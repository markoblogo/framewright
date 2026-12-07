/*!
 * scroll-video.js v3 — vídeo controlado pelo scroll. Zero dependências. Vários por página.
 *
 * MODO VÍDEO (recomendado: qualidade cheia, arquivo leve, decodificação por hardware)
 * <section class="sv" data-src="media/tour.mp4" data-poster="media/tour.jpg"
 *          data-src-mobile="media/tour-m.mp4" data-poster-mobile="media/tour-m.jpg" data-length="500">
 *   <div class="sv-sticky">
 *     <div class="sv-step" data-from="0.05" data-to="0.30">…texto…</div>
 *   </div>
 * </section>
 * O MP4 precisa ser gerado com engine/make-video.sh (keyframes curtos = busca instantânea).
 *
 * MODO QUADROS (alternativa: sequência de imagens em <canvas>, com crossfade entre quadros)
 * <section class="sv" data-frames="frames/tour/f_" data-count="167" data-ext="webp">…</section>
 *
 * data-length  altura do trecho em vh (quanto scroll o vídeo consome). padrão 500
 * data-speed   alternativa ao data-length: 1 = 4 s de vídeo por tela rolada (2 = mais rápido).
 *              A altura é calculada quando o vídeo informa a duração.
 * data-smooth  0–1, quanto o vídeo persegue o scroll por quadro de tela. 1 = colado. padrão 0.22
 * data-fit     cover | contain. padrão cover
 *
 * data-timemap "p:t,p:t,…" mapa não linear scroll → tempo (ambos 0–1). Ex.: "0:0,0.4:0.45,0.5:0.48,1:1"
 *              faz o vídeo andar devagar entre 40% e 50% do scroll (pausa sem quadro duplicado).
 * data-snap    salto maior que isso (0–1) vai direto, sem perseguir (recarregar no meio). padrão 0.3
 * data-reduced "static": com prefers-reduced-motion o vídeo não carrega e o section ganha .sv-static
 *              (a página mostra a versão estática).
 * Um .sv-frame dentro do .sv-sticky recebe o vídeo (para a página mover/recortar o quadro).
 * data-alpha   "stacked": vídeo com transparência gerado pelo engine/make-alpha.mjs (cor em cima,
 *              máscara embaixo). Vira um <canvas class="sv-media sv-alpha"> por cima da página; a capa
 *              (PNG transparente em data-poster) aparece até o 1º quadro e fica se o WebGL/vídeo falhar.
 *
 * No <section>: CSS vars --p (progresso 0–1) e --load (0–1); classes .is-ready, .is-loaded, .is-failed.
 * Em cada .sv-step: classe .is-active dentro da janela e --sp (0–1) progresso local.
 * Evento "sv:progress": detail {progress (scroll cru), smooth (progresso suavizado = o que o vídeo
 * mostra; use este para animar geometria em sincronia), time, duration}. Evento "sv:error" se o vídeo falhar.
 */
