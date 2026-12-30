B='/tmp/claude-0/s/130292540809/scratchpad/b3/src/';O='/tmp/claude-0/s/130292540809/scratchpad/sim/bak219/src/'
def E(p,L):
    s=open(O+p,encoding='utf-8').read()
    for a,b in L: assert s.count(a)==1,(p,s.count(a),a[:100]);s=s.replace(a,b)
    open(B+p,'w',encoding='utf-8').write(s)
S=open(O+'skills.js',encoding='utf-8').read()
i=S.index(" else{/* 레전드종결: 무지개 검기");j=S.index(" if(hv){const ix=i.x+ax*(1.7",i);OLD=S[i:j]
i=S.index("else{const c=Math.floor(R(7));flash(x,y,z,2.4*f1,RB[c],.2)");j=S.index("}};",i);OLDH=S[i:j]
NEW=""" else{/* 레전드종결: 거대한 무기의 환영이 함께 휘둘러지고, 벤 자리의 공간이 검게 갈라짐. 세 번째(망치는 매번)는 하늘에서 내려찍기 + 여섯 날개 */const fin=hv||i.n===2,h=i.n*2+(tm|0)%7,V9='#1c0740',GD='#ffcf3a';
  swing(i,R0*1.36,V9,GD,T0*1.55,{da:.1,dy:-.06});swing(i,R0*1.14,GD,'#fffbe6',T0*1.2);if(!lite)swing(i,R0*1.5,RB[h%7],RB[(h+3)%7],T0*1.7,{da:-.12,dy:.14,k:.75});
  fly(V9,GD,R0*.95,8.5);fly(GD,'#ffffff',R0*.6,7,{d:.07,rx:(i.n%2?-1:1)*.4});
  rift(X1+ax*.5,fp?1.5:1.6,Z1+az*.5,(fin?5.4:4)*(fp?.62:1),(fin?1.25:.95)*(fp?.62:1),fin?.12:i.n?.95:-.95,fin?.62:.46);
  crack(X1,Z1,fin?3:1.7,GD,'#ffffff',fin?1.1:.8);ring(X1,.12,Z1,fin?4.2:2.8,GD,.42);lit(X1,2.2,Z1,'#ffe0a0',34,.22);petal(X1,.9,Z1,fin?9:5,GD,{v:6,up:6,s:.11});
  if(fin){beam(X1,Z1,fp?.5:.75,15,GD,'#ffffff',.42,{k:1.1});ring(X1,.14,Z1,6,RB[h%7],.55,{d:.05});if(!lite)wall(X1,Z1,3.6,1.5*f1,V9,GD,.45,{k:1});deb(X1,.2,Z1,7,rock(0),pm('#2a1550'),{v:6,up:8,s:.2,r:.6,T:.7});if(!fp)wing6(i.x-ax*.35,i.z-az*.35);cam3.kick=Math.max(cam3.kick,.62)}}
"""
NEWH="""else{rift(x,y+.1,z,2.1*f1,.42*f1,R(-1.2,1.2),.3);if(!lite)rift(x,y+.1,z,1.7*f1,.34*f1,R(.6,2.2),.26,{d:.04});flash(x,y,z,1.5*f1,'#ffd76a',.15);petal(x,y,z,3,'#ffcf3a',{v:6})"""
E('skills.js',[(OLD,NEW),(OLDH,NEWH),
("/* 꼬리빛 */\ntail:","""/* 갈라진 공간: 속은 검은 별하늘, 가장자리는 금빛 */
rif:['',`float y=v.y,sy=max(0.,sin(y*3.1416)),o=smoothstep(0.,.13,q)*(1.-smoothstep(.5,1.,q));float j=nz(vec3(y*8.,sd,0.))*.6+nz(vec3(y*24.,sd,3.))*.4;float w=(.08+.5*j)*pow(sy,.9)*o;float d=abs(v.x-.5+(nz(vec3(y*6.,sd,9.))-.5)*.2)*2.;float a=smoothstep(w+.015,w-.03,d);float rm=smoothstep(w*.55,w,d)*a;float e=exp(-max(0.,d-w)*15.)*o*pow(sy,.6);vec2 sp=vec2(v.x*9.,y*26.);float st=step(.93,hs(vec3(floor(sp),sd)))*smoothstep(.5,.1,length(fract(sp)-.5));vec3 in_=c3*(.6+1.1*nz(vec3(v.x*5.,y*6.-t*.8,sd)))+st*1.6;vec3 co=mix(in_,c2*1.7,rm);co=mix(c*1.7,co,a);gl_FragColor=vec4(co,clamp(max(a,e*1.15),0.,1.)*k*nf);`,{n:1}],
/* 무기의 환영 */
gho:['',`vec3 N=cross(dFdx(w),dFdy(w));N/=max(1e-6,length(N));float f=clamp(1.-abs(dot(N,V)),0.,1.);float g=clamp(.5+.5*N.y,0.,1.);float hh=smoothstep(.15,1.,p.y/am);vec3 b=mix(c3,c,.35+.65*g);b=mix(b,c2*1.2,clamp(pow(f,2.)*.8+hh*.45*g,0.,1.));gl_FragColor=vec4(b,k);`,{n:1}],
/* 꼬리빛 */
tail:"""),
("X.atk=i=>{if(!i.go){","""/* 갈라진 공간 한 줄 (늘 화면을 봄). rl=기운 각도 */
const rift=(x,y,z,len,wd,rl,T0,o={})=>{const m=M(gPv(),mat('rif','#ffc52e','#fff6d0','#2a0c66'),[wd,len/2,1],x,y,z);m.quaternion.copy(cam.quaternion);m.rotateZ(rl);m.renderOrder=6;m.material.depthTest=false;add(T0,[m],q=>{m.material.uniforms.q.value=q;m.scale.y=len/2*(.45+.55*eo(q*5))},o)};
/* 여섯 날개: 직접 그린 그림 한 장이 등 뒤에서 펼쳐짐 */
const wgT=()=>tex('wg9',(g,n)=>{g.translate(n/2,n*.56);const f=(a,l,w,c)=>{g.save();g.rotate(a);const q=g.createLinearGradient(0,0,0,-l);q.addColorStop(0,c[0]);q.addColorStop(.55,c[1]);q.addColorStop(1,c[2]);g.fillStyle=q;g.strokeStyle='#4a2408';g.lineWidth=n*.006;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-w,-l*.6,0,-l);g.quadraticCurveTo(w*1.1,-l*.5,0,0);g.fill();g.stroke();g.restore()};for(const s of[-1,1])for(const[a0,a1,L,m]of[[2.55,1.95,.36,7],[1.75,1.15,.46,8],[1.0,.22,.52,10]])for(let i=0;i<m;i++){const u=i/(m-1);f(s*(a0+(a1-a0)*u),n*L*(.62+.38*u),n*.045,['#b8720e','#ffcf3a','#fffbe8'])}},512);
const wing6=(x,z)=>{const m=spr(wgT(),'#ffffff',1.12,0);m.position.set(x,1.9,z);m.renderOrder=4;add(.5,[m],q=>{const k=bk(q*4.2),f=1-ss(.55,1,q);m.scale.set(6.4*(.15+.85*k),6.4*(.55+.45*k),1);m.position.y=1.9+q*.35;m.material.opacity=f})};
/* 거대한 무기 환영: 지금 든 무기 모양 그대로 크게. 휘두르는 방향은 몸동작과 같음 */
let gwf=null;export const setGW=f=>{gwf=f};
const giant=i=>{const g0=gwf&&gwf();if(!g0)return;const bb=g0.boundingBox||(g0.computeBoundingBox(),g0.boundingBox),fin=i.k==='망치'||i.n===2,k=(fp?3.2:fin?5.6:5)/Math.max(.1,bb.max.y),mt=mat('gho','#ffc21f','#fffbe0','#e0720a',{am:bb.max.y}),m=M(g0,mt,k),ol=M(g0,outMat('#1c0740',.07,g0.attributes.sn?{a:'sn'}:{}),1),p=new T.Group(),r=new T.Group();m.add(ol);m.position.y=-bb.max.y*k*.02;r.add(m);p.add(r);p.position.set(i.x+Math.cos(i.a)*(fp?2.2:.2),fp?1:1.15,i.z+Math.sin(i.a)*(fp?2.2:.2));p.rotation.y=-i.a;const dl=Math.max(.02,i.dl||.05),s=i.n===1?-1:1,T0=dl+.36;m.rotation.y=fin?0:Math.PI/2;
 let gt=0;add(T0+.2,[p],(q,t0,dt)=>{gt+=J.stopped()?0:dt;const t=Math.min(gt,T0),u=cl((t-dl*.55)/(dl*.45+.13)),e=u*u*(3-2*u);if(fin){r.rotation.z=2.0-e*3.45}else{r.rotation.set(0,s*(1.75-e*3.3),-Math.PI/2+s*(.35-e*.5),'YZX')}const f=1-ss(dl+.17,T0,t);mt.uniforms.k.value=.92*f*ss(0,.03,t);ol.visible=f>.6;m.scale.setScalar(k*(.55+.45*ss(0,dl*.8,t)))})};
X.atk=i=>{if(!i.go){if(i.g>=9&&!fp)giant(i);"""),
("import {pm,mk,sph,ico,cone,cyl,tor,rock,box} from './proc.js';","import {pm,mk,sph,ico,cone,cyl,tor,rock,box} from './proc.js';import {outMat} from './finish.js';"),
])
E('main.js',[
("export function swing(k,n,D){AT={k:SWG[k]?k:'검',n:n%3,T:D,t:0}}","export function swing(k,n,D,g){AT={k:SWG[k]?k:'검',n:n%3,T:D,t:0,g9:g>=9};SK.setGW(gwG)}\nconst gwG=()=>{let w=null;if(fp)w=vm&&vm.wm;else for(const o of act.h.values())if(o.me&&o.wm)w=o.wm;return w&&w.geometry};"),
("s=SWG[A1.k][A1.n],w=ph(A1)[0]","s=A1.g9&&A1.n===2?SWG.망치[0]:SWG[A1.k][A1.n],w=ph(A1)[0]"),
("const h=phase(),k=AT.k,n=AT.n,run=o.mv>0,c=","const h=phase(),k=AT.k,n=AT.n,g9=AT.g9,run=o.mv>0,c=g9&&n===2?'ch2':"),
("const full=k==='검'&&n===2||k==='도끼'&&n===1,","const full=g9?k!=='망치'&&n===1:k==='검'&&n===2||k==='도끼'&&n===1,"),
("ln=(k==='망치'?.3:full?.26:.22)*m,","ln=(k==='망치'?.3:full?.26:.22)*m*(g9?2.1:1),"),
("up=k==='망치'?1.15:k==='도끼'?.5:full?.4:0;","up=(k==='망치'?1.15:k==='도끼'?.5:full?.4:0)+(g9?k==='망치'?.5:n===2?1.5:full?.35:0:0);"),
("o.wS=1+.38*Math.min(h.w,1-h.r)}","o.wS=1+(g9?.6:.38)*Math.min(h.w,1-h.r)}"),
("const trC=(S,p)=>new T.Color(p.w&&p.w.g>=2?","const trC=(S,p)=>new T.Color(p.w&&p.w.g>=9?'#ffd34d':p.w&&p.w.g>=2?"),
("if(p.me){o.root.visible=!fp;","if(p.me){o.me=1;o.root.visible=!fp;"),
])
