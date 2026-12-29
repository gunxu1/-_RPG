import * as T from 'three';
import {VEG} from './veg.js';
export {T};
export const U=1/32,V3=T.Vector3,C3=T.Color;
export const pack={h:null,b:null};
const S2L=new Float32Array(256);for(let i=0;i<256;i++){const c=i/255;S2L[i]=c<=.04045?c/12.92:Math.pow((c+.055)/1.055,2.4)}
export async function loadPack(b64){const bin=atob(b64),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);
 const ab=await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();const n=new DataView(ab).getUint32(0,true);pack.h=JSON.parse(new TextDecoder().decode(new Uint8Array(ab,4,n)));pack.b=ab;pack.o=(4+n+3)&~3}
const arr=(K,r)=>new K(pack.b,pack.o+r[0],r[1]);
/* 색 바꾸기: (r,g,b 0~1 sRGB, 높이 0~1) → [r,g,b] */
export const hsl=(r,g,b)=>{const c=new C3().setRGB(r,g,b);const h={};c.getHSL(h);return h};
const tmpC=new C3();export const fromHsl=(h,s,l)=>{const q=(a,b,t)=>{t=(t%1+1)%1;return t<1/6?a+(b-a)*6*t:t<.5?b:t<2/3?a+(b-a)*(2/3-t)*6:a};s=Math.min(1,Math.max(0,s));l=Math.min(1,Math.max(0,l));if(!s)return[l,l,l];const b=l<.5?l*(1+s):l+s-l*s,a=2*l-b;return[q(a,b,h+1/3),q(a,b,h),q(a,b,h-1/3)]};
export const toHsl=(r,g,b)=>{const M=Math.max(r,g,b),m=Math.min(r,g,b),l=(M+m)/2,d=M-m;if(d<1e-5)return[0,0,l];const s=d/(1-Math.abs(2*l-1)+1e-6);let h=M===r?((g-b)/d)%6:M===g?(b-r)/d+2:(r-g)/d+4;return[(h/6+1)%1,s,l]};
const GEO=new Map();
/* 같은 자리의 면을 모아 부드러운 방향(sn)을 구함: 외곽선용. soft 면 명암에도 씀(각진 느낌 없앰) */
export function smooth(g,soft){const p=g.attributes.position;let n=g.attributes.normal;if(!n){g.computeVertexNormals();n=g.attributes.normal;g.deleteAttribute('normal')}const N=p.count,M=new Map(),k=new Array(N),sz=g.boundingBox||(g.computeBoundingBox(),g.boundingBox),q=1200/Math.max(sz.max.x-sz.min.x,sz.max.y-sz.min.y,sz.max.z-sz.min.z),sn=new Float32Array(N*3);for(let i=0;i<N;i++){const e=k[i]=Math.round(p.getX(i)*q)+','+Math.round(p.getY(i)*q)+','+Math.round(p.getZ(i)*q);let L=M.get(e);if(!L)M.set(e,L=[]);L.push(i)}
 const o=soft?new Float32Array(N*3):null;for(const L of M.values()){let x=0,y=0,z=0;for(const i of L){x+=n.getX(i);y+=n.getY(i);z+=n.getZ(i)}let l=Math.hypot(x,y,z)||1;for(const i of L){sn[i*3]=x/l;sn[i*3+1]=y/l;sn[i*3+2]=z/l;if(o){let a=0,b=0,c=0;const nx=n.getX(i),ny=n.getY(i),nz=n.getZ(i);for(const j of L){const d=nx*n.getX(j)+ny*n.getY(j)+nz*n.getZ(j);if(d>.2){a+=n.getX(j);b+=n.getY(j);c+=n.getZ(j)}}const m=Math.hypot(a,b,c)||1;o[i*3]=a/m;o[i*3+1]=b/m;o[i*3+2]=c/m}}}
 g.setAttribute('sn',new T.BufferAttribute(sn,3));if(o)g.setAttribute('normal',new T.BufferAttribute(o,3))}
