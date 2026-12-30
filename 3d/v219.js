/* ===== v220: 던전 — 방 나눔·봉인 없이 넓은 한 곳. 몬스터 떼(원거리 섞임)를 다 잡으면 가운데에 보스가 나오고, 보스를 잡으면 바로 다음 단계 =====
   사냥터는 2000×2000 (자리 0~2000). 보스전은 그 가운데 1000×1000 만 쓰고, 보스 기술이 0~1000 자리를 쓰므로 그동안 자리를 500 씩 당김 (dgShift, 그림도 같이 당겨서 화면은 그대로)
   DG.big 새 맵, DG.ph 'b' 쉬는 시간 · 'x' 몬스터 떼 · 'f' 보스전, DG.fl 몇 번째 단계인지, DG.tot 떼 전체 수, DG.q 아직 안 나온 수 */
const DGRV=3,DGRR=95,DGPK=7,DGCAP=24,dgRs={},DGOB={};
function dgBig(){return !!(DG&&DG.big)}
const dgAr=(ph=DG.ph,fl=DG.fl)=>ph==='f'||ph==='b'&&fl>0;
function dgW(){return DG&&DG.big&&!dgAr()?2000:1000}
function dgbPut(x,y){P.x=DX+x;P.y=y}
const dgbHome=()=>dgbPut(1000+rnd(-60,60),1000+rnd(-60,60)),dgbMem=()=>DG&&DG.pt?DG.pt.mem.filter(m=>m.p===(RM&&RM.me)||pm_(m.p)).length:1;
/* 지형: r 바위 · p 기둥 · w 가로 벽 · v 세로 벽 · c 수정. c:1 은 가운데 것 (보스가 나오면 무너짐) */
const DGOS={r:[62,46],p:[34,30],w:[108,27],v:[27,92],c:[46,38]};
function dgObs(n){if(DGOB[n])return DGOB[n];const R=srng(4400+n*17),L=[],put=(k,x,y,c)=>{const s=DGOS[k];if(L.some(o=>Math.abs(o.x-x)<o.rx+s[0]+90&&Math.abs(o.y-y)<o.ry+s[1]+90))return 0;L.push({k,x:Math.round(x),y:Math.round(y),rx:s[0],ry:s[1],c:c?1:0,a:R()});return 1},K=['r','w','p','v','r','c'];
 for(let i=0;i<6;i++){const a=i*1.047+n*.37,d=290+(i%2)*110;put(K[i],1000+Math.cos(a)*d,1000+Math.sin(a)*d,1)}
 for(let i=0,k=0;i<600&&k<15;i++){const x=140+R()*1720,y=140+R()*1720;if(Math.abs(x-1000)<625&&Math.abs(y-1000)<610)continue;if(put(K[(k+n)%6],x,y,0))k++}return DGOB[n]=L}
