/* ===================== 다른 유저 부드럽게 걷기 =====================
   위치는 1초에 3~4번만 들어오므로, 받은 자리를 모아 두고 약 0.35초 전 자리를 두 지점 사이에서 계산해 그림.
   화면에 그릴 때만 씀: p.presence 원본(판정·파티·저장이 읽는 값)은 바꾸지 않음. */
const NVD=350,NVX=200,NVJ=320;let NVM=new Map();
function nvIn(L){const n=performance.now(),on=new Set();for(const p of L){const q=p.presence;on.add(p.peer);let S=NVM.get(p.peer);if(S&&S.q===q)continue;const x=+q.x||0,y=+q.y||0,dg=String(q.dg||''),dd=q.dd?1:0,l=S&&S.b[S.b.length-1];
  /* 처음 봄, 던전 드나듦, 부활, 멀리 순간이동: 미끄러지지 않고 바로 그 자리 */
  if(!S||S.dg!==dg||S.dd&&!dd||Math.hypot(x-l.x,y-l.y)>NVJ){NVM.set(p.peer,{q,dg,dd,b:[{x,y,t:n}],x,y,t:0,ex:0,ey:0,nw:0});continue}
  S.q=q;S.dd=dd;/* 오래 가만히 있다 움직이면 방금 떠난 것으로 */if(n-l.t>1200){l.t=n-300}
  /* 뭉쳐서 도착한 소식은 간격을 조금 벌림 */S.b.push({x,y,t:Math.min(n+200,Math.max(n,l.t+180))});if(S.b.length>8)S.b.shift();S.nw=1}
 for(const k of NVM.keys())if(!on.has(k))NVM.delete(k)}
function nvAt(S,t){const b=S.b;let i=b.length-1;if(t>=b[i].t){const l=b[i],a=b[i-1];if(!a)return[l.x,l.y];/* 늦으면 가던 쪽으로 0.2초까지, 점점 느려지며 멈춤 */const u=Math.min(NVX,t-l.t),k=(u-u*u/(2*NVX))/Math.max(120,l.t-a.t);return[l.x+(l.x-a.x)*k,l.y+(l.y-a.y)*k]}
 while(i>0&&b[i-1].t>t)i--;if(!i)return[b[0].x,b[0].y];const a=b[i-1],c=b[i],k=(t-a.t)/(c.t-a.t);return[a.x+(c.x-a.x)*k,a.y+(c.y-a.y)*k]}
/* 그릴 때 쓰는 정보: 자리만 부드러운 값으로 바꾼 사본. 이름표·칭호·말풍선·펫·스킨 효과가 모두 이것을 씀 */
function nvQ(p){const q=p.presence,S=NVM.get(p.peer);if(!S)return q;const n=performance.now();if(!S.o||S.oq!==q||n-S.t>3){const d=n-S.t,[tx,ty]=nvAt(S,n-NVD);if(S.nw){S.nw=0;const ex=S.x-tx,ey=S.y-ty;if(d<400&&Math.hypot(ex,ey)<NVJ){S.ex=ex;S.ey=ey}else S.ex=S.ey=0}else{const k=Math.exp(-d/130);S.ex*=k;S.ey*=k}S.x=tx+S.ex;S.y=ty+S.ey;S.t=n;S.oq=q;S.o={...q,x:S.x,y:S.y}}return S.o}