export function geo(name,recolor,rk){const key=name+'|'+(rk||'');if(GEO.has(key))return GEO.get(key);if(VEG[name]&&!pack.h[name].V0){const q=VEG[name]();pack.h[name]={V0:q,b:q.b}}const h=pack.h[name];if(!h)throw new Error('no model '+name);
 let g;const base=recolor?geo(name):null;
 if(base){g=new T.BufferGeometry();for(const k in base.attributes)if(k!=='color')g.setAttribute(k,base.attributes[k]);g.setIndex(base.index);g.boundingBox=base.boundingBox;g.boundingSphere=base.boundingSphere}
 else if(h.V0){g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(h.V0.P,3));g.setAttribute('normal',new T.BufferAttribute(h.V0.N,3));g.computeBoundingBox();g.computeBoundingSphere()}
 else{g=new T.BufferGeometry();const p=arr(Uint16Array,h.p),n=p.length,P=new Float32Array(n),b=h.b;for(let i=0;i<n;i++)P[i]=b[i%3]+p[i]/65535*b[3+i%3];g.setAttribute('position',new T.BufferAttribute(P,3));if(h.n)g.setAttribute('normal',new T.BufferAttribute(arr(Int8Array,h.n),3,true));
  g.setIndex(new T.BufferAttribute(arr(h.i32?Uint32Array:Uint16Array,h.i),1));if(h.j){g.setAttribute('skinIndex',new T.BufferAttribute(arr(Uint8Array,h.j),4));g.setAttribute('skinWeight',new T.BufferAttribute(arr(Uint8Array,h.w),4,true))}if(/Tree|Willow|Bush|Plant|Lily/.test(name))g.computeVertexNormals();if(h.j||/^(w_|croc)/.test(name))smooth(g,/^(wolf|bull|bat|spider|dragon|croc|dem|bdm|orc)$/.test(name));g.computeBoundingBox();g.computeBoundingSphere()}
 const c=h.V0?h.V0.C:arr(Uint8Array,h.c),C=new Uint16Array(c.length);for(let i=0;i<c.length;i+=3){let r=c[i]/255,gg=c[i+1]/255,b=c[i+2]/255;if(recolor){const y=(g.attributes.position.array[i+1]-h.b[1])/h.b[4];const q=recolor(r,gg,b,y);r=q[0];gg=q[1];b=q[2]}C[i]=S2L[Math.max(0,Math.min(255,r*255|0))]*65535;C[i+1]=S2L[Math.max(0,Math.min(255,gg*255|0))]*65535;C[i+2]=S2L[Math.max(0,Math.min(255,b*255|0))]*65535}
 g.setAttribute('color',new T.BufferAttribute(C,3,true));GEO.set(key,g);return g}
