import re
s=open('wp/wp.js',encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("import {T,V3,smooth} from '../src/core.js';import {mats} from '../src/relic.js';import {outMat} from '../src/finish.js';","import {T,V3,smooth} from './core.js';import {mats} from './relic.js';import {outMat} from './finish.js';\n/* 1이면 손에 들 때 쓰는 가벼운 모형 */let LO=0;const sg=(n,m=5)=>LO?Math.max(m,Math.round(n*.5)):n;")
r("m.color.setScalar(k);return m},gl=(c,k=1.6)=>new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k),side:2})","m.color.setScalar(k);return m},gl=(c,k=1.6)=>new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k),side:2,fog:false})")
r("bevelSegments:2,curveSegments:14}","bevelSegments:LO?1:2,curveSegments:LO?5:14}")
r("bevelThickness:.03,bevelSegments:2})","bevelThickness:.03,bevelSegments:LO?1:2})")
r("curveSegments:40}","curveSegments:LO?16:40}")
r("new T.CylinderGeometry(a,b,h,n)","new T.CylinderGeometry(a,b,h,sg(n,7))")
r("new T.TorusGeometry(r,t,10,n,a)","new T.TorusGeometry(r,t,LO?4:10,sg(n,8),a)")
r("new T.SphereGeometry(1,28,20)","new T.SphereGeometry(1,LO?14:28,LO?9:20)")
r("n,r,8);","LO?n>>2:n,r,LO?6:8);")
r("const s=new T.Shape(),n=40;","const s=new T.Shape(),n=LO?18:40;")
r("const n=26,A=[]","const n=LO?14:26,A=[]")
r("const mt=g=>{","export const wmt=g=>{")
r("return{edge:g===7","return{base:m,edge:g===7")
r("export function build(cls,g){const M=mt(g);","export function build(cls,g,M=wmt(g)){")
r("(p=>new T.Vector2(...p)),28)","(p=>new T.Vector2(...p)),LO?12:28)") if "(p=>new T.Vector2(...p)),28)" in s else r("new T.Vector2(...p)),28)","new T.Vector2(...p)),LO?12:28)")
r("new T.Vector2(...p)),24)","new T.Vector2(...p)),LO?10:24)",2)
# 카드 그림은 한 장에 모음
r("const tx=k=>cv(200,300,(c)=>{","const tx1=(c,k)=>{");r("c.moveTo(60,280);c.lineTo(130,20);c.stroke()}});","c.moveTo(60,280);c.lineTo(130,20);c.stroke()}};\n  const tm=new T.MeshBasicMaterial({map:cv(600,600,c=>{for(let k=0;k<6;k++){c.save();c.translate(k%3*200,(k/3|0)*300);c.beginPath();c.rect(0,0,200,300);c.clip();tx1(c,k);c.restore()}}),fog:false});")
r("uv.setXY(i,(ps.getX(i)+w)/(2*w),ps.getY(i)/h)","{const k6=k%6;uv.setXY(i,(k6%3+.01+.98*(ps.getX(i)+w)/(2*w))/3,(1-(k6/3|0)+.01+.98*ps.getY(i)/h)/2)}")
r("new T.MeshBasicMaterial({map:tx(k)})","tm")
r("{map:t}","{map:t,fog:false}")
s+="""
/* ---- 직업 → 무기 ---- */
export const WC={warrior:'대검',priest:'십자가',mage:'마술봉',archer:'활',time:'시계',fate:'카드'},CW={};for(const k in WC)CW[WC[k]]=k;WC.time='대검';/* 없어진 직업: 예전 버전 접속자는 전사로 보임 */
export const MY={c:''},OT={검:1,도끼:1,망치:1};
/* 저장된 종류(검·도끼·망치)를 든 사람의 직업 무기로 */export const wk=(t,c)=>OT[t]?WC[c==null?MY.c:c]||'대검':t;export const isW=t=>!!(OT[t]||CW[t]);
/* 손에 쥐는 자리와 크기 */const HD={대검:[-1.5,.68],십자가:[-.95,.7],마술봉:[-1.0,.66],활:[0,.68],시계:[-.95,.7],카드:[-1.45,.66]};
const WM=new Map(),MC=new Map();
/* 조각들을 재질별로 모아 한 덩어리로 (그리는 횟수를 줄임) */
export function wmesh(t,g,hi){const key=t+g+(hi?'h':'');let W=WM.get(key);if(W)return W;const mk=t+g;let M=MC.get(g);if(!M)MC.set(g,M=wmt(g));LO=hi?0:1;let o;try{o=build(CW[t],g,M)}finally{LO=0}
 const[gy,sc]=HD[t],B=new Map(),X=new T.Matrix4().makeScale(sc,sc,sc).multiply(new T.Matrix4().makeTranslation(t==='활'?.02:0,-gy,0));o.updateMatrixWorld(true);o.traverse(q=>{if(!q.isMesh||q.material.side===T.BackSide)return;let L=B.get(q.material);if(!L)B.set(q.material,L=[]);L.push(q)});
 const L=[...B].sort((a,b)=>(a[0].isMeshBasicMaterial?1:0)-(b[0].isMeshBasicMaterial?1:0)),P=[],N=[],S=[],U=[],G=new T.BufferGeometry(),ms=[];let on=0;const v=new V3(),m4=new T.Matrix4(),m3=new T.Matrix3();
 for(const[m,Q]of L){const st=P.length/3;for(const q of Q){const g0=q.geometry.index?q.geometry.toNonIndexed():q.geometry,A=g0.attributes,p=A.position,n=A.normal,s=A.sn||n,u=A.uv,fl=q.matrixWorld.determinant()<0;m4.multiplyMatrices(X,q.matrixWorld);m3.getNormalMatrix(m4);for(let i=0;i<p.count;i++){const j=fl?i-i%3+[0,2,1][i%3]:i;v.fromBufferAttribute(p,j).applyMatrix4(m4);P.push(v.x,v.y,v.z);v.fromBufferAttribute(n,j).applyMatrix3(m3).normalize();N.push(v.x,v.y,v.z);v.fromBufferAttribute(s,j).applyMatrix3(m3).normalize();S.push(v.x,v.y,v.z);u?U.push(u.getX(j),u.getY(j)):U.push(0,0)}}G.addGroup(st,P.length/3-st,ms.length);ms.push(m);if(!m.isMeshBasicMaterial)on=P.length/3}
 for(const[k,a,n]of[['position',P,3],['normal',N,3],['sn',S,3],['uv',U,2]])G.setAttribute(k,new T.Float32BufferAttribute(a,n));G.computeBoundingBox();G.computeBoundingSphere();const O=new T.BufferGeometry();for(const k of['position','normal','sn'])O.setAttribute(k,G.attributes[k]);O.setDrawRange(0,on);O.boundingSphere=G.boundingSphere;O.boundingBox=G.boundingBox;WM.set(key,W={G,O,ms,ln:M.line});return W}
/* 재질을 따로 쓰는 무기 하나 (br: 밝기) */
export function wobj(t,g,hi,br=1,own){const W=wmesh(t,g,hi);let ms=W.ms;if(own||br!==1)ms=ms.map(m=>{const c=m.clone();c.color.multiplyScalar(m.map?1:br);return c});const m=new T.Mesh(W.G,ms);m.castShadow=true;m.add(new T.Mesh(W.O,outMat(W.ln,.026,{a:'sn'})));m.userData.ms=ms;return m}
/* 뽑기 연출용: 조각이 나뉜 채로. 재질 이름은 relic 과 같게 */
export function wrel(t,g){const M=wmt(g),o=new T.Group(),b=build(CW[t],g,M);o.add(b);const L=[];b.traverse(q=>{if(q.isMesh&&q.material.side===T.BackSide)L.push(q);else if(q.isMesh)q.castShadow=true});
 b.updateMatrixWorld(true);const B=new T.Box3().setFromObject(b),c=B.getCenter(new V3()),H=B.max.y-B.min.y,k=3.5/Math.max(H,(B.max.x-B.min.x)*1.05);b.scale.setScalar(k);b.position.set(-c.x*k,-c.y*k,-c.z*k);o.grip=(HD[t][0]-c.y)*k;o.wpn=true;o.half=H*k/2;o.b=b;o.mt={...M,gold:M.trim,edgeS:M.edge};o.traverse(q=>{q.frustumCulled=false});return o}
"""
open('src/wpn.js','w',encoding='utf-8').write(s)
FI=open('src_bak220/forge.js',encoding='utf-8').read().split('\n')[1]
assert FI.startswith('import')
def ed(f,L):
    t=open('src_bak220/'+f,encoding='utf-8').read()
    for a,b in L:
        assert t.count(a)==1,(f,t.count(a),a[:100]);t=t.replace(a,b)
    open('src/'+f,'w',encoding='utf-8').write(t)
ed('relic.js',[("import {tex} from './rooms.js';","import {tex} from './rooms.js';import {wk,isW,wrel} from './wpn.js';"),("export function relic(t,g,MT=mats(g)){","export function relic(t,g,MT){if(isW(t))return wrel(wk(t),g);MT=MT||mats(g);")])
ed('forge.js',[("const k=I?I.t+I.g:''","const k=I?wk(I.t)+I.g:''"),("wp=WPNS[I.t]?1:0","wp=isW(I.t)?1:0"),(FI,FI+"import {wk,isW} from './wpn.js';"),("[['검',3.7],['도끼',4.9],['망치',6.1]]","[['대검',3.7],['십자가',4.9],['활',6.1]]")])
t=open('src_bak220/cine.js',encoding='utf-8').read()
a="export function item(t,g,col){";assert t.count(a)==1
t=t.replace(a,"""export function item(t,g,col){if(isW(t)){/* 직업 무기: 달궈지는 색은 게임이 넣은 emissive 로 */const o=new T.Group(),m=wobj(wk(t),g,1,1,1),b=m.geometry.boundingBox,c=b.getCenter(new V3()),s=2.7/Math.max(b.max.y-b.min.y,(b.max.x-b.min.x)*1.05);m.scale.setScalar(s);m.position.copy(c).multiplyScalar(-s);o.add(m);const mt=o.mt={emissive:new T.Color(0),emissiveIntensity:0},B=m.userData.ms.map(q=>q.color.clone()),E=new T.Color();m.onBeforeRender=()=>{const k=Math.min(.8,mt.emissiveIntensity*.6);E.copy(mt.emissive).multiplyScalar(1.7);m.userData.ms.forEach((q,i)=>q.color.copy(B[i]).lerp(E,k))};return o}""")
t=t.replace("import {forge} from './forge.js';","import {forge} from './forge.js';import {wk,isW,wobj} from './wpn.js';",1)
open('src/cine.js','w',encoding='utf-8').write(t)
ed('actors.js',[
("export function hero(cls,sk){const k=","export function hero(cls,sk){const o=hero0(cls,sk);o.cl=cls||'';return o}function hero0(cls,sk){const k="),
("export function arm(o,k,type,g,col,en){const key=","export function arm(o,k,type,g,col,en){if(k==='w'&&isW(type)){/* 직업 무기. 활은 왼손 */const t=wk(type,o.cl||''),kk='W'+t+g+(en>=10?'b':en>=5?'a':'');if(o.wk===kk)return;o.wk=kk;if(o.wm)o.wm.parent.remove(o.wm);const m=wobj(t,g,o.fp,en>=10?1.02:en>=5?.94:.86);m.userData.t=t;if(t==='활'&&!o.fp){m.rotation.set(0,BOWR,0);o.L.add(m)}else o.R.add(m);o.wm=m;m.userData.r=m.rotation.clone();return}const key="),
])
t=open('src/actors.js',encoding='utf-8').read();i=t.index('\n',t.index('import '))
# import 줄 맨 끝에
j=[m.end() for m in re.finditer(r"^import .*$",t,re.M)][-1]
t=t[:j]+"\nimport {wk,isW,wobj} from './wpn.js';const BOWR=-1.57;"+t[j:]
_a="time:['me',mine('#168a96','#e8c25a')]";assert t.count(_a)==1;t=t.replace(_a,"time:['me',mine('#c02f34','#aab4c4')]")
open('src/actors.js','w',encoding='utf-8').write(t)
