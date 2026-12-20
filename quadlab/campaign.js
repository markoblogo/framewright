'use strict';
const $=id=>document.getElementById(id);
const tones=['#63f6c3','#61ccff','#c6a1ff','#ff9e7d','#ffda65'];
const fresh=()=>({clean:true,solo:true});
const attempts=levels.map(fresh);
let best=levels.map(()=>0),choice=0;
const saveKey='fw.quadlab.stars.v1';
try{
 const stored=JSON.parse(localStorage.getItem(saveKey));
 best=best.map((_,i)=>[1,2,3].includes(stored?.[i])?stored[i]:0);
}catch{$('storage').textContent='Session scores only'}
function totals(){
 const amount=best.reduce((a,b)=>a+b,0);
 $('stars').textContent=amount+' / 15';$('points').textContent=amount*100;
 $('clears').textContent=best.filter(Boolean).length+' / 5';
}
function theme(i){document.body.style.setProperty('--accent',tones[i])}
function record(win){
 const {solo,clean}=attempts[current],score=1+Number(solo)+Number(clean);
 $('earned').textContent='★'.repeat(win?score:0)+'☆'.repeat(win?3-score:3);
 if(!win)return;
 best[current]=Math.max(best[current],score);
 steps.children[current].classList.add('done');
 try{localStorage.setItem(saveKey,JSON.stringify(best))}catch{$('storage').textContent='Session scores only'}
}
function flash(){
 const el=$('game');el.classList.remove('flash');void el.offsetWidth;el.classList.add('flash');
 if(!solved()||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 const stage=document.querySelector('.stage');
 for(let i=0;i<24;i++){
  const star=document.createElement('span'),a=i*Math.PI/12;
  star.className='spark';star.textContent=i%2?'✦':'★';star.setAttribute('aria-hidden','true');
  star.style.setProperty('--dx',Math.cos(a)*stage.clientWidth*.48+'px');
  star.style.setProperty('--dy',Math.sin(a)*stage.clientHeight*.49+'px');
  star.onanimationend=()=>star.remove();stage.append(star);
 }
}
function art(i){
 const h=[162,202,267,12,43][i];
 const face=(pts,l,offset=0)=>'<polygon points="'+pts+'" fill="hsl('+(h+offset)+' 76% '+l+'%)"/>';
 let a='<svg aria-hidden="true" viewBox="0 0 220 174">';
 a+=face('13,94 57,70 162,70 207,94 188,127 126,160 77,147 33,130',15,30);
 for(const [pts,l] of [['13,94 57,104 33,130',34],['33,130 57,104 82,148',23],['57,104 105,110 82,148',30],['82,148 105,110 126,160',16],['105,110 165,106 126,160',23],['165,106 188,127 126,160',12],['165,106 207,94 188,127',32]])a+=face(pts,l,26);
 a+=face('13,94 57,70 159,67 207,94 165,112 102,118 48,109',53);
 a+=face('13,92 57,69 159,66 207,92 165,106 102,113 48,104',33);
 a+=face('13,92 57,69 105,92 48,104',60)+face('48,104 105,92 165,106 102,113',48);
 const shard=(x,y,s,angle)=>'<g transform="translate('+x+' '+y+') rotate('+angle+') scale('+s+')">'+face('0,0 -27,-46 0,-91 27,-46',68)+face('0,0 -27,-46 -4,-36',45)+face('0,0 -4,-36 27,-46',29,15)+face('0,-91 -27,-46 -4,-36',87)+face('0,-91 -4,-36 10,-60',62)+face('0,0 27,-46 10,-60',52,9)+'</g>';
 for(let n=0;n<3+i;n++)a+=shard(57+n*110/(2+i),93+(n%2)*6,.23+.32*((n+2*i)%3)/2,(n/(2+i)-.5)*58);
 a+=shard(109,99,.84+i*.05,[-9,9,0,-12,0][i]);
 a+='<path d="M66 21l2 9 8 2-8 2-2 9-2-9-8-2 8-2z M155 12l1 6 6 2-6 1-1 6-2-6-5-1 5-2z" fill="#fff"/>';
 return a+'</svg>';
}
const compact=matchMedia('(max-width:680px)');
function landscape(){
 const pos=compact.matches?[[23,20],[76,20],[49,49],[23,79],[76,79]]:[[11,56],[30,39],[50,60],[70,39],[89,56]];
 let s='<svg class="sky" viewBox="0 0 1000 400" preserveAspectRatio="none" aria-hidden="true">';
 for(let i=1;i<200;i++)s+='<circle cx="'+(i*137%1000)+'" cy="'+(i*i*73%375)+'" r="'+(i%8===0?1.7:.8)+'" fill="white" opacity="'+(.16+i%5*.1)+'"/>';
 for(let k=0;k<3;k++){
  const ridge=Array.from({length:25},(_,j)=>[j*44-20,310+34*k+48*Math.cos(j*.85+k)+21*Math.sin(j*4.2)]);
  for(let j=1;j<ridge.length;j++){
   const [x,y]=ridge[j-1],[u,v]=ridge[j];
   s+='<polygon points="'+[x,y,u,v,u+45,420,x,420]+'" fill="'+['#304878','#22335b','#142343'][k]+'"/><polygon points="'+[x,y,x+12,420,u+45,420]+'" fill="#081835" opacity=".34"/>';
  }
 }
 s+='<polyline points="'+pos.map(([x,y])=>[x*10,y*4]).join(' ')+'" stroke="#bcecff" fill="none" stroke-width="2.5" stroke-dasharray="4 9" opacity=".78"/></svg>';
 $('land').innerHTML=s;
 pos.forEach(([x,y],i)=>{
  const b=document.createElement('button');
  b.className='isle';b.style.cssText='left:'+x+'%;top:'+y+'%;--tone:'+tones[i];
  b.innerHTML=art(i)+'<strong>0'+(i+1)+' · '+levels[i].name+'</strong><span class="stars">'+'★'.repeat(best[i])+'<i>'+'☆'.repeat(3-best[i])+'</i></span>';
  b.onclick=()=>choose(i);$('land').append(b);
 });
 choose(choice);
}
function choose(i){
 choice=i;theme(i);
 [...document.querySelectorAll('.isle')].forEach((el,k)=>{el.classList.toggle('chosen',k===i);el.setAttribute('aria-current',k===i?'step':'false')});
 $('difficulty').textContent='Island 0'+(i+1)+' / '+['Rookie','Scout','Specialist','Expert','Master'][i];
 $('mission').textContent=levels[i].name;
 $('brief').textContent=levels[i].rule;
 const state=current===i?used:saves.get(i)?.used;
 $('play').textContent=(state?.length?(state.length===levels[i].points.length/2-2?'Replay':'Continue'):'Play')+' 0'+(i+1)+'  →';
}
function showMap(){
 $('game').hidden=true;$('home').hidden=false;
 choice=best.findIndex(n=>!n);if(choice<0)choice=current;
 totals();landscape();window.scrollTo(0,0);
}
$('map').onclick=showMap;
compact.onchange=()=>{if(!$('home').hidden)landscape()};
$('play').onclick=()=>{
 $('home').hidden=true;$('game').hidden=false;loadLevel(choice);
 if(solved())$('reset').click();
 window.scrollTo(0,0);
};