/* 재질: 부드러운 명암 + 가장자리 빛 */
const RIM={value:new C3(.35,.42,.55)};export const rim=RIM;
export function rimFn(k){return sh=>{sh.uniforms.uRim=RIM;sh.uniforms.uSnow=k&&k.snow||{value:0};sh.uniforms.uWind=k&&k.wind||{value:0};sh.uniforms.uWA=wAmp;sh.uniforms.uWP=wPos;sh.uniforms.uGF=gFar;
 sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uRim;uniform float uSnow;').replace('#include <opaque_fragment>',`${k&&k.snow?'{vec3 wn=inverseTransformDirection(normal,viewMatrix);float sn=smoothstep(.35,.7,wn.y)*uSnow;outgoingLight=mix(outgoingLight,(reflectedLight.directDiffuse+reflectedLight.indirectDiffuse)/max(diffuseColor.rgb,vec3(.04))*vec3(.86,.92,1.),sn);}':''}${k&&k.rim?'{float rf=1.-abs(dot(normalize(vViewPosition),normal));outgoingLight+=uRim*pow(rf,2.5)*'+(k.rim).toFixed(2)+';}':''}\n#include <opaque_fragment>`);
 if(k&&k.wind){sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nuniform float uWind,uWA,uGF;uniform vec3 uWP;').replace('#include <begin_vertex>',`#include <begin_vertex>
 #ifdef USE_INSTANCING
 {vec3 ip=(modelMatrix*instanceMatrix*vec4(0.,0.,0.,1.)).xyz;float ww=max(0.,position.y)*${(k.amp||.03).toFixed(3)};float s1=sin(uWind*1.7+ip.x*.7+ip.z*.4)*.62+sin(uWind*3.1+ip.x*1.3-ip.z*.8)*.28+sin(uWind*5.3+ip.z*2.1)*.14;transformed.x+=s1*ww*uWA;transformed.z+=(cos(uWind*1.3+ip.x*.3)*.6+sin(uWind*4.1+ip.z)*.2)*ww*uWA;${k.amp>.05?'vec2 pd=ip.xz-uWP.xz;float pl=length(pd);float pk=smoothstep(1.5,.2,pl)*min(1.,uWA);transformed.xz+=normalize(pd+vec2(.001))*pk*max(0.,position.y)*.75;transformed.y*=1.-pk*.45;transformed*=1.-smoothstep(uGF*.6,uGF,length(ip.xz-cameraPosition.xz));':''}}
 #endif`)}}}
export const mats={};export const wAmp={value:1},wPos={value:new V3(0,0,0)},gFar={value:1e5};export const wind={value:0},snow={value:0};
export function mat(k){if(mats[k])return mats[k];let m;
 if(k==='stat'){m=new T.MeshLambertMaterial({vertexColors:true,flatShading:true});m.onBeforeCompile=rimFn({snow})}
 else if(k==='tree'){m=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide});const f=rimFn({snow,wind,amp:.022});m.onBeforeCompile=sh=>{f(sh);sh.fragmentShader=sh.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')}}
 else if(k==='grass'){m=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide});const f=rimFn({wind,amp:.09});m.onBeforeCompile=sh=>{f(sh);sh.fragmentShader=sh.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')}}
 m.customProgramCacheKey=()=>k;return mats[k]=m}
export function chMat(o={}){const m=new T.MeshLambertMaterial({vertexColors:true,flatShading:!!o.flat});if(o.tint)m.color.set(o.tint);if(o.em){m.emissive.set(o.em);m.emissiveIntensity=o.ei||.5}if(o.op<1){m.transparent=true;m.opacity=o.op}m.onBeforeCompile=rimFn({rim:o.rim||.9});m.customProgramCacheKey=()=>'ch'+(o.rim||.9)+(o.flat?1:0);return m}
/* 동작 */
const san=n=>T.PropertyBinding.sanitizeNodeName(n).replace(/\./g,'_');const CLIPS=new Map();
export function clips(name){if(CLIPS.has(name))return CLIPS.get(name);const h=pack.h[name],src=h.A?h:h.hum?pack.h.knight:null,o={};if(src)for(const k in src.A){const a=src.A[k],R=arr(Int16Array,a.r),P=arr(Float32Array,a.p),t=new Float32Array(a.f);for(let i=0;i<a.f;i++)t[i]=i/(a.f-1)*a.d;const tr=[];
  a.rb.forEach((b,i)=>{const v=new Float32Array(a.f*4);let mv=0;for(let f=0;f<a.f;f++){for(let e=0;e<4;e++){v[f*4+e]=R[(f*a.rb.length+i)*4+e]/32767;if(f&&Math.abs(v[f*4+e]-v[e])>2e-4)mv=1}}const nm=san(src.B[b][0])+'.quaternion';tr.push(mv?new T.QuaternionKeyframeTrack(nm,t,v):new T.QuaternionKeyframeTrack(nm,[0],v.slice(0,4)))});
  a.pb.forEach((b,i)=>{const v=new Float32Array(a.f*3);for(let f=0;f<a.f;f++)for(let e=0;e<3;e++)v[f*3+e]=P[(f*a.pb.length+i)*3+e];tr.push(new T.VectorKeyframeTrack(san(src.B[b][0])+'.position',t,v))});
  o[k]=new T.AnimationClip(k,a.d,tr)}CLIPS.set(name,o);return o}
/* 뼈대 캐릭터 한 명 */
const HT=new Map();
export function rig(name,geom,material){const h=pack.h[name],g=new T.Group(),bones=h.B.map(b=>{const o=new T.Bone();o.name=san(b[0]);o.position.set(b[2],b[3],b[4]);o.quaternion.set(b[5],b[6],b[7],b[8]);o.scale.set(b[9],b[10],b[11]);return o});h.B.forEach((b,i)=>{b[1]>=0?bones[b[1]].add(bones[i]):g.add(bones[i])});
 const V=arr(Float32Array,h.V),inv=h.J.map((_,i)=>new T.Matrix4().fromArray(V,i*16)),mesh=new T.SkinnedMesh(geom||geo(name),material);mesh.frustumCulled=false;mesh.castShadow=true;g.add(mesh);const sk=new T.Skeleton(h.J.map(j=>bones[j]),inv);g.updateMatrixWorld(true);mesh.bind(sk,new T.Matrix4());
 const mx=new T.AnimationMixer(g),cl=clips(name),ac={};for(const k in cl){ac[k]=mx.clipAction(cl[k])}
 let ht=HT.get(name);if(!ht){if(ac.idle){ac.idle.play();mx.update(0.01)}g.updateMatrixWorld(true);sk.update();const bb=new T.Box3(),v=new V3(),n=mesh.geometry.attributes.position.count;for(let i=0;i<n;i+=3){mesh.getVertexPosition(i,v);bb.expandByPoint(v)}ht={h:bb.max.y-bb.min.y,y:bb.min.y,w:Math.max(bb.max.x-bb.min.x,bb.max.z-bb.min.z)};HT.set(name,ht);if(ac.idle)ac.idle.stop()}
 return{g,mesh,bones:Object.fromEntries(bones.map(b=>[b.name,b])),sk,mx,ac,ht,cur:null}}

/* 멀리 있을 때 쓰는 간단한 모양: 가까운 점끼리 합쳐서 면 수를 줄임 */
export function lowGeo(g){if(g.userData.lo!==undefined)return g.userData.lo;const n=(g.index||g.attributes.position).count;let r=null;if(n>=900){if(!g.boundingBox)g.computeBoundingBox();for(const c of[9,7,5.5,4.5]){const o=lowG1(g,c);if(!o)break;r=o;if(o.index.count<n*.42)break}if(r&&r.index.count>n*.8)r=null}return g.userData.lo=r}
function lowG1(g,CN){const p=g.attributes.position,ix=g.index,n=ix?ix.count:p.count,b=g.boundingBox,h=Math.max(b.max.y-b.min.y,(b.max.x-b.min.x)*.8),cy=h/CN,cx=h/(CN*1.22),M=new Map(),id=new Uint32Array(p.count),A={},ks=Object.keys(g.attributes);for(const k of ks)A[k]=[];const S=[];let N=0;
 for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),f=(y-b.min.y)/h<.32?2.2:1,k=Math.round(x/cx*f)+','+Math.round((y-b.min.y)/cy)+','+Math.round(z/cx*f);let q=M.get(k);if(q===undefined){q=N++;M.set(k,q);S.push(0)}id[i]=q;S[q]++;for(const a of ks){const at=g.attributes[a];for(let c=0;c<at.itemSize;c++)A[a][q*at.itemSize+c]=(A[a][q*at.itemSize+c]||0)+at.getComponent(i,c)}}
 const I=[],seen=new Set();for(let i=0;i<n;i+=3){const a=id[ix?ix.getX(i):i],c=id[ix?ix.getX(i+1):i+1],d=id[ix?ix.getX(i+2):i+2];if(a===c||c===d||a===d)continue;const k=[a,c,d].sort((x,y)=>x-y).join();if(seen.has(k))continue;seen.add(k);I.push(a,c,d)}
 if(!I.length)return null;const o=new T.BufferGeometry();for(const a of ks){const s=g.attributes[a].itemSize;for(let q=0;q<N;q++)for(let c=0;c<s;c++)A[a][q*s+c]/=S[q];o.setAttribute(a,new T.Float32BufferAttribute(A[a],s))}o.setIndex(I);if(o.attributes.normal)o.normalizeNormals();o.boundingBox=b;o.boundingSphere=g.boundingSphere;return o}
