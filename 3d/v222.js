/* ===== v222: 기본 공격이 직업마다 다르게 맞음 =====
   코앞(95 안)은 전처럼 모두 맞음 → 예전 망치·도끼·검보다 좁아지는 곳이 없음. 그 밖은 직업마다 닿는 모양이 다름.
   먼 거리는 230까지만(들판 몬스터가 나를 알아채는 거리) → 들키지 않고 때릴 수는 없음 */
const WRC={대검:130,십자가:150,마술봉:200,활:230,시계:130,카드:170},WFR=230;let WAQ=[],WTG=null;
const wFar=()=>WRC[wK('검')],wFly=(k,d)=>k==='마술봉'?.17+d/32*.025:k==='활'?.3*d/230:k==='카드'?.3*d/170:k==='십자가'?.12:0;
function wIn(k,n,m,dx,dy,d,tx,ty){const r=m.r||0,f=d?(dx*P.fx+dy*P.fy)/d:1;if(d<95+r)return 1;if(d>WFR+(m.boss?r:0))return 0;
 if(k==='대검')return n===1?d<115+r:d<130+r&&f>.3;if(k==='시계')return d<130+r;
 if(k==='카드')return d<170+r&&(n===2||f>.7);
 if(k==='활'){const g=Math.atan2(P.fy,P.fx);for(const q of n===2?[-.27,0,.27]:[0]){const c=Math.cos(g+q),s=Math.sin(g+q),a=dx*c+dy*s;if(a>0&&Math.abs(dx*s-dy*c)<22+r)return 1}return 0}
 return Math.hypot(m.x-tx,m.y-ty)<(n===2?110:k==='마술봉'?85:80)+r}
function wHit(t){const k=wK('검'),n=D3SN,s=wS(),R=WRC[k],tx=t?t.x:P.x+P.fx*R*.8,ty=t?t.y:P.y+P.fy*R*.8,td=Math.hypot(tx-P.x,ty-P.y),b=D3S===2?D3.contact():0;
 for(const m of Ms.slice()){if(!canHit(m))continue;const dx=m.x-P.x,dy=m.y-P.y,d=Math.hypot(dx,dy);if(!wIn(k,n,m,dx,dy,d,tx,ty))continue;if(k==='대검'||k==='시계')hitM(m,s.m);else{WAQ.push({m,t:b+wFly(k,k==='마술봉'?td:d),u:s.m})}}
 if(D3S!==2){/* 2D: 날아가는 빛 */const c=GC6[P.w.g],g=Math.atan2(P.fy,P.fx);if(k==='활'||k==='카드'||k==='마술봉'){const L=k==='활'?n===2?[-.27,0,.27]:[0]:k==='카드'?n===2?[0,1,2,3,4,5].map(q=>q*1.047):[-.45,0,.45]:[0],T=wFly(k,k==='마술봉'?td:R)+.02,v=(k==='마술봉'?td:R)/T;for(const q of L)for(let i=0;i<14;i++)fx.push({k:'p',x:P.x+Math.cos(g+q)*i*2.6-Math.sin(g+q)*(i%2?1.6:-1.6),y:P.y+Math.sin(g+q)*i*2.6+Math.cos(g+q)*(i%2?1.6:-1.6),vx:Math.cos(g+q)*v,vy:Math.sin(g+q)*v,c:i>9?'#fff':c,t:T})}
  if(k==='마술봉'||k==='십자가')setTimeout(()=>fx.push({k:'r',x:tx,y:ty,r:n===2?110:85,c,t:.3,T:.3,w:6}),wFly(k,td)*1000);if(k==='시계')fx.push({k:'r',x:P.x,y:P.y,r:130,c,t:.3,T:.3,w:5})}}
/* 날아간 것이 닿는 순간에 피해가 들어감 */
function wAq(dt){for(let i=WAQ.length-1;i>=0;i--){const a=WAQ[i];if((a.t-=dt)>0)continue;WAQ.splice(i,1);if(P.dead||!Ms.includes(a.m)||!canHit(a.m))continue;JDT=performance.now()+11;hitM(a.m,a.u)}}