const dgObA=()=>dgBig()&&!dgAr()?dgObs(Math.max(1,DG.st)):[];
function dgoPush(e,r,sd){for(const o of dgObA()){const rx=o.rx+r,ry=o.ry+r,X=e.x-DX-o.x,Y=e.y-o.y;let dx=X/rx,dy=Y/ry;const d=Math.hypot(dx,dy);if(d>=1)continue;let a=d<1e-4?0:Math.atan2(dy,dx);if(sd)a+=sd*.02;/* 몬스터는 옆으로 돌아감 */e.x=DX+o.x+Math.cos(a)*rx*1.002;e.y=o.y+Math.sin(a)*ry*1.002}}
const dgoHit=(x,y,r)=>dgObA().some(o=>{const a=(x-DX-o.x)/(o.rx+r),b=(y-o.y)/(o.ry+r);return a*a+b*b<1});
const dgSee=(x,y,X,Y)=>{const n=Math.ceil(Math.hypot(X-x,Y-y)/24);for(let i=1;i<n;i++)if(dgoHit(x+(X-x)*i/n,y+(Y-y)*i/n,2))return false;return true};
function dgbP(){const W=dgW();if(W===2000)dgoPush(P,16,0);P.x=Math.max(DX+20,Math.min(DX+W-20,P.x));P.y=Math.max(15,Math.min(W-15,P.y))}
function dgbM(m){if(m.hd){dgoPush(m,14,m.sd);m.x=Math.max(DX+40,Math.min(DX+1960,m.x));m.y=Math.max(40,Math.min(1960,m.y))}else{m.x=Math.max(DX+34,Math.min(DX+966,m.x));m.y=Math.max(34,Math.min(966,m.y))}}
/* 사냥터 ↔ 보스전 자리 바꾸기 */
function dgShift(ar){const s=ar?-500:500;P.x+=s;P.y+=s;HZ=[];for(const f of fx){f.x+=s;f.y+=s}if(D3TX){D3TX+=s;D3TY+=s}if(ar){P.x=Math.max(DX+70,Math.min(DX+930,P.x));P.y=Math.max(70,Math.min(930,P.y))}}
/* 새 단계 시작 (파티장·혼자) */
function dgFloor(n){HZ=[];Ms=Ms.filter(m=>!m.dg);if(dgAr())dgShift(0);else dgbHome();DG.st=n;DG.fl=(DG.fl|0)+1;DG.tot=DG.q=DGPK*(6+2*(dgbMem()-1));DG.pt0=0;DG.ph='x';DG.t=0;DG.lb=null;dgbSay()}
function dgbSay(){const n=DG.st;big={s:'🏰 '+ROM[n-1]+'단계 · 몬스터 떼',c:n>=7?'#ff8a9d':'#d9ccff',t:2};snd(70,.6,'sawtooth',.1);log('⚔️ 몬스터 '+DG.tot+'마리를 모두 잡으면 보스가 나와요. 활 표시 몬스터의 공격은 바위 뒤에서 막을 수 있어요','#d9ccff')}
/* 한 무리(7마리: 가까이 5 · 원거리 2)가 한쪽에서 나옴. 한 마리는 약하고 떼 전체 체력·경험치·강화석은 정해져 있음 */
function dgPack(){const n=DG.st,S=DS[n-1],pM=DG.pt?DG.pt.mult:1,pA=DG.pt?DG.pt.atk:1,pool=D.filter(q=>q.z===Math.min(7,n-1)),us=[P];if(DG.pt)for(const mm of DG.pt.mem){const o=mm.p!==(RM&&RM.me)&&pm_(mm.p);if(o&&String(o.presence.dg||'')===dgKey())us.push({x:+o.presence.x,y:+o.presence.y})}
 let X=0,Y=0,bd=-1;for(let i=0;i<24;i++){const u=us[i%us.length],a=rnd(0,6.283),r=rnd(430,620),x=Math.max(130,Math.min(1870,u.x-DX+Math.cos(a)*r)),y=Math.max(130,Math.min(1870,u.y+Math.sin(a)*r));if(dgoHit(DX+x,y,40))continue;const d=Math.min(420,...us.map(q=>Math.hypot(q.x-DX-x,q.y-y)));if(d>bd){bd=d;X=x;Y=y}if(d>=420)break}if(bd<0){X=1000;Y=150}
 const rk=10/DG.tot,c=Math.min(DGPK,DG.q);for(let i=0;i<c;i++){const rg=i>=5,b=rg?pool[pool.length-1]:pool[i%Math.max(1,pool.length-1)],m=spawn(Object.assign({},b,{z:DZ,g:1,xp:Math.max(1,Math.round((b.x0||b.xp)*.6*rk)),atk:Math.round(S.atk*.15*pA)})),a=i*.898;m.x=DX+X+Math.cos(a)*rnd(34,90);m.y=Y+Math.sin(a)*rnd(34,90);m.hp=m.mhp=Math.max(1,Math.round(S.hp*(n>=13?.05:.5)/DG.tot*pM));m.dg=1;m.ap=1;m.hd=1;m.rk=rk;m.sd=i%2?1:-1;m.at=rnd(.3,2);if(rg)m.rg=1;dgbM(m);Ms.push(m)}
 DG.q-=c;burst(DX+X,Y,'#b98cff',26,300);fx.push({k:'r',x:DX+X,y:Y,r:120,c:'#b98cff',t:.5,T:.5,w:8})}
