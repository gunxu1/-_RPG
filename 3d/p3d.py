import json,base64,re
s=open('new194.html',encoding='utf-8').read()
def r(o,n,c=1):
    global s
    k=s.count(o)
    assert k==c,(k,o[:90])
    s=s.replace(o,n)
B='../b3/'
# ---- 버전 (테스트 전용) ----
r('JGV=194','JGV=200');r('var MY=194','var MY=200')
# ---- 캔버스 ----
r('<canvas id="c"></canvas>','<canvas id="c3"></canvas><canvas id="c"></canvas>')
r('canvas{display:block;width:100%;height:100%}','canvas{display:block;width:100%;height:100%}#c3{position:fixed;left:0;top:0;display:none;pointer-events:none}#c{position:relative}')
# ---- 맵 크기 ----
r('SAFE=900,ZW=2890,FH=1700,LH=1200,','SAFE=1500,ZW=4600,FH=2700,LH=1900,LBX=675,LBY=820,')
r('DX=30000,','DX=60000,');r('TRW=850;','TRW=1300;')
r('DUMS.push(mkDum(-TRW+140+(i%5)*145,i<5?340:680,0))','DUMS.push(mkDum(-TRW/2-340+(i%5)*170,LH*.5+(i<5?-150:150),0))')
r('P.x=SAFE*.45;P.y=500','P.x=LBX;P.y=LBY+170',5)
r('zEY=z=>z==0?620:850;','zEY=z=>z==0?1000:FH/2;')
r('DGX=SAFE*.44,DGY=210,TPS=[[SAFE*.73,780]]','DGX=675,DGY=300,TPS=[[1120,1210]]')
r('HBX=SAFE*.56,HBY=LH-170,','HBX=675,HBY=1500,')
r('PTH={x:180,y:862}','PTH={x:250,y:1290}');r('PTB={x:150,y:92}','PTB={x:700,y:92}'.replace('700','-420').replace('92}','330}'))
m=re.search(r'CNX=845,CNY=1102',s);assert m;s=s.replace('CNX=845,CNY=1102','CNX=1080,CNY=1520')
# 지형: 넓어진 만큼 길·광장·장애물도
i=s.index('function TER(z){');j=s.index('function obsAt(',i);t=s[i:j]
def q(o,n,c=1):
    global t
    assert t.count(o)==c,(t.count(o),o);t=t.replace(o,n)
