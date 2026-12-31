function advance(dt,springs,base,{K,D,a,wave,tool,ballX,ballZ,approach,spread=0}){
 const clamp=(x,min,max)=>Math.min(max,Math.max(min,x));
 const decay=Math.exp(-D*dt*.5);
 for(const p of springs){
  p.v*=decay;p.u*=decay;p.q+=p.v*dt*.5;p.h+=p.u*dt*.5;
 }
 // Smooth the prescribed vertical drive, including starts and stops.
 const before=base.v;
 base.phase+=13*dt;
 const goal=wave?.016*Math.sin(base.phase):0;
 base.v+=dt*(900*(goal-base.z)-60*base.v);
 base.z+=dt*base.v;
 const acceleration=(base.v-before)/dt;
 for(let i=0;i<2;i++){
  const p=springs[i],r=springs[1-i],sx=i?.117:-.117;
  let influence=tool===1?Math.exp(-(((sx-ballX)/.143)**2+((.36-ballZ)/.148)**2)):tool===2?1:0;
  const stiffness=K*(1+(i?1:-1)*clamp(spread,0,.06))**2;
  const force=-acceleration;
  
  let target=tool?Math.max(0,(approach-38)*.00086)*influence:0;
  p.v+=dt*(-stiffness*p.q+force+3.2*(1-Math.cos(a))+13*(r.q-p.q)+(tool===1?target*90*(.36-ballZ):0));
  p.u+=dt*(-stiffness*p.h+3.5*Math.sin(a)-stiffness*target+12*(r.h-p.h));
 }
 // Integrate only after both accelerations used the same positions.
 for(const p of springs){
  p.q=clamp(p.q+.5*dt*p.v,-.082,.082);p.h=clamp(p.h+.5*dt*p.u,-.095,.065);
  // A one-way follower changes the surface, never the driving mass.
  p.lag??=0;p.lagV??=0;
  p.lagV+=dt*(625*(p.q-p.lag)-32*p.lagV);
  p.lag+=dt*p.lagV;
  p.v*=decay;p.u*=decay;
  if(Math.abs(p.q)>=.082&&p.q*p.v>0)p.v=0;
  if((p.h<=-.095||p.h>=.065)&&p.h*p.u>0)p.u=0;
 }
}
if(typeof module!=='undefined')module.exports=advance;
