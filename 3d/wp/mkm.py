import re
t=open('src_bak220/main.js',encoding='utf-8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
def rng(a,b,new):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+new+t[j:]
r("import {setShp} from './pets.js';","import {setShp} from './pets.js';import {wk,isW,WC,CW,MY,wmesh} from './wpn.js';export {wmesh};")
# ---- 자세표 ----
rng("const REST={검:","/* 때리는 순간 게임이 알려줌.","""/* 직업 무기마다: 쥔 자세, 세 가지 동작(시작 → 지나는 곳 → 끝), 손목 비틀기 */
const REST={대검:[.38,-.44,-.82,-.24,.88,-.42],십자가:[.4,-.5,-.86,-.14,.95,-.28],마술봉:[.36,-.38,-.72,-.12,.9,-.44],활:[.27,-.2,-.8,-.3,.95,-.06],시계:[.4,-.5,-.86,-.12,.96,-.24],카드:[.33,-.4,-.68,.1,.96,-.26]},ROLL={대검:-.35,십자가:.1,마술봉:.15,활:-1.0,시계:.1,카드:.2};
const SWG={
 대검:[[[.46,-.02,-.74,.62,.8,.2],[.1,-.1,-1,-.12,.42,-1],[-.44,-.44,-.78,-1,-.3,-.45]],[[-.46,-.1,-.72,-.95,.3,.1],[-.02,-.14,-1.02,0,.2,-1],[.52,-.26,-.76,1,.04,-.38]],[[.08,.04,-.7,.05,.9,.5],[.04,-.06,-1.02,0,.55,-.85],[.02,-.46,-1,-.02,-.32,-1]]],
 십자가:[[[.24,.02,-.7,.18,.9,.36],[.1,-.08,-1,0,.55,-.85],[.04,-.36,-1.05,-.04,-.08,-1]],[[.34,-.34,-.5,.05,.7,-.7],[.12,-.24,-1.15,0,.3,-1],[.1,-.26,-1.12,0,.28,-1]],[[.12,-.1,-.72,0,1,-.1],[.1,.12,-.82,0,1,-.06],[.1,-.5,-.92,0,1,-.1]]],
 마술봉:[[[.42,-.12,-.66,.5,.85,.1],[.14,-.1,-.9,-.1,.55,-.85],[-.06,-.24,-.9,-.5,.3,-.85]],[[-.14,-.16,-.66,-.55,.8,.05],[.08,-.08,-.92,.05,.55,-.9],[.36,-.22,-.86,.5,.3,-.85]],[[.18,-.3,-.7,0,.8,-.5],[.14,.06,-.78,-.05,1,.12],[.1,-.16,-1.02,-.05,.32,-1]]],
 활:[[[.12,-.1,-.86,-.2,.97,-.05],[.12,-.09,-.9,-.18,.98,-.04],[.15,-.07,-.76,-.28,.95,.12]],[[.02,-.12,-.86,.3,.95,-.05],[.02,-.11,-.9,.28,.95,-.04],[.06,-.08,-.76,.36,.92,.12]],[[.1,-.14,-.8,-.95,.32,-.05],[.1,-.12,-.92,-.96,.28,-.04],[.12,-.06,-.72,-.95,.36,.14]]],
 시계:[[[.36,-.36,-.52,.1,.75,-.65],[.1,-.2,-1.12,0,.5,-.9],[.08,-.22,-1.1,0,.46,-.92]],[[.14,-.3,-.78,0,1,-.1],[.12,-.24,-.84,0,1,-.1],[.14,-.28,-.8,0,1,-.1]],[[.14,-.04,-.72,.05,1,.2],[.1,.06,-.88,0,.95,-.3],[.06,-.42,-.98,0,.25,-1]]],
 카드:[[[-.2,-.26,-.6,-.75,.7,-.1],[.06,-.16,-.88,-.1,.8,-.6],[.42,-.2,-.78,.8,.55,-.4]],[[.46,-.24,-.62,.75,.7,-.1],[.14,-.14,-.88,.1,.8,-.6],[-.2,-.24,-.8,-.75,.5,-.45]],[[.12,-.42,-.6,0,.9,-.3],[.1,-.08,-.86,0,1,-.12],[.1,-.2,-1.0,0,.6,-.8]]]};
""")
r("export function swing(k,n,D,g){AT={k:SWG[k]?k:'검',","export function swing(k,n,D,g){k=wk(k);AT={k:SWG[k]?k:'대검',")
rng("const PK={검:.115","/* 예비 동작: 최대 0.16초 */","const PK={대검:.14,십자가:.14,마술봉:.11,활:.07,시계:.14,카드:.1},PN0={대검:.06,십자가:.07,마술봉:.05,활:.12,시계:.06,카드:.04},/* 날아가서 맞는 무기는 조금 늦게 맞음 */FLY={};")
r("return Math.max(0,q[0]+(q[1]-q[0])*.55-AT.t)}","return Math.max(0,q[0]+(q[1]-q[0])*.55+(FLY[AT.k]||0)-AT.t)}")
# ---- 1인칭 ----
r("if(me.w)A.arm(vm,'w',me.w.t","vm.fp=1;vm.cl=me.cls||'';if(me.w)A.arm(vm,'w',me.w.t")
r("k=me.w?me.w.t:'검',R0=REST[k]||REST.검","k=me.w?wk(me.w.t,me.cls||''):'대검',R0=REST[k]||REST.대검")
r("s=A1.g9&&A1.n===2?SWG.망치[0]:SWG[A1.k][A1.n]","s=SWG[A1.k][A1.n]")
r("hd=A1.k==='망치'?.5:e+.1","hv=(A1.k==='대검'||A1.k==='십자가'||A1.k==='시계')&&A1.n===2,hd=hv?Math.max(.55,e+.12):e+.1")
r("if(A1.k==='망치'&&q>e&&q<hd)","if(hv&&q>e&&q<hd)")
r("vm.h.rotateY(k==='검'?.25:-.35);","{const f=phase0(),q=f?f.k:0,on=f?1-f.r:0;vm.h.rotateY(ROLL[k]);/* 시계: 두 번째는 바늘처럼 거꾸로 한 바퀴 */if(f&&k==='시계'&&AT.n===1)vm.h.rotateZ(q*6.2832);if(f&&k==='카드'){if(AT.n===2)vm.h.rotateY(q*6.2832*(q<1?1:0));vm.R.scale.x=1}if(f&&k==='마술봉'&&AT.n===2)vm.h.rotateZ(Math.sin(f.w*3.14)*.5*on)}")
r("vm.R.scale.setScalar((k==='망치'?.27:.28)*","vm.R.scale.setScalar(({대검:.27,십자가:.27,마술봉:.3,활:.25,시계:.27,카드:.25}[k]||.27)*")
rng("/* 망치는 두 손으로 */","const dgC={}","""/* 대검·십자가는 두 손으로, 활은 오른손이 시위를 당김 */const bw=k==='활',two=(k==='대검'||k==='십자가'||bw)&&me.w;vm.h2.visible=vm.fb.visible=!!two;if(two){if(bw){const f=phase0(),pl=f?f.w*(1-f.raw):0,rl=f&&f.raw>0?Math.max(0,1-f.r)*.35:0;vm.h2.position.set(hx+.05+.1*pl*kx,hy-.02-.03*pl,hz+.14+.3*pl+.2*rl);vm.h2.quaternion.copy(vm.h.quaternion);vmArm(vm.fb,vm.h2.position.x,vm.h2.position.y,vm.h2.position.z,.62*kx,-1.1,.1)}else{vc.copy(vb).multiplyScalar(-.17*sc1);vm.h2.position.set(hx+vc.x,hy+vc.y,hz+vc.z);vm.h2.quaternion.copy(vm.h.quaternion);vmArm(vm.fb,hx+vc.x,hy+vc.y,hz+vc.z,-.5*kx,-1.2,-.15)}vm.h2.scale.setScalar(sc1);vm.fb.scale.setScalar(sc1)}}
const phase0=()=>AT?phase():null;
""")
# ---- 3인칭 ----
r("o.wS=1;o.inn.position.z=0;o.inn.rotation.x=0;","o.wS=1;o.inn.position.x=o.inn.position.z=0;o.inn.rotation.x=o.inn.rotation.z=0;if(o.wm&&o.wm.userData.r)o.wm.rotation.copy(o.wm.userData.r);")
rng("/* 무기마다 다른 동작. 온몸을","  else{if(o.mv>0)o.play('run'","""/* 직업 무기마다 전혀 다른 세 동작 */const h=phase(),k=AT.k,n=AT.n,B=BM[k],g9=AT.g9,run=o.mv>0,c=B.c[n],Q=CQ[c]||CQ._,cq=h.k<1?Q[0]*h.w+(Q[1]-Q[0])*h.k:Q[1]+h.r*(Q[2]-Q[1]),Jn=J.val('an'),m=run?.5:1,on=1-h.r;
   if(run){o.play('run',{sp:Math.min(1.7,Math.max(.85,(p.spd||175)/190))});A.over(o,c,cq,1-h.r*h.r)}else{A.over(o);o.play(c,{q:cq,fade:.04})}
   const b=[0,0,0,0,0,0];B.f(b,n,h,on,g9?1.6:1,run);const I=o.inn;I.rotation.y+=b[0]*(run?.6:1);I.rotation.x=(-.157*Jn*h.w*(1-h.k)*on+b[1])*m+B.s*h.f*.14;I.rotation.z=b[2]*m;I.position.z=b[3]*m;I.position.x=b[5]*m;y=b[4]*(run?.6:1);if(o.wm&&B.w)B.w(o.wm,n,h,on);
   const st=Math.sin(h.raw*3.1416)*.1,sq=h.k>=1?Math.max(0,1-(AT.t-h.te)/.14)*(.05+.1*B.s):0,cr=.24*Jn*(run?.6:1)*h.w*(1-h.raw),sy=(1+st-sq)*(1-cr),sx=1/Math.sqrt(Math.max(.4,sy));I.scale.set(sx,sy,sx);o.wS=1+(g9?.5:.3)*Math.min(h.w,1-h.r)}
""")
r("function heroes(S){const seen=new Set();for(const p of S.heroes){","""/* 동작 그림에서 쓰는 구간: 힘 모으기 끝, 휘두르기 끝, 마무리 */
const CQ={_:[.16,.62,.96],shoot:[.04,.3,.95],raise:[.16,.42,.8],cast:[.2,.5,.95],spin:[.05,.85,1],jump:[.1,.5,.9],cheer:[.1,.4,.7]},hop=h=>Math.sin(Math.min(1,h.w*.35+h.raw*.65)*3.1416);
/* b = [돌기, 앞뒤 기울기, 옆 기울기, 앞으로, 위로, 옆으로]. s = 묵직함 */
const BM={
 /* 전사: 온몸을 실어 크게 벰 → 한 바퀴 돌려 벰 → 뛰어올라 내려찍기 */
 대검:{c:['sl1','sl2','ch2'],s:1,f(b,n,h,on,g){if(n===1){b[0]=(-.6*h.w*(1-h.k)+h.k*6.2832)*(h.k<1?1:0);b[3]=.26*g*h.k*on;b[4]=.3*hop(h)}else if(n===2){b[1]=.32*h.k*on;b[3]=(-.25*h.w*(1-h.k)+.45*g*h.k)*on;b[4]=1.15*Math.sqrt(g)*hop(h)}else{b[0]=.8*((1-h.k)*h.w-h.k)*on;b[1]=.2*h.k*on;b[3]=(-.2*h.w*(1-h.k)+.28*g*h.k)*on}}},
 /* 성직자: 십자가로 내려침 → 앞으로 내밀어 빛을 쏨 → 하늘로 들어 올렸다가 땅에 꽂음 */
 십자가:{c:['chop','sl3','raise'],s:.7,f(b,n,h,on,g){if(n===0){b[1]=.26*h.k*on;b[3]=.2*g*h.k*on;b[4]=.4*hop(h)}else if(n===1){b[0]=.35*(h.w-h.k*1.3)*on;b[3]=(-.22*h.w*(1-h.k)+.42*g*h.k)*on}else{const u=h.k<1?h.w*(1-h.k*h.k):0;b[4]=.75*g*u;b[1]=-.2*u+.2*(h.k>=1?on:0)}}},
 /* 마법사: 손목으로 톡 → 빙글 돌며 톡 → 떠올라 별을 쏟음 */
 마술봉:{c:['cast','sl2','raise'],s:.2,f(b,n,h,on,g){if(n===0){b[1]=-.1*h.w*on+.12*h.k*on;b[3]=-.14*h.k*on;b[2]=.1*h.w*on}else if(n===1){b[0]=h.k<1?-.4*h.w*(1-h.k)-h.k*6.2832:0;b[4]=.28*hop(h)}else{const u=Math.sin(Math.min(1,(h.w+h.raw+h.r)/3)*3.1416);b[4]=.85*Math.sqrt(g)*u;b[1]=-.16*u;b[2]=.12*Math.sin(h.raw*6.28)}},w(m,n,h,on){m.rotation.y=(h.w+h.k)*3.14*on}},
 /* 궁수: 당겨 쏘고 뒤로 밀림 → 옆으로 미끄러지며 → 뛰어 몸을 돌리며 세 발 */
 활:{c:['shoot','shoot','shoot'],s:.15,f(b,n,h,on,g){const rc=h.k*on;b[1]=-.12*rc;b[3]=-.3*Math.sqrt(g)*rc;if(n===1){b[5]=-.42*Math.sin(Math.min(1,(h.w+h.r)/1.6)*3.1416);b[2]=.2*h.w*on}else if(n===2){b[4]=1.05*Math.sqrt(g)*Math.sin(Math.min(1,(h.w*.8+h.raw*.3+h.r)/2.1)*3.1416);b[0]=h.r>0?-6.2832*h.r:0;b[1]=.18*h.w*on}},w(m,n,h){const p=h.w*(1-h.raw);m.scale.set(1-.14*p,1,1+.0*p)}},
 /* 시간술사: 시계로 찌르기 → 시간을 되감듯 거꾸로 두 바퀴 → 내려찍어 시간을 멈춤 */
 시계:{c:['sl3','spin','ch2'],s:.6,f(b,n,h,on,g){if(n===0){b[0]=.3*(h.w-h.k)*on;b[3]=(-.2*h.w*(1-h.k)+.5*g*h.k)*on}else if(n===1){b[0]=h.k<1?-h.k*12.566:0;b[4]=.2*hop(h)}else{b[4]=.7*Math.sqrt(g)*hop(h);b[1]=.24*h.k*on;b[3]=.2*h.k*on}},w(m,n,h){if(n===0)m.rotation.y=h.k*6.2832}},
 /* 운명술사: 카드를 휙 → 반대로 휙 → 팽이처럼 돌며 사방으로 뿌림 */
 카드:{c:['sl1','sl2','spin'],s:.2,f(b,n,h,on,g){if(n<2){const s=n?-1:1;b[0]=s*.75*(h.w*(1-h.k)-h.k)*on;b[2]=s*.2*h.w*on;b[5]=s*.18*h.k*on;b[4]=.16*hop(h)}else{b[0]=h.k<1?h.k*12.566:0;b[4]=.55*Math.sqrt(g)*hop(h)}},w(m,n,h,on){const q=1-.45*h.w*(1-h.k)+.3*h.k*on;m.scale.set(q,1+.1*h.k*on,1)}}};
function heroes(S){const seen=new Set();for(const p of S.heroes){if(p.me)MY.c=p.cls||'';""")
r("const tool=an&&an.tool;if(tool)A.arm","const tool=an&&an.tool&&!p.w&&an.tool;if(tool)A.arm")
r("if(!fp)trail(S,o.wm,","if(!fp)trail(S,o.wm&&NOTR[o.wm.userData.t]?null:o.wm,")
r("/* 무기 끝이 지나간 자리에 남는 빛 띠 */","const NOTR={활:1};/* 무기 끝이 지나간 자리에 남는 빛 띠 */")
# 가방 그림: 무기는 미리 찍은 그림을 씀
r("wp=t==='검'||t==='도끼'||t==='망치',root","wp=isW(t),root");r("wp?t==='도끼'?0:t==='망치'?.75:1.571:0","0")
r("it.traverse(m=>{if(m.material)m.material.dispose()});if(!k)","it.traverse(m=>{if(m.material)[].concat(m.material).forEach(q=>q.dispose())});if(!k)")
open('src/main.js','w',encoding='utf-8').write(t)

# ================= 이펙트 =================
t=open('src_bak220/skills.js',encoding='utf-8').read()
rng("/* 휘두른 자리의 검기: 검=대각선","const petal=","""/* ---- 직업마다 다른 공격 그림 ---- */
/* 모양 그림: 진한 테두리 + 색 + 밝은 속 */
const SHP={cross:(g,r)=>{const a=r*.2,b=r*.34;g.moveTo(-a,-a);g.lineTo(-b,-r);g.lineTo(b,-r);g.lineTo(a,-a);g.lineTo(r*.8,-b);g.lineTo(r*.8,b);g.lineTo(a,a);g.lineTo(b,r*1.05);g.lineTo(-b,r*1.05);g.lineTo(-a,a);g.lineTo(-r*.8,b);g.lineTo(-r*.8,-b)},star:(g,r)=>{for(let i=0;i<10;i++){const a=i/10*PI2-1.571,q=i%2?r*.46:r;g[i?'lineTo':'moveTo'](Math.cos(a)*q,Math.sin(a)*q)}},card:(g,r)=>{const w=r*.62,h=r*.95,c=r*.12;g.moveTo(-w+c,-h);g.lineTo(w-c,-h);g.quadraticCurveTo(w,-h,w,-h+c);g.lineTo(w,h-c);g.quadraticCurveTo(w,h,w-c,h);g.lineTo(-w+c,h);g.quadraticCurveTo(-w,h,-w,h-c);g.lineTo(-w,-h+c);g.quadraticCurveTo(-w,-h,-w+c,-h)},hand:(g,r)=>{g.moveTo(-r*.09,r*.2);g.lineTo(-r*.2,-r*.5);g.lineTo(0,-r);g.lineTo(r*.2,-r*.5);g.lineTo(r*.09,r*.2)}};
const mixc=(a,b,k)=>'#'+new T.Color(a).lerp(new T.Color(b),k).getHexString();
const shpT=(kd,c,c2)=>once('shp'+kd+c+c2,()=>{const n=160,k=document.createElement('canvas');k.width=k.height=n;const g=k.getContext('2d');g.translate(n/2,n/2);g.lineJoin='round';const dk=mixc(c,'#080418',.72);
 if(kd==='clock'){const R0=68;g.lineWidth=20;g.strokeStyle=dk;g.beginPath();g.arc(0,0,R0-4,0,7);g.stroke();g.lineWidth=11;g.strokeStyle=c;g.stroke();g.lineWidth=3;g.strokeStyle=c2;g.beginPath();g.arc(0,0,R0-14,0,7);g.stroke();for(let i=0;i<12;i++){g.save();g.rotate(i*PI2/12);g.fillStyle=i%3?c:c2;g.fillRect(-(i%3?2:4),-(R0-18),i%3?4:8,i%3?9:16);g.restore()}}
 else{g.beginPath();SHP[kd](g,62);g.closePath();g.lineWidth=20;g.strokeStyle=dk;g.stroke();g.fillStyle=c;g.fill();if(kd==='card'){g.fillStyle=mixc(c2,'#ffffff',.5);g.fillRect(-28,-49,56,98);g.fillStyle=c;g.beginPath();SHP.star(g,24);g.closePath();g.fill()}else{g.beginPath();SHP[kd](g,38);g.closePath();g.fillStyle=mixc(c2,'#ffffff',.45);g.fill()}}
 const t=new T.CanvasTexture(k);t.colorSpace=T.SRGBColorSpace;return t});
const shp=(kd,c,c2,s,x,y,z,ro=0,top=0)=>{const m=spr(shpT(kd,c,c2),'#ffffff',1.12,0);m.position.set(x,y,z);m.scale.set(s,s,1);m.material.rotation=ro;if(top)m.material.depthTest=false;m.renderOrder=7;return m};
/* 화살 모형 (+x 를 봄) */
const arG=()=>once('arG',()=>{const P=[],q=(g,x,sx,sy,sz,rz)=>{g=g.index?g.toNonIndexed():g.clone();g.scale(sx,sy,sz);g.rotateZ(rz||0);g.translate(x,0,0);P.push(...g.attributes.position.array)};q(new T.CylinderGeometry(1,1,1,5),0,.035,1.5,.035,1.571);q(new T.ConeGeometry(1,1,4),.88,.17,.5,.09,-1.571);for(const s of[0,1.571]){const b=new T.BoxGeometry(1,1,1).toNonIndexed();b.scale(.36,.3,.03);b.rotateX(s);b.translate(-.68,0,0);P.push(...b.attributes.position.array)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.computeVertexNormals();return g});
/* 앞으로 날아가는 것. kd: arrow 이거나 모양 이름, da: 옆으로 벌어진 각도, far: 거리, sp: 도는 빠르기 */
const shoot=(i,kd,c,c2,s,far,T0,o={})=>{const a=i.a+(o.da||0),ax=Math.cos(a),az=Math.sin(a),st=fp?1.3:.7,y=(fp?1.42:1.25)+(o.dy||0),x0=i.x+ax*st-az*(o.sd||0),z0=i.z+az*st+ax*(o.sd||0);if(fp)s*=.62;let m;if(kd==='arrow'){m=M(arG(),hot(mixc(c,c2,.35),1.35),s,x0,y,z0);m.rotation.set(0,-a,0,'YXZ');m.add(M(arG(),outMat(mixc(c,'#080418',.75),.03),1))}else m=shp(kd,c,c2,s*1.25,x0,y,z0,o.r0||0);
 const n=lite?2:4,L=[m];for(let q=0;q<n;q++){const b=spr(tGl(),c,1.5,snow.value>.5?0:1);b.scale.setScalar(s*(.8-q*.13));L.push(b)}const up=o.up||0;add(T0,L,q=>{const at_=u=>{u=cl(u);const e=1-(1-u)*(1-u*.4);return[x0+ax*far*e,y+Math.sin(u*3.1416)*up-(o.fall||0)*u*u,z0+az*far*e]},p=at_(q),f=1-ss(o.hd||.8,1,q);m.position.set(...p);if(kd==='arrow')m.scale.setScalar(s*(.35+.65*f));else{m.material.rotation=(o.r0||0)+q*(o.sp||0);m.material.opacity=f;const k=s*1.25*(.6+.4*eo(q*4));if(kd==='card'){m.scale.set(k*(.35+.65*Math.abs(Math.cos(q*9+(o.da||0)*4))),k,1)}else m.scale.set(k,k,1)}for(let w=0;w<n;w++){L[w+1].position.set(...at_(q-(w+1)*.055));L[w+1].material.opacity=f*(.6-w*.12)}},{d:o.d})};
/* 제자리에서 튀어나오는 모양 (늘 화면을 봄) */
const stamp=(kd,x,y,z,s,c,c2,T0,o={})=>{if(fp)s*=.55;const m=shp(kd,c,c2,.01,x,y,z,o.r0||0,1);add(T0,[m],q=>{const k=s*(o.from?o.from+(1-o.from)*eo(q*4):bk(Math.min(1,q*5)));m.scale.set(k,k*(o.t||1),1);m.position.y=y+(o.drop?o.drop*Math.pow(1-Math.min(1,q*4),2):0)+(o.rise||0)*q;m.material.rotation=(o.r0||0)+(o.sp||0)*(o.ez?eo(q*2):q);m.material.opacity=1-ss(o.hold||.5,1,q)},{d:o.d})};
/* 시계판 + 도는 바늘 두 개 */
const clock=(x,y,z,s,c,c2,T0,o={})=>{stamp('clock',x,y,z,s,c,c2,T0,{...o,sp:(o.sp||0)*.12});stamp('hand',x,y,z,s*.62,c2,'#ffffff',T0,{...o,r0:o.r1||0,sp:o.sp||-9,ez:1});stamp('hand',x,y,z,s*.42,c,c2,T0,{...o,r0:2,sp:(o.sp||-9)*.3,ez:1})};
/* 땅에 눕는 시계 */
const floorClock=(x,z,r,c,c2,T0)=>{const m=M(gPl(),once('fclk'+c+c2,()=>new T.MeshBasicMaterial({map:shpT('clock',c,c2),transparent:true,depthWrite:false,fog:false})),.01,x,.08,z);m.renderOrder=3;add(T0,[m],q=>{const k=r*bk(Math.min(1,q*4))*(1-ei(ss(.75,1,q)));m.scale.set(Math.max(.01,k),1,Math.max(.01,k));m.rotation.y=q*2.6})};
/* 직업 무기의 기본 그림. 등급이 오르면 색을 바꿔 여러 겹으로 불림 (o.da 가 있으면 덧겹) */
let MU=0,SWO=0;const RGE={활:7.2,카드:5.3},DIS={십자가:1,마술봉:1};
const swing=(...a)=>{if(SWO)return;const m=MU;MU=0;try{swing0(...a)}finally{MU=m}};
function swing0(i,r,c,c2,T0,o={}){const n=i.n%3,k=i.k,far=(RGE[k]||i.td||3.4)-(fp?1.3:.7),FT=.215+(i.td||4)*.025,ex=o.da?1:0,f=fp?[Math.cos(i.a)*.5,Math.sin(i.a)*.5]:[0,0],y=(fp?1.5:1.35)+(o.dy||0),d=(o.d||0),kk=o.k||1,ax=Math.cos(i.a),az=Math.sin(i.a),D=DIS[k]&&i.td?Math.max(i.td,fp?3.6:2.2):fp?3.6:2.2,X=i.x+ax*D,Z0=i.z+az*D;if(fp)r*=.86;const S=(rx,fl,sp,dy=0,rr=1,q=1)=>slash(i.x+f[0],y+dy,i.z+f[1],i.a+(o.da||0),r*rr,c,c2,T0,{sp:sp||2.5,rx,fl,k:kk*q*(fp?.85:1),d,go:o.go,cv:.16});
 if(k==='대검')return n===1?S(.12,1,2.9):n===2?S(1.3,0,2.35,.2):S(-.75,0,2.6,.1);
 if(k==='십자가'){/* 가로 세로로 그은 빛 십자가 */if(n===1){S(.05,ex,1.25,0,.95,.8);if(!ex)shoot(i,'cross',c,c2,Math.min(1.5,r*.42),far,.2)}else{S(1.45,0,1.7,.1,.86,.9);if(!ex)S(.08,1,1.5,.05,.7,.7)}if(!ex)stamp('cross',X,n===2?1.9:1.5,Z0,Math.min(n===2?2.7:1.7,r*(n===2?1.05:.62)),c,c2,T0*1.5,{drop:n===2?2.6:0,hold:.55,d});else ring(X,.12,Z0,r*.7,c,T0*1.1,{d});if(n===2&&!ex)beam(X,Z0,.42,9,c,'#ffffff',T0*1.2,{k:.9*kk});return}
 if(k==='마술봉'){/* 별이 줄지어 휘어짐 + 별 하나가 날아감 */const m=N(ex?3:5),w=n===2?1.3:.95,s0=n===1?-1:1;for(let q=0;q<m;q++){const u=m>1?q/(m-1)*2-1:0,a=i.a+s0*u*w+(o.da||0),R1=r*(n===2?.78:.68);stamp('star',i.x+Math.cos(a)*R1,y+.25+(1-u*u)*(n===2?1.5:.55),i.z+Math.sin(a)*R1,(.34+.2*(1-u*u))*Math.min(1.5,r/3)*(ex?.8:1),c,c2,T0*1.25,{d:d+q*.018,sp:s0*3,rise:.4,hold:.35})}if(!ex){S(n===1?.35:-.35,n===1,2.1,.1,.72,.55);if(n===2)for(const q of[-1,0,1])shoot(i,'star',c,c2,Math.min(1.3,.8+r*.09),far,FT,{da:q*.2,up:2.1,fall:.6,sp:9,hd:.93});else shoot(i,'star',c,c2,Math.min(1.7,1+r*.12),far,FT,{sp:9,up:1.7,fall:.6,hd:.93})}return}
 if(k==='활'){/* 화살: 세 번째는 부채꼴 세 발 */const s=.72+r*.09,far=7.2-(fp?1.3:.7);if(ex)shoot(i,'arrow',c,c2,s*.72,far*.95,.3,{da:(o.da>0?1:-1)*(n===2?.52:.13),d:.02});else if(n===2)for(const q of[-1,0,1])shoot(i,'arrow',c,c2,s,far,.3,{da:q*.27,d:Math.abs(q)*.02});else shoot(i,'arrow',c,c2,s*1.1,far,.28);if(!ex){const x=i.x+ax*(fp?1.8:.95),z=i.z+az*(fp?1.8:.95);ring(x,fp?1.4:1.25,z,.75+r*.08,c,.26,{rx:1.571,rz:-i.a+1.571});flash(x,fp?1.4:1.25,z,1+r*.12,c,.16)}return}
 if(k==='시계'){/* 시계판이 뜨고 바늘이 빠르게 돎 */if(n===1){S(.06,1,3.1,-.1,.85,.75);if(!ex)floorClock(i.x,i.z,Math.max(r*.95,4.1),c,c2,T0*1.7)}else{if(!ex){clock(X,n===2?1.7:1.45,Z0,Math.min(n===2?2.5:1.9,r*(n===2?.95:.72)),c,c2,T0*1.6,{sp:n?14:-9,hold:.6});if(n===2)floorClock(X,Z0,r*.8,c,c2,T0*2)}else ring(X,1.3,Z0,r*.5,c,T0,{rx:1.571,rz:-i.a+1.571,d});if(!ex||n===2)S(n===2?1.35:.05,0,n===2?1.9:1.2,0,.82,.7)}return}
 /* 카드: 부채꼴로 흩뿌림. 세 번째는 사방으로 */const m=n===2?N(ex?5:7):ex?2:3,s=.42+r*.07;for(let q=0;q<m;q++){const u=m>1?q/(m-1)*2-1:0,da=n===2?q/m*PI2+(ex?.4:0):u*(ex?.5:.32)*(n?-1:1);shoot(i,'card',c,c2,s*(ex?.8:1),far,n===2?.4:.32,{da,d:d+(n===2?0:q*.022),sp:(n?-1:1)*7,up:.18})}if(!ex)S(n===2?.05:n?.4:-.4,n===1,n===2?3.1:2.2,0,.68,.5)}
""")
# 거대한 무기 환영
rng("const giant=i=>{","X.atk=i=>{","""const giant=i=>{const g0=gwf&&gwf();if(!g0)return;const bb=g0.boundingBox||(g0.computeBoundingBox(),g0.boundingBox),kd=i.k,fin=i.n===2,by=kd==='활'||kd==='카드',k=(kd==='활'?2.5:fin?5.6:kd==='카드'?3.9:5)/Math.max(.1,bb.max.y),mt=mat('gho','#ffc21f','#ffe68c','#e0720a',{am:bb.max.y}),m=M(g0,mt,k),ol=M(g0,outMat('#1c0740',.07,g0.attributes.sn?{a:'sn'}:{}),1),p=new T.Group(),r=new T.Group();m.add(ol);m.position.y=-bb.max.y*k*.02;r.add(m);p.add(r);p.position.set(i.x+Math.cos(i.a)*.2,1.15,i.z+Math.sin(i.a)*.2);p.rotation.y=-i.a;const dl=Math.max(.02,i.dl||.05),s=i.n===1?-1:1,T0=dl+.36,sw=kd==='대검'||kd==='마술봉'&&!fin||kd==='시계'&&!fin&&i.n===0;m.rotation.y=sw&&!fin?Math.PI/2:kd==='활'?Math.PI:0;/* 세워지는 환영은 늘 화면을 바라봄 */const ux=Math.cos(i.a),uz=Math.sin(i.a);if(!sw&&kd!=='활')p.rotation.y=0;
 let gt=0;add(T0+.2,[p],(q,t0,dt)=>{gt+=J.stopped()?0:dt;const t=Math.min(gt,T0),u=cl((t-dl*.55)/(dl*.45+.13)),e=u*u*(3-2*u),f=1-ss(dl+.17,T0,t);let sc=.55+.45*ss(0,dl*.8,t);
  if(sw){if(fin)r.rotation.z=2.0-e*3.45;else r.rotation.set(0,s*(1.75-e*3.3),-Math.PI/2+s*(.35-e*.5),'YZX')}
  else if(kd==='활'){/* 등 뒤에서 함께 당겨 쏘는 활 */const pl=ss(0,dl*.8,t)*(1-u);r.position.set(-.9*pl-.5*Math.sin(u*3.14),1.0+.2*fin,0);m.scale.x=1}
  else if(kd==='카드'){/* 등 뒤에서 활짝 펴지는 카드 */r.rotation.y=fin?e*6.2832:s*(.8-1.6*e);r.rotation.z=fin?0:s*(.25-.5*e);r.position.set(-.6*ux,.3,-.6*uz-.5);sc*=.5+.5*bk(Math.min(1,t/(dl+.05)))}
  else if(fin){/* 하늘에서 내려와 꽂힘 */{const q=DIS[kd]&&i.td?i.td:2.1;r.position.set(q*ux,1.4+4.6*(1-e),q*uz)}}
  else{/* 앞에 세워져 도는 시계 */r.position.set(1.5*e*ux,.3,1.5*e*uz);const d=ux<0?-1:1;r.rotation.z=kd==='시계'?d*6.2832*e:d*((1-e)*1.3-.55*e)}
  mt.uniforms.k.value=.92*f*ss(0,.03,t);ol.visible=f>.6;m.scale.setScalar(k*sc)})};
""")
r("i.k==='망치'?.17:i.k==='도끼'?.12:.05","i.k==='대검'||i.k==='십자가'?.1:.06")
r("X.atk=i=>{if(!i.go){","X.atk=i=>{i.k=wk(i.k);i.n=(i.n||0)%3;if(!i.go){")
r("big=k==='망치'?1.35:k==='도끼'?1.18:1,T0=(k==='망치'?.5:k==='도끼'?.46:.38)*","hv=(k==='대검'||k==='십자가'||k==='시계')&&i.n===2,big=hv?1.24:k==='대검'?1.12:1,T0=(hv?.5:k==='대검'?.44:.4)*")
r("D=(k==='망치'?1.7:2.3)+","D=(hv?1.8:2.3)+");r(",hv=k==='망치',f1=",",f1=")
rng(" const fly=(c,c2,r,go,o={})=>slash(","cam3.kick=Math.max(cam3.kick,.1+g*.045)",""" const KD={십자가:'cross',마술봉:'star',활:'arrow',시계:'hand',카드:'card'}[k],fly=(c,c2,r,go,o={})=>KD?shoot(i,KD,c,c2,KD==='arrow'?.7+r*.16:KD==='hand'?r*.4:Math.min(1.3,r*.3),KD==='hand'?go*.7:(RGE[k]||i.td||3.4)-(fp?1.3:.7),KD==='hand'?.4:KD==='star'?.17+(i.td||4)*.025:.32,{d:o.d||.03,sp:KD==='star'||KD==='card'?8:KD==='hand'?-16:0,da:o.rx?o.rx*.35:o.d>.05?-.14:0,dy:.15}):slash(i.x+ax*1.2,fp?1.4:1.1,i.z+az*1.2,i.a,r,c,c2,fp?.34:.5,{sp:2,rx:o.rx||0,cv:.2,go:fp?go*1.3:go,k:(o.k||1)*(fp?.7:1),d:o.d||.03});""")
r("else if(k==='도끼'&&i.n!==1){","else if(k==='대검'&&i.n===0){")
r("slash(i.x+ax*1.4,fp?1.5:1.2,i.z+az*1.4,i.a,R0*.8,","if(!KD)slash(i.x+ax*1.4,fp?1.5:1.2,i.z+az*1.4,i.a,R0*.8,")
t=t.replace("import {outMat} from './finish.js';","import {outMat} from './finish.js';import {wk} from './wpn.js';",1)
r("X.atk=i=>{i.k=wk(i.k);i.n=(i.n||0)%3;if(!i.go){","/* 던지는 무기는 손에서 나가는 그림과, 닿은 자리에서 터지는 그림을 나눠서 그림 */X.atk=i=>{if(i.go&&i.fl>0&&!i.im){MU=1;try{atkB(i)}finally{MU=0}at(i.fl,()=>{SWO=1;try{atkB({...i,im:1})}finally{SWO=0}});return}atkB(i)};const atkB=i=>{i.k=wk(i.k);i.n=(i.n||0)%3;if(!i.go){")
i0=t.index("D=(hv?1.8:2.3)+");j0=t.index(",X1=",i0);t=t[:i0]+"D=i.im||DIS[k]&&i.td?Math.max(i.td,2.2):"+t[i0+2:j0]+t[j0:]
r(",fly=(c,c2,r,go,o={})=>KD?",",fly=(...a)=>{if(SWO)return;const m=MU;MU=0;try{fly0(...a)}finally{MU=m}},fly0=(c,c2,r,go,o={})=>KD?")
r("ix=i.x+ax*(1.7+(fp?.9:0)),iz=i.z+az*(1.7+(fp?.9:0))","iD=DIS[k]&&i.td?D:1.7+(fp?.9:0),ix=i.x+ax*iD,iz=i.z+az*iD")
r(" if(hv){const iD"," if(DIS[k]){/* 떨어진 자리: 맞는 범위만큼 고리가 퍼짐 */const R2=i.n===2?3.4:k==='마술봉'?2.65:2.5,cc=g<2?'#9fdcff':c;ring(X1,.14,Z1,R2,cc,.4);if(k==='마술봉'){boom(X1,.9,Z1,R2*.42,cc,'#ffffff',mixc(cc,'#080418',.6),.32,{am:.7});for(let q=0;q<(lite?4:7);q++){const a=q/7*PI2+i.n;stamp('star',X1+Math.cos(a)*R2*.6,1.1,Z1+Math.sin(a)*R2*.6,.42,cc,'#ffffff',.42,{sp:5,rise:.8,hold:.3})}}}\n if(hv){const iD")
for a in["function add(T0,L,f,o={}){","const at=(t,f)=>{","const spark=(x,y,z,c,n,s=5,o)=>"] :assert t.count(a)==1,a
r("function add(T0,L,f,o={}){","function add(T0,L,f,o={}){if(MU)return{};")
r("const at=(t,f)=>{","const at=(t,f)=>{if(MU)return;")
r("const spark=(x,y,z,c,n,s=5,o)=>","const spark=(x,y,z,c,n,s=5,o)=>MU?0:")
r("k:o.w,n:o.n,c:o.c};","k:o.w,n:o.n,c:o.c,td:o.td,fl:o.fl,dl:DIS[o.w]||RGE[o.w]?o.dl:null};")
r("function lit(x,y,z,c,i=60,T0=.5){","function lit(x,y,z,c,i=60,T0=.5){if(MU)return;")
open('src/skills.js','w',encoding='utf-8').write(t)