q('850+(R()-.5)*360','HM+(R()-.5)*600');q('850+sg*(260+R()*140)','HM+sg*(430+R()*230)');q('850+(R()-.5)*260','HM+(R()-.5)*430')
q('850-sg*(400+R()*80)','HM-sg*(660+R()*130)');q('850-sg*(380+R()*90)','HM-sg*(630+R()*150)');q('P2.y+sg*(300+R()*80)','P2.y+sg*(420+R()*130)');q('850+sg*(430+R()*120)','HM+sg*(700+R()*190)')
q('r:290+R()*40','r:400+R()*60');q('r:270+R()*40','r:380+R()*60');q('r:330+R()*30','r:450+R()*40');q('r:180+R()*40','r:260+R()*60');q('r:170+R()*30','r:250+R()*50')
q('x:lo+W*.4,y:150,rx:430,ry:140','x:lo+W*.4,y:230,rx:620,ry:190');q('850-sg*720,rx:300,ry:120','HM-sg*1130,rx:460,ry:170');q('850-sg*720,rx:260,ry:110','HM-sg*1130,rx:420,ry:160');q('850+sg*720,rx:360,ry:110','HM+sg*1130,rx:520,ry:160')
q('a<900&&T.obs.length<52','a<2400&&T.obs.length<112');q('a<1400&&T.dec.length<300','a<2600&&T.dec.length<620');q('sg=z%2?1:-1,','sg=z%2?1:-1,HM=FH/2,')
assert '850' not in t,re.findall('.{20}850.{20}',t)
s=s[:i]+t+s[j:]
r("i<(d.n==='거대 멧돼지'?12:32)","i<(d.n==='거대 멧돼지'?26:68)")
# 로비 건물에 부딪히기
r('if(P.x>=SAFE)obsPush(P,','if(D3S>0&&P.x<SAFE)d3Col(P);if(P.x>=SAFE)obsPush(P,')
# ---- 그리기 ----
r('function draw(){let w=VW*ZOOM,h=VH*ZOOM;','function draw(){let w=VW*ZOOM,h=VH*ZOOM;if(D3S>0)d3Draw();else{')
r('gdArrow();cx.setTransform(DQ,0,0,DQ,0,0);w=VW;h=VH;','gdArrow()}cx.setTransform(DQ,0,0,DQ,0,0);w=VW;h=VH;')
r("skDraw(){const T=Date.now()/1000;cx.save();\nif(P.shd>0){","skDraw(){const T=Date.now()/1000;cx.save();if(D3S>0&&D3PH&&P.shd>0)d3At(P.x,P.y,.7);\nif(P.shd>0&&!(D3S>0&&!D3PH)){")
r("if(f.g)continue;const [X,Y]=sfxPos(f);\nif(f.k=='spk')","if(f.g||D3S>0&&!d3Sk(f))continue;const [X,Y]=sfxPos(f);\nif(f.k=='spk')")
r("for(const p of PJ){const X=p.x-cam.x,Y=p.y-cam.y,a=","for(const p of PJ){if(D3S>0){if(!D3PH)break;d3At(p.x,p.y,.9)}const X=p.x-cam.x,Y=p.y-cam.y,a=")
r("if(h.k=='mark'){h.x=P.x;h.y=P.y}const X=h.x-cam.x","if(h.k=='mark'){h.x=P.x;h.y=P.y}if(D3S>0&&top)d3At(h.x,h.y,0);const X=h.x-cam.x")
r("a=Math.min(1,f.t/.25)*(f.al||1);\n if(f.k=='tm')","a=Math.min(1,f.t/.25)*(f.al||1);if(D3S>0)d3Sq(X,Y,f.k=='circle'?1.8:f.k=='decal'?1.65:f.k=='tm'?1.5:1);\n if(f.k=='tm')")
r("const b=Math.sin(T*3+g.v)*3;cx.save();","const b=Math.sin(T*3+g.v)*3;cx.save();if(D3S>0)d3At(g.x,g.y,.3);")
r(' if(V(PTH.x,PTH.y-80,130)){',' if(D3S<1&&V(PTH.x,PTH.y-80,130)){');r(' if(V(PTB.x,PTB.y-110,230)){',' if(D3S<1&&V(PTB.x,PTB.y-110,230)){')
r('const on=ptWR()<=0;cx.save();cx.translate(p.x-cam.x,p.y-cam.y)','const on=ptWR()<=0;cx.save();if(D3S>0)d3At(p.x,p.y,.1);cx.translate(p.x-cam.x,p.y-cam.y)')
r("cx.save();cx.fillStyle='rgba(0,0,0,.22)';cx.beginPath();cx.ellipse(X,Y+46,26,7,0,0,7);cx.fill();\n cx.fillStyle='#7a5230';cx.fillRect(X-4,Y-6,8,52)","if(!D3DM){cx.save();cx.fillStyle='rgba(0,0,0,.22)';cx.beginPath();cx.ellipse(X,Y+46,26,7,0,0,7);cx.fill();\n cx.fillStyle='#7a5230';cx.fillRect(X-4,Y-6,8,52)")
r("cx.stroke();cx.restore();\n const L=dumTxt(m)","cx.stroke();cx.restore()}\n const L=dumTxt(m)")
# 펫
r("function pbDraw(id){ptPowD();","function pbDraw(id){if(D3S<1)ptPowD();")
r("const S=PB,X=S.x-cam.x,Y=S.y-cam.y;if(X<-90","const S=PB,X=S.x-cam.x,Y=S.y-cam.y;if(D3S>0){const A=S.at&&S.at.k===id?ptPose(S.at):null;D3P.push({id:'pme',k:id,sh:ptShn(id)?1:0,x:S.x+(A?A.x:0),y:S.y+(A?A.y:0),lift:A?A.h:0,A:A?{r:A.r,f:A.f,sx:A.sx,sy:A.sy,spin:A.spin||0,dx:S.at.x,dy:S.at.y}:null,st:S.st,tt:A?S.at.t:S.st==='idle'||S.st==='sleep'?S.T:S.t,w:S.w,mv:!A&&S.st==='walk',f:S.f,home:1,nm:PTD[id][0]});return}if(X<-90")
r("PTON++;if(k==='g')return petPeer(S,q,x,y,id);","PTON++;if(k==='g')return petPeer(S,q,x,y,id);if(D3S>0){D3P.push({id:'p'+id,k,sh:q.ps===1?1:0,x:S.x,y:S.y,mv:S.mv,st:S.mv?'walk':'idle',tt:S.T,w:S.w,f:S.f,home:1,nm:PTD[k][0]});return}")
r("const X=S.x-cam.x,Y=S.y-cam.y;if(X<-60||X>VW*ZOOM+60||Y<-10||Y>VH*ZOOM+80||PTON","const X=S.x-cam.x,Y=S.y-cam.y;if(D3S<1&&(X<-60||X>VW*ZOOM+60||Y<-10||Y>VH*ZOOM+80)||PTON")
# 감자욱: 구르기·땅파기·새싹
r("petUpd(dt);const S=PET,X=S.x-cam.x,Y=S.y-cam.y;if(X<-80||X>VW*ZOOM+80||Y<-120||Y>VH*ZOOM+80)return drawPetParts(X,Y);","petUpd(dt);const S=PET,X=S.x-cam.x,Y=S.y-cam.y;if(D3S<1&&(X<-80||X>VW*ZOOM+80||Y<-120||Y>VH*ZOOM+80))return drawPetParts(X,Y);if(D3S<1){")
r("cx.ellipse(X,Y+2,13-Math.min(4,air/10),4.6,0,0,6.3);cx.fill();cx.restore();","cx.ellipse(X,Y+2,13-Math.min(4,air/10),4.6,0,0,6.3);cx.fill();cx.restore()}")
r(" const k=1;cx.save();\n if(S.st==='bury'"," if(D3S>0){const lk=S.st==='dig'?(t<.5?0:Math.min(1,(t-.5)/.35)):S.st==='bury'?1:S.st==='out'?(t<.5?1:Math.max(0,1-(t-.5)/.28)):0,gr=S.st==='dig'?Math.max(t<.5?.62*(1-t*2):0,Math.min(.1,Math.max(0,t-1)*.7)):S.st==='bury'?Math.max(.1,spr):S.st==='out'?(t<.5?spr:.62*Math.min(1,(t-.5)/.28)):S.st==='roll'?.3:.62;S.lk3=lk;D3P.push({id:PWO?'p'+PWO.id:'pme',k:'g',sh:petSh()?1:0,x:S.x,y:S.y,g:{sx,sy,rot,hop,depth,mode,limbs,arm,spr:gr,sw,roll:S.st==='roll'?1:0},st:S.st==='happy'?'happy':'idle',tt:t,f:S.face,home:1,nm:S.st==='bury'||S.st==='dig'?'':PTD.g[0]});return}\n const k=1;cx.save();\n if(S.st==='bury'")
# 1인칭: 펫 자리 · 이동 방향
r("const tx=P.x+(P.fx<0?52:-52),ty=P.y+13,","const [tx,ty,wv]=ptWn(S,P.x,P.y,dt,S.st==='happy'||ptBat(),{me:1}),")
r("const mv=d>(S.st==='walk'?8:44);if(S.st==='happy')","const mv=d>(S.st==='walk'?8:20);if(S.st==='happy')")
r("if(mv){const v=Math.min(420,d*5.4),k=Math.min(1,dt*9);","if(mv){const v=Math.min(wv,d*5.4),k=Math.min(1,dt*9);")
r("S.x+=S.vx*dt;S.y+=S.vy*dt;S.w+=dt*13;if(Math.abs(S.vx)>12)","S.x+=S.vx*dt;S.y+=S.vy*dt;S.w+=dt*Math.min(13,5+Math.hypot(S.vx,S.vy)*.05);if(Math.abs(S.vx)>12)")
r("const dx=x+52*S.s-S.x,dy=y+13-S.y,d=Math.hypot(dx,dy);","const [wx,wy,wv]=k==='g'&&S.g&&S.g.on&&n-S.g.last<250?[S.x,S.y,0]:ptWn(S,x,y,dt,0),dx=wx-S.x,dy=wy-S.y,d=Math.hypot(dx,dy);")
r("S.mv=d>(S.mv?8:44);if(S.mv){const v=Math.min(420,d*5.4)*dt;S.x+=dx/d*v;S.y+=dy/d*v;S.w+=dt*13;","S.mv=d>(S.mv?8:20);if(S.mv){const v=Math.min(wv,d*5.4)*dt;S.x+=dx/d*v;S.y+=dy/d*v;S.w+=dt*Math.min(13,5+wv*.05);")
r("function petPeer(S,q,x,y,id){","function petPeer(S,q,x,y,id){/* 화면 밖에 있던 동안은 S가 따라갔으므로 그 자리에서 이어감 */if(S.g&&S.g.on){if(performance.now()-S.g.last<250){S.x=S.g.x;S.y=S.g.y}else{S.g.x=S.x;S.g.y=S.y}}")
r("const tx=S.ev?PRZ.b.w/2+42:S.x+(S.fx<0?42:-42),ty=S.ev?176:S.y+10,ex=tx-S.px,ey=ty-S.py,d=Math.hypot(ex,ey);S.pm=d>(S.pm?6:34);if(S.pm){const v=Math.min(330,d*5);","const pw=PRW.on===S.on&&PRW.T<=S.T?PRW:PRW={on:S.on};PRW.T=S.T;pw.x=S.px;pw.y=S.py;const [tx,ty,wv]=S.ev?[PRZ.b.w/2+42,176,330]:ptWn(pw,S.x,S.y,dt,0,{r:[50,112],fix:q=>prFix(q,R)});S.px=pw.x;S.py=pw.y;const ex=tx-S.px,ey=ty-S.py,d=Math.hypot(ex,ey);S.pm=d>(S.pm?6:16);if(S.pm){const v=Math.min(330,wv,d*5);")
r("function prOut(){","let PRW={};const prFix=(q,R)=>{if(PR.on==='h'){q.x=Math.max(56,Math.min(R.w-56,q.x));q.y=Math.max(222,Math.min(R.h-34,q.y));for(const [x,y,a,b] of [[320,300,104,58],[486,250,40,32],[122,240,86,48]]){const u=(q.x-x)/a,v=(q.y-y)/b,k=Math.hypot(u,v);if(k<1){const e=k<.01?[0,1]:[u/k,v/k];q.x=x+e[0]*a;q.y=y+e[1]*b}}}else{q.y=Math.max(166,Math.min(R.h-40,q.y));const c=prPath(q.y),w=46+(q.y<230?66:0);q.x=Math.max(c-w,Math.min(c+w,q.x))}return q};function prOut(){")
r("const tx=P.x+sg*46,ty=P.y+13,","const own=Math.hypot(P.x-S.x,P.y-S.y),bur=S.st==='bury'||S.st==='dig',[tx,ty,wv]=bur&&own<(S.noWake?9e9:190)?[S.x,S.y,0]:ptWn(S,P.x,P.y,dt,S.st==='happy'||S.st==='out',{me:!PWO}),")
r("const want=dist>(S.st==='roll'?14:46);","const want=dist>(S.st==='roll'?14:20)||!!(S.wn&&S.wn.w)&&own>40;")
r("if(dist<14){S.st='stand'","if(dist<14&&!want){S.st='stand'")
r("else if(S.idle>2.3){","else if(S.idle>2.3&&(S.wn&&(S.wn.n||0)>=(S.wq||2))){S.wn.n=0;S.wq=2+Math.floor(Math.random()*4);")
r("const sp=Math.min(dist*5,340),a=","const sp=Math.min(dist*5,wv>400?340:wv*1.25),a=")
r("dx+=joy.x;dy+=joy.y;if(P.dead){dx=0;dy=0}","dx+=joy.x;dy+=joy.y;const fv=D3FP();if(fv){if(keys.arrowleft)dx++;if(keys.arrowright)dx--}if(P.dead){dx=0;dy=0}")
r("if(l>.1){P.fx=dx/(Math.min(l,1)||1);P.fy=dy/(Math.min(l,1)||1)}","if(fv)[dx,dy]=d3Mv(dx,dy,dt);else if(l>.1){P.fx=dx/(Math.min(l,1)||1);P.fy=dy/(Math.min(l,1)||1)}")
r("const end=e=>{hold=0;","const end=e=>{if(e.pointerId!==D3V.id||e.pointerType==='mouse')hold=0;")
# 10연뽑 결과창이 안 닫히던 것 + 상자 열리는 시간 1초 늘림
r("gcok=0;$('gc').style.display='none';pulling=0;ren()","gcok=0;$('gc').classList.remove('g10');$('gc').style.display='none';pulling=0;ren()")
r("top==9?1400:1500)}else setTimeout(()=>rev(),1500)","top==9?2400:2500)}else setTimeout(()=>rev(),2500)")
r("for(let i=0;i<12;i++)setTimeout(()=>snd(180+i*50,.08,'square',.06),i*110);","sfxPull(top);")
r("gcok=1;if(top==6)mythSnd();","gcok=1;sfxRev(top,n,cwc);")
r("for(let i=0;i<=top;i++)setTimeout(()=>snd(330+i*110,.25,'triangle',.09),i*110);\nif(top>=5)setTimeout(()=>{for(let i=0;i<8;i++)setTimeout(()=>snd(660+i*120,.3,'sine',.1),i*80)},700);","")
r("setTimeout(tck,1700)","setTimeout(tck,2700)")
# ---- 이펙트·소리 연결 ----
r("function hitFx(m){const g=P.w?P.w.g:0;","function hitFx(m){const g=P.w?P.w.g:0;if(D3S===2){if(g>=6)D3.skill('hit',{x:m.x,y:m.y,g});return}")
# 1인칭: 보고 있는 쪽의 적을 먼저 때림 (범위·피해는 그대로)
r("for(const m of Ms)if(canHit(m)){const d=Math.hypot(m.x-P.x,m.y-P.y);if(d<nd){nd=d;n=m}}\nif(n){const d=Math.hypot(n.x-P.x,n.y-P.y)||1;P.fx=","for(const m of Ms)if(canHit(m)){let d=Math.hypot(m.x-P.x,m.y-P.y);if(D3FP()&&d<s.rg+m.r&&(m.x-P.x)*Math.cos(D3V.yaw)+(m.y-P.y)*Math.sin(D3V.yaw)>d*.6)d=d*.3-80;if(d<nd){nd=d;n=m}}\nif(n){const d=Math.hypot(n.x-P.x,n.y-P.y)||1;P.fx=")
r("function atkFx(g,t){","function atkFx(g,t){d3Swing(g,t);if(D3S===2)return;")
r("P.mp-=k.mp;SKCD[id]=k.cd;","P.mp-=k.mp;SKCD[id]=k.cd;d3Cast(id);")
r("dumRec(m,d,c);hitFx(m);snd(c?420:220,.07,'sawtooth');","dumRec(m,d,c);hitFx(m);d3Hit(m,d,c);")
r("if(d>P.tt.md)P.tt.md=d;snd(c?420:220,.07,'sawtooth');","if(d>P.tt.md)P.tt.md=d;d3Hit(m,d,c);")
a=s.index("function snd(f,d,t,v){if(MUTE");b=s.index('\n',a);s=s[:a]+s[b+1:]
r("try{mxBoot()}catch(e){console.error(e)}requestAnimationFrame(loop)}","try{mxBoot()}catch(e){console.error(e)}try{d3Boot()}catch(e){console.error(e)}requestAnimationFrame(loop)}")
# 펫 방 · 부화 · 뽑기
r("function prDraw(){let w=VW*ZOOM,h=VH*ZOOM;","function prDraw(){if(D3S===2)try{if(d3Room())return}catch(e){console.error(e)}let w=VW*ZOOM,h=VH*ZOOM;")
r("}cx.restore();w=w0;h=h0;\n cx.textAlign='center';cx.textBaseline='middle';{const nm=S.on","}cx.restore();prTxt(w0,h0)}\nfunction prTxt(w,h){const S=PR;cx.textAlign='center';cx.textBaseline='middle';{const nm=S.on")
r("if(!CIN)(PR.on?prDraw():draw())","if(!d3Busy())(PR.on?prDraw():draw())")
r(" if(!H.bg||H.bw!==W0||H.bh!==Q0){"," if(!(D3S===2&&d3Hat(H,cv,W0,Q0,t,C))){if(!H.bg||H.bw!==W0||H.bh!==Q0){")
k=s.index("function ptHat()");e=s.index(" /* 소리: 시간표 */",k);s=s[:e]+" }"+s[e:]
i=s.index("  if(t>5){const wide=W>640");e=s.index("\n",i);T9=s[i:e];s=s[:i]+"  cn9T(c,t,W,H);"+s[e:]
k=s.index("function cn9(c,t,W,H,it,S)");s=s[:k]+"function cn9T(c,t,W,H){const X=W/2,Y=H/2;"+T9.strip()+"}\n"+s[k:]
r("cx=c;M.f(c,t,k.width/u,k.height/u,it,S)}","cx=c;d3Cin(g,c,k,t,k.width/u,k.height/u,it,S)||M.f(c,t,k.width/u,k.height/u,it,S)}")
r("const S={lo:LFX,eq,cls:P.cls},J=[()=>cnSp(it.t,it.g),","const S={lo:LFX,eq,cls:P.cls};if(D3S===2){setTimeout(()=>{D3CN=1;D3.cineWarm(g,d3CiS(it,S,0))},260);return S}const J=[()=>cnSp(it.t,it.g),")
r("g.innerHTML='<div class=ray></div><div class=cap>🎁</div>';","g.innerHTML='<div class=ray></div><div class=cap>🎁</div>';d3Pl(it,top);")
r("탭하여 닫기</p>';gcok=1;","탭하여 닫기</p>';d3PlO();gcok=1;")
r("렉이 심하면 이펙트를 줄이고 화질을 낮음으로 바꿔 보세요. 보스 공격 예고와 데미지 숫자는 그대로 보여요.</small></div>';","렉이 심하면 이펙트를 줄이고 화질을 낮음으로 바꿔 보세요. 보스 공격 예고와 데미지 숫자는 그대로 보여요.</small></div>'+jUI();")
import re as _re
_m=_re.search(r"function dex\(\)\{return '<p>📖 몬스터 도감</p>'.*\n",s);assert _m;s=s.replace(_m.group(0),"/* 도감은 아래 3D 연결 코드에 있음 */\n")
r("/* v165: 초보자 안내 */\n","""/* 연출 설정 */
.jfx h4{margin:12px 0 4px;color:#ffd34d;font-size:14px}.jop{width:100%;margin-top:8px;min-height:40px}.jr{display:grid;grid-template-columns:58px minmax(0,1fr) auto;gap:10px;align-items:center;padding:7px 0;border-top:1px solid #33425f}.jr>button{min-height:38px;padding:4px;border-color:#ffd34d;color:#ffd34d}.jr.off>button{border-color:#56688c;color:#aebbd6}.jr b{font-size:14px;display:block}.jr small{color:#aebbd6;font-size:12px;line-height:1.35;display:block;word-break:keep-all}.jr label{white-space:nowrap;font-size:13px;color:#cdd8ee}.jr input{width:58px;font-size:16px;padding:6px 4px;text-align:right;border-radius:8px;border:1px solid #56688c;background:#0c1326;color:#fff;margin-right:3px;touch-action:auto}.jr.off>div,.jr.off label{opacity:.55}
/* 몬스터 도감 */
.dxh{display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:4px 16px;align-items:center;padding:12px 14px;border-radius:12px;background:linear-gradient(135deg,#2c3f6e,#1b2747);margin-bottom:12px}.dxh>div>b{font-size:18px;display:block}.dxh small{font-size:12px;color:#b9c8e6}.dxn{text-align:center}.dxn>b{color:#ffd34d;font-size:20px!important}.dxn i{font-style:normal;font-size:13px;color:#b9c8e6}.dxb{grid-column:1/-1;height:8px;border-radius:4px;background:#0c1326;overflow:hidden;margin-top:4px}.dxb i{display:block;height:100%;border-radius:4px;background:linear-gradient(90deg,#ffb52e,#ffe27a)}
.dxz{margin:0 0 12px;border-radius:12px;overflow:hidden;background:#121a2c;border:1px solid #34435f}.dxz.all{border-color:#ffd34d}.dxz header{display:flex;align-items:center;gap:8px;padding:8px 12px;background:linear-gradient(90deg,#0a0f1c77,#0a0f1c55),linear-gradient(90deg,var(--zc),#1c2740);text-shadow:0 1px 3px #000c}.dxz header b{font-size:15px}.dxz header small{font-size:12px;color:#e8eefc}.dxz header span{margin-left:auto;font-size:13px;font-weight:bold;color:#fff}.dxz.all header span{color:#ffe27a}
.dxg{display:grid;grid-template-columns:repeat(var(--n,3),minmax(0,1fr));gap:7px;padding:8px}.dxc{position:relative;text-align:center;padding:6px 4px 8px;border-radius:10px;background:linear-gradient(#26344f,#18223a);min-width:0}.dxc>b{display:block;font-size:13px;line-height:1.25;word-break:keep-all}.dxc>small{font-size:12px;color:#a9bbdc}.dxc.bs{background:linear-gradient(#4d3a1c,#241a12);box-shadow:inset 0 0 0 1.5px #ffc94a}.dxc.bs>b{color:#ffe08a}.dxc em{position:absolute;z-index:1;top:5px;left:5px;font-style:normal;font-size:11px;font-weight:bold;padding:1px 6px;border-radius:6px;background:#ffc94a;color:#3a2400}
.dxp{height:86px;display:flex;align-items:flex-end;justify-content:center;margin-bottom:4px;background:radial-gradient(ellipse 42% 9% at 50% 95%,#0007,#0000)}.dxp img{height:84px;width:100%;max-width:92px;object-fit:contain}.dxp span{font-size:44px;line-height:80px}.dxc.no .dxp img,.dxc.no .dxp span{filter:brightness(0) opacity(.55)}.dxc.no{background:#161f33;box-shadow:none;outline:1px dashed #3c4c6c;outline-offset:-1px}.dxc.no>b{color:#7f90b2}.dxc.no>small{color:#7f90b2}.dxc.no em{background:#4a5672;color:#c9d4ea}
/* v165: 초보자 안내 */
""")
r('<button onclick="op(7)">⚙️<small>설정</small></button></div>','<button onclick="op(7)">⚙️<small>설정</small></button><button id="mnb" onclick="mnTog()">☰<small>메뉴</small></button></div>')
r("' · 🧪'+P.pot+'</span></p>';","' · 🧪'+P.pot+'</span></p>';h=mnHead(h);")
r("SKS=null;ui=ui==n?0:n;","SKS=null;MNW=0;ui=ui==n?0:n;mnUI();")
r("const gdSel=s=>()=>document.querySelector(s);","const gdSel=s=>()=>mnSee(document.querySelector(s));")
r("/* v165: 초보자 안내 */\n","""/* 휴대폰 메뉴 접기 */
#mnb{display:none!important}body.mnm #mnb{display:flex!important;order:-1;border-color:#ffd34d;color:#ffd34d}
body.mnf #tp>button:not(#mnb):not(#tpB){display:none!important}body.mnw #tp{visibility:hidden}@media(orientation:landscape) and (max-height:570px){body.mnw #et{visibility:hidden}}
.wh{position:sticky;top:-12px;z-index:5;display:flex;align-items:center;gap:7px;margin:-12px -12px 8px;padding:9px 10px;background:#1a2233;border-bottom:1px solid #45587c}.wh b{font-size:17px;white-space:nowrap}.wh span{flex:1;min-width:0;font-size:12px;line-height:1.35;color:#ffe9a8;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.wh button{flex:none;min-height:40px;padding:4px 10px;font-size:14px;font-weight:bold}.wh .whm{border-color:#ffd34d;color:#ffd34d}
.whn{display:none;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;margin:0 0 10px;padding:0 0 10px;border-bottom:1px solid #45587c}.whn.on{display:grid}.whn button{min-height:44px;padding:4px;font-size:14px;margin:0}.whn .now{border-color:#ffd34d;color:#ffd34d}
body.mnm #o{scroll-padding-top:64px}@media(max-width:639px){body.mnm #o{right:8px}}
@media(orientation:landscape) and (max-height:570px){body.mnm #mnb{order:99}body.mnm #tp button{width:min(46px,calc((100vw - 250px - env(safe-area-inset-left,0px) - env(safe-area-inset-right,0px))/9))}body.mnm #o{top:calc(8px + env(safe-area-inset-top,0px));width:94vw;max-width:640px;max-height:calc(100vh - 16px - env(safe-area-inset-top,0px) - env(safe-area-inset-bottom,0px))}}
/* v165: 초보자 안내 */
""")
r("#gc button{pointer-events:auto}","#d3v,#d3l{position:fixed;display:none;z-index:3;transform:translateX(-50%);padding:4px 9px;border-radius:9px;border:1.5px solid #8fb4e8;background:#141d33d9;color:#dff0ff;font-size:12px;font-weight:bold;white-space:nowrap;touch-action:manipulation}body.ptin #d3v,body.ptin #d3l{display:none!important}#d3l.on{border-color:#ffd34d;color:#ffd34d}#gc button{pointer-events:auto}#gc .g3c{position:absolute;inset:0;width:100%;height:100%}#gc.g3>:not(.g3c){position:relative}#gc.g3{justify-content:flex-end;padding:0 10px calc(5vh + env(safe-area-inset-bottom,0px));box-sizing:border-box}#gc.g3.g10[style*=\"flex\"]{display:grid!important;grid-template-columns:1fr 1fr;align-content:end;justify-items:center;gap:4px 6px}#gc.g3.g10>:not(.rv):not(.g3c){grid-column:1/3}#gc.g3.g10 .rv[style*=\"34px\"]{grid-column:1/3;width:auto;font-size:24px!important;padding:2px 16px}#gc.g3.g10 .rv:not([style*=\"34px\"]){margin:0;width:100%;box-sizing:border-box;padding:2px 6px;font-size:13px;white-space:nowrap;overflow:hidden}#gc.g3 .rv{padding:3px 14px;border-radius:12px;background:#120c30b8;font-size:16px}#gc.g3 p{margin:4px 0;text-shadow:0 1px 4px #000}@media (min-aspect-ratio:1/1){#gc.g3{justify-content:center;padding:6px 3vw 6px 51vw}#gc.g3.g10{align-content:center}}")
# 설정
k=s.index("let h='<h3 style=\"margin:6px 0\">⚙️ 설정</h3>");e=s.index("<div class=sbox><b>🔊 소리</b>",k)
s=s[:e]+"<div class=sbox><b>🧊 3D 화면</b><div class=srow><span>3D로 보기</span><button onclick=\"d3Set('+(D3EN&&D3S>0?0:1)+')\">'+(D3S>0?'켜짐':'꺼짐')+'</button></div><div class=srow><span>3D 화질</span>'+[['낮음',0],['보통',1],['높음',2]].map(q=>'<button onclick=\"d3Qset('+q[1]+')\"'+(D3QF.q===q[1]?' style=\"border-color:#ffd34d;color:#ffd34d\"':'')+'>'+q[0]+'</button>').join('')+'</div><div class=srow><span>시점</span>'+[['기본',0],['1인칭',1]].map(q=>'<button onclick=\"d3View('+q[1]+')\"'+(D3V.on===q[1]?' style=\"border-color:#ffd34d;color:#ffd34d\"':'')+'>'+q[0]+'</button>').join('')+'</div><div class=srow><span>1인칭 화면 고정</span>'+[['끄기',0],['켜기',1]].map(q=>'<button onclick=\"d3Lock('+q[1]+')\"'+(D3V.lk===q[1]?' style=\"border-color:#ffd34d;color:#ffd34d\"':'')+'>'+q[0]+'</button>').join('')+'</div><div class=srow><span>1인칭 감도</span>'+[['느림',0],['보통',1],['빠름',2]].map(q=>'<button onclick=\"d3Sens('+q[1]+')\"'+(D3V.sn===q[1]?' style=\"border-color:#ffd34d;color:#ffd34d\"':'')+'>'+q[0]+'</button>').join('')+'</div></div>"+s[e:]
# ---- 스킬 3D 연결 · 부화 건너뛰기 ----
r("SCH.push=function(...a){if(typeof CURSK!=='undefined'&&CURSK)a.forEach(c=>{if(c&&!c.sk)c.sk=CURSK});","SCH.push=function(...a){if(typeof CURSK!=='undefined'&&CURSK)a.forEach(c=>{if(c&&!c.sk){c.sk=CURSK;c.fn=d3Tag(c.fn)}});")
r("if(wd>0){skWind(id);","if(wd>0){d3Tag(skWind)(id);")
r("/* v57: 보스 고유 스킬 획득 연출","d3SkWrap();\n/* v57: 보스 고유 스킬 획득 연출")
r("if(P.shd>0&&!(D3S>0&&!D3PH)){","if(P.shd>0&&!(D3S>0)){")
r("for(const f of SFX){if(!f.g)continue;const q=","for(const f of SFX){if(!f.g||D3S>0&&(f.s3||f.k=='tm'||f.k=='bx'))continue;const q=")
r("for(const p of PJ){if(D3S>0){if(!D3PH)break;","for(const p of PJ){if(D3S>0){if(!D3PH||D3S===2)break;")
r("<canvas id=pth></canvas><div class=pht></div></div>'","<canvas id=pth></canvas><div class=pht></div><button id=ptsk>건너뛰기 ⏭</button></div>'")
r("if(t>=K.e&&!H.end){H.end=1;","if(t>=K.e&&!H.end){H.end=1;{const b=$('ptsk');b&&b.remove()}")
r("#cnsk{position:absolute;","body.fp3 #lg{font-size:12px;right:auto;max-width:max(42vw,200px)}body.fp3 #lg div{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden}body.fp3 #lg div:nth-last-child(n+3){display:none}#ptw #ptsk,#cnsk{position:absolute;")
r("if(fl){cx.globalAlpha=Math.min(.7,fl.t*1.5);","if(fl){cx.globalAlpha=Math.min(.7,fl.t*1.5)*(D3S>0?.18:1);")
# ---- 업데이트 내역 ----
r("const NOTES=[\n","""const NOTES=[
{day:'2026-12-28',until:'2026-12-28',v:'v200',lab:'',t:'🧊 3D종결RPG 시험판',pages:[
 {h:'🧑 내 캐릭터가 새 모습이 됐어요',items:[
  ['🧑','새 3D 캐릭터','2D의 갈색 머리 주인공을 3D로 새로 만들었어요. 모든 직업이 같은 얼굴이고, 옷 색은 직업마다 달라요']]},
 {h:'🎬 때리는 맛을 새로 만들었어요',items:[
 ['💥','타격감','닿는 순간 잠깐 멈추고, 몬스터가 하얗게 번쩍이며 밀려나요. 불꽃 조각과 피해 숫자도 새로 만들었어요'],
 ['🧣','캐릭터 동작','휘두르기 전에 움츠리고 끝나면 몸이 더 넘어가요. 흔들리는 목도리도 생겼어요'],
 ['🏹','쏘는 스킬','손에 빛이 모이고, 쏘는 순간 불꽃이 터지고, 주황색 꼬리가 남아요'],
 ['🌙','낮과 밤, 비와 눈','하늘빛이 바뀌고 밤에는 등불이 켜져요. 비, 눈, 바람도 있어요'],
 ['🔊','소리와 진동','타격음에 묵직한 저음이 깔리고, 휴대폰이 울려요'],
 ['⚙️','하나씩 바꾸기','설정의 연출에서 25가지를 끄고 켜고 세기를 바꿀 수 있어요. 어지러우면 흔들림 줄이기를 켜 주세요']]},
 {h:'📱 휴대폰 메뉴가 간단해졌어요',items:[
 ['☰','오른쪽 메뉴 접기','평소에는 메뉴와 가방만 보여요. ☰를 누르면 모두 펼쳐지고, 하나를 고르면 저절로 접혀요'],
 ['🪟','넓어진 창','가방, 상점, 설정 같은 창의 위쪽 메뉴를 한 줄로 줄였어요. 닫기 단추는 내려도 항상 보여요'],
 ['📖','새 몬스터 도감','사냥터별로 나눠서 3D 몬스터 그림이 나와요. 못 만난 몬스터는 그림자로 보여요'],
 ['🐊','대형 악어 수정','다리와 꼬리만 보이던 대형 악어를 새로 만들었어요']]},
 {h:'⚔️ 공격 동작이 커졌어요',items:[
 ['🗡️','온몸으로 휘둘러요','검, 도끼, 망치를 휘두를 때 몸을 비틀고 파고들어요. 세 번째 검은 한 바퀴 돌며 베고, 망치는 뛰어올라 내려찍어요. 달리면서도 때려요'],
 ['👾','몬스터도 덤벼들어요','몸을 움츠렸다가 뛰어들어 때리고, 맞으면 뒤로 젖혀져요'],
 ['🎬','전설 이상 연출 소리','뽑기에서 전설, 종결, 레전드종결 연출 소리가 나요']]},
 {h:'🐾 펫이 자유롭게 다녀요',items:[
 ['🐾','옆자리 고정이 없어졌어요','펫이 내 둘레를 돌아다니다 쉬고, 내가 걸으면 뒤나 옆으로 따라와요. 멀어지면 뛰어와요'],
 ['🏡','펫 방과 다른 유저의 펫','부화소에서도 돌아다니고, 다른 유저의 펫도 똑같이 움직여요']]},
 {h:'✨ 장비가 빛나요',items:[
 ['✨','투구·갑옷·신발의 빛','등급이 높을수록 밝게 빛나고 빛줄기가 훑고 지나가요. 신화부터는 등 뒤에 빛무리도 생겨요. +5, +10 강화는 더 밝아요'],
 ['⚔️','무기 소리','검, 도끼, 망치를 휘두르는 소리를 새로 바꿨어요. 무기마다 소리가 달라요'],
 ['🎁','뽑기 소리','상자가 덜컹거리는 소리, 열리는 소리, 장비가 나오는 소리를 넣었어요. 높은 등급은 팡파르가 울려요'],
 ['🔒','1인칭 화면 고정','고정을 켜면 공격하거나 움직일 때 화면이 저절로 돌지 않고, 내가 돌릴 때만 돌아요']]},
 {h:'⚔️ 무기와 장비가 3D로 보여요',items:[
 ['🛡️','입은 장비가 겉으로 보여요','투구, 갑옷, 신발이 등급마다 다른 모양과 색으로 보여요. 다른 유저 것도 보여요. 산타 옷과 눈의 요정 옷을 입으면 옷이 위에 보여요'],
 ['⚔️','무기 동작','검은 베기와 찌르기, 도끼는 찍기와 돌려베기, 망치는 두 손 내려찍기로 바뀌었어요. 등급별 타격 연출도 모두 3D예요. 피해와 범위, 속도는 그대로예요'],
 ['💀','종말의 지배자','해골 왕의 모습을 처음부터 새로 만들었어요. 맞는 범위와 공격은 그대로예요'],
 ['👁','1인칭이 편해졌어요','때릴 때 화면이 휙휙 돌지 않아요. 보는 쪽의 적을 먼저 때리고, 뒤에서 맞으면 붉은 표시가 떠요. 작은 지도는 보는 쪽이 위예요'],
 ['🎚️','1인칭 감도','설정에서 느림, 보통, 빠름을 고를 수 있어요']]},
 {h:'⚡ 스킬이 모두 3D가 됐어요',items:[
 ['⚡','스킬 31개','기본 스킬, 직업 스킬, 보스 스킬의 연출을 하나하나 입체로 새로 만들었어요. 피해와 범위, 쿨타임은 그대로예요'],
 ['🔒','1인칭 화면 고정','1인칭에서 고정 단추(PC는 L키)를 누르면 화면이 저절로 돌거나 흔들리지 않아요'],
 ['🐣','부화 건너뛰기','펫이 태어나는 장면 오른쪽 위에 건너뛰기 버튼이 생겼어요'],
 ['📏','크기','캐릭터는 더 크게, 사냥터 몬스터는 더 작게 보여요. 맞는 범위는 그대로예요']]},
 {h:'👁 1인칭 시점이 생겼어요',items:[
 ['👁','보는 방법','작은 지도 아래 단추, 설정, PC는 V키로 켜고 꺼요. 처음에는 기본 시점이에요'],
 ['👆','움직이는 방법','왼쪽 조이스틱으로 걷고 화면 오른쪽을 밀면 둘러봐요. PC는 마우스나 ← → 키로 돌려요'],
 ['🐾','펫 동작','걷기, 재롱, 신남, 응원, 잠, 공격 동작을 2D 때처럼 다시 넣었어요. 감자욱은 구르고 땅을 파요'],
 ['🎁','뽑기','10연뽑 결과창이 닫히지 않던 문제를 고쳤고, 상자가 열리는 시간을 1초 늘렸어요'],
 ['👑','던전 보스','던전 보스의 몸집이 훨씬 커졌어요. 맞는 범위와 공격 범위는 그대로예요']]},
 {h:'🐣 펫과 뽑기도 3D예요',items:[
 ['🥚','부화소와 이별의 언덕','방 안을 3D로 새로 만들었어요. 마을에 있는 두 건물도 다시 지었어요'],
 ['🐣','부화 장면','펫 6마리마다 다른 3D 무대에서 알이 깨져요. 이로치는 무지개빛이 나와요'],
 ['🎁','뽑기','보물 상자가 열리고 나온 장비가 3D로 떠올라요. 7·8·9등급 연출도 3D예요'],
 ['🐾','펫 모습','2D 펫과 같은 얼굴, 색, 무늬로 다시 만들었어요'],
 ['✨','그림 마감','캐릭터, 몬스터, 보스, 나무, 집에 외곽선을 넣고 색과 모양을 다듬었어요']]},
 {h:'🧊 화면이 3D로 바뀌었어요',items:[
 ['🏘️','마을과 사냥터','마을, 사냥터 10곳, 던전 15곳, 캐릭터, 몬스터, 펫이 모두 3D예요'],
 ['⚔️','싸움','휘두르는 궤적, 마법진, 빛기둥이 나오고 아래쪽에 연타 수와 총 피해가 보여요'],
 ['🎬','필살기','레벨 70 직업 스킬과 강한 보스 스킬을 쓰면 캐릭터 문장과 스킬 이름이 나와요'],
 ['🧭','주변 지도','오른쪽 위에 주변 길과 몬스터를 보여 주는 지도가 생겼어요']]},
 {h:'🗺️ 맵이 커졌어요',items:[
 ['📐','사냥터 넓이 약 2.5배','길과 광장, 장애물도 넓어진 만큼 다시 놓았고 몬스터도 2배로 늘렸어요'],
 ['🏡','마을도 넓어졌어요','부화소, 텔레포트, 명예의 전당, 훈련장 자리가 바뀌었어요. 이름표를 보고 찾아 주세요']]},
 {h:'🔊 효과음을 새로 만들었어요',items:[
 ['💥','타격·치명타·발소리','실제로 녹음한 소리로 바뀌었어요. 땅에 따라 발소리도 달라요'],
 ['✨','스킬 소리','불, 얼음, 번개, 빛, 시간 같은 속성마다 소리가 달라요'],
 ['⚙️','화질 바꾸기','렉이 있으면 설정의 3D 화질에서 낮춰 주세요. 2D로 되돌릴 수도 있어요']]}]},
""")
# ---- 3D 코드 넣기 ----
g=open('d3glue.js',encoding='utf-8').read().replace("const SFB={};","const SFD="+open(B+'snd.json').read()+";\nconst SFB={};")
r('/*JGEND*/',lambda:0) if 0 else None
s=s.replace('/*JGEND*/',"addEventListener;\nObject.assign(window,{jSet,jRd,jRst,jOp,mnTog,mnWin,d3Sens,d3View,d3Lock,d3Set,d3Qset});\n/*JGEND*/",1)
k=s.index('function mythBack(c){');k=s.rindex('\n',0,k)+1
s=s[:k]+g+s[k:]
eng=open(B+'d3.min.js',encoding='utf-8').read().replace('</script','<\\/script')
pk=base64.b64encode(open(B+'pack.gz','rb').read()).decode()
k=s.index('<canvas id="c3">')
s=s[:k]+'<script type="text/plain" id="d3pack">'+pk+'</script>\n<script>/* three.js (MIT) + 3D 엔진 */\n'+eng+'\nwindow.D3=D3;</script>\n'+s[k:]
open('new3d.html','w',encoding='utf-8').write(s);print(len(s.encode())>>10,'KB')
