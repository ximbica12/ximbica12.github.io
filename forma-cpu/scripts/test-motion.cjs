/* Exercise the actual integrator bundled in studio.html, using Node's standard library. */
const assert=require('node:assert/strict'),advance=require('./motion.cjs')
function trial(hz,K,D){
 const base={phase:0,z:0,v:0}
 let springs=[0,1].map(()=>({q:0,v:.8,u:0,h:0}))
 const step=dt=>advance(dt,springs,base,{K,D,a:0,tool:0,wave:false,ballZ:.36,ballX:0,approach:0})
 let error=0,peak=0,peakTime=0
 for(let i=1;i<=3*hz;i++){
  step(1/hz)
  const q=springs[0].q
  assert(Number.isFinite(q))
  error=Math.max(error,Math.abs(q-springs[1].q))
  if(q>peak){peak=q;peakTime=i/hz}
 }
 assert(error<1e-9,'Asymmetric response')
 assert(peak>0&&peak<.082,'Peak clipped or absent')
 assert(Math.abs(springs[0].q)<.001,'Did not settle within 1 mm')
 return {hz,K,D,peak_mm:peak*1000,peak_s:peakTime,max_asymmetry_mm:error*1000}
}
const a=trial(120,145,8),b=trial(240,145,8),c=trial(120,145,14)
assert(Math.abs(a.peak_mm-b.peak_mm)<1)
assert(c.peak_mm<a.peak_mm)
function drive(hz){
 const base={phase:0,z:0,v:0},springs=[0,1].map(()=>({q:0,v:0,u:0,h:0}))
 let tBase=0,tSurface=0,peak=-1,surface=-1
 for(let i=0;i<7*hz;i++){
  const t=i/hz
  advance(1/hz,springs,base,{K:145,D:8,a:0,tool:0,wave:t<4,ballZ:.36,ballX:0,approach:0})
  if(t>=3 && t<3.42 && base.z>peak){peak=base.z;tBase=t}
  if(t>=3.1 && t<3.52 && base.z+springs[0].q>surface){surface=base.z+springs[0].q;tSurface=t}
 }
 assert(peak>.01 && surface>peak && tSurface>tBase && tSurface-tBase<.24)
 assert(Math.abs(springs[0].q)<.001 && Math.abs(base.z)<.0001)
 return {hz,base_mm:peak*1000,control_mm:surface*1000,delay_ms:(tSurface-tBase)*1000}
}
const d=drive(120),e=drive(240)
assert(Math.abs(d.delay_ms-e.delay_ms)<10)
console.log(JSON.stringify([a,b,c,d,e],null,2))
function paired(spread){
 const base={phase:0,z:0,v:0},s=[0,1].map(()=>({q:0,v:.8,u:0,h:0}))
 let diff=0,peak=0,lag=0,t1=0,t2=0
 for(let i=0;i<480;i++){
  advance(1/120,s,base,{K:145,D:8,a:0,tool:0,wave:false,ballZ:.36,ballX:0,approach:0,spread})
  diff=Math.max(diff,Math.abs(s[0].q-s[1].q))
  if(s[0].q>peak){peak=s[0].q;t1=i}
  if(s[0].lag>lag){lag=s[0].lag;t2=i}
 }
 assert(t2>t1 && t2-t1<24)
 assert(s.every(p=>Math.abs(p.lag)<.001))
 return {spread,difference_mm:diff*1000,lag_ms:(t2-t1)*1000/120}
}
const same=paired(0),offset=paired(.03)
assert(same.difference_mm<1e-6 && offset.difference_mm>0)
console.log({same,offset})