/* 원거리 몬스터: 거리를 두고, 멈춰서 조준(0.6초)한 뒤 처음 조준한 쪽으로 쏨. 지형에 맞으면 사라짐 */
function dgbRg(m,ex,ey,ds,sp,dt){m.at-=dt;if(m.wu>0){if((m.wu-=dt)<=0){const c=(DTH[DG.st-1]||[])[3]||'#ff8a4a';HZ.push({k:'proj',z:DZ,x:m.x,y:m.y,vx:Math.cos(m.wa)*250,vy:Math.sin(m.wa)*250,t:2.2,r:10,dmg:m.d.atk*1.6,pct:0,c:/^#[0-9a-f]{6}$/i.test(c)?c:'#ff8a4a',mb:1});snd(520,.08,'square',.03)}return}
 const see=ds<380&&dgSee(m.x,m.y,m.x+ex,m.y+ey);if(ds>300||!see){m.x+=ex/ds*sp*dt;m.y+=ey/ds*sp*dt}else if(ds<150){m.x-=ex/ds*sp*.6*dt;m.y-=ey/ds*sp*.6*dt}if(see&&m.at<=0){m.at=rnd(2.6,3.6);m.wu=.6;m.wa=Math.atan2(ey,ex)}}
/* 서로 겹치지 않게 조금씩 밀어냄 */
function dgbSep(L){for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j],x=b.x-a.x,y=b.y-a.y;if(Math.abs(x)>36||Math.abs(y)>36)continue;const d=Math.hypot(x,y);if(d>=36)continue;const k=d<.1?1:(36-d)*.12/d,u=d<.1?1:x,v=d<.1?a.sd:y;a.x-=u*k;a.y-=v*k;b.x+=u*k;b.y+=v*k}}
/* 몬스터 떼 (파티장·혼자): 화면에 24마리까지, 줄어들면 계속 나옴 → 다 잡으면 보스 */
function dgExp(dt){const L=Ms.filter(m=>m.hd&&!m.dead);dgbSep(L);if(DG.q>0){if((DG.pt0-=dt)<=0&&L.length+Math.min(DGPK,DG.q)<=DGCAP){DG.pt0=.7;dgPack()}return}if(!L.length){Ms=Ms.filter(m=>!m.dg);dgShift(1);dgSpawn(DG.st)}}
const dgLeft=()=>(DG.q|0)+Ms.filter(m=>m.dg&&!m.dead&&!m.boss).length;
/* 파티원: 파티장이 보낸 상태를 따라감 */
function dgbSync(d,was){const b=d.b;if(!dgBig()||!Array.isArray(b))return;const f0=DG.fl|0,a0=dgAr(was,f0);DG.fl=b[0]|0;DG.tot=b[1]|0;DG.q=b[2]|0;const a1=dgAr();if(a0!==a1)dgShift(a1);if(DG.fl!==f0&&DG.ph==='x'){if(!f0)dgbHome();dgbSay()}if(was!=='f'&&DG.ph==='f'){const n=DG.st;big={s:'🏰 '+ROM[n-1]+'단계 · '+DS[n-1].n,c:'#ff4d6d',t:2.5}}}
/* 매 화면: 친구 구하기 · 지형에 막히는 탄 · 길 안내 */
let dgbT0=0;function dgbTick(dt){{const n=performance.now();dt=Math.min(.5,(n-dgbT0)/1000);dgbT0=n}/* 느린 기기에서도 3초는 3초 */
 if(DG.ph==='x')for(const h of HZ)if(h.mb&&h.t>0&&dgoHit(h.x,h.y,0)){h.t=0;h.hitp=1;burst(h.x,h.y,h.c,6,120)}
 if(DG.pt&&!P.dead)for(const mm of DG.pt.mem){if(mm.p===(RM&&RM.me))continue;const o=pm_(mm.p),q=o&&o.presence;if(!q||!q.dd||String(q.dg||'')!==dgKey()||Math.hypot(+q.x-P.x,+q.y-P.y)>DGRR){dgRs[mm.p]=0;continue}if((dgRs[mm.p]=(dgRs[mm.p]||0)+dt)>=DGRV){dgRs[mm.p]=-1.5;ptSend({k:'rv',id:DG.pt.id,w:mm.p})}}
 if(P.dead&&DG.pt){const near=DG.pt.mem.some(m=>{const o=m.p!==(RM&&RM.me)&&pm_(m.p),q=o&&o.presence;return q&&!q.dd&&Math.hypot(+q.x-P.x,+q.y-P.y)<=DGRR});dgRs.me=near?Math.min(DGRV,(dgRs.me||0)+dt):0}
 GDT=null;if(!P.dead&&DG.ph==='x'){let b=null,bd=1e9;for(const m of Ms)if(m.dg&&!m.dead){const d=Math.hypot(m.x-P.x,m.y-P.y);if(d<bd){bd=d;b=m}}if(b&&bd>380)GDT={x:b.x,y:b.y}}}
function dgbNet(d,from){const q=PTY.me;if(d.k==='al'){delete PTY.dead[from];return 1}if(d.k!=='rv')return 0;if(!DG||!DG.big||!P.dead||d.w!==(RM&&RM.me))return 1;const o=pm_(from),z=o&&o.presence;if(!z||z.dd||Math.hypot(+z.x-P.x,+z.y-P.y)>DGRR+160)return 1;
 P.dead=0;P.hp=Math.round(MHP()*.4);P.shd=Math.max(P.shd||0,2);dgRs.me=0;ptSend({k:'al',id:q.id});const nm=(q.mem.find(m=>m.p===from)||{}).n||'친구';big={s:'💚 '+nm+'님이 일으켜 줬어요!',c:'#8fe39a',t:2};burst(P.x,P.y,'#8fe39a',30,260);[523,659,784].forEach((f,i)=>setTimeout(()=>snd(f,.2,'triangle',.08),i*70));return 1}
function dgbHud(){const n=DG.st;return DG.ph==='b'?'🏰 '+(DG.fl?'다음 단계까지 ':'던전 준비 ')+Math.max(0,Math.ceil(DG.bt))+'초':DG.ph==='x'?'🏰 '+ROM[n-1]+'단계 · ⚔️ 남은 몬스터 '+dgLeft()+'마리':'🏰 던전 '+ROM[n-1]+'단계 · 남은 시간 '+Math.ceil(DG.t)+'초'}
/* 이름표: 원거리 몬스터 · 쓰러진 친구 (T 가 있으면 3D) */
function dgbLab(T){if(!dgBig())return;const at=(x,y,h,f)=>{cx.save();if(T){const p=T(x,y,h);if(p[3]<.35){cx.restore();return}}else cx.translate(x-cam.x,y-cam.y-h*20);f();cx.restore()},tag=(s,c)=>{cx.font='bold 14px JGF,sans-serif';d3Tx(s,0,0,c)};cx.globalAlpha=1;
 if(DG.ph==='x')for(const m of Ms){const r=m.rg||m.fl&4;if(!r||m.dead||Math.abs(m.x-P.x)>900||Math.abs(m.y-P.y)>900)continue;const w=m.wu>0||m.fl&8;at(m.x,m.y,2.5,()=>{cx.font=(w?22:15)+'px serif';cx.textAlign='center';cx.textBaseline='middle';cx.fillText(w?'❗':'🏹',0,0)})}
 const dead=(x,y,nm,v,me)=>at(x,y,.9,()=>{cx.font='30px serif';cx.textAlign='center';cx.textBaseline='middle';cx.fillText('👻',0,Math.sin(performance.now()/300)*3);cx.lineWidth=5;cx.strokeStyle='#0009';cx.beginPath();cx.arc(0,0,27,0,7);cx.stroke();cx.strokeStyle='#8fe39a';cx.beginPath();cx.arc(0,0,27,-1.571,-1.571+6.283*Math.max(0,Math.min(1,v/DGRV)));cx.stroke();cx.translate(0,-42);tag(me?(v>0?'친구가 구하는 중이에요':'친구가 옆에 '+DGRV+'초 있으면 일어나요'):(v>0?'구하는 중…':'🆘 '+nm+' · 옆에 '+DGRV+'초'),me?'#ffe9a8':'#8fe39a')});
 if(DG.pt)for(const mm of DG.pt.mem){if(mm.p===(RM&&RM.me))continue;const o=pm_(mm.p),q=o&&o.presence;if(q&&q.dd&&String(q.dg||'')===dgKey())dead(+q.x,+q.y,mm.n,dgRs[mm.p]||0)}if(P.dead)dead(P.x,P.y,'',dgRs.me||0,1)}
/* 작은 지도: 한 곳 + 지형 */
function dgbMap(pt,k){const s=dgAr()?-500:0,R=(x,y,w,h,c)=>{const a=pt(DX+x+s,y+s);cx.fillStyle=c;cx.fillRect(a[0],a[1],Math.max(2,w*k),Math.max(2,h*k))};R(0,0,2000,2000,s?'#2c3040':'#4a4668');if(s)R(500,500,1000,1000,'#7a4a34');for(const o of dgObs(Math.max(1,DG.st)))if(!s||!o.c)R(o.x-o.rx,o.y-o.ry,o.rx*2,o.ry*2,'#8d88a8')}
function dgbMap2(){const B=d3Btn(),R=33,X=B.v?B.l-R-10:VW-R-10-SI.r,Y=(B.v?46:B.b+38)+R+SI.t*(B.v?1:0),k=R*2/2000,s=dgAr()?500:0,pt=(x,y)=>[X-R+(x-DX+s)*k,Y-R+(y+s)*k];cx.save();cx.globalAlpha=.92;cx.fillStyle='#101a2a';cx.fillRect(X-R-3,Y-R-3,R*2+6,R*2+6);dgbMap(pt,k);const dot=(x,y,c,r)=>{const b=pt(x,y);cx.fillStyle=c;cx.beginPath();cx.arc(b[0],b[1],r,0,7);cx.fill()};for(const m of Ms)if(m.dg&&!m.dead)dot(m.x,m.y,m.boss?'#ff3aa0':'#ff7a6a',m.boss?4:1.8);for(const p of onl){const q=p.presence;if(q&&String(q.dg||'')===dgKey())dot(+q.x,+q.y,q.dd?'#fff':'#7fe0ff',2.6)}dot(P.x,P.y,'#ffe08a',3.2);cx.restore()}
/* 2D 바닥과 지형 */
function dgbBg(ax,ay){const n=Math.min(DS.length,Math.max(1,DG.st)),T=Date.now()/1000,w=VW*ZOOM,h=VH*ZOOM,ar=dgAr(),vis=(x,y,W,H)=>x<w&&y<h&&x+W>0&&y+H>0;if(ar){ax-=500;ay-=500}cx.fillStyle='#07060c';cx.fillRect(0,0,w,h);
 cx.save();cx.beginPath();cx.rect(ax,ay,2000,2000);cx.clip();for(let i=-1;i<2;i++)for(let j=-1;j<2;j++){const x=ax+500+i*1000,y=ay+500+j*1000;if(!vis(x,y,1000,1000))continue;cx.drawImage(dgTex(n),x,y,1000,1000);if(i||j){cx.globalAlpha=.2;cx.fillStyle='#0b0a18';cx.fillRect(x,y,1000,1000);cx.globalAlpha=1}else dgOver(n,x,y,T)}cx.restore();
 const t=26,W=(x,y,q,p)=>{if(!vis(ax+x,ay+y,q,p+16))return;cx.fillStyle='#0d0b14';cx.fillRect(ax+x,ay+y+8,q,p+8);cx.fillStyle='#6d6780';cx.fillRect(ax+x,ay+y,q,p);cx.fillStyle='#8f89a6';cx.fillRect(ax+x,ay+y,q,5);cx.strokeStyle='#3d3850';cx.lineWidth=2;const v=p>q;for(let i=40;i<(v?p:q);i+=40){cx.beginPath();v?(cx.moveTo(ax+x,ay+y+i),cx.lineTo(ax+x+q,ay+y+i)):(cx.moveTo(ax+x+i,ay+y+5),cx.lineTo(ax+x+i,ay+y+p));cx.stroke()}};W(-t,-t,2000+2*t,t);W(-t,2000,2000+2*t,t);W(-t,0,t,2000);W(2000,0,t,2000);
 if(ar){cx.strokeStyle='#ff5a6a';cx.lineWidth=6;cx.globalAlpha=.55+.25*Math.sin(T*4);cx.strokeRect(ax+500,ay+500,1000,1000);cx.globalAlpha=1}
 for(const o of dgObs(n)){if(ar&&o.c||!vis(ax+o.x-130,ay+o.y-130,260,260))continue;if(o.k==='w'||o.k==='v'){W(o.x-o.rx,o.y-o.ry,o.rx*2,o.ry*2);continue}cx.save();cx.translate(ax+o.x,ay+o.y);cx.fillStyle='#0007';cx.beginPath();cx.ellipse(0,8,o.rx,o.ry,0,0,7);cx.fill();
  if(o.k==='c'){for(const [x,s] of[[-22,.7],[20,.8],[0,1.15]]){cx.fillStyle='#8f7bff';cx.beginPath();cx.moveTo(x,-62*s);cx.lineTo(x+17*s,-14*s);cx.lineTo(x,14);cx.lineTo(x-17*s,-14*s);cx.fill();cx.fillStyle='#d6ccff';cx.beginPath();cx.moveTo(x,-62*s);cx.lineTo(x,14);cx.lineTo(x-17*s,-14*s);cx.fill()}}
  else if(o.k==='p'){cx.fillStyle='#5b5570';cx.fillRect(-26,-46,52,56);cx.fillStyle='#9a94b4';cx.beginPath();cx.ellipse(0,-46,26,17,0,0,7);cx.fill();cx.fillStyle='#fff2';cx.fillRect(-20,-40,9,48)}
  else{cx.fillStyle='#4c475c';cx.beginPath();cx.moveTo(-o.rx,6);cx.lineTo(-o.rx*.7,-o.ry*.9);cx.lineTo(-6,-o.ry*1.25);cx.lineTo(o.rx*.66,-o.ry*.8);cx.lineTo(o.rx,8);cx.lineTo(o.rx*.4,o.ry*.75);cx.lineTo(-o.rx*.5,o.ry*.7);cx.fill();cx.fillStyle='#7f7a94';cx.beginPath();cx.moveTo(-o.rx*.7,-o.ry*.9);cx.lineTo(-6,-o.ry*1.25);cx.lineTo(o.rx*.66,-o.ry*.8);cx.lineTo(o.rx*.1,-o.ry*.25);cx.fill()}cx.restore()}}

/* 업데이트 내역: 시작화면 작은 글씨 → 누르면 창 (자동 공지 없음, 설정에도 없음) */
function upDraw(){const e=$('ntc');e.innerHTML='<div class="ntb upw"><h2>업데이트 내역</h2>'+NOTES.map((n,k)=>'<button class=uph data-k="'+k+'" aria-expanded="'+(UPO===k)+'"><span>'+(UPO===k?'▼':'▶')+' '+(/^v/.test(n.v||'')?n.v+' · ':'')+n.day.replace(/-/g,'.')+(n.lab||'')+'</span><small>'+n.pages.reduce((a,p)=>a+p.items.length,0)+'개</small></button>'+(UPO===k?'<div class=upl>'+n.pages.map(p=>(p.h?'<div class=upt>'+p.h+'</div>':'')+p.items.map(i=>'<div class=upi><span>'+i[0]+'</span><p><b>'+i[1]+'</b><small>'+i[2]+'</small></p></div>').join('')).join('')+'</div>':'')).join('')+'<div class=upc><button class=clok>닫기</button></div></div>';e.style.display='flex'}
setTimeout(()=>{$('ntc').addEventListener('click',v=>{const e=$('ntc');if(!e.querySelector('.upw'))return;const h=v.target.closest('.uph');if(h){const y=e.querySelector('.ntb').scrollTop,k=+h.dataset.k;UPO=UPO===k?-1:k;upDraw();e.querySelector('.ntb').scrollTop=y;return}if(v.target===e||v.target.closest('.upc button')){e.style.display='none';e.innerHTML=''}});
{const b=$('upb'),n=NOTES[0];b.innerHTML='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h11v15a3 3 0 0 0 3 3H8a3 3 0 0 1-3-3V6H3a3 3 0 0 1 3-3zM9 8h5M9 12h5"/></svg><b>'+n.v+' 업데이트</b><span>'+esc(n.t.replace(/^[^가-힣A-Za-z0-9]+/,''))+'</span><i>›</i>';b.style.display='flex';b.addEventListener('click',()=>{UPO=0;upDraw()})}},0);/* NOTES 가 만들어진 뒤에 */
