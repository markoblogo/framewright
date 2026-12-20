const $=s=>document.querySelector(s), reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const landscape='assets/fw-landscape.mp4',portrait='assets/fw-portrait.mp4';
const intro=$('#intro'),iv=$('#intro-video');
function finishIntro(){intro.classList.add('done');iv.pause();}
if(reduced)finishIntro();else{iv.src=matchMedia('(max-width:600px)').matches?portrait:landscape;iv.onended=finishIntro;iv.onerror=finishIntro;iv.play().catch(finishIntro);setTimeout(finishIntro,2300);}
const hv=$('#hero-video');$('#replay').onclick=()=>{iv.pause();hv.src=landscape;hv.muted=false;$('.hero-art').classList.add('playing');hv.currentTime=0;hv.play().catch(()=>$('.hero-art').classList.remove('playing'));};hv.onended=()=>$('.hero-art').classList.remove('playing');
let counterSeen=false,currentCounts={"methods":10,"profiles":23,"reviews":437,"films":341,"trials":344};
function countUp(){for(const el of document.querySelectorAll('[data-count]')){const n=currentCounts[el.dataset.count];if(reduced){el.textContent=n;continue;}const start=performance.now();function frame(t){const p=Math.min(1,(t-start)/850);el.textContent=Math.round(n*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(frame);}requestAnimationFrame(frame);}}
new IntersectionObserver((entries,o)=>{if(entries.some(e=>e.isIntersecting)){counterSeen=true;countUp();o.disconnect();}},{threshold:.2}).observe($('.counters'));
const base='https://raw.githubusercontent.com/markoblogo/framewright/main/';
async function readJSON(url){const r=await fetch(url,{cache:'no-cache',signal:AbortSignal.timeout(8000)});if(!r.ok)throw Error('Source unavailable');return r.json();}
function selectProfile(candidate,current){const date=p=>typeof p?.updated==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(p.updated)?p.updated:'';return date(candidate)&&date(candidate)>=date(current)?candidate:current;}
function applyProfile(p){if(typeof p.description==='string'){const el=$('#description'),name='Anton Biletskiy (ABVx)',parts=p.description.split(name);el.textContent='';if(parts.length===2){const a=document.createElement('a');a.textContent=name;a.href='https://abvx.xyz/';a.target='_blank';a.rel='noopener noreferrer';el.append(document.createTextNode(parts[0]),a,document.createTextNode(parts[1]));}else el.textContent=p.description;}if(typeof p.headline==='string'){const h=$('#headline');h.textContent='';const parts=p.headline.match(/^(.+?[.!?])\s+(.+)$/);if(parts){h.append(document.createTextNode(parts[1]),document.createElement('br'));let em=document.createElement('em');em.textContent=parts[2];h.append(em);}else h.textContent=p.headline;}if(typeof p.boundary==='string'&&$('#boundary'))$('#boundary').textContent=p.boundary;if(Array.isArray(p.capabilities)&&p.capabilities.length===3){document.querySelectorAll('.capabilities article').forEach((a,i)=>{a.querySelector('h3').textContent=p.capabilities[i].title;a.querySelector('p').textContent=p.capabilities[i].text;});}}
async function updateData(){let snapshot;try{snapshot=await readJSON('snapshot.json');}catch{return;}try{let saved=JSON.parse(localStorage.getItem('fw-catalogue'));if(saved&&saved.counts&&saved.profile&&saved.date&&saved.evidenceVersion===1)snapshot={...(saved.date>snapshot.date?saved:snapshot),profile:selectProfile(saved.profile,snapshot.profile)};}catch{}applyProfile(snapshot.profile);currentCounts=snapshot.counts;if(counterSeen)countUp();const sources=[base+'docs/public-profile.json',base+'skills/video-production-router/references/catalog.json',base+'skills/video-production-router/references/tools.json',base+'skills/video-production-router/references/review-ledger.json','https://api.github.com/repos/markoblogo/framewright/releases?per_page=10',base+'docs/public-evidence.json'];
const r=await Promise.allSettled(sources.map(readJSON));const toolsOK=[['methods',1],['tools',2],['tools',3]].every(([key,i])=>Array.isArray(r[i].value?.[key]));
const evidence=r[5].value;
const storiesOK=Array.isArray(evidence?.films) && Array.isArray(evidence?.trials) &&
  /^\d{4}-\d{2}-\d{2}$/.test(evidence.updated) && evidence.updated>=snapshot.date;
const countsOK=toolsOK && storiesOK;
if(r[0].status==='fulfilled')snapshot.profile=selectProfile(r[0].value,snapshot.profile);
if(countsOK){
  snapshot.counts={methods:r[1].value.methods.length,profiles:r[2].value.tools.length,
    reviews:r[3].value.tools.length,films:evidence.films.length,trials:evidence.trials.length};
  snapshot.date=evidence.updated;
  currentCounts=snapshot.counts;
  countUp();
}
if(r[4].status==='fulfilled'){const rel=r[4].value.find(v=>!v.draft);if(rel&&/^https:\/\/github.com\/markoblogo\/framewright\/releases\//.test(rel.html_url))snapshot.release=rel;}
applyProfile(snapshot.profile);const rel=snapshot.release;if(rel){const a=$('#release');a.textContent=rel.tag_name+' · '+(rel.prerelease?'experimental release ↗':'release ↗');a.href=rel.html_url;}
$('#data-status').textContent=(countsOK?'Catalogue read from GitHub · ':'Saved catalogue · ')+snapshot.date+'. Format variants count once. Trials include partial and failed attempts. '+snapshot.counts.profiles+' detailed tool profiles. Review entries include untested candidates.'+(r[0].status==='fulfilled'?'':' Description uses the saved snapshot.');
try{if(countsOK)localStorage.setItem('fw-catalogue',JSON.stringify({...snapshot,evidenceVersion:1}));}catch{}}
updateData();
let ids=['zZx5ZM5p59g','RGHZ8AY3Z2k','_fkugk-1FbA','oObZ_K32IDI','4almCynPti8','qwEvrajpM-o'];
const titles={'zZx5ZM5p59g':'Can I Speak to a Human? · A Robot Meets CAPTCHA','RGHZ8AY3Z2k':'Can This AI-Built World Leave the Browser?','_fkugk-1FbA':'One Robot. Many Bodies. Meet TeCoBot','oObZ_K32IDI':'AI Can Rewrite It. Who Maintains It?','4almCynPti8':"The Brain Is Onboard. The Battery Isn’t.",'qwEvrajpM-o':'AI Is Coming for Your Nose'};
let index=0,player,playing=false,apiReady=false,playlistLive=false,userSelected=false,nativeIndexes=[];
function show(){const id=ids[index];$('#film-cover').src='https://i.ytimg.com/vi/'+id+'/maxresdefault.jpg';$('#film-cover').onerror=function(){this.onerror=null;this.src='https://i.ytimg.com/vi/'+id+'/hqdefault.jpg';};$('#film-cover').alt=titles[id]||'Framewright film preview';$('#film-title').textContent=titles[id]||'Framewright experiment';$('#film-count').textContent=String(index+1).padStart(2,'0')+' / '+String(ids.length).padStart(2,'0');$('#left-preview img').src='https://i.ytimg.com/vi/'+ids[(index-1+ids.length)%ids.length]+'/mqdefault.jpg';$('#right-preview img').src='https://i.ytimg.com/vi/'+ids[(index+1)%ids.length]+'/mqdefault.jpg';$('#play').style.display=playing?'none':'block';}
function select(delta){userSelected=true;if(player?.pauseVideo)player.pauseVideo();index=(index+delta+ids.length)%ids.length;playing=false;show();}
$('#prev').onclick=$('#left-preview').onclick=()=>select(-1);$('#next').onclick=$('#right-preview').onclick=()=>select(1);show();
function capturePlaylist(){
 const choice=FramewrightPlaylist.choose(player?.getPlaylist?.(),ids[index],userSelected||playlistLive);
 if(!choice)return;
 ids=choice.ids;nativeIndexes=choice.nativeIndexes;index=choice.index;playlistLive=true;
 const data=player?.getVideoData?.();if(data?.video_id===ids[index]&&data.title)titles[ids[index]]=data.title;
 $('#playlist-status').textContent='Newest first · live YouTube playlist · '+ids.length+' films available.';show();
}
window.onYouTubeIframeAPIReady=()=>{apiReady=true;player=new YT.Player('player',{host:'https://www.youtube-nocookie.com',width:'100%',height:'100%',playerVars:{listType:'playlist',list:'PLXX_Mo7C9ZvA',playsinline:1,origin:location.origin,rel:0},events:{onReady:()=>{capturePlaylist();for(let i=1;i<=8;i++)setTimeout(()=>{if(!playlistLive)capturePlaylist();},i*700);},onStateChange:e=>{if(e.data===1){playing=true;$('#play').style.display='none';const n=nativeIndexes.indexOf(player.getPlaylistIndex());if(n>=0&&n<ids.length){index=n;$('#film-count').textContent=String(n+1).padStart(2,'0')+' / '+ids.length;$('#film-title').textContent=titles[ids[n]]||'Framewright experiment';}}},onError:()=>{$('#playlist-status').textContent='YouTube playback unavailable here. Open the full playlist ↗';}}});};
new IntersectionObserver((es,o)=>{if(es.some(e=>e.isIntersecting)){const script=document.createElement('script');script.src='https://www.youtube.com/iframe_api';script.onerror=()=>{$('#playlist-status').textContent='Selected examples · open the playlist for the latest additions.';};document.head.append(script);o.disconnect();}},{rootMargin:'200px'}).observe($('#work'));
$('#play').onclick=()=>{userSelected=true;if(player?.playVideoAt&&playlistLive){$('#play').style.display='none';player.playVideoAt(nativeIndexes[index]);}else{const f=document.createElement('iframe');f.title=titles[ids[index]]||'Framewright film';f.src='https://www.youtube-nocookie.com/embed/'+ids[index]+'?autoplay=1&list=PLXX_Mo7C9ZvA&rel=0';f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;$('#player').replaceWith(f);$('#play').style.display='none';}};
$('#contact-form').onsubmit=e=>{e.preventDefault();const n=$('#name').value.trim(),email=$('#email').value.trim(),m=$('#message').value.trim();if(!n||!email||!m)return;const body=m+'\n\nFrom: '+n+' <'+email+'>';location.href='mailto:a.biletskiy@gmail.com?subject='+encodeURIComponent('Framewright enquiry from '+n)+'&body='+encodeURIComponent(body);$('#form-status').textContent='Your email app should open with a draft. Review it there and send when ready. You can also email the address shown on this page.';};

// The podcast is independent of the work carousel; no iframe is created until a click.
const podcastPlay=document.getElementById('podcast-play');
const podcastDialog=document.getElementById('podcast-dialog');
if(podcastPlay&&podcastDialog){
 podcastPlay.addEventListener('click',event=>{
  if(event.ctrlKey||event.metaKey||event.shiftKey||event.altKey)return;
  event.preventDefault();if(player?.pauseVideo)player.pauseVideo();
  const frame=document.createElement('iframe');frame.title='Beyond the Render Episode II — Real Footage, Real Decisions';
  frame.src='https://www.youtube-nocookie.com/embed/OGhqLts5ZBM?autoplay=1&rel=0&playsinline=1';
  frame.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';frame.allowFullscreen=true;frame.referrerPolicy='strict-origin-when-cross-origin';
  document.getElementById('podcast-player').replaceChildren(frame);podcastDialog.showModal();document.getElementById('podcast-close').focus();
 });
 document.getElementById('podcast-close').addEventListener('click',()=>podcastDialog.close());
 podcastDialog.addEventListener('click',event=>{const r=podcastDialog.getBoundingClientRect();if(event.target===podcastDialog&&(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom))podcastDialog.close();});
 podcastDialog.addEventListener('close',()=>{document.getElementById('podcast-player').replaceChildren();podcastPlay.focus({preventScroll:true});});
}