(function () {
  'use strict';
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  class ScrollVideo {
    constructor(el) {
      this.el = el;
      const d = el.dataset;
      this.smooth = parseFloat(d.smooth || '0.22');
      this.snap = parseFloat(d.snap || '0.3');
      this.fit = d.fit || 'cover';
      this.map = (d.timemap || '0:0,1:1').split(',').map((pt) => pt.split(':').map(Number)).sort((a, b) => a[0] - b[0]);
      if (d.reduced === 'static' && matchMedia('(prefers-reduced-motion: reduce)').matches) {
        el.classList.add('sv-static'); return;
      }
      el.style.setProperty('--sv-length', (d.length || 500) + 'vh');
      this.sticky = el.querySelector('.sv-sticky');
      this.host = el.querySelector('.sv-frame') || this.sticky;
      this.steps = [...el.querySelectorAll('.sv-step')].map((s) => ({
        el: s, from: parseFloat(s.dataset.from || 0), to: parseFloat(s.dataset.to || 1), on: null,
      }));
      this.progress = 0; this.sp = 0; this.current = 0; this.visible = false; this.fresh = true;

      this.tick = this.tick.bind(this);
      this.measure = this.measure.bind(this);
      this.onScroll = this.onScroll.bind(this);

      // Celular em pé usa a versão vertical leve, se existir (decidido uma vez, sem troca no resize).
      const mobile = d.srcMobile && matchMedia('(orientation: portrait) and (max-width: 900px)').matches;
      if (d.src) this.setupVideo(mobile ? d.srcMobile : d.src, mobile ? (d.posterMobile || d.poster) : d.poster);
      else this.setupFrames();

      this.measure();
      window.addEventListener('resize', this.measure, { passive: true });
      new ResizeObserver(() => this.measure()).observe(document.body); // fontes/imagens mudam a altura da página
      window.addEventListener('scroll', this.onScroll, { passive: true });
      new IntersectionObserver(([e]) => { this.visible = e.isIntersecting; if (this.visible) this.start(); },
        { rootMargin: '50% 0px' }).observe(el);
      this.onScroll();
    }

    /* ---------- geometria: medida 1x, sem getBoundingClientRect no scroll ---------- */
    measure() {
      const r = this.el.getBoundingClientRect();
      const prev = this.span, w = window.innerWidth, h = window.innerHeight;
      // posição no filme medida com a geometria ANTERIOR (vale mesmo se o scroll mudou junto com o resize)
      const p = prev > 0 ? clamp((window.scrollY - this.top) / prev, 0, 1) : this.progress;
      this.top = r.top + window.scrollY;
      this.span = r.height - h;
      // Janela redimensionada dentro do trecho: mantém o mesmo ponto do filme (altura em vh muda o span).
      // Só em mudança real de janela: a barra do navegador do celular (±100px de altura) não mexe no scroll.
      const resized = this.vw && (w !== this.vw || Math.abs(h - this.vh) > 150);
      this.vw = w; this.vh = h;
      if (resized && prev > 0 && p > 0 && p < 1 && Math.abs(this.span - prev) > 1) {
        window.scrollTo(0, this.top + p * this.span);
      }
      if (this.canvas) this.sizeCanvas();
      this.onScroll();
    }

    onScroll() {
      const p = this.span > 0 ? clamp((window.scrollY - this.top) / this.span, 0, 1) : 0;
      this.progress = p;
      this.el.style.setProperty('--p', p.toFixed(4));
      for (const s of this.steps) {
        const sp = (p - s.from) / (s.to - s.from);
        const on = sp >= 0 && sp <= 1;
        if (on !== s.on) { s.el.classList.toggle('is-active', on); s.on = on; }
        if (on) s.el.style.setProperty('--sp', sp.toFixed(3));
      }
      this.start();
    }

    length() { return this.video ? (this.duration || 0) : (this.count - 1); }
    start() { if (!this.raf) this.raf = requestAnimationFrame(this.tick); }

    // mapa não linear: interpolação linear entre os pontos de data-timemap
    timeAt(p) {
      const m = this.map;
      if (p <= m[0][0]) return m[0][1];
      for (let i = 1; i < m.length; i++) {
        if (p <= m[i][0]) { const [p0, t0] = m[i - 1], [p1, t1] = m[i]; return t0 + (t1 - t0) * ((p - p0) / (p1 - p0 || 1)); }
      }
      return m[m.length - 1][1];
    }

    // Uma só fonte de verdade: o progresso suavizado (sp). Tempo do vídeo e geometria saem dele.
    tick() {
      this.raf = 0;
      const diff = this.progress - this.sp;
      if (this.fresh || Math.abs(diff) > this.snap || Math.abs(diff) < 0.00015) this.sp = this.progress;
      else this.sp += diff * this.smooth;
      this.fresh = false;
      this.current = this.timeAt(this.sp) * this.length();
      this.video ? this.seek() : this.draw();
      this.el.dispatchEvent(new CustomEvent('sv:progress', {
        detail: { progress: this.progress, smooth: this.sp, time: this.video ? this.current : this.current / (this.count - 1), duration: this.duration || 1 },
      }));
      if ((this.sp !== this.progress || this.pending) && this.visible) this.start();
    }

    /* ---------------------------------- VÍDEO ---------------------------------- */
    setupVideo(src, poster) {
      const v = this.video = document.createElement('video');
      v.className = 'sv-media';
      v.muted = true; v.playsInline = true; v.preload = 'auto';
      v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.disablePictureInPicture = true;
      v.setAttribute('aria-hidden', 'true');
      v.style.objectFit = this.fit;
      if (this.el.dataset.alpha === 'stacked') this.setupAlpha(v, poster);
      else { if (poster) v.poster = poster; this.host.prepend(v); }
      if (poster) this.el.classList.add('is-ready');
      v.addEventListener('error', () => {
        if (this.posterImg) this.posterImg.style.visibility = 'visible';
        this.el.classList.add('is-failed');
        this.el.dispatchEvent(new CustomEvent('sv:error'));
      });

      v.addEventListener('loadedmetadata', () => {
        this.duration = v.duration - 0.001;
        const sp = parseFloat(this.el.dataset.speed || '');
        if (sp > 0 && !this.el.dataset.length) {
          this.el.style.setProperty('--sv-length', Math.max(150, 100 + (v.duration / (4 * sp)) * 100) + 'vh');
          this.measure();
        }
        this.onScroll();
      });
      v.addEventListener('loadeddata', () => this.el.classList.add('is-ready'));
      v.addEventListener('seeked', () => { if (this.pending) this.start(); });
      v.addEventListener('loadeddata', () => this.start()); // 1º quadro certo ao abrir no meio

      // Só baixa quando a seção está a ~1,5 tela de distância (o 1º vídeo da página baixa na hora).
      const io = new IntersectionObserver(([e]) => {
        if (!e.isIntersecting) return;
        io.disconnect(); this.fetchVideo(src);
      }, { rootMargin: '150% 0px' });
      io.observe(this.el);
    }

    /* ------------------------- VÍDEO COM TRANSPARÊNCIA ------------------------- */
    setupAlpha(v, poster) {
      v.className = 'sv-alpha-src';
      v.style.cssText = 'position:absolute;left:0;top:0;width:2px;height:2px;opacity:0;pointer-events:none';
      const c = this.alphaCanvas = document.createElement('canvas');
      c.className = 'sv-media sv-alpha'; c.setAttribute('aria-hidden', 'true'); c.style.objectFit = 'contain';
      this.host.prepend(c);
      if (poster) {
        const img = this.posterImg = document.createElement('img');
        img.className = 'sv-media sv-poster'; img.alt = ''; img.src = poster; img.style.objectFit = 'contain';
        this.host.prepend(img);                                   // embaixo do canvas
      }
      this.host.append(v);
      const gl = c.getContext('webgl', { premultipliedAlpha: true, alpha: true, antialias: false, preserveDrawingBuffer: false });
      if (!gl) return;                                            // sem WebGL: fica a capa
      const sh = (type, src) => { const o = gl.createShader(type); gl.shaderSource(o, src); gl.compileShader(o); return o; };
      const pr = gl.createProgram();
      gl.attachShader(pr, sh(gl.VERTEX_SHADER, 'attribute vec2 p;varying vec2 uv;void main(){uv=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}'));
      gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, 'precision mediump float;varying vec2 uv;uniform sampler2D t;uniform float e;' +
        'void main(){vec3 col=texture2D(t,vec2(uv.x,min(uv.y*.5,.5-e))).rgb;float a=texture2D(t,vec2(uv.x,.5+e+uv.y*(.5-e))).r;gl_FragColor=vec4(col*a,a);}'));
      gl.linkProgram(pr); gl.useProgram(pr);
      const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
      const loc = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
      const tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tex);
      for (const [k, val] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, val);
      this.gl = gl; this.glE = gl.getUniformLocation(pr, 'e');
      const draw = () => this.drawAlpha();
      v.addEventListener('seeked', draw);
      v.addEventListener('loadeddata', draw);
    }

    drawAlpha() {
      const v = this.video, gl = this.gl, c = this.alphaCanvas;
      if (!gl || !v.videoWidth || v.readyState < 2) return;
      const w = v.videoWidth, h = v.videoHeight / 2;
      if (c.width !== w || c.height !== h) { c.width = w; c.height = h; gl.viewport(0, 0, w, h); }
      try { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, v); } catch (e) { return; }
      gl.uniform1f(this.glE, 0.5 / v.videoHeight);
      gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      if (this.posterImg && !this.drawn) { this.drawn = true; this.posterImg.style.visibility = 'hidden'; this.el.classList.add('is-drawn'); }
    }

    // Baixa o arquivo inteiro e toca da memória: busca local = sem espera de rede no scroll.
    fetchVideo(src) {
      const v = this.video;
      fetch(src).then(async (res) => {
        if (!res.ok) throw new Error(res.status);
        const total = +res.headers.get('content-length') || 0;
        if (!res.body || !total) return res.blob();
        const reader = res.body.getReader(), chunks = []; let got = 0;
        for (;;) {
          const { done, value } = await reader.read();
          if (done) break;
          chunks.push(value); got += value.length;
          this.el.style.setProperty('--load', (got / total).toFixed(3));
        }
        return new Blob(chunks, { type: 'video/mp4' });
      }).then((blob) => {
        v.src = URL.createObjectURL(blob);
        this.el.style.setProperty('--load', 1);
        this.el.classList.add('is-loaded');
      }).catch(() => { v.src = src; });
    }

    seek() {
      const v = this.video;
      if (!this.duration) return;
      const t = clamp(this.current, 0, this.duration);
      if (v.seeking) { this.pending = true; return; }   // nunca empilha buscas
      this.pending = false;
      if (Math.abs(v.currentTime - t) > 1 / 120) v.currentTime = t;
    }

    /* --------------------------------- QUADROS --------------------------------- */
    setupFrames() {
      const d = this.el.dataset;
      this.base = d.frames; this.count = parseInt(d.count, 10);
      this.ext = d.ext || 'webp'; this.pad = parseInt(d.pad || '4', 10);
      this.canvas = this.el.querySelector('.sv-canvas') || Object.assign(document.createElement('canvas'), { className: 'sv-canvas sv-media' });
      if (!this.canvas.parentNode) this.host.prepend(this.canvas);
      this.ctx = this.canvas.getContext('2d', { alpha: false });
      this.frames = new Array(this.count); this.loaded = 0; this.drawnKey = '';
      this.sizeCanvas(); this.loadFrames();
    }

    sizeCanvas() {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      this.canvas.width = Math.round(this.canvas.clientWidth * dpr);
      this.canvas.height = Math.round(this.canvas.clientHeight * dpr);
      this.drawnKey = ''; this.draw();
    }

    loadFrames() {
      const seen = new Uint8Array(this.count), q = [];
      const push = (i) => { if (i < this.count && !seen[i]) { seen[i] = 1; q.push(i); } };
      push(0); push(this.count - 1);
      for (let step = 64; step >= 1; step >>= 1) for (let i = 0; i < this.count; i += step) push(i);
      let next = 0;
      const worker = () => {
        if (next >= q.length) return;
        const i = q[next++], img = new Image();
        img.src = this.base + String(i + 1).padStart(this.pad, '0') + '.' + this.ext;
        img.decode().then(() => {
          this.frames[i] = img; this.loaded++;
          this.el.style.setProperty('--load', (this.loaded / this.count).toFixed(3));
          if (this.loaded === this.count) this.el.classList.add('is-loaded');
          this.drawnKey = ''; this.draw(); worker();
        }, () => { this.loaded++; worker(); });
      };
      for (let k = 0; k < 6; k++) worker();
    }

    nearest(i) {
      if (this.frames[i]) return this.frames[i];
      for (let o = 1; o < this.count; o++) {
        if (this.frames[i - o]) return this.frames[i - o];
        if (this.frames[i + o]) return this.frames[i + o];
      }
      return null;
    }

    paint(img, alpha) {
      const { width: cw, height: ch } = this.canvas, iw = img.naturalWidth, ih = img.naturalHeight;
      const s = this.fit === 'contain' ? Math.min(cw / iw, ch / ih) : Math.max(cw / iw, ch / ih);
      this.ctx.globalAlpha = alpha;
      this.ctx.drawImage(img, (cw - iw * s) / 2, (ch - ih * s) / 2, iw * s, ih * s);
    }

    // Crossfade entre o quadro atual e o próximo: 12 fps de imagem parecem movimento contínuo.
    draw() {
      if (!this.ctx) return;
      const f = clamp(this.current, 0, this.count - 1), i = Math.floor(f), frac = f - i;
      const a = this.nearest(i), b = frac > 0.02 ? this.frames[i + 1] : null;
      const key = i + ':' + (b ? frac.toFixed(2) : 0);
      if (!a || key === this.drawnKey) return;
      this.paint(a, 1);
      if (b) this.paint(b, frac);
      this.drawnKey = this.frames[i] ? key : '';
      this.el.classList.add('is-ready');
    }
  }

  const init = () => document.querySelectorAll('.sv:not([data-sv-init])').forEach((el) => {
    el.dataset.svInit = '1';
    el.scrollVideo = new ScrollVideo(el);
  });
  window.ScrollVideo = ScrollVideo;
  window.initScrollVideos = init;
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
