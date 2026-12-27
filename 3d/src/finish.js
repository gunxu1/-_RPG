/* 마감: 외곽선 · 바닥 그늘 · 별 모양 */
import * as T from 'three';
const M=new Map();export const oline={k:{value:1}};
/* 뒤집은 껍데기로 그리는 외곽선. w = 월드 두께 */
export function outMat(c,w=.03,o={}){const key=c+w+(o.a||'')+(o.u||0);if(!o.u&&M.has(key))return M.get(key);const m=new T.MeshBasicMaterial({color:c,side:T.BackSide,fog:true});m.onBeforeCompile=s=>{s.uniforms.uO=oline.k;s.vertexShader=(o.a?'attribute vec3 '+o.a+';\n':'')+'uniform float uO;\n'+s.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
 {vec3 on=${o.a||'normal'};
 #ifdef USE_SKINNING
 mat4 om=bindMatrixInverse*(skinWeight.x*boneMatX+skinWeight.y*boneMatY+skinWeight.z*boneMatZ+skinWeight.w*boneMatW)*bindMatrix;on=(om*vec4(on,0.)).xyz;
 #endif
 vec3 n2=normalize(normalMatrix*on);float od=clamp(-mvPosition.z*.034,.35,1.7);mvPosition.xyz+=n2*${w.toFixed(4)}*uO*od;gl_Position=projectionMatrix*mvPosition;}`)};m.customProgramCacheKey=()=>'ol'+w+(o.a||'');if(!o.u)M.set(key,m);return m}
export const star=(n=5,r=.45)=>{const s=new T.Shape();for(let i=0;i<n*2;i++){const a=i/n*Math.PI+Math.PI/2,q=i%2?r:1;s[i?'lineTo':'moveTo'](Math.cos(a)*q,Math.sin(a)*q)}return new T.ShapeGeometry(s)};
/* 부드러운 바닥 그늘 */
let bt=null;export const blobT=()=>{if(bt)return bt;const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),g=x.createRadialGradient(32,32,2,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.45,'rgba(255,255,255,.62)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return bt=new T.CanvasTexture(c)};
let bm=null,bg=null;export function blob(r,z){bm=bm||new T.MeshBasicMaterial({color:'#0c1426',alphaMap:null,map:blobT(),transparent:true,opacity:.42,depthWrite:false,fog:false});if(!bg){bg=new T.PlaneGeometry(2,2);bg.rotateX(-Math.PI/2)}const m=new T.Mesh(bg,bm);m.scale.set(r,1,z||r);m.position.y=.05;m.renderOrder=1;return m}
