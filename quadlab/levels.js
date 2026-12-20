// Each polygon is convex. A face touching the closing edge uniquely partitions
// the remaining polygon into three independent, even sub-polygons.
function solutions(n){
 const cache=new Map();
 function range(a,b){
  if(b-a===1)return [[]];
  const id=a+':'+b;
  if(cache.has(id))return cache.get(id);
  const out=[];
  for(let i=a+1;i<b-1;i+=2)for(let j=i+1;j<b;j+=2){
   const cuts=[[a,i],[i,j],[j,b]].filter(([u,v])=>v-u>1);
   for(const l of range(a,i))for(const m of range(i,j))for(const r of range(j,b))
    out.push([...cuts,...l,...m,...r]);
  }
  cache.set(id,out);return out;
 }
 return range(0,n-1);
}
function ring(n,rx,ry,angle){
 return Array.from({length:n},(_,i)=>{
  const t=angle+2*Math.PI*i/n;
  return [Math.round(360+rx*Math.cos(t)),Math.round(235+ry*Math.sin(t))];
 });
}
const levels=[
 {name:'The wing plate',points:[[58,268],[131,168],[310,76],[448,62],[590,99],[668,188],[611,277],[487,345],[290,401],[123,367]],rule:'Connect two dots to cut the plate. Make four faces with four sides each. Edges can’t cross.'},
 {name:'Single use',points:ring(12,293,190,Math.PI/12),limit:1,rule:'Make five quads. Each dot can take only one cut. Used dots fade.'},
 {name:'Keep clear',points:ring(12,240,191,-Math.PI/2),locked:[1,4,5,8,11],limit:2,rule:'Make five quads without touching a red lock. At most two cuts per dot.'},
 {name:'Twin hubs',points:ring(14,290,188,0),hubs:[0,7],locked:[2],limit:2,rule:'Make six quads. Give each gold hub exactly two cuts. Avoid red. Other dots take at most one.'},
 {name:'Final assembly',points:ring(16,297,190,Math.PI/16),hubs:[2,10],locked:[0,5,8,13],limit:2,rule:'Make seven quads. Two cuts per gold hub, none at red locks, one at most everywhere else.'}
];
function capacity(level,i){
 if(level.locked?.includes(i))return 0;
 if(level.hubs)return level.hubs.includes(i)?2:1;
 return level.limit||Infinity;
}
function routes(level){
 return solutions(level.points.length).filter(path=>{
  const uses=level.points.map(()=>0);
  for(const [a,b] of path)if(++uses[a]>capacity(level,a)||++uses[b]>capacity(level,b))return false;
  return !level.hubs||level.hubs.every(i=>uses[i]===2);
 });
}
