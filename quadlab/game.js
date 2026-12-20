'use strict';

let current=0,P=levels[0].points,paths=[],used=[];
const saves=new Map();
const steps=document.querySelector('.steps');
levels.forEach((l,i)=>{
 const b=document.createElement('button');b.textContent=String(i+1).padStart(2,'0');
 b.title=l.name;b.setAttribute('aria-label','Level '+(i+1)+' · '+l.name);b.onclick=()=>loadLevel(i);steps.append(b);
});
function loadLevel(i){
 saves.set(current,{faces,history,used});
 current=i;P=levels[i].points;
 paths=routes(levels[i]);
 ({faces,history,used}=saves.get(i)||{faces:initial(),history:[],used:[]});
 $('level').textContent='Level '+(i+1)+' / '+levels.length;
 $('name').textContent=levels[i].name;
 $('rule').textContent=levels[i].rule;
 $('vertices').textContent=P.length;
 [...steps.children].forEach((el,k)=>el.setAttribute('aria-pressed',String(k===i)));
 theme(i);cancel();
}
const degree=i=>used.filter(pair=>pair.includes(i)).length;
const available=i=>degree(i)<capacity(levels[current],i);
const options=()=>paths.filter(path=>used.every(([a,b])=>path.some(([u,v])=>key(a,b)===key(u,v))));
const initial=()=>[P.map((_,i)=>i)];
let faces=initial(),history=[],selected=null,guide=[],smooth=true;
const xy=i=>P[i].join(',');
const key=(a,b)=>a<b?a+':'+b:b+':'+a;
const edges=f=>f.map((a,i)=>[a,f[(i+1)%f.length]]);
const adjacent=(a,b)=>faces.some(f=>edges(f).some(([x,y])=>key(x,y)===key(a,b)));
const shared=(a,b)=>faces.find(f=>f.includes(a)&&f.includes(b));
const solved=()=>faces.every(f=>f.length===4);
const count=()=>faces.filter(f=>f.length===4).length;
function cut(a,b){
 const face=shared(a,b);
 if(!face)return 'That cut would cross an edge. Try another point.';
 if(adjacent(a,b))return 'Already connected. Choose a point farther away.';
 const [i,j]=[face.indexOf(a),face.indexOf(b)].sort((x,y)=>x-y);
 if((j-i)%2===0)return 'That leaves an odd-sided face. Skip two dots along this face.';
 if(!available(a)||!available(b))return 'This dot has no cuts left.';
 if(!options().some(path=>path.some(([u,v])=>key(a,b)===key(u,v))))return 'This cut would block the solution. Choose a different endpoint.';
 history.push(faces);used.push([a,b]);
 faces=faces.filter(f=>f!==face).concat([face.slice(i,j+1),face.slice(j).concat(face.slice(0,i+1))]);
 return '';
}
function pick(i){
 if(solved())return;
 guide=[];
 if(!available(i))attempts[current].clean=false;
 if(!available(i))return render("That dot is unavailable. Try another.","warn");
 if(selected===null){selected=i;return render('Choose a second dot on the same face.');}
 if(selected===i)return cancel();
 const error=cut(selected,i);
 if(error)attempts[current].clean=false;
 if(error)return render(error,'warn');
 selected=null;render();flash();
}
function cancel(){selected=null;guide=[];render()}
$('hint').onclick=()=>{
 if(solved())return;
 attempts[current].solo=false;
 guide=options()[0].find(([a,b])=>!adjacent(a,b));selected=null;render('Connect the two dots on the dashed line.');
};
$('reset').onclick=()=>{history=[];used=[];faces=initial();attempts[current]=fresh();cancel()};
$('again').onclick=()=>{if(current+1<levels.length)loadLevel(current+1);else showMap()};
$('undo').onclick=()=>{if(history.length){attempts[current].clean=false;faces=history.pop();used.pop()}cancel()};
document.addEventListener('keydown',e=>{
 if($('game').hidden)return;
 if(e.key==='Escape'){if(selected!==null||guide.length)cancel();else showMap()}
 if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='z'){e.preventDefault();$('undo').click()}
});
function render(msg='',style=''){
 const win=solved();
 document.body.classList.toggle('won',win);
 $('score').textContent=count()+' / '+(P.length/2-1);$('cuts').textContent=history.length+' / '+(P.length/2-2);
 $('undo').disabled=!history.length;
 record(win);
 $('export').disabled=!win;
 $('again').textContent=current===levels.length-1?'Map →':'Next →';
 $('msg').textContent=win?'Level clear! '+(1+Number(attempts[current].solo)+Number(attempts[current].clean))*100+' pts · OBJ ready':msg||(count()?'Keep going. Split a blue face.':'Select a dot to start your first cut.');
 $('msg').className=win?'good':style;
 let s='<defs><linearGradient id="plate" x2=".3" y2="1"><stop stop-color="#49738a"/><stop offset="1" stop-color="#21394b"/></linearGradient></defs>';
 const outline=P.map((_,i)=>xy(i)).join(' ');
 s+='<polygon points="'+outline+'" fill="#071013" transform="translate(0 13)"/>';
 for(const f of faces){
  const done=f.length===4;
  const [x,y]=average(f.map(i=>P[i]));
  s+='<polygon points="'+f.map(xy).join(' ')+'" fill="'+(done?'#235c52':'url(#plate)')+'" stroke="'+(done?'#92edca':'#9bc7dc')+'" stroke-width="2.5"/>';
  s+='<text x="'+x+'" y="'+(y+6)+'" fill="'+(done?'#c5ffe4':'#d7e9ef')+'" text-anchor="middle" font-family="monospace" font-size="18">'+(done?'':f.length+' SIDES')+'</text>';
 }
 if(guide.length)s+='<polyline points="'+guide.map(xy).join(' ')+'" stroke="#ffd28c" stroke-dasharray="9 8" stroke-width="3"/>';
 s+='<line id="aim" stroke="#adfbd3" stroke-width="2" stroke-dasharray="6 5" pointer-events="none"/>';
 P.forEach(([x,y],i)=>{
  const locked=levels[current].locked?.includes(i),hub=levels[current].hubs?.includes(i);
  const c=locked?'#ff8b82':selected===i?'#86ffcf':guide.includes(i)?'#ffd28c':!available(i)?'#67818c':hub?'#ffd28c':'#f1faf9';
  s+='<g class="point" data-i="'+i+'" role="button" aria-label="Vertex '+(i+1)+'" tabindex="0" transform="translate('+x+' '+y+')"><circle r="36" fill="transparent"/><circle class="node" r="'+(c==='#f1faf9'?10:15)+'" fill="'+c+'" stroke="#0c202a" stroke-width="4"/>'+(locked||hub?'<text y="6" fill="#0c202a" font-family="Arial" font-weight="bold" font-size="18" text-anchor="middle">'+(locked?'×':2-degree(i))+'</text>':'')+'</g>';
 });
 $('mesh').innerHTML=s;
 for(const el of document.querySelectorAll('.point')){
  el.onclick=()=>pick(+el.dataset.i);
  el.onkeydown=e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();el.click();document.querySelector('[data-i="'+el.dataset.i+'"]').focus()}};
 }
 rebuild();
}
$('mesh').onpointermove=e=>{
 if(selected===null||e.pointerType==='touch')return;
 const pos=new DOMPoint(e.clientX,e.clientY).matrixTransform($('mesh').getScreenCTM().inverse());
 const [x,y]=P[selected];for(const [k,v] of Object.entries({x1:x,y1:y,x2:pos.x,y2:pos.y}))$('aim').setAttribute(k,v);
};
$('mesh').onpointerleave=()=>$('aim').setAttribute('x2',$('aim').getAttribute('x1')||0)||$('aim').setAttribute('y2',$('aim').getAttribute('y1')||0);
const average=ps=>ps[0].map((_,i)=>ps.reduce((s,p)=>s+p[i],0)/ps.length);
// A closed plate with matching top and bottom cuts. Every edge has two faces.
function plate(){
 const v=[-1,1].flatMap(side=>P.map(([x,y])=>[x-360,y-235,side*52]));
 return {v,f:[...faces,...faces.map(f=>f.map(i=>i+P.length).reverse()),...edges(initial()[0]).map(([a,b])=>[b,a,a+P.length,b+P.length])]};
}
function subdivide({v,f}){
 const centers=f.map(face=>average(face.map(i=>v[i])));
 const E=new Map(),around=v.map(()=>[]),mid=v.map(()=>[]);
 f.forEach((face,i)=>edges(face).forEach(([a,b])=>{
  around[a].push(centers[i]);const k=key(a,b);
  if(!E.has(k))E.set(k,{a,b,c:[]});
  E.get(k).c.push(centers[i]);
 }));
 const next=[...v,...centers],quads=[];
 for(const edge of E.values()){
  const {a,b,c}=edge,m=average([v[a],v[b]]);
  mid[a].push(m);mid[b].push(m);
  edge.id=next.push(average([v[a],v[b],...c]))-1;
 }
 v.forEach((p,i)=>{
  const n=around[i].length,F=average(around[i]),R=average(mid[i]);
  next[i]=p.map((x,j)=>(F[j]+2*R[j]+(n-3)*x)/n);
 });
 f.forEach((face,i)=>face.forEach((a,j)=>{
  const at=k=>E.get(key(a,face[(j+k+face.length)%face.length])).id;
  quads.push([a,at(1),v.length+i,at(-1)]);
 }));
 return {v:next,f:quads};
}
let model,yaw=.27,pitch=.77,drag;
const canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d');
function rebuild(){
 $('mode').textContent=(smooth?'Catmull–Clark':'Base mesh')+' · Drag to rotate';
 model=plate();if(smooth)model=subdivide(subdivide(model));
 $('raw').setAttribute('aria-pressed',String(!smooth));$('smooth').setAttribute('aria-pressed',String(smooth));draw();
}
function draw(){
 const w=canvas.clientWidth,h=canvas.clientHeight,r=Math.min(devicePixelRatio,2);
 canvas.width=w*r;canvas.height=h*r;ctx.scale(r,r);
 const pts=model.v.map(([x,y,z])=>{
  const u=x*Math.cos(yaw)-y*Math.sin(yaw),a=x*Math.sin(yaw)+y*Math.cos(yaw);
  return [u,a*Math.cos(pitch)-z*Math.sin(pitch),a*Math.sin(pitch)+z*Math.cos(pitch)];
 });
 const scale=Math.min((w-44)/Math.max(...pts.map(p=>Math.abs(p[0])*2)),(h-22)/Math.max(...pts.map(p=>Math.abs(p[1])*2)));
 const shapes=model.f.map(f=>f.map(i=>pts[i])).sort((a,b)=>average(a)[2]-average(b)[2]);
 for(const poly of shapes){
  const [a,b,c]=poly,U=b.map((x,i)=>x-a[i]),V=c.map((x,i)=>x-a[i]);
  const [x,y,z]=U.map((_,i)=>U[(i+1)%3]*V[(i+2)%3]-U[(i+2)%3]*V[(i+1)%3]);
  if(z>0)continue;
  const l=Math.max(0,(x*.25+y*.68-z*.68)/Math.hypot(x,y,z));
  ctx.beginPath();poly.forEach(([u,v])=>ctx.lineTo(w/2+u*scale,h/2+v*scale));ctx.closePath();
  ctx.fillStyle='hsl('+(solved()?162:199)+' 26% '+(20+l*55)+'%)';ctx.fill();
  ctx.strokeStyle=smooth?'#11293399':'#bde9eb';ctx.lineWidth=smooth?.85:1.6;ctx.stroke();
 }
}
$('raw').onclick=()=>{smooth=false;rebuild()};$('smooth').onclick=()=>{smooth=true;rebuild()};
canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,yaw,pitch]};
canvas.onpointermove=e=>{if(drag){yaw=drag[2]+(e.clientX-drag[0])*.012;pitch=drag[3]+(e.clientY-drag[1])*.012;draw()}};
canvas.onlostpointercapture=()=>drag=null;
canvas.onkeydown=e=>{if(e.key.startsWith('Arrow')){e.preventDefault();yaw+=((e.key==='ArrowRight')-(e.key==='ArrowLeft'))*.12;pitch+=((e.key==='ArrowDown')-(e.key==='ArrowUp'))*.12;draw()}};
// Swap Y and Z to export a Y-up mesh and correct the screen-space winding.
$('export').onclick=()=>{
 if(!solved())return;
 const name='QuadLab-'+(current+1)+(smooth?'-smooth':'-base');
 const data=['o '+name,...model.v.map(([x,y,z])=>'v '+[x,z,y].map(a=>(a/100).toFixed(7)).join(' ')),...model.f.map(face=>'f '+face.map(i=>i+1).join(' '))];
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data.join('\n')+'\n'],{type:'text/plain'}));
 a.download=name+'.obj';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),30000);
};
window.onresize=()=>{if(!$('game').hidden)draw()};showMap();
