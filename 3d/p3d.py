import json,base64,re
s=open('new194.html',encoding='utf-8').read()
def r(o,n,c=1):
    global s
    k=s.count(o)
    assert k==c,(k,o[:90])
    s=s.replace(o,n)
B='../b3/'
# ---- 버전 (테스트 전용) ----
r('JGV=194','JGV=224');r('var MY=194','var MY=224')
# ---- 캔버스 ----
r('<canvas id="c"></canvas>','<canvas id="c3"></canvas><canvas id="c"></canvas>')
r('canvas{display:block;width:100%;height:100%}','canvas{display:block;width:100%;height:100%}#c3{position:fixed;left:0;top:0;display:none;pointer-events:none}#c{position:relative}')
# ---- 맵 크기 ----
r('if((!ui||pui)&&started&&!MC.open){','if((!ui||pui)&&started&&!MC.open&&!TF.on){')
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
# 펫 대격돌: 첫 화면 단추, 마을 입구, 온라인 연결
r('<button onclick="go()" class="lgo">모험 시작</button>','<button onclick="go();window.tfQ=0" class="lgo">모험 시작</button>')
r("let a=null;if(started&&P&&ptOK()","let a=null;if(started&&P&&!ui&&!DG&&!P.dead&&!PTU.on&&!CIN&&!PR.on&&Math.hypot(P.x-TFX,P.y-TFY-20)<95)a=['⚔️ 패왕의 전장 들어가기',()=>tfOpen()];else if(started&&P&&ptOK()")
r("cnDraw(T);cx.restore()}","cnDraw(T);tfMk();cx.restore()}")
r("const R={me,up(){","const R={me,/* 펫 대격돌 방 */tfJoin(code,cb){if(!(cl&&cl.connected)||!/^(\\d{4}|list)$/.test(code))return null;const tb=NS+'_tft/'+code+'/',o={tb,cb};R._tf.add(o);cl.subscribe(tb+'+');return{set(v){try{if(cl.connected)cl.publish(tb+me,JSON.stringify(v),{qos:1,retain:false})}catch(e){}},off(){R._tf.delete(o);for(const q of R._tf)if(q.tb===tb)return;try{cl.unsubscribe(tb+'+')}catch(e){}}}},_tf:new Set(),up(){")
r("c.on('message',(tp,buf)=>{","c.on('message',(tp,buf)=>{if(tp.startsWith(NS+'_tft/')){if(buf&&buf.length&&buf.length<8000)for(const o of [...R._tf])if(tp.startsWith(o.tb)&&tp!==o.tb+me)try{o.cb(JSON.parse(buf.toString()))}catch(e){}return}")
r("if(R._hb)c.subscribe(HB+'#');","if(R._hb)c.subscribe(HB+'#');for(const o of R._tf)c.subscribe(o.tb+'+');")
# 펫 대격돌 음악과 승수 순위
r("5:51.892},BGZ=","5:51.892,6:60.952},BGZ=")
r("const n=BGZ[typeof pz=='function'&&started?pz():-1]||1;","const n=typeof TF!=='undefined'&&TF.on?6:BGZ[typeof pz=='function'&&started?pz():-1]||1;")
r("_tf:new Set(),","_tf:new Set(),tfRank:{set(o){try{if(cl&&cl.connected&&P.uid)cl.publish(NS+'_tfr/'+P.uid,JSON.stringify(o),{qos:1,retain:true})}catch(e){}},sub(f){R._tr=f;try{cl.subscribe(NS+'_tfr/+')}catch(e){}}},")
r("if(tp.startsWith(NS+'_tft/')){","if(tp.startsWith(NS+'_tfr/')){const u=tp.slice(NS.length+5);if(R._tr&&buf&&buf.length<300&&/^[a-z0-9]{6,16}$/.test(u))try{R._tr(u,buf.length?JSON.parse(buf.toString()):null)}catch(e){}return}if(tp.startsWith(NS+'_tft/')){")
r("for(const o of R._tf)c.subscribe(o.tb+'+');","for(const o of R._tf)c.subscribe(o.tb+'+');if(R._tr)c.subscribe(NS+'_tfr/+');")
# 다른 유저 부드럽게 걷기
r("PTON=0;for(const p of onl){const q=p.presence;","PTON=0;for(const p of onl){const q=nvQ(p);")
r("onl=c.peers.filter(p=>!p.isMe&&p.presence&&p.presence.n);","onl=c.peers.filter(p=>!p.isMe&&p.presence&&p.presence.n);nvIn(onl);")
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
r("if(e.pointerType=='mouse'){hold=1;return}","if(e.pointerType=='mouse'){if(!(e.button===2&&D3FP()))hold=1;return}")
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
/* 패왕의 전장 */
.tfm h2.tlg{margin:-18px -18px 0;padding:20px 12px 16px;border-radius:20px 20px 0 0;background:radial-gradient(ellipse 70% 120% at 50% 0,#5a3aa8,#1c1440 72%);border-bottom:4px solid #f0b648;line-height:1}.tfm h2.tlg span{display:inline-block;font:400 clamp(34px,10.5vw,46px)/1.1 JGT,JGF,sans-serif;letter-spacing:.01em;color:#ffcf5a;background:linear-gradient(#fff8d8 12%,#ffd45a 46%,#e08a1e 54%,#ffe08a 92%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 2px 0 #5a2a08) drop-shadow(0 4px 6px #0009)}@media(orientation:landscape) and (max-height:570px){.tfm:has(.tlg){gap:8px}.tfm h2.tlg{padding:9px 12px 6px}.tfm h2.tlg span{font-size:29px}}
body.tfon #toast{top:auto;bottom:46%}
#tfw{--ink:#4a2c18;--wd:#8a5a34;--wd2:#6b4226;--pp:#fff5de;--pp2:#ffe6b5;--or:#c8501c;--gr:#4f9a34;display:none;position:fixed;inset:0;z-index:39;overflow:hidden;background:#a9dbe0;color:var(--ink);font-family:JGF,sans-serif;font-size:15px;line-height:1.35;word-break:keep-all;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;touch-action:none}#tfw *{box-sizing:border-box}#tfw i{font-style:normal}#tfw em{font-style:normal}
#tfw button{font:inherit;margin:0;min-width:0;min-height:0;color:var(--ink);background:var(--pp2);border:2px solid var(--wd);border-radius:14px;padding:6px 10px;touch-action:manipulation;cursor:pointer}#tfw button.pri{background:var(--gr);border-color:#2f6a1d;color:#fff;box-shadow:0 3px 0 #2f6a1d}#tfw button.no{opacity:.5}#tfw button:focus-visible{outline:3px solid #2a7fc0}
#tfw .g{width:1em;height:1em;display:block;flex:none}#tfw .im{display:inline-block;flex:none;width:24px;height:24px;background-image:var(--it);background-size:700% 400%;border:2px solid var(--wd2);border-radius:7px;vertical-align:middle}#tfw .co{width:19px;height:19px;flex:none;display:inline-block;vertical-align:middle}
#tfw .hx{flex:none;width:36px;height:36px;display:block;position:relative;color:#a48a6c}#tfw .hx .hd0{position:absolute;inset:0;width:100%;height:100%}#tfw .hx .g{position:absolute;left:26%;top:34%;width:48%;height:48%}#tfw .h0{--a:#efe0c2;--b:#b79c78}#tfw .h1{--a:#ffc98a;--b:#a8602a;color:#6a3410}#tfw .h2{--a:#a9e07e;--b:#3f7f28;color:#1f4d10}#tfw .h3{--a:#ffd23e;--b:#b8720a;color:#6b3a00}
#tfc{position:absolute;left:0;top:0;width:100%;height:100%;touch-action:none}
/* 위: 라운드 간판 */
#tftop{position:absolute;left:0;right:0;top:0;padding:calc(6px + env(safe-area-inset-top,0px)) calc(8px + env(safe-area-inset-right,0px)) 0 calc(8px + env(safe-area-inset-left,0px));display:grid;grid-template-columns:1fr auto 1fr;align-items:start;gap:8px;pointer-events:none}#tftop>*{pointer-events:auto}#tftop .mn{width:44px;height:44px;padding:0;display:grid;place-items:center;font-size:20px;background:var(--pp)}#tftop button.st{justify-self:end;height:44px;white-space:nowrap;background:var(--or);border-color:#8a2f0a;color:#fff;box-shadow:0 3px 0 #8a2f0a}
#tftop .sg{position:relative;height:44px;padding:0 14px 6px;display:flex;align-items:center;gap:10px;color:#fff3d6;background:repeating-linear-gradient(0deg,#0000 0 12px,#5a351c40 12px 13px),#9a6539;border:3px solid var(--wd2);border-radius:16px;overflow:hidden}#tftop .sg>b{font-size:18px;white-space:nowrap}#tftop #tfsec{min-width:24px;text-align:right;font-size:20px;font-variant-numeric:tabular-nums}#tftop .rs{display:flex;gap:4px;align-items:center}#tftop .rs i{width:21px;height:21px;border-radius:50%;display:grid;place-items:center;font-size:12px;color:#6b4226;background:#c99a68}#tftop .rs .p{background:#7f5230;color:#a97c52}#tftop .rs .n{background:#ffdf7a;color:#8a2f0a;width:26px;height:26px;font-size:16px}#tftop u{position:absolute;left:0;right:0;bottom:0;height:6px;background:#5a351c}#tfbar{position:absolute;left:0;top:0;bottom:0;background:#a5e06a}
/* 참가자 */
#tfpl{position:absolute;display:flex}#tfpl b{display:flex;align-items:center;gap:3px}#tfw .ht{color:#e2402a}#tfban span{display:flex;align-items:center;justify-content:center;gap:4px;font-size:18px}#tfw #tfpl button{position:relative;display:flex;align-items:center;gap:6px;padding:0;background:none;border:0}#tfpl .av{flex:none;width:40px;height:40px;border-radius:50%;padding:4px;background:conic-gradient(#5cb83c calc(var(--p)*1%),#c9b08c 0);border:2px solid var(--pp)}#tfpl .av img{display:block;width:100%;height:100%;border-radius:50%;background:var(--pp2);object-fit:cover;object-position:50% 30%}#tfpl b{font-size:14px;background:var(--pp);border-radius:8px;padding:0 6px;font-variant-numeric:tabular-nums}#tfpl .me .av{background:conic-gradient(#ff9d2e calc(var(--p)*1%),#c9b08c 0)}#tfpl .me b{background:#ffdf7a}#tfpl .vs .av{border-color:#e2402a;box-shadow:0 0 0 2px #e2402a}#tfpl .on .av{border-color:#2a7fc0;box-shadow:0 0 0 2px #2a7fc0}#tfpl .dd{filter:grayscale(1);opacity:.6}
/* 단짝 */
#tftr{position:absolute;display:flex}#tfw #tftr button{display:flex;align-items:center;padding:0;background:none;border:0}#tftr button b{font-size:15px}#tftr em{display:flex;gap:4px}#tftr small i{color:#a08a70}#tftr small .c{color:var(--or)}
/* 가게 */
#tfbt{position:absolute;left:0;right:0;bottom:0;padding:0 calc(6px + env(safe-area-inset-right,0px)) calc(6px + env(safe-area-inset-bottom,0px)) calc(6px + env(safe-area-inset-left,0px));color:#fff3d6;background:repeating-linear-gradient(0deg,#0000 0 26px,#5a351c33 26px 28px),#9a6539;border-top:4px solid var(--wd2)}
#tfbt .hd{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:7px 0 6px}#tfbt .gd{display:flex;align-items:center;justify-content:center;gap:7px;min-width:104px;background:var(--pp);color:var(--ink);border:3px solid var(--wd2);border-radius:22px;height:44px}#tfbt .gd b{font-size:25px}#tfw #tfbt .gd .co{width:28px;height:28px}#tfw #tfbt .rr{display:flex;align-items:center;gap:8px;height:44px;padding:0 14px;color:#fff;background:#e0762a;border-color:#8a3f0a;box-shadow:inset 0 -4px 0 #bb5a16}#tfbt .rr b{font-size:16px;font-weight:400}#tfbt .rr small{display:flex;align-items:center;gap:3px;font-size:16px}#tfbt .rr .g{font-size:18px}
#tfbt .sh{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;min-width:0}#tfw #tfbt .sh>button,#tfbt .sh .e{position:relative;padding:0;border:3px solid var(--c,#7a4d2a);border-radius:14px;overflow:hidden;background:#7a4d2a}#tfw #tfbt .sh>button{color:var(--ink);background:radial-gradient(circle at 50% 115%,var(--c) 0 48%,#0000 49%),var(--pp)}#tfbt .sh>button>img{position:absolute;pointer-events:none;object-fit:contain}#tfbt .ts{position:absolute;z-index:1;left:5px;top:5px;display:flex;flex-direction:column;gap:3px;font-size:12.5px}#tfbt .ts i{display:flex;align-items:center;gap:4px}#tfbt .ft{position:absolute;left:0;right:0;bottom:0;height:27px;display:flex;align-items:center;padding:0 5px;background:var(--pp);border-top:3px solid var(--c)}#tfbt .ft span{flex:1;text-align:center;font-size:15px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}#tfbt .ft b{position:absolute}#tfbt .pr{position:absolute;right:-3px;top:-3px;display:flex;align-items:center;gap:3px;font-size:20px;background:var(--c);color:#fff;border-radius:0 0 0 12px;padding:3px 7px 2px 7px;text-shadow:0 1px 1px #0007}#tfw #tfbt .pr .co{width:18px;height:18px}#tfw #tfbt .sh .mg{background:radial-gradient(circle at 50% 115%,var(--c) 0 48%,#0000 49%),#ffe27a;border-color:#fff;box-shadow:0 0 0 3px #ff9d2e}#tfbt .up{position:absolute;z-index:1;left:50%;bottom:27px;transform:translateX(-50%);background:#e2402a;color:#fff;border:2px solid #fff;border-radius:12px;padding:0 9px;font-size:14px;white-space:nowrap}
#tfbt .sell{position:absolute;inset:0;z-index:2;background:#d8472aee;border:3px dashed #ffe0d0;border-radius:14px;display:flex;align-items:center;justify-content:center;gap:12px;font-size:19px;color:#fff;pointer-events:none}#tfbt .sell b{display:flex;align-items:center;gap:5px}
#tfbt .vw{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;min-height:120px;text-align:center}#tfbt .vw b{font-size:18px}#tfbt .vw button{min-height:46px;padding:0 22px}
/* 설명 */
#tfin{position:absolute;z-index:3;width:min(300px,calc(100vw - 16px));padding:12px;background:var(--pp);border:3px solid var(--wd);border-radius:18px;display:flex;flex-direction:column;gap:7px;font-size:14px}#tfin>b{font-size:17px;padding-right:38px}#tfw #tfin .x{position:absolute;right:3px;top:3px;width:40px;height:40px;padding:0;border:0;background:none;font-size:26px;z-index:1}#tfin small{color:#7d6248}#tfin>em{color:var(--or)}#tfin u{color:var(--or);text-decoration:none}#tfin .of{color:#8f7a62}#tfin .us .of{opacity:.45}#tfin .on{color:var(--or)}#tfin .mx{display:flex;flex-wrap:wrap;gap:5px 10px}#tfin .us{display:flex;gap:4px}#tfin .us img{width:44px;height:44px;border:3px solid;border-radius:12px;background:var(--pp2)}#tfin .ih{display:flex;align-items:center;gap:9px;padding-right:36px}#tfin .ih b{font-size:17px}#tfw #tfin .ih .im{width:44px;height:44px;border-radius:12px}#tfin .uh{margin:-12px -12px 0;padding:6px 40px 6px 10px;display:flex;gap:10px;align-items:center;border-radius:14px 14px 0 0;background:color-mix(in srgb,var(--c) 38%,#fff5de)}#tfin .uh img{width:64px;height:64px;object-fit:contain}#tfin .uh b{font-size:17px;display:block}#tfin .uh small{display:flex;gap:10px;color:var(--ink)}#tfin .uh small i{display:flex;align-items:center;gap:4px}#tfin .uh span{display:flex;font-size:14px;color:#a8602a}#tfin .uh .s3{color:#d98a00}#tfw #tfin>button:not(.x){min-height:44px;border-color:#8a2f0a;background:#e2573b;color:#fff}
#tfban{position:absolute;left:50%;top:29%;translate:-50% 0;width:max-content;max-width:88%;display:flex;flex-direction:column;align-items:center;pointer-events:none;padding:10px 28px 12px;background:var(--pp);border:4px solid var(--wd);border-radius:24px;animation:tfb 2s both;text-align:center}#tfban b{font-size:26px;font-weight:400}#tfban.w{background:#ffdf7a}#tfban.l{background:#d9cfc4}#tfban:empty{display:none}@keyframes tfb{0%{opacity:0;transform:scale(.6)}10%{transform:scale(1.06);opacity:1}16%,82%{opacity:1;transform:none}100%{opacity:0}}@media(prefers-reduced-motion:reduce){@keyframes tfb{0%,80%{opacity:1}100%{opacity:0}}}
#tfmo{display:none;position:absolute;inset:0;z-index:5;background:#3b2416a6;align-items:center;justify-content:center;padding:12px}
.tfm{width:min(480px,100%);max-height:100%;overflow:auto;background:var(--pp);border:5px solid var(--wd);border-radius:26px;padding:18px;text-align:center;display:flex;flex-direction:column;gap:12px;touch-action:pan-y}.tfm h2{margin:0;font-size:27px;font-weight:400;color:var(--or)}.tfm p{margin:0}.tfm small{color:#7d6248}.tfm .tfrow{display:flex;gap:8px}.tfm .tfrow.col{flex-direction:column}#tfw .tfm .tfrow button{flex:1;min-height:48px}.tfsc{overflow:auto;text-align:left;max-height:58vh;touch-action:pan-y}.tfsc ol{margin:0;padding-left:22px}.tfsc li{margin-bottom:8px}.tfsc li b{color:var(--or);font-weight:400}.tfl{padding:10px 0;border-bottom:2px dotted #d3b88c}.tfl b{font-weight:400}.tfl>b{display:flex;align-items:center;gap:8px;margin-bottom:4px;font-size:16px}.tfl small span{filter:brightness(.72)}.itl{display:flex;align-items:center;gap:10px}.itl>div{flex:1}#tfw .itl>.im{width:48px;height:48px;border-radius:12px}.itl .rc{display:flex;gap:3px}#tfw .itl .rc .im{width:28px;height:28px}.tfsc table{width:100%;border-collapse:collapse}.tfsc th{font-weight:400;filter:brightness(.75)}.tfsc td,.tfsc th{padding:6px 2px;text-align:center;border-bottom:2px dotted #d3b88c}.tfrk{display:flex;flex-direction:column;gap:4px;text-align:left}.tfrk div{display:flex;align-items:center;gap:8px;padding:3px 10px;border-radius:12px;background:#f3e2bd}.tfrk .me{background:#ffdf7a}.tfrk b{width:16px;font-weight:400}.tfrk span{width:84px;flex:none;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.tfrk i{display:flex;flex-wrap:wrap}.tfrk img{width:30px;height:30px}
@media(orientation:portrait){#tfpl{left:6px;right:6px;top:calc(56px + env(safe-area-inset-top,0px));display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:5px}#tfw #tfpl button{gap:4px;height:44px;min-width:0;background:var(--pp);border-radius:22px;padding:0 6px 0 1px;display:grid;grid-template-columns:40px minmax(0,1fr);grid-template-rows:1fr 1fr;row-gap:0;line-height:1.1}#tfpl .av{grid-row:1/3}#tfpl .nm{font-size:12px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;align-self:end;text-align:left}#tfw #tfpl b{background:none;padding:0;font-size:16px;align-self:start}#tfw #tfpl .me{background:#ffdf7a}
#tftr{left:6px;right:6px;top:calc(104px + env(safe-area-inset-top,0px));gap:5px;overflow-x:auto;scrollbar-width:none;touch-action:pan-x}#tfw #tftr button{flex:none;gap:2px;min-height:36px;background:var(--pp);border-radius:19px;padding:0 9px 0 1px}#tftr button .nm{display:none}#tftr .l1 .nm,#tftr .l2 .nm{display:inline;font-size:13px}#tfin{left:8px;top:calc(146px + env(safe-area-inset-top,0px))}
#tfw #tfbt .sh>button{height:122px}#tfbt .sh>button>img{left:0;top:18px;width:100%;height:76px}#tfbt .ts em{display:none}#tfbt .ts{font-size:16px}#tfbt .ft{height:28px}}
@media(orientation:landscape){#tftop .mn{justify-self:start}#tfpl{flex-direction:column;gap:7px;right:calc(8px + env(safe-area-inset-right,0px));top:calc(62px + env(safe-area-inset-top,0px));width:170px}#tfw #tfpl button{justify-content:flex-start;background:var(--pp);border-radius:23px;padding:0 12px 0 1px}#tfpl .nm{flex:1;text-align:left;font-size:13.5px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}#tfw #tfpl b{background:none;padding:0;font-size:17px}#tfw #tfpl .me{background:#ffdf7a}#tftr{flex-direction:column;gap:3px;left:calc(8px + env(safe-area-inset-left,0px));top:calc(62px + env(safe-area-inset-top,0px));width:130px}#tfw #tftr button{gap:7px;text-align:left;height:38px;background:var(--pp);border-radius:19px;padding:0 10px 0 1px}#tftr .nm{flex:1}#tfin{left:calc(146px + env(safe-area-inset-left,0px));top:calc(62px + env(safe-area-inset-top,0px))}
#tfbt{left:50%;right:auto;transform:translateX(-50%);width:min(760px,100%);border:4px solid var(--wd2);border-bottom:0;border-radius:20px 20px 0 0;display:grid;grid-template-columns:132px minmax(0,1fr);gap:8px;padding-top:7px}#tfbt .hd{flex-direction:column;align-items:stretch;justify-content:center;padding:0}#tfw #tfbt .rr{padding:0 8px;justify-content:center;gap:5px}#tfbt .rr .g{display:none}#tfw #tfbt .sh>button{height:112px}#tfbt .sh>button>img{right:6px;top:4px;width:62%;height:82px}#tfbt .vw{grid-column:1/3;min-height:110px}#tfbt .up{left:8px;transform:none}}
@media(orientation:landscape) and (max-height:570px){#tftop .mn{width:42px;height:36px}#tftop button.st,#tftop .sg{height:36px}#tfpl{top:46px;left:calc(8px + env(safe-area-inset-left,0px));right:auto;width:112px;gap:3px}#tfw #tfpl button{height:32px}#tfpl .nm{display:none}#tfpl .av{width:31px;height:31px;padding:3px}#tftr{top:190px;width:112px;gap:2px;max-height:calc(100vh - 194px);overflow-y:auto;scrollbar-width:none;touch-action:pan-y}#tfw #tftr button{height:30px;flex:none;gap:4px}#tfw #tftr .hx{width:28px;height:28px}#tftr .nm{font-size:13px}
#tfbt{left:auto;right:0;top:44px;width:calc(168px + env(safe-area-inset-right,0px));transform:none;grid-template-columns:minmax(0,1fr);grid-template-rows:auto minmax(0,1fr);gap:5px;padding-top:5px;border-width:3px 0 0 3px;border-radius:16px 0 0 0}#tfbt .hd{flex-direction:row;gap:5px}#tfbt .gd{min-width:0;flex:1;height:36px;gap:4px}#tfbt .gd b{font-size:20px}#tfw #tfbt .gd .co{width:20px;height:20px}#tfw #tfbt .rr{height:36px;padding:0 7px}#tfbt .rr b{display:none}#tfbt .rr .g{display:block}#tfbt .sh{grid-template-columns:minmax(0,1fr);grid-template-rows:repeat(3,minmax(0,1fr));gap:5px}#tfw #tfbt .sh>button{height:auto;min-height:0}#tfbt .sh>button>img{height:calc(100% - 22px);top:1px;width:56%;right:22px}#tfbt .ts em{display:none}#tfbt .ts{font-size:15px}#tfbt .ft{height:23px}#tfbt .up{bottom:26px;left:4px;font-size:14px;padding:0 6px}#tfbt .vw{grid-column:1;grid-row:1/3}#tfin{left:126px;top:44px;max-height:calc(100vh - 54px);overflow:auto}.tfm{padding:10px 14px;gap:8px}.tfm h2{font-size:20px}.tfsc{max-height:48vh}#tfban{top:22%}#tfban b{font-size:21px}}
#tfw .tfrow .fr,#tfw .tfrow .pri{font-size:17px;min-height:52px}#tfw .fr{background:#3f8ac8;border-color:#1f5a8e;color:#fff;box-shadow:inset 0 -4px 0 #2f72aa;min-height:52px;font-size:19px}.tfcd{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px}#tfci{min-width:0;height:54px;border:3px solid var(--wd);border-radius:14px;background:#fff;color:var(--ink);font:28px JGF,sans-serif;letter-spacing:8px;text-align:center;user-select:text;-webkit-user-select:text;touch-action:auto}#tfci::placeholder{color:#cbb594}.tfm .er{color:#c0301c}
.tfco{display:flex;align-items:center;justify-content:center;gap:14px}.tfco b{font-size:46px;letter-spacing:8px;line-height:1;font-weight:400}.tfst{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:7px}.tfst.n2{padding:0 12%}#tfw .tfst button{width:calc(100% - 8px);min-height:44px;padding:0 2px;font-size:14px;margin-top:4px;background:var(--gr);border-color:#2f6a1d;color:#fff;box-shadow:none}#tfw .tfst button.rm{background:#fff;border-color:#b9563f;color:#b03a22}.tfst>div>:last-child{margin-top:auto}#tfw .tfm .pri small{color:#fff;margin-left:6px}.lh{display:flex;flex-direction:column;gap:12px;min-width:0}.tfsz{display:grid;grid-template-columns:2fr 3fr 4fr;gap:6px}#tfw .tfsz button{min-height:46px;padding:0 4px;font-size:16px;background:var(--pp2);box-shadow:none}#tfw .tfsz .on{background:#3f8ac8;border-color:#1f5a8e;color:#fff}.tfst>div{background:var(--pp2);border:2px solid var(--wd);border-radius:14px;padding:6px 2px;display:flex;flex-direction:column;align-items:center;font-size:14px}.tfst .no{background:none;border-style:dashed;color:#9a7d5c}.tfst img,.tfst i{width:54px;height:54px;object-fit:contain}.tfst span{max-width:100%;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}#tfw .tfm button:disabled{opacity:.55}#tfw #tftop button.ok{background:var(--gr);border-color:#2f6a1d;box-shadow:none}#tfpl .off{opacity:.6}
.tfm *{touch-action:pan-y}#tfw .tfm button{touch-action:manipulation}#tfw .tfm #tfci{touch-action:auto}#tfw #tftr *{touch-action:pan-x pan-y}
.tfcs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px}#tfw .tfcs button{display:flex;flex-direction:column;align-items:center;gap:7px;padding:14px 7px 10px;border:3px solid #6a4fb0;border-radius:18px;background:linear-gradient(#fff,#ece2ff);box-shadow:inset 0 -5px 0 #c9b6f2;animation:tfcd .45s var(--d) backwards cubic-bezier(.2,1.5,.5,1)}#tfw .tfcs .now{border-color:#c8861c;background:linear-gradient(#fff,#ffeeb8);box-shadow:inset 0 -5px 0 #f2cf72}.tfcs i{width:56px;height:56px;border-radius:50%;background:#6a4fb0;color:#fff;display:grid;place-items:center;font-size:32px}.tfcs .now i{background:#d8901c}.tfcs b{font-size:17px;line-height:1.15;font-weight:400}.tfcs span{font-size:14px;line-height:1.35;flex:1}#tfw .tfcs small{margin:0;font-size:12px;opacity:.75}@keyframes tfcd{from{transform:translateY(40px) rotateY(90deg);opacity:0}}
#tfw #tftr button.cd{flex:none}#tftr .cd span,#tfin .cdi{width:32px;height:32px;border-radius:10px;border:2px solid #fff;background:#6a4fb0;color:#fff;display:grid;place-items:center;font-size:19px}#tfw #tftop button.see{background:#6a4fb0;border-color:#3f2c78;color:#fff;box-shadow:none;font-size:15px}
#tfw .lb{display:flex;align-items:center;justify-content:center;gap:8px;min-height:46px}#tfw .lb small{margin:0;opacity:.75}#tfw .lb .g{color:#e0961a;font-size:20px}.tflb{display:flex;flex-direction:column;gap:4px;max-height:min(420px,52vh);overflow:auto}.tflb>div{display:grid;grid-template-columns:30px minmax(0,1fr) auto 46px;gap:8px;align-items:center;padding:7px 12px;border-radius:12px;background:var(--pp2);text-align:left}.tflb b{font-weight:400;text-align:center}.tflb span{overflow:hidden;white-space:nowrap;text-overflow:ellipsis}.tflb em{font-style:normal;color:var(--or);font-size:17px}#tfw .tflb small{margin:0;text-align:right}.tflb .me{box-shadow:inset 0 0 0 3px #e8a020}.tflb .t1 b,.tflb .t2 b,.tflb .t3 b{border-radius:50%;width:28px;height:28px;line-height:28px;color:#fff;background:#e0961a}.tflb .t2 b{background:#8c97a8}.tflb .t3 b{background:#b0703a}.tflb hr{width:100%;border:0;border-top:2px dashed var(--wd);margin:4px 0}
@media(orientation:landscape) and (max-height:570px){.tfcs i{width:40px;height:40px;font-size:24px}#tfw .tfcs button{padding:8px 7px;gap:4px}.tflb{max-height:180px}}@media(prefers-reduced-motion:reduce){#tfw .tfcs button{animation:none}}
.tfrl{display:flex;flex-direction:column;gap:6px;max-height:168px;overflow:auto}.tfrl p{margin:6px 0}#tfw .tfrl button{display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:10px;align-items:center;text-align:left;min-height:48px;flex:none;padding:0 14px}.tfrl span{overflow:hidden;white-space:nowrap;text-overflow:ellipsis}.tfrl small{margin:0}
#ln .lgo.lgf{margin-top:14px;box-shadow:none;background:linear-gradient(#7cc4ee,#3a7fb8);border-color:#d3efff;color:#06243a}@media(orientation:landscape) and (max-height:570px){#ln .lgo.lgf{margin-top:9px}.tfst img,.tfst i{width:44px;height:44px}.tfm.lo2{width:min(760px,100%);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:18px;align-items:center}.lh{gap:9px}.tfco b{font-size:34px}}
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
@media(orientation:landscape) and (max-height:570px){body.mnm #mnb{order:99}body.mnm #tp button{width:min(46px,calc((100vw - 250px - env(safe-area-inset-left,0px) - env(safe-area-inset-right,0px))/10))}body.mnm #o{top:calc(8px + env(safe-area-inset-top,0px));width:94vw;max-width:640px;max-height:calc(100vh - 16px - env(safe-area-inset-top,0px) - env(safe-area-inset-bottom,0px))}}
/* v165: 초보자 안내 */
""")
r("#gc button{pointer-events:auto}","#d3v,#d3l{position:fixed;display:none;z-index:3;transform:translateX(-50%);padding:4px 9px;border-radius:9px;border:1.5px solid #8fb4e8;background:#141d33d9;color:#dff0ff;font-size:12px;font-weight:bold;white-space:nowrap;touch-action:manipulation}body.ptin #d3v,body.ptin #d3l{display:none!important}#d3l.on{border-color:#ffd34d;color:#ffd34d}#gc button{pointer-events:auto}#gc .g3c{position:absolute;inset:0;width:100%;height:100%}#gc.g3>:not(.g3c){position:relative}#gc.g3{justify-content:flex-end;padding:0 10px calc(5vh + env(safe-area-inset-bottom,0px));box-sizing:border-box}#gc.g3.g10[style*=\"flex\"]{display:grid!important;grid-template-columns:1fr 1fr;align-content:end;justify-items:center;gap:4px 6px}#gc.g3.g10>:not(.rv):not(.g3c){grid-column:1/3}#gc.g3.g10 .rv[style*=\"34px\"]{grid-column:1/3;width:auto;font-size:24px!important;padding:2px 16px}#gc.g3.g10 .rv:not([style*=\"34px\"]){margin:0;width:100%;box-sizing:border-box;padding:2px 6px;font-size:13px;white-space:nowrap;overflow:hidden}#gc.g3 .rv{padding:3px 14px;border-radius:12px;background:#120c30b8;font-size:16px}#gc.g3 p{margin:4px 0;text-shadow:0 1px 4px #000}@media (min-aspect-ratio:1/1){#gc.g3{justify-content:center;padding:6px 3vw 6px 51vw}#gc.g3.g10{align-content:center}}")
# 설정
k=s.index("let h='<h3 style=\"margin:6px 0\">⚙️ 설정</h3>");e=s.index("<div class=sbox><b>🔊 소리</b>",k)
s=s[:e]+"<div class=sbox><b>🧊 3D 화면</b><div class=srow><span>3D로 보기</span><button onclick=\"d3Set('+(D3EN&&D3S>0?0:1)+')\">'+(D3S>0?'켜짐':'꺼짐')+'</button></div><div class=srow><span>3D 화질</span>'+[['낮음',0],['보통',1],['높음',2]].map(q=>'<button onclick=\"d3Qset('+q[1]+')\"'+(D3QF.q===q[1]?' style=\"border-color:#ffd34d;color:#ffd34d\"':'')+'>'+q[0]+'</button>').join('')+'</div><div class=srow><span>시점</span>'+[['기본',0],['1인칭',1]].map(q=>'<button onclick=\"d3View('+q[1]+')\"'+(D3V.on===q[1]?' style=\"border-color:#ffd34d;color:#ffd34d\"':'')+'>'+q[0]+'</button>').join('')+'</div><div class=srow><span>1인칭 카메라</span>'+[['눈높이',0],['뒤에서',1]].map(q=>'<button onclick=\"d3Far('+q[1]+')\"'+((D3V.zd?1:0)===q[1]?' style=\"border-color:#ffd34d;color:#ffd34d\"':'')+'>'+q[0]+'</button>').join('')+'</div><div class=srow><span>1인칭 감도</span>'+[['느림',0],['보통',1],['빠름',2]].map(q=>'<button onclick=\"d3Sens('+q[1]+')\"'+(D3V.sn===q[1]?' style=\"border-color:#ffd34d;color:#ffd34d\"':'')+'>'+q[0]+'</button>').join('')+'</div></div>"+s[e:]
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
# ---- 획득 장면 3D ----
r("function cnPlay(g,it,S,done){const M=CNS[g],","function cnPlay(g,it,S,done){const M=D3S===2&&!S.no3?C3S[g]:CNS[g],")
r("setTimeout(()=>fin(0),M.T*1000+700)","setTimeout(()=>fin(0),(M.T+(M.w||0))*1000+700)")
r("if(g==9)cnBgm(0);\n const fr=","if(g==9||D3S===2)cnBgm(0);\n const fr=")
r("const n=performance.now(),t=(n-t0)/1000;if(t>=M.T){fin(0);return}if(!au&&t<M.T-.3)au=cnAPlay(g,t);","const n=performance.now(),t=d3Ct(S,g,(n-t0)/1000,k);if(t>=M.T){fin(0);return}au=d3Au(au,g,t,S,M);")
r("cancelAnimationFrame(raf);clearTimeout(tm);CIN=null;sb2.remove();","cancelAnimationFrame(raf);clearTimeout(tm);CIN=null;S.c&&S.c.off&&S.c.off();sb2.remove();")
r("[7,8,9].forEach(cnAGet)","(D3S===2?['37','38','39','39b']:[7,8,9]).forEach(cnAGet)")
r("cnALoad(top);setTimeout","D3S===2?(cnALoad('3'+top),top==9&&cnALoad('39b')):cnALoad(top);setTimeout")
# ---- 업데이트 내역 ----
r("const NOTICE=NOTES[0],","const ")
r("const NOTES=[\n","""const NOTES=[
{day:'2026-12-30',until:'2026-12-31',v:'v224',lab:'',t:'⚖️ 직업 밸런스',pages:[
 {h:'⚖️ 직업 밸런스',items:[
  ['📏','기준','가까이서 싸우는 직업은 피해가 조금 더 높고, 멀리서 싸우는 직업은 조금 낮아요. 성직자는 회복과 보호가 있어서 그다음이에요'],
  ['🏹','궁수 피해가 줄어요','기본 공격과 보스 스킬의 피해 20% 보너스가 없어졌어요. 연속 사격은 ×1.8 → ×1, 쿨타임 4초 → 6초예요. 관통 화살과 폭풍의 화살 피해, 사거리는 그대로예요']]},
 {h:'⬆️ 강해진 직업',items:[
  ['🗡️','전사','강철 베기 ×4.5 → ×5.5, 회전 참격 ×2.2 → ×2.5, 대지 분쇄 ×15 → ×18'],
  ['✝️','성직자','기본 공격 피해 25% 증가, 천상의 심판 ×12 → ×20'],
  ['⭐','마법사','마력탄 ×4.2 → ×4.5, 번개 폭풍 ×3.6 → ×5, 운석 강림 ×18 → ×20'],
  ['🃏','운명술사','카드 던지기 ×1.4 → ×1.6']]}]},
{day:'2026-12-30',until:'2026-12-31',v:'v223',lab:'',t:'⏳ 시간술사 삭제 · 일반 확정 뽑기 변경',pages:[
 {h:'⏳ 시간술사',items:[
  ['🚫','이제 고를 수 없어요','직업은 전사, 성직자, 마법사, 궁수, 운명술사 5개예요'],
  ['⚔️','시간술사였다면','전사로 바뀌어요. 레벨, 장비, 강화, 골드, 스탯은 그대로예요'],
  ['✨','스킬','시간술사 스킬이 있던 칸에 전사 스킬이 들어가요. 보스 스킬은 그대로예요']]},
 {h:'👑 일반 뽑기 확정',items:[
  ['🎫','신화급 이상으로','2,000번째 확정이 전설급 이상에서 신화급 이상으로 바뀌었어요. 신화급 90%, 전설급 9%, 종결급 0.9%, 레전드종결급 0.1%예요'],
  ['👍','그대로인 것','고급 뽑기 확정, 뽑기 가격, 평소 확률, 세던 횟수는 그대로예요']]}]},
{day:'2026-12-30',until:'2026-12-31',v:'v222',lab:'',t:'🎯 직업마다 다른 공격 방식',pages:[
 {h:'🎯 기본 공격',items:[
  ['🏹','궁수: 원거리','거리 230까지 화살이 날아가며 지나는 적을 모두 뚫어요. 세 번째는 세 발을 부채꼴로 쏴요'],
  ['⭐','마법사: 투척','거리 200까지 별을 던지고, 떨어진 자리에서 터져 주변 적이 맞아요. 세 번째는 더 크게 터져요'],
  ['🃏','운명술사: 카드 던지기','거리 170까지 카드를 부채꼴로 던져요. 세 번째는 사방으로 뿌려요'],
  ['✝️','성직자: 빛의 십자가','거리 150까지, 적이 있는 자리에 십자가가 떨어져 주변 적이 맞아요'],
  ['🗡️','전사: 큰 베기','앞쪽을 거리 130까지 넓게 베고, 두 번째는 한 바퀴를 베어요']]},
 {h:'💥 피해',items:[
  ['⏱️','닿는 순간에','화살, 별, 카드, 십자가는 적에게 닿는 순간에 피해가 들어가요'],
  ['👍','그대로인 것','한 방 피해와 공격 속도는 그대로예요. 거리 95 안의 적은 어느 직업이든 전처럼 모두 맞아요']]}]},
{day:'2026-12-30',until:'2026-12-31',v:'v221',lab:'',t:'⚔️ 직업마다 다른 무기',pages:[
 {h:'⚔️ 직업 무기',items:[
  ['🗡️','무기가 직업에 맞게 바뀌어요','전사는 대검, 성직자는 십자가 지팡이, 마법사는 마술봉, 궁수는 활, 운명술사는 카드 부채를 들어요. 등급마다 모양도 모두 달라요'],
  ['💥','공격 모션','직업마다 세 가지씩, 모두 다른 동작으로 때려요. 1인칭과 소리도 직업마다 달라요. 모션은 3D 화면에서 나와요'],
  ['🌌','레전드종결급','거대한 무기 환영도 직업 무기로 나와요']]},
 {h:'🎒 가지고 있던 무기',items:[
  ['✅','등급과 강화는 그대로','검, 도끼, 망치가 모두 내 직업 무기로 바뀌어요. 등급, 능력치, 강화 단계는 그대로예요'],
  ['⬆️','가장 좋은 무기로','처음 한 번, 가방에 등급이 더 높고 더 강한 무기가 있으면 바꿔 들어요. 쓰던 무기는 가방에 있어요'],
  ['🔄','직업 변경과 거래','직업을 바꾸거나 거래로 무기를 받아도 내 직업 무기로 바뀌어요']]},
 {h:'⚖️ 공격 방식',items:[
  ['⏱️','공격 속도','대검 0.6초, 십자가 지팡이 0.55초, 시계 지팡이 0.5초, 마술봉 0.45초, 활 0.4초, 카드 부채 0.35초예요. 빠를수록 한 방은 가벼워요'],
  ['👍','약해진 무기는 없어요','초당 피해는 검과 도끼보다 0.2%, 망치보다 6% 높아요']]}]},
{day:'2026-12-30',until:'2026-12-31',v:'v220',lab:'',t:'👑 확정 뽑기 확률 공개',pages:[
 {h:'👑 확정 뽑기',items:[
  ['🎫','일반 뽑기에도 확정','일반 뽑기 2,000번 안에 전설급 이상이 안 나오면 2,000번째는 신화급 이상 확정이에요. 무료 뽑기도 같이 세요'],
  ['🎟️','고급 뽑기는 전설급 이상으로','300번째에 전설급만 나오던 것을 전설급 이상으로 바꿨어요. 종결급과 레전드종결급도 나와요. 세던 횟수는 그대로 이어져요'],
  ['📊','확정 확률 공개','고급 확정은 전설급 75%, 종결급 24%, 레전드종결급 1%예요. 일반 확정은 신화급 90%, 전설급 9%, 종결급 0.9%, 레전드종결급 0.1%예요. 상점에서도 볼 수 있어요'],
  ['👍','그대로인 것','뽑기 가격과 평소 확률은 바뀌지 않아요']]},
 {h:'🏰 던전',items:[
  ['👾','몬스터 떼','봉인과 방 나누기를 없앴어요. 넓은 한 곳에서 몬스터 42마리가 몰려오고, 다 잡으면 가운데에 보스가 나와요. 파티는 한 명마다 14마리씩 늘어요'],
  ['🏹','원거리 몬스터','활 표시가 있는 몬스터는 멀리서 쏴요. ❗가 뜨면 옆으로 피하거나 바위 뒤로 숨으세요'],
  ['🪨','지형','바위, 기둥, 무너진 벽, 수정이 생겼어요. 단계마다 자리가 달라요'],
  ['⏩','바로 다음 단계','보스를 잡으면 3초 뒤 그 자리에서 다음 단계가 시작돼요'],
  ['🎁','보상','단계 보상은 그대로예요. 몬스터가 많아진 만큼 한 마리의 체력, 공격, 경험치, 강화석은 줄었어요']]},
 {h:'⚔️ 레전드종결급 무기',items:[
  ['🌌','때릴 때 모션','몸을 던지며 크게 휘두르고, 거대한 무기 환영이 함께 움직여요. 벤 자리는 공간이 검게 갈라져요. 3D 화면에서 나와요'],
  ['🪽','세 번째 공격','높이 뛰어올라 내려찍고 등 뒤로 금빛 날개 여섯 장이 펼쳐져요. 망치는 매번 나와요'],
  ['👍','그대로인 것','피해, 공격 속도, 범위는 바뀌지 않아요']]},
 {h:'🐾 패왕의 전장',items:[
  ['🚪','들어가는 곳','시작화면 버튼을 없앴어요. 마을에 있는 건물로 들어가면 돼요']]},
 {h:'🏅 칭호',items:[
  ['❓','칭호 효과','아직 못 얻은 칭호는 효과가 ???로 보여요. 얻으면 공개돼요']]}]},
{day:'2026-12-29',until:'2026-12-31',v:'v219',lab:'',t:'🏰 친구와 함께하는 던전',pages:[
 {h:'🏰 던전이 넓어졌어요',items:[
  ['🗺️','4배 넓은 던전','던전이 예전보다 4배 넓어졌어요'],
  ['⏱️','제한 시간','제한 시간은 보스전에서만 줄어요']]},
 {h:'👥 친구와 함께',items:[
  ['💚','쓰러진 친구 구하기','쓰러진 친구 옆에 3초 있으면 체력 40%로 일어나요'],
  ['👍','그대로인 것','보스의 체력과 공격, 던전 보상, 스킬 확률은 바뀌지 않아요']]},
 {h:'📜 업데이트 소식',items:[
  ['📜','시작화면에서 보기','접속할 때 공지가 뜨지 않아요. 시작화면 아래 작은 글씨를 누르면 지난 내역까지 볼 수 있어요'],
  ['🔈','닫기 소리','창을 닫을 때 나는 소리가 작고 부드러워졌어요']]}]},
{day:'2026-12-29',until:'2026-12-31',v:'v218',lab:'',t:'🗼 시련의 탑',pages:[
 {h:'🗼 시련의 탑이 열렸어요',items:[
  ['🗼','하루 3번, 끝없이 올라가요','던전 창에서 [시련의 탑]을 누르면 들어가요. Lv 10부터예요. 3분 동안 오를 수 있는 데까지 올라가고, 5층마다 보스가 나와요'],
  ['📜','날마다 바뀌는 규칙','보스가 빨라지는 날, 기본 공격이 2배인 날처럼 15가지 규칙이 매일 하나씩 돌아가요'],
  ['🎫','며칠 쉬어도 괜찮아요','입장권은 매일 오전 9시에 3장씩, 9장까지 모여요']]},
 {h:'💪 수련',items:[
  ['🔹','실패 없는 성장','탑에서 받은 수련의 조각으로 공격 · 방어 · 체력을 0.5%씩 올려요. 실패하거나 내려가지 않고, 각각 +25%까지 올라요'],
  ['🎁','못 올라가도 받아요','새 층을 깨면 조각을 받고, 막혀도 한 층을 깨거나 60초 버티면 조각 30개를 받아요. 하루에 100개까지예요']]}]},
{day:'2026-12-29',until:'2026-12-31',v:'v217',lab:'',t:'🧭 보내 주신 의견 반영',pages:[
 {h:'🍀 운이 나빠도 강해져요',items:[
  ['👑','고급 뽑기 천장','고급 뽑기 300번 안에 전설급 이상이 안 나오면 300번째는 꼭 전설급이에요. 남은 횟수는 상점에서 보여요. 눈송이로 뽑아도 같이 세요'],
  ['🔨','강화 실패 보정','강화에 실패할 때마다 그 단계의 성공 확률이 조금씩 올라요. 성공하면 그 단계만 처음으로 돌아가요. 대장간에서 지금 확률이 보여요']]},
 {h:'🎟️ 고급 뽑기 확률이 올랐어요',items:[
  ['👑','전설급 이상 되돌리기','전설급 0.34% → 0.5% · 종결급 0.06% → 0.069% · 레전드종결급 0.0007% → 0.001%. 낮추기 전 확률로 돌아왔어요'],
  ['🎟️','신화급 · 안준서급 · 김지욱급','신화급 2% → 2.5% · 안준서급 4% → 4.3% · 김지욱급 8% → 8.2%. 늘어난 만큼 일반급 이하가 줄었어요']]},
 {h:'🏰 던전 노가다 줄이기',items:[
  ['⚔️','보스 35% 제한 폐지','스킬 한 번에 보스 체력을 35%까지만 깎던 제한을 없앴어요. 던전과 사냥터의 모든 보스예요'],
  ['🪜','들쭉날쭉하던 난이도','보스 체력을 6단계 25%, 9단계 23%, 13단계 64%, 14단계 44% 줄였어요. 더 어려워진 단계는 없어요'],
  ['⏱️','예상과 최고 기록','던전 창에서 단계마다 지금 힘으로 깰 만한지와 내 최고 기록이 보여요']]},
 {h:'🏅 칭호 효과',items:[
  ['🏅','칭호에 효과가 생겼어요','장착한 칭호 1개의 효과를 받아요. 던전 정복, 강화, 뽑기, 사냥, 파티용이 따로 있으니 할 일에 맞춰 바꿔 끼세요'],
  ['💪','가장 센 칭호','종언을 넘어선 자는 공격·방어·체력 +15%예요. 칭호 창에서 아직 못 얻은 칭호의 효과도 볼 수 있어요'],
  ['👥','파티 칭호','함께라서 강하다는 파티원 모두 공격 +3%, 최강의 파티는 4인 파티 모두 공격 +6%예요. 서로 겹치지 않아요']]},
 {h:'🧭 뭘 할지, 얼마나 강해졌는지',items:[
  ['💪','전투력','왼쪽 위에 내 전투력이 보이고, 강해지면 얼마나 올랐는지 같이 떠요'],
  ['🎯','다음 할 일','Lv 10이 넘어도 끝까지 다음 할 일을 하나씩 알려줘요. ✕를 누르면 꺼지고 설정에서 다시 켤 수 있어요'],
  ['👋','오랜만에 온 분','3일 넘게 쉬다 오면 긴 공지 대신 바뀐 것 3줄과 지금 할 일 하나만 보여요'],
  ['🖥️','2D 먼저','처음 들어올 때 가벼운 2D를 먼저 추천해요. 이미 고른 분은 그대로예요']]}]},
{day:'2026-12-29',until:'2026-12-31',v:'v216',lab:'',t:'⚔️ 보스 한 방 막기',pages:[
 {h:'⚔️ 보스를 스킬 한 방에 못 죽여요',items:[
  ['🛡️','한 번에 최대 35%','스킬을 한 번 쓰면 보스 체력을 최대 35%까지만 깎아요. 사냥터 보스와 던전 보스 모두예요. 여러 번 때리는 스킬도 한 번 쓴 것으로 합쳐서 세요'],
  ['👍','그대로인 것','스킬 피해량, 기본 공격, 일반 몬스터에게 주는 피해는 바뀌지 않아요']]}]},
{day:'2026-12-29',until:'2026-12-31',v:'v215',lab:'',t:'⚡ 1인칭 마을 렉 줄이기',pages:[
 {h:'⚡ 1인칭 마을이 가벼워졌어요',items:[
  ['🏘️','마을 렉 줄이기','1인칭으로 볼 때 마을이 버벅이던 것을 줄였어요'],
  ['🌲','먼 곳은 가볍게','멀어서 잘 안 보이는 나무·풀·몬스터를 가볍게 그려요. 사냥터 1인칭도 같이 가벼워졌어요']]}]},
{day:'2026-12-29',until:'2026-12-31',v:'v214',lab:'',t:'👁️ 새 1인칭',pages:[
 {h:'👁️ 1인칭 조작이 바뀌었어요',items:[
  ['🔭','가까이 · 멀리','PC는 마우스 휠, 휴대폰은 화면 오른쪽에서 두 손가락으로 눈높이와 캐릭터 뒤를 오가요. 작은 지도 아래 단추로도 돼요'],
  ['🎯','내가 돌릴 때만','화면이 저절로 돌지 않아요. 옆으로 밀면 몸이 도는 대신 옆으로 걸어요'],
  ['🖱️','PC 조작','눈높이에서는 클릭하면 마우스로 바로 둘러보고, 뒤에서 볼 때는 오른쪽 버튼을 누른 채 돌려요'],
  ['↕️','위아래 넓게','하늘과 발밑까지 볼 수 있고, 가로 화면에서는 더 넓게 보여요']]}]},
{day:'2026-12-29',until:'2026-12-31',v:'v213',lab:'',t:'🐾 패왕의 전장 · 🎟️ 고급 뽑기',pages:[
 {h:'🐾 펫이 날아다니던 문제를 고쳤어요',items:[
  ['🗡️','자객 펫','전투가 시작되면 하늘로 날아가던 자객이 이제 연기와 함께 사라졌다가 적 뒤에서 나타나요'],
  ['📍','위치 튐','뛰는 순간 엉뚱한 칸으로 순간이동하고 미끄러지던 것도 고쳤어요']]},
 {h:'🎟️ 고급 뽑기 확률이 바뀌었어요',items:[
  ['👑','신화 이상','신화 3% → 2% · 전설 0.5% → 0.34% · 종결 0.069% → 0.06% · 레전드종결 0.001% → 0.0007%'],
  ['📦','그 밖의 등급','줄어든 만큼 일반급 이하가 조금 늘었어요. 중간급·김지욱급·안준서급은 그대로예요'],
  ['💰','가격','가격은 그대로예요. 눈송이로 뽑는 고급 뽑기에도 똑같이 적용돼요']]}]},
{day:'2026-12-29',until:'2026-12-31',v:'v212',lab:'',t:'⚔️ 무기 이펙트',pages:[
 {h:'⚔️ 3D 무기 이펙트가 세졌어요',items:[
  ['🌀','칼 궤적','하얗기만 하던 궤적이 무기 등급 색으로 빛나요'],
  ['🌙','검기','더 크고 진해졌어요. 중간 등급부터는 앞으로 날아가는 검기도 나가요'],
  ['💥','타격','모든 등급에서 때린 자리에 별 모양 빛이 터져요. 치명타는 금색이에요'],
  ['👑','신화 이상','신화·전설·종결·레전드종결은 전용 이펙트가 더 화려해졌어요'],
  ['❄️','눈밭에서도 잘 보이게','하얀 눈 위에서 이펙트가 흐리게 보이던 것을 고쳤어요. 공격력과 사거리는 그대로예요']]}]},
{day:'2026-12-29',until:'2026-12-31',v:'v211',lab:'',t:'❤️ 던전 체력바',pages:[
 {h:'❤️ 던전 체력바',items:[
  ['❤️','머리 위 체력바','던전에 들어가면 내 캐릭터 머리 위에 체력바가 보여요. 많이 닳으면 빨간색으로 바뀌어요'],
  ['👥','파티 친구도','파티 던전에서는 같이 간 친구들 머리 위에도 체력바가 보여요']]}]},
{day:'2026-12-29',until:'2026-12-31',v:'v210',lab:'',t:'🧊 3D 업데이트',pages:[
 {h:'🧊 종결RPG가 3D가 됐어요',items:[
  ['🖥️','2D와 3D 고르기','처음 들어오면 3D와 2D 중에 골라요. 설정에서 언제든 바꿀 수 있고, 어느 쪽이든 기록은 그대로 이어져요'],
  ['🏘️','모든 곳이 3D','마을, 사냥터 10곳, 던전 15곳, 대장간, 부화소, 이별의 언덕까지 모두 입체로 바뀌었어요'],
  ['🧑','캐릭터와 장비','주인공이 3D가 됐고, 입은 투구, 갑옷, 신발이 겉으로 보여요. 등급이 높을수록 밝게 빛나요'],
  ['👁️','1인칭 시점','작은 지도 아래 단추나 PC의 V키로 바꿔요'],
  ['⚙️','느리면 이렇게','설정의 3D 화질을 낮추거나 2D로 바꿔 주세요']]},
 {h:'🗺️ 맵이 커졌어요',items:[
  ['📐','사냥터 약 2.5배','사냥터가 넓어지고 몬스터도 2배로 늘었어요'],
  ['🏡','마을 자리 변경','부화소, 텔레포트, 명예의 전당, 훈련장 자리가 바뀌었어요. 이름표를 보고 찾아 주세요'],
  ['🌦️','날씨와 낮밤','폭포와 호수에는 비, 설산에는 눈이 내려요. 낮과 밤은 5분마다 바뀌어요'],
  ['🎄','12월 31일까지','크리스마스 장식이 켜져 있는 동안은 모든 곳에 눈이 와요. 설정에서 끌 수 있어요']]},
 {h:'⚔️ 새 콘텐츠: 패왕의 전장',items:[
  ['🐾','펫으로 겨루는 전략 게임','펫을 사서 판에 놓으면 알아서 싸워요. 첫 화면의 모험 시작 아래나 마을의 그루터기 경기장에서 들어가요'],
  ['⭐','합치기와 단짝','같은 펫 2마리를 모으면 합쳐져서 강해지고, 같은 종이나 같은 역할이 모이면 단짝 힘이 켜져요'],
  ['👥','1대1부터 1대1대1대1까지','2명, 3명, 4명 중에 골라요. 인원마다 하트 수가 달라요'],
  ['🚪','친구와 하기','공개 방은 목록에서 바로 들어오고, 비공개 방은 코드 4자리로 들어와요. 방장이 빈 자리에 AI를 넣거나 뺄 수 있어요'],
  ['🏆','승수 순위','AI 없이 사람끼리 한 판만 순위에 들어가요. 이 판에서 나가거나 35초 넘게 끊기면 탈락이에요'],
  ['ℹ️','보상','아직 보상은 없고, 내 레벨, 골드, 장비는 바뀌지 않아요']]},
 {h:'💥 싸움이 시원해졌어요',items:[
  ['🗡️','무기 동작','검은 3번, 도끼는 2번, 망치는 3번 이어지는 동작으로 때려요. 무기마다 소리도 달라요'],
  ['⚡','스킬과 보스 공격','스킬 31개와 보스의 번개, 운석, 화염, 장판이 모두 입체로 나와요. 피해와 범위, 쿨타임은 그대로예요'],
  ['📳','타격감','때리는 순간 잠깐 멈추고 몬스터가 밀려나요. 설정의 연출에서 하나씩 끄거나 세기를 바꿀 수 있어요'],
  ['👑','보스','던전 보스의 몸집이 커졌어요. 맞는 범위와 공격 범위는 그대로예요']]},
 {h:'🎁 뽑기와 대장간',items:[
  ['🎬','획득 장면','전설, 종결, 레전드종결을 얻는 장면을 새로 만들었어요. 레전드종결은 조이스틱으로 걸어가 직접 얻어요'],
  ['🔨','대장간','대장장이가 모루에서 직접 두드려요. 성공 확률과 비용은 그대로예요'],
  ['💥','장비 파괴 확률','+5부터 강화 실패 때 +0으로 초기화될 확률이 1%p씩 올랐어요. +5는 1%에서 2%, +20은 12%에서 13%예요. 강화보호권을 쓰면 막을 수 있어요'],
  ['🎒','장비 그림','가방, 상점, 대장간의 장비 그림도 3D 모형으로 바뀌어요'],
  ['🔟','10연뽑','결과창이 닫히지 않던 문제를 고쳤어요']]},
 {h:'🐾 펫',items:[
  ['🐾','자유로운 펫','펫이 내 둘레를 돌아다니다 쉬고, 내가 걸으면 따라와요. 다른 유저의 펫도 똑같이 움직여요'],
  ['🐣','부화 장면','펫마다 다른 무대에서 알이 깨져요. 오른쪽 위 단추로 건너뛸 수 있어요']]},
 {h:'📱 더 편해졌어요',items:[
  ['☰','휴대폰 메뉴 접기','평소에는 메뉴와 가방만 보이고, ☰를 누르면 모두 펼쳐져요'],
  ['📖','몬스터 도감','사냥터별로 나눠 3D 몬스터 그림으로 보여요'],
  ['🧭','작은 지도','오른쪽 위에 주변 길과 몬스터가 보여요'],
  ['🚶','다른 유저의 걸음','뚝뚝 끊겨 보이던 다른 유저가 부드럽게 걸어요']]}]},
""")
# ---- 3D가 고장 나면 스스로 2D로 ----
r("if(D3S>0)d3Draw();else{","if(D3S>0)try{d3Draw();D3ER=0}catch(e){console.error(e);if(++D3ER>12)d3Fail()}else{")
r("n.day.replace(/-/g,'.')+(n.lab||'')+'</span>","n.day.replace(/-/g,'.')+(/^v/.test(n.v||'')?' · '+n.v:'')+(n.lab||'')+'</span>")
# ---- 던전 머리 위 체력바 ----
r("function bar(x,y,w,h,p,c){","/* 던전에서 사람 머리 위 체력바 (x=가운데, y=위쪽) */const DHP={},DHL=[];function dgHp(k,v,x,y){v=Math.max(0,Math.min(1,+v||0));const o=DHP[k]??v,q=DHP[k]=Math.abs(o-v)<.004?v:o+(v-o)*.25,W=46,c=v>.3?['#8af59a','#22b04c']:['#ff9a8a','#d0202a'];cx.globalAlpha=1;cx.fillStyle='#000c';cx.fillRect(x-W/2-1,y,W+2,7);const g=cx.createLinearGradient(0,y+1,0,y+6);g.addColorStop(0,c[0]);g.addColorStop(1,c[1]);cx.fillStyle=g;cx.fillRect(x-W/2,y+1,W*q,5)}\nfunction bar(x,y,w,h,p,c){")
r("String(q.n).slice(0,12),X,Y-50-qy);","String(q.n).slice(0,12),X,Y-50-qy);if(DG&&!q.dd)DHL.push([p.peer,(+q.php||0)/100,X,Y-42-qy]);")
r("cx.fillText((ADM?'👑 ':'')+(P.nick||''),PX,PY-50-my_);","cx.fillText((ADM?'👑 ':'')+(P.nick||''),PX,PY-50-my_);if(DG){for(const a of DHL)dgHp(...a);if(!P.dead)dgHp('me',P.hp/MHP(),PX,PY-42-my_)}DHL.length=0;")
# ---- 파괴 확률: +5부터 1%p씩 (요청) ----
r(".01,.01,.02,.02,.03,.03,.04,.04,.05,.05,.06,.07,.08,.09,.10,.12][e]??.12",".02,.02,.03,.03,.04,.04,.05,.05,.06,.06,.07,.08,.09,.10,.11,.13][e]??.13")
# ---- 대장간 3D ----
r("// background: wall + beams\n","const d3f=d3Forge(c,x,W,H,r,dt,i,e);if(!d3f){\n// background: wall + beams\n")
r("if(F.res&&F.res.t>0){const R=F.res;","}\nif(F.res&&F.res.t>0){const R=F.res;")
r("if(K=='sup'){x.save();x.translate(W/2,H*.45)","if(K=='sup'&&!d3f){x.save();x.translate(W/2,H*.45)")
# ---- 보스 공격: 3D에서 입체로 그리는 것은 바닥 그림에서 뺌 ----
r("if(h.k=='storm'){const a=","if(h.k=='storm'&&D3S!==2){const a=")
r("if(h.big&&h.st=='ice'){cx.font","if(h.big&&h.st=='ice'&&D3S!==2){cx.font")
r("cx.stroke();cx.setLineDash([])}else{const g=cx.createRadialGradient(X,Y,5,X,Y,h.r)","cx.stroke();cx.setLineDash([])}else if(D3S!==2){const g=cx.createRadialGradient(X,Y,5,X,Y,h.r)")
r("else if(h.k=='ring'){const R=warn","else if(h.k=='ring'&&(warn||D3S!==2)){const R=warn")
r('신화 3%·전설 0.5%·종결 0.069%·레전드종결 0.001% (신화 이상 합계 약 10배)','신화 2%·전설 0.34%·종결 0.06%·레전드종결 0.0007% (일반의 약 6.7배 = 값 차이 6.6배보다 조금 높게)')
r('6:30000,7:5000,8:690,9:10}','6:20000,7:3400,8:600,9:7}')
r('신화 이상 확률 <b>10배 UP</b>','신화 이상 확률 <b>6배 UP</b>')
r("else if(h.k=='vortex'){cx.globalAlpha","else if(h.k=='vortex'&&D3S!==2){cx.globalAlpha")
exec(open('map2d.py',encoding='utf-8').read())
# ---- 처음 2D·3D 고르기 ----
PV=lambda n:'data:image/webp;base64,'+base64.b64encode(open('pv%d.webp'%n,'rb').read()).decode()
k=s.index('</style>',s.index('#c3{position:fixed'));s=s[:k]+open('md3.css',encoding='utf-8').read().strip()+s[k:]
# ---- v216 보스 35% 상한은 v217에서 없앰 ----
# ---- v217 피드백 반영 ----
r("/* v93: ⅩⅢ~ⅩⅤ 극악 난이도 재설계 (ⅩⅤ 신규) */","/* v93: ⅩⅢ~ⅩⅤ 극악 난이도 재설계 (ⅩⅤ 신규) *//* v217: 앞뒤 단계와 이어지게 6·9·13·14단계 체력만 낮춤 */DS[5].hp=167000;DS[8].hp=592000;DS[12].hp=8e6;DS[13].hp=18e6;")
r("const it=[];for(let i=0;i<n;i++)it.push(roll(pr));const top=","const pg0=P.pg|0,pg1=P.pgn|0,PGR=pgRoll(n,pr),it=PGR.it;const top=")
r("if(pr)P.ppc=(P.ppc||0)+n;","if(pr){P.ppc=(P.ppc||0)+n;P.pg=PGR.c}else P.pgn=PGR.c;")
r("LQ=null;big=big0;gq=0;if(fr)P.fpu=0;","LQ=null;big=big0;gq=0;P.pg=pg0;P.pgn=pg1;if(fr)P.fpu=0;")
r("save();ren();return}setTimeout(tck,2700);","save();ren();return}if(PGR.hit)pgSay(PGR.hit);setTimeout(tck,2700);")
r("'</div><div class=tkl>'+list+'</div>'+(!pr&&gdFree()","'</div><div class=tkl>'+list+'</div>'+pgBar(pr)+(!pr&&gdFree()")
r("const ok=Math.random()<fRate(i);let kind='ok',to=from;","const fb0=fFb(from),ok=Math.random()<fRb(i);let kind='ok',to=from;fFbSet(from,ok?0:fb0+1);")
r("F.an={t:0,dur:1.5+Math.min(1.1,from*.08),ok,kind,from,","F.an={t:0,dur:1.5+Math.min(1.1,from*.08),ok,kind,fb:fb0,from,")
r("""<span style="color:#ffcf6a">'+Math.round(fRate(i)*100)+'%</span></div>""","""<span style="color:#ffcf6a">'+fPc(fRb(i))+(fRb(i)>fRate(i)?' <small style="color:#9fe0a0">(기본 '+fPc(fRate(i))+(fFb(i.e)?' · 실패 '+fFb(i.e)+'번':'')+(i.e>=15&&ttV('hi')?' · 칭호':'')+')</small>':'')+'</span></div>'+(fRate(i)<.95?'<div class=row><span>실패 보정</span><span style="color:#9fe0a0">실패마다 +'+fPc(fRate(i)*FBK)+'p</span></div>':'')+'""")
r("p=Math.round(fRate(i)*100),dz=","p=+(fRb(i)*100).toFixed(1),dz=")
r("단계가 오를수록 비용은 늘고 확률은 낮아져요.","단계가 오를수록 비용은 늘고 확률은 낮아져요. 실패하면 그 단계의 성공 확률이 조금씩 올라요.")
r("if(!lw){P.tt.dg++;if(n>(P.tt.dmax||0))P.tt.dmax=n;","if(!lw){dgRec(n);P.tt.dg++;if(n>(P.tt.dmax||0))P.tt.dmax=n;")
r("""DGT[k]+'초</span></div>').join('')""","""DGT[k]+'초</span>'+dgTag(k+1)+'</div>').join('')""")
r("""' · 총 클리어 '+(P.tt.dg||0)+'회</div></div><div class=dgst>'""","""' · 총 클리어 '+(P.tt.dg||0)+'회</div>'+dgHead()+'</div><div class=dgst>'""")
r("""DS[DS.length-1].n""" if 0 else """+'</div><div style="font-size:11px;color:#ff8a9a;margin:-2px 0 6px""","""+'</div><div style="font-size:11px;color:#9ab;margin:-2px 0 8px;line-height:1.5">깰 만한지는 전투력, 낀 스킬, 체력으로 계산한 예상이에요. ⏱ 혼자 · 👥 파티 최고 기록</div><div style="font-size:11px;color:#ff8a9a;margin:-2px 0 6px""")
r("(DG?'종결의 던전':pz()<0?'안전 지대':ZN[pz()]),14,98);","(DG?'종결의 던전':pz()<0?'안전 지대':ZN[pz()]),14,98);cpHud();")
r("else noticeShow(()=>fsAuto(end))}","else{const nx=()=>fsAuto(end);if(!rtShow(nx))noticeShow(nx)}}")
r("function gdNext(){const t=P.tut;if(P.lv>=10)return 0;","function gdNext(){const t=P.tut;if(!gdNw()||P.lv>=10)return gdPlan().n;")
r("function gdWay(n){","function gdWay(n){if(n>6)return gdWay2(n);")
r("function gdAsk(){if(gdOn()||!gdNw())return;","function gdAsk(){if(gdOn())return;")
r("toast('강화 재료가 모자라요. 사냥하면 골드와 강화석이 나와요','#ffe9a8');","toast('강화 재료가 모자라요. 사냥하면 골드와 강화석이 나와요','#ffe9a8');else if(n===10)toast('무기 강화, 레벨, 더 좋은 무기로 전투력이 올라요','#ffe9a8');else if(n===14)toast('갑옷 강화, 레벨, 체력 포인트로 최대 체력이 올라요','#ffe9a8');")
r("if(!v&&nw&&!gdOn()&&!DG){n=gdNext();if(n&&!t.gx){cls='gl';v={m:'🎯 '+GDG[n]};","if(!v&&!gdOn()&&!DG){n=gdNext();if(n&&!(t&&t.gx)){cls='gl';v={m:'🎯 '+gdLbl(n)};")
r("const busy=pulling||","const busy=PR.on||PTU.on||TF.on||pulling||")
r("function gdGoal(v){if(!P.tut)return;","function gdGoal(v){if(!P.tut)P.tut={nw:0};")
r("(nw&&!gdOn()&&gdNext()?","(!gdOn()&&gdNext()?");r("gdGoal('+(P.tut.gx?1:0)+')","gdGoal('+((P.tut||{}).gx?1:0)+')");r("'+(P.tut.gx?'꺼짐","'+((P.tut||{}).gx?'꺼짐")
r("'fpu','gf','xs','pe','inf'","'fpu','gf','xs','pe','pg','pgn','ffb','dgb','tw','inf'");r("DEEP={bsk:1,","DEEP={tw:1,ffb:1,dgb:1,bsk:1,")
k=s.index('</style>',s.index('#c3{position:fixed'));s=s[:k]+".pgb .pgo{flex-wrap:wrap;gap:2px 10px;justify-content:flex-start;margin:0 0 3px;font-size:12px}.pgb .pgo b{color:inherit}.pgb .pgo small{flex-basis:100%}.pgb{margin:0 0 8px;padding:7px 9px;border-radius:8px;background:#0006;border:1px solid #ffd34d55;font-size:13px}.pgb div{display:flex;justify-content:space-between}.pgb b{color:#ffd34d}.pgb i{display:block;height:7px;margin:5px 0;border-radius:4px;background:#0009;overflow:hidden}.pgb u{display:block;height:100%;background:linear-gradient(90deg,#bd8a3a,#ffe08a)}.pgb small{display:block;font-size:11px;line-height:1.45;color:#cbb;word-break:keep-all}#dgm .dgp{position:relative;z-index:1;margin-top:6px;font-size:13px;color:#e8dcff;word-break:keep-all}#dgm .dgp b{color:#ffcf6a}#dgm .dgr{color:#9fe0ff}#gdw .rtn{margin-top:10px;padding:9px 11px;border:1px solid #ffd34d88;border-radius:10px;background:#ffd34d18}.lgf small{display:block;font-size:12px;opacity:.8}"+s[k:]
# ---- v217 고급 뽑기: 신화 2 → 2.5%, 안준서 4 → 4.3%, 김지욱 8 → 8.2%, 늘린 만큼 일반급 이하에서 뺌. 전설급부터 위는 v212 값으로 되돌림 ----
r("고급 뽑기: 김지욱 8%·안준서 4%·신화 2%·","고급 뽑기: 김지욱 8.2%·안준서 4.3%·신화 2.5%·")
r("전설 0.34%·종결 0.06%·레전드종결 0.0007%","전설 0.5%·종결 0.069%·레전드종결 0.001%")
r("const hiT={4:80000,5:40000,6:20000,7:3400,8:600,9:7}","const hiT={4:82000,5:43000,6:25000,7:5000,8:690,9:10}")
# ---- v217 칭호 효과 ----
r("*(P.buf>0?1.5:1)*petAtkM()*(FTB>0?1.3:1));","*(P.buf>0?1.5:1)*petAtkM()*(FTB>0?1.3:1)*ttAtk());")
r("const DEF=()=>1+(P.lv-1)*1.2+P.pd+(P.a?iv(P.a)*.5:0)+(P.h?iv(P.h)*.35:0)+(P.buf>0?3:0);","const DEF=()=>(1+(P.lv-1)*1.2+P.pd+(P.a?iv(P.a)*.5:0)+(P.h?iv(P.h)*.35:0)+(P.buf>0?3:0))*ttDef();")
r("const MHP=()=>Math.round(100+(P.lv-1)*20+P.ph*10+(P.a?iv(P.a)*3:0));","const MHP=()=>Math.round((100+(P.lv-1)*20+P.ph*10+(P.a?iv(P.a)*3:0))*ttHp());")
r("const CP=()=>Math.round(8+(P.lv-1)*3+P.pa*2+(P.w?iv(P.w):0));","const CP=()=>Math.round((8+(P.lv-1)*3+P.pa*2+(P.w?iv(P.w):0))*(1+ttV('atk')/100)*twM(0));")
r("const d=Math.max(1,Math.round(a-DEF()*.5));P.hp-=d;","const d=Math.max(1,Math.round((a-DEF()*.5)*(DG?1-ttV('dr')/100:1)));P.hp-=d;")
r("P.xp+=rw*Math.round(d.xp*1.5*(xb>0?2:1));","P.xp+=rw*Math.round(d.xp*1.5*(xb>0?2:1)*(m.dg?1:ttXp(d)));")
r("GOLDM*ptGold()));P.kc","GOLDM*ptGold()*(1+ttV('gold')/100)));P.kc")
r("*(c?2:1)*gt*(P.cls==='archer'?1.2:1)));","*(c?2:1)*gt*(P.cls==='archer'?1.2:1)*(m.boss&&!m.dg&&!m.dum?1+ttV('fb')/100:1)));")
r("FGC=e=>Math.max(5,Math.round(EC(e)*.2));","FGC=e=>Math.max(5,Math.round(EC(e)*.2*(1-ttV('fg')/100)));")
r("if(ok){const r2=Math.random();kind=","if(ok){const r2=Math.random()/(ttV('big')||1);kind=")
r("else{kind=from>0?'drop':'fail';to=Math.max(0,from-1)}","else if(from>0&&Math.random()*100<ttV('keep')){kind='fail';to=from}else{kind=from>0?'drop':'fail';to=Math.max(0,from-1)}")
r("PRN=e=>e<10?1:","PRN=e=>e<5&&ttV('vip')?0:e<10?1:")
r("크리티컬 0.1% (+2)</span> · <span style=\"color:#ffd700\">슈퍼 0.001% (+3)</span>","크리티컬 '+.1*(ttV('big')||1)+'% (+2)</span> · <span style=\"color:#ffd700\">슈퍼 '+.001*(ttV('big')||1)+'% (+3)</span>")
r("tkP=(n,pr)=>offP(pr?(n==1?PC1P:PC10P):(n==1?PC1:PC10),TKD[n])","tkP=(n,pr)=>{const v=offP(pr?(n==1?PC1P:PC10P):(n==1?PC1:PC10),TKD[n]);return pr?Math.round(v*(1-ttV('tk')/100)):v}")
r("sl=(o,c,n)=>c<o?xTag(TKD[n])+'<s>'","sl=(o,c,n)=>c<o?(xsOn()?xTag(TKD[n]):'')+'<s>'")
r("SKCD[id]=k.cd;","SKCD[id]=k.cls==='boss'?k.cd*(1-ttV('bcd')/100):k.cd;")
r("P.bfp--;P.buf=BUFT;toast('💪 강화 물약! 60초 동안","P.bfp--;P.buf=BUFT+ttV('buf');toast('💪 강화 물약! '+P.buf+'초 동안")
r("const ls=Math.floor(Math.max(0,P.gold)*.5);","const lp=ttV('dl')?.25:.5,ls=Math.floor(Math.max(0,P.gold)*lp);")
r("(골드 50% 손실: -'","(골드 '+lp*100+'% 손실: -'")
r("if(!P.tt.own.includes(k))return;P.tt.eq=k}save();ren()}","if(!P.tt.own.includes(k))return;P.tt.eq=k}TTPC.t=-1e9;P.hp=Math.min(P.hp,MHP());GDP.v=null;const s=k>=0?ttTxt(k):'';if(s)toast('🏅 '+TT[k].n+': '+s,'#8fe39a');save();ren()}")
r("""· 획득 조건: '+esc(t.d)+'</p>'+(P.tt.eq==k""","""· 획득 조건: '+esc(t.d)+'</p>'+ttEff(k)+(P.tt.eq==k""")
r("""획득 조건: <b>'+esc(t.d)+'</b></p>""","""획득 조건: <b>'+esc(t.d)+'</b></p>'+ttEff(k)+'""")
r("""' <button onclick="teq(-1)">해제</button>':'')+'</p>';""","""' <button onclick="teq(-1)">해제</button>':'')+'</p><p style="font-size:13px;color:#b8c0d4;line-height:1.5;word-break:keep-all">장착한 칭호 1개의 효과만 받아요.'+(P.tt.eq>=0?' 지금 효과: <b style="color:#8fe39a">'+(ttTxt(P.tt.eq)||'없음')+'</b>':'')+'</p>';""")
r("""'<small style="color:#aaa">'+TR[t.r]+'</small>')+'</div>'""","""'<small style="color:#aaa">'+TR[t.r]+'</small>')+(ttTxt(k)?'<small style="color:#8fe39a;word-break:keep-all">'+ttTxt(k)+'</small>':'')+'</div>'""")
r("얻은 칭호를 장착하면 내 이름 위에 보여요. 능력치는 오르지 않아요.","얻은 칭호를 장착하면 내 이름 위에 보이고 그 칭호의 효과를 받아요. 효과는 장착한 1개만 받아요.")
# ---- v218 시련의 탑 ----
r("function dgUpd(dt){if(!DG)return;","function dgUpd(dt){if(!DG)return;if(DG.tw)return twUpd(dt);")
r("dgEnd=function(ok,why){if(!DG)return _end(ok,why);","dgEnd=function(ok,why){if(!DG)return _end(ok,why);if(DG.tw)return twEnd(ok,why);")
r("P.hp<=0){if(DG){P.tt.nb=0;P.tt.nk=0;dgEnd(0,'사망');P.hp=MHP();big={s:'던전 실패 · 골드 손실 없음'","P.hp<=0){if(DG){const tw=DG.tw;P.tt.nb=0;P.tt.nk=0;dgEnd(0,'사망');P.hp=MHP();big={s:tw?'🗼 여기까지! 골드 손실 없음':'던전 실패 · 골드 손실 없음'")
r("const c=Math.random()<CRT(),gt=GATE(m),d=Math.max(1,Math.round(ATK()","const c=Math.random()<CRT(),gt=GATE(m);let d=Math.max(1,Math.round(ATK()")
r("if(m.tst>0&&m.tsa!=null&&tmSave(m,d,c))return tck();","if(m.dg&&DG&&DG.tw)d=twDm(m,d);if(m.tst>0&&m.tsa!=null&&tmSave(m,d,c))return tck();")
r("cx.fillText((DG.ph=='b'?'🏰 '","cx.fillText(DG.tw?'🗼 시련의 탑 '+DG.tw.f+'층 · 남은 시간 '+Math.max(0,Math.ceil(DG.t))+'초 · 🔹+'+DG.tw.g:(DG.ph=='b'?'🏰 '")
r("(DG?'종결의 던전':pz()<0?'안전 지대':ZN[pz()]),14,98);","(DG?DG.tw?'시련의 탑':'종결의 던전':pz()<0?'안전 지대':ZN[pz()]),14,98);")
r("if(!m.boss&&DG&&Math.random()<PTFD)","if(!m.boss&&DG&&!DG.tw&&Math.random()<PTFD)")
r("m.rt=m.dg?1e9:m.boss?60:8;","m.rt=m.dg?1e9:m.boss?60:8;if(m.dg&&DG&&DG.tw)twKill(m);")
r("""onclick="dgClose()">닫기 ✕</button></div><div class=pls><div class=dgh>""","""onclick="dgClose()">닫기 ✕</button></div>'+twTabs()+'<div class=pls>'+(PTY.tab?twHtml()+'</div>':'')+'<div class=dgh>""")
r("const box=$('dgmb'),o=box.querySelector('.pls')","if(PTY.tab)h=h.slice(0,h.indexOf('</div><div class=dgh>')+6);const box=$('dgmb'),o=box.querySelector('.pls')")
r("나온 뒤에는 잠시 기다려야 다시 들어갈 수 있어요.'","나온 뒤에는 잠시 기다려야 다시 들어갈 수 있어요.','시련의 탑은 하루 3번이에요. 층을 올라 수련의 조각을 받고, 그걸로 공격 · 방어 · 체력을 실패 없이 올려요.'")
k=s.index('</style>',s.index('#c3{position:fixed'));s=s[:k]+open('v218.css',encoding='utf-8').read().strip()+s[k:]
# ---- v219 던전 개편 ----
r("zwd=z=>z==DZ?1000:","zwd=z=>z==DZ?(dgBig()?2000:1000):");r("const zH=z=>z==DZ||z<0?LH:FH;","const zH=z=>z==DZ?(dgBig()?2000:LH):z<0?LH:FH;")
r("Math.min(DG?985:FH-15,P.y))","Math.min(DG?(DG.big?1985:985):FH-15,P.y))")
r("if(DG)P.x=Math.max(DX+20,Math.min(DX+980,P.x));","if(DG){if(DG.big)dgbP();else P.x=Math.max(DX+20,Math.min(DX+980,P.x))}")
r("m.kb.t-=dt;if(m.dg){","m.kb.t-=dt;if(m.dg&&!m.hd){")
r("ag=m.dg?2000:","ag=m.dg?(m.hd?4000:2000):")
r("if(z>=0&&z<NZ)obsPush(m,z,m.r*.6)}","if(z>=0&&z<NZ)obsPush(m,z,m.r*.6);if(m.dg&&DG&&DG.big)dgbM(m)}")
r("cam.x=DG?(w>=1000?DX+500-w/2:Math.max(DX,Math.min(DX+1000-w,P.x-w/2)))","cam.x=DG?(w>=dgW()?DX+dgW()/2-w/2:Math.max(DX,Math.min(DX+dgW()-w,P.x-w/2)))")
r("cam.y=DG&&h>=1000?500-h/2:Math.max(DG?0:-TOPB,Math.min((DG?1000:FH)-h,P.y-h/2))","cam.y=DG&&h>=dgW()?dgW()/2-h/2:Math.max(DG?0:-TOPB,Math.min((DG?dgW():FH)-h,P.y-h/2))")
r("if(DG){dgBg(DX-cam.x,-cam.y)}","if(DG){DG.big?dgbBg(DX-cam.x,-cam.y):dgBg(DX-cam.x,-cam.y)}")
r("hzDraw(1);skDraw();aura();const PX=","if(DG&&DG.big)dgbLab(0);hzDraw(1);skDraw();aura();const PX=")
r("if(String(q.dg||'')!==myDg||(myDg&&!q.dg))continue;if(!myDg&&+q.x>=DX)continue;const X=","if(String(q.dg||'')!==myDg||(myDg&&!q.dg))continue;if(!myDg&&+q.x>=DX||q.dd&&dgBig())continue;const X=")
s,_n=re.subn(r"hi=DG\?DX\+980:",lambda m:"hi=DG?DX+dgW()-20:",s);assert _n==2,_n
s,_n=re.subn(r"DG\|\|pz\(\)<0\?980:",lambda m:"DG?dgW()-20:pz()<0?980:",s);assert _n==2,_n
r("(DG.ph=='b'?'🏰 '+ROM[DG.st-1]+'단계 '+DS","DG.big?dgbHud()+(DG.pt?' · 👥'+DG.pt.mem.length+'명':''):(DG.ph=='b'?'🏰 '+ROM[DG.st-1]+'단계 '+DS")
r("yy+=16}}}\ncx.restore();","yy+=16}}if(DG.big&&!(D3S>0))dgbMap2()}\ncx.restore();")
r("DG={st:1,t:0,ph:'b',bt:3,rx:P.x,ry:P.y,pt:pt||null};","DG={st:1,t:0,ph:'b',bt:2,rx:P.x,ry:P.y,pt:pt||null,big:1,fl:0,tot:0,q:0};")
r("PTY.dq=[];P.x=DX+200;P.y=500;P.hp=MHP();","PTY.dq=[];dgbHome();P.hp=MHP();")
r("m.d.sp=U13[n].sp[1];Ms.push(m);","m.d.sp=U13[n].sp[1];if(DG.big){m.x=DX+500;m.y=400}Ms.push(m);")
r("cnt=10;for(let i=0;i<cnt;i++)","cnt=DG.big?0:10;for(let i=0;i<cnt;i++)")
r("log('던전 몬스터 '+cnt+'마리와 '+S.n+' 등장! 보스를 쓰러뜨리면 클리어','#c9f')","log(S.n+' 등장! 쓰러뜨리면 클리어','#c9f')")
r("}else if(ds>m.r+20){m.x+=ex/ds*sp*dt","}else if(m.rg)dgbRg(m,ex,ey,ds,sp,dt);else if(ds>m.r+20){m.x+=ex/ds*sp*dt")
s=s.replace("if(DG.ph=='f')hzUpd(dt);","if(DG.ph=='f'||DG.ph=='x')hzUpd(dt);")
r("(m.boss&&!m.dg?5:1)*2/* v85: 강화석 2배 */","(m.boss&&!m.dg?5:1)*2/* v85: 강화석 2배 */*(m.rk||1)")
r("(m.enr?1:0)|(m.dsh?2:0)","(m.enr?1:0)|(m.dsh?2:0)|(m.rg?4:0)|(m.wu>0?8:0)")
r("DG.ph='b';DG.bt=5;","DG.ph='b';DG.bt=DG.big?3:5;")
r("if(DG.tw)return twUpd(dt);","if(DG.tw)return twUpd(dt);if(DG.big)dgbTick(dt);")
r("if(DG.bt<=0)dgSpawn(DG.st);return}","if(DG.bt<=0)(DG.big?dgFloor:dgSpawn)(DG.st);return}if(DG.ph=='x')return dgExp(dt);")
r("function ptSpec(dt){","function ptSpec(dt){if(dgBig())return;")
r("ph:DG.ph,t:Math.round(DG.t),","ph:DG.ph,b:DG.big?[DG.fl,DG.tot,DG.q]:0,t:Math.round(DG.t),")
r("DG.st=d.st;DG.ph=d.ph;DG.t=d.t;DG.bt=d.bt;","const was=DG.ph;DG.st=d.st;DG.ph=d.ph;DG.t=d.t;DG.bt=d.bt;dgbSync(d,was);")
r("['dmg','heal','hl','shd','dd','tm'].includes(d.k)","['dmg','heal','hl','shd','dd','tm','rv','al'].includes(d.k)")
r("if(d.k=='tm')return tmNet(d,e.peer);","if(d.k=='tm')return tmNet(d,e.peer);if(dgbNet(d,e.peer))return;")
r("big={s:'👻 쓰러졌습니다 · 파티원을 관전합니다'","big={s:'👻 쓰러졌어요 · 친구가 구해 줄 수 있어요'");r("쓰러졌습니다. 남은 파티원이 모두 쓰러지기 전까지 관전합니다","쓰러졌어요. 친구가 옆에 3초 있으면 다시 일어나요")
r("(P.dead?' · 👻 관전 중':'')","(P.dead?' · 👻 쓰러짐':'')")
r("공격과 회복이 파티 전체에 공유돼요. 쓰러지면 남은 파티원을 관전해요.","몬스터 떼를 모두 잡으면 보스가 나와요. 쓰러진 친구 옆에 3초 있으면 일으켜요.")
r("'한 단계를 깰 때마다 골드와 강화석을 받아요.'","'몬스터 떼를 모두 잡으면 보스가 나오고, 보스를 잡으면 다음 단계로 넘어가요. 쓰러진 친구 옆에 3초 있으면 일으켜요.','한 단계를 깰 때마다 골드와 강화석을 받아요.'")
# ---- 업데이트 내역은 시작화면에서만 ----
i=s.index("const ntKey=()=>");j=s.index("/* ===== v157: 전체화면 안내창",i);s=s[:i]+"function noticeShow(next){next&&next()}/* v219: 접속할 때 공지를 띄우지 않음 */\n"+s[j:]
i=s.index("function upHist(){");j=s.index("let bsel=null;",i);s=s[:i]+s[j:]
r("+ctlUI()+upHist()+admUI()","+ctlUI()+admUI()")
r("""window.tfQ=0" class="lgo">모험 시작</button></div></div></div></div>""","""window.tfQ=0" class="lgo">모험 시작</button></div></div></div></div><button id="upb" type="button" style="display:none"></button>""")
k=s.index('</style>',s.index('#c3{position:fixed'));s=s[:k]+"""
#upb{position:relative;z-index:1;align-items:center;justify-content:center;gap:8px;max-width:min(92vw,420px);min-height:44px;margin:0;padding:6px 12px;border:0;background:none;color:#e6e9f2;font-size:14px;line-height:1.3;text-shadow:0 1px 3px #000,0 0 8px #000;cursor:pointer}#upb b{color:#f0cd84;white-space:nowrap}#upb span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#upb i{font-style:normal;font-size:18px;opacity:.8}#upb svg{flex:none;color:#f0cd84}#upb:focus-visible{outline:2px solid #f0cd84}
.upw h2{margin-bottom:10px}.upw .uph{width:100%;min-height:44px;border:0;color:#fff;font-size:14px;text-align:left}.upw .upl{padding:4px 4px 10px}.upw .upt{margin:10px 0 4px;font-size:15px}.upi{display:flex;gap:8px;padding:5px 0;text-align:left}.upi>span{flex:none;width:22px;text-align:center;font-size:17px;line-height:1.3}.upi p{margin:0;word-break:keep-all}.upi b{display:block;font-size:14px;line-height:1.4}.upi small{display:block;font-size:13px;line-height:1.5}.upc{position:sticky;bottom:-14px;margin:10px -14px -14px;padding:10px 14px 14px;background:#141022}.upc button{width:100%;min-height:46px}
@media(orientation:landscape) and (max-height:570px){#upb{position:absolute;bottom:calc(30px + env(safe-area-inset-bottom));left:50%;transform:translateX(-50%)}}
"""+s[k:]
r("</b></p>'+ttEff(k)+'<div style=\"background:#0008","</b></p><p style=\"margin:4px 0\">효과: <b style=\"color:#99a\">???</b> <small>(얻으면 공개돼요)</small></p><div style=\"background:#0008")
# ---- 3D 코드 넣기 ----
g=(open('v223.js',encoding='utf-8').read()+'\n'+open('v222.js',encoding='utf-8').read()+'\n'+open('v221.js',encoding='utf-8').read().replace('@@WPA@@','data:image/webp;base64,'+base64.b64encode(open('wpa.webp','rb').read()).decode())+'\n'+open('v217.js',encoding='utf-8').read()+'\n'+open('v218.js',encoding='utf-8').read()+'\n'+open('v219.js',encoding='utf-8').read()+'\n'+open('d3glue.js',encoding='utf-8').read().replace('@@PV3@@',PV(3)).replace('@@PV2@@',PV(2))+'\n'+open('tfcore.js',encoding='utf-8').read()+'\n'+open('nv.js',encoding='utf-8').read()+'\n'+open('tfui.js',encoding='utf-8').read()+'\n'+open('tfplus.js',encoding='utf-8').read()+'\n'+open('tfmp.js',encoding='utf-8').read().replace('@@V@@',re.search(r'JGV=(\d+)',s).group(1))+'\n').replace("const SFB={};","const SFD="+open(B+'snd.json').read()+";\nconst SFB={};")
r('/*JGEND*/',lambda:0) if 0 else None
s=s.replace('/*JGEND*/',"addEventListener;\nObject.assign(window,{jSet,jRd,jRst,jOp,mnTog,mnWin,tfOpen,tfTit,d3Sens,d3View,d3Far,d3Set,d3Qset,twIn,twUp,twTab});\n/*JGEND*/",1)
k=s.index('function mythBack(c){');k=s.rindex('\n',0,k)+1
s=s[:k]+g+s[k:]
eng=open(B+'d3.min.js',encoding='utf-8').read().replace('</script','<\\/script')
pk=base64.b64encode(open(B+'pack.gz','rb').read()).decode()
k=s.index('<canvas id="c3">')
s=s[:k]+'<script type="text/plain" id="d3pack">'+pk+'</script>\n<script>/* three.js (MIT) + 3D 엔진 */\n'+eng+'\nwindow.D3=D3;</script>\n'+s[k:]
# ---- v221 직업 무기 ----
r("const nm=i=>G[i.g]+' '+i.t+(","const nm=i=>G[i.g]+' '+wT(i.t)+(")
r("const s=WS[P.w.t];P.acd=s.cd;let n=null,nd=170;","const s=wS(),R=wFar();P.acd=s.cd;let n=null,nd=Math.max(170,R+40),ht=null;")
r("if(D3FP()&&d<s.rg+m.r&&","const d0=d;if(D3FP()&&d<Math.min(230,R+m.r)&&")
r("if(d<nd){nd=d;n=m}}\nif(n){","if(d<nd){nd=d;n=m;ht=d0<Math.min(WFR+(m.boss?m.r:0),R+m.r)?m:null}}\nif(n){")
r("atkFx(P.w.g,P.w.t);P.sw=.2;\nfor(const m of Ms){if(!canHit(m))continue;const dx=m.x-P.x,dy=m.y-P.y,d=Math.hypot(dx,dy);if(d<s.rg+m.r&&(s.aoe||(dx*P.fx+dy*P.fy)/(d||1)>.1))hitM(m,s.m)}}","WTG=ht;atkFx(P.w.g,P.w.t);P.sw=.2;wHit(ht)}")
r("if(keys[' ']||hold)doAtk();","wAq(dt);if(keys[' ']||hold)doAtk();")
r("const w=WS[P.w?P.w.t:'검']||WS.검;let x=w.m/w.cd;","const w=wS();let x=w.m/w.cd;")
r("function atkFx(g,t){d3Swing(g,t);if(D3S===2)return;","function atkFx(g,t){d3Swing(g,t);if(D3S===2)return;t='검';")
r("const w=t==='망치'?['whm',.8,0]:t==='도끼'?['wax',.75,0]:['wsw',.6,20],r=[1,.94,1.05][D3SN];if(D3S===2)D3.swing(t,D3SN,t==='망치'?.8:t==='도끼'?.52:.29,g);","const w=wK(t),n=D3SN;if(D3S===2)D3.swing(w,D3SN,wS().cd*.93,g);")
r("setTimeout(()=>sfxP(w[0],w[1],r,.08),Math.max(0,wu-20));","setTimeout(()=>wSnd(w,n),Math.max(0,wu-20));")
r("g,w:t,n:D3SN,dl:","g,w,td:Math.max(.5,WTG?Math.hypot(WTG.x-P.x,WTG.y-P.y)/32:wFar()*.8/32),fl:w==='마술봉'||w==='활'||w==='카드'?wFly(w,WTG?Math.hypot(WTG.x-P.x,WTG.y-P.y):wFar()*.8):0,n:D3SN,dl:")
r("hv:P.w&&P.w.t==='망치',","hv:P.cls==='warrior'||D3SN===2&&(P.cls==='priest'||P.cls==='time'),")
r("for(const t of['검','도끼','망치','갑옷','투구','신발'])for(let g=0;g<G.length;g++)L.push([t,g]);","for(const t of['갑옷','투구','신발'])for(let g=0;g<G.length;g++)L.push([t,g]);")
r("function icon(t,g){const k=t+g;if(!IC[k]){","function icon(t,g,cl){const wk=wK(t,cl),k=(wk||t)+g;if(!IC[k]&&wk&&WPOK)return IC[k]=wIcon(wk,g);if(!IC[k]){")
r("function wp(c,t,g,s,en){en=en||0;const g0=g;g=VG(g);","function wp(c,t,g,s,en,cl){en=en||0;const g0=g,wk=WPOK?wK(t,cl):'';g=VG(g);")
r("c.fillStyle=a;\nif(t=='검'){c.fillRect(-2,-2,4,18);","c.fillStyle=a;\nif(wk){if(g0>=6)c.shadowBlur=0;c.imageSmoothingQuality='high';wpSpr(c,wk,g0,-37,wk==='활'&&cl!==undefined?-37:-58,74);c.shadowBlur=0}\nelse if(t=='검'){c.fillRect(-2,-2,4,18);")
r("if(g>=2){c.fillStyle='#fff';c.beginPath();c.arc(0,t=='갑옷'?-16:-9","if(g>=2&&!wk){c.fillStyle='#fff';c.beginPath();c.arc(0,t=='갑옷'?-16:-9")
r("if(WPN);else if(g0==6)mythFront(c)","if(WPN||wk);else if(g0==6)mythFront(c)")
r("wp(cx,e.w.t,e.w.g,.85,e.w.e);cx.restore()};","wp(cx,e.w.t,e.w.g,.85,e.w.e,an.cls||'');cx.restore()};")
r("function cnSp(t,g){return cnMk('i'+t+g,","function cnSp(t,g){return cnMk('i'+wK(t)+t+g,")
r("cnOY={검:22,도끼:20,망치:16,","cnOY={검:21,도끼:21,망치:21,");r("cnWD={검:64,도끼:84,망치:62,","cnWD={검:64,도끼:64,망치:64,")
r("const types=['검','도끼','망치','갑옷','투구','신발'],tot","await wpaLoad();const types=['검','갑옷','투구','신발'],tot")
r("'<div>'+(t&&g>=0?'<img src=\"'+icon(t,g)+'\">","'<div>'+(t&&g>=0?'<img src=\"'+icon(t,g,x.c||'')+'\">")
r("'+G[g]+' '+t+'</b>","'+G[g]+' '+wT(t,x.c||'')+'</b>")
r("'+G[w.g]+' '+w.t+'</b>","'+G[w.g]+' '+wT(w.t,x.c||'')+'</b>")
r("'+G[o.g]+' '+o.t+' +'+o.e+'","'+G[o.g]+' '+wT(o.t,o.c||'')+' +'+o.e+'")
r("P.fr.best={w:G[i.g]+' '+i.t,","P.fr.best={w:G[i.g]+' '+wT(i.t),");r("w=G[a.g]+' '+F.it.t;","w=G[a.g]+' '+wT(F.it.t);");r("bn=G[a.g]+' '+F.it.t;","bn=G[a.g]+' '+wT(F.it.t);")
r("'</small><small>'+it.t+(it.e?","'</small><small>'+wT(it.t)+(it.e?");r("'+G[it.g]+' '+it.t+'</b><small>'","'+G[it.g]+' '+wT(it.t)+'</b><small>'")
r("더 좋은 '+i.t+' 끼기","더 좋은 '+wT(i.t)+' 끼기")
r("검·도끼·망치·갑옷·투구·신발 중 하나가 무작위로 나와요","내 직업 무기·갑옷·투구·신발 중 하나가 무작위로 나와요")
r("검, 도끼, 망치, 갑옷, 투구, 신발은 같은 확률로 나와요","종류는 무기 50%, 갑옷·투구·신발 각각 약 16.7%로 나와요")
r("TO.indexOf(P.inv[a].t)-TO.indexOf(P.inv[b].t)","bTO(P.inv[a].t)-bTO(P.inv[b].t)",2);r("function bsort(){const TO=['검','도끼','망치','갑옷','투구','신발'],","function bsort(){const TO=['검','갑옷','투구','신발'],bTO=t=>isWp(t)?0:TO.indexOf(t),")
# 관리자 도구: 무기는 한 종류로
r("function admTools(){const ty=['검','도끼','망치','갑옷','투구','신발'];","function admTools(){const ty=['검','갑옷','투구','신발'];")
r("ty.map(t=>'<option>'+t+'</option>')","ty.map(t=>'<option value=\"'+t+'\">'+(isWp(t)?'무기':t)+'</option>')")
r("ts=t=='*'?['검','도끼','망치','갑옷','투구','신발']:[t]","ts=t=='*'?['검','갑옷','투구','신발']:[t]")
r("['검','도끼','망치','갑옷','투구','신발'].map(t=>'<option>'+t+'</option>')","['검','갑옷','투구','신발'].map(t=>'<option value=\"'+t+'\">'+(isWp(t)?'무기':t)+'</option>')")
r("ts=it.t==='*'?TS:TS.includes","ts=it.t==='*'?TS.filter(t=>t!=='도끼'&&t!=='망치'):TS.includes")
r("${PT.map(t=>`<label","${PT.filter(t=>t!=='도끼'&&t!=='망치').map(t=>`<label");r('value="${t}"> ${t}</label>','value="${t}"> ${isWp(t)?\'무기\':t}</label>')
r("${PT.map(t=>`<option>${t}</option>`)","${PT.filter(t=>t!=='도끼'&&t!=='망치').map(t=>`<option value=\"${t}\">${isWp(t)?'무기':t}</option>`)")
r("(!ts.length||ts.includes(it.t))","(!ts.length||ts.includes(it.t)||isWp(it.t)&&ts.some(isWp))")
s=s.replace("6부위 전부","4부위 전부").replace("'6부위':t)","'4부위':wT(t))").replace("'6부위':d.it.t)","'4부위':isWp(d.it.t)?'무기':d.it.t)").replace("'6부위':it.t)","'4부위':wT(it.t))").replace("'6부위':o.it.t)","'4부위':wT(o.it.t))")
r("else{mig();mig3()}","else{mig();mig3()}")
r("function mythBack(c){","setInterval(()=>{if(started&&P&&!P.wcv&&!CIN)wBest()},500);\nfunction mythBack(c){")
# v223: 시간술사 없앰
import re as _re
_m=_re.search(r"\ntime:\{n:'시간술사'.*?\},(?=\nfate:)",s);assert _m;s=s[:_m.start()]+s[_m.end():]
_n=len(_re.findall(r"\{id:'t[123]',cls:'time',.*?\},\n",s));assert _n==3,_n;s=_re.sub(r"\{id:'t[123]',cls:'time',.*?\},\n","",s)
r("const SKM={};SKD.forEach(","/* 예전 버전으로 접속한 사람의 '시간술사'는 전사로 보임 (목록에는 안 나옴) */Object.defineProperty(CLS,'time',{value:CLS.warrior});const SKM={};SKD.forEach(")
r("if(typeof P.mp!=='number')P.mp=MMP();skAuto(1)}","if(typeof P.mp!=='number')P.mp=MMP();tmWar();skAuto(1)}")
r("archer:'활',time:'시계',fate:'카드'},WCN","archer:'활',fate:'카드',time:'대검'},WCN")
r("if(k==='time'){c.fillStyle='#d9b45a'","if(k==='-'){c.fillStyle='#d9b45a'")
# v224: 직업 밸런스. 같은 스킬이 두 번 정의돼 있어(뒤가 쓰임) 둘 다 바꿈
def al(a,b,c):r(a,b,c)
r("*(P.cls==='archer'?1.2:1)","")
al("mu:4.2","mu:4.5",2);al("Math.abs(da)<.95)hitM(m,4.5)","Math.abs(da)<.95)hitM(m,5.5)",2);al("hitsIn(P.x,P.y,180,2.2)","hitsIn(P.x,P.y,180,2.5)",2);al("hitsIn(P.x,P.y,300,15)","hitsIn(P.x,P.y,300,18)",2)
al("hitM(m,3.6)","hitM(m,5)",2);al("hitsIn(tx,ty,220,18)","hitsIn(tx,ty,220,20)",2);al("mu:6.5","mu:7.8",2);al("hitsIn(tx,ty,230,2)","hitsIn(tx,ty,230,2.4)",2);al("mu:1.4*k","mu:1.6*k",1);al("hitsIn(tx,ty,180,12)","hitsIn(tx,ty,180,20)",2)
_c=len(_re.findall(r"(k:'arrow'[^}]*?mu:)1\.5\b",s));assert _c==2,_c;s=_re.sub(r"(k:'arrow'[^}]*?mu:)1\.5\b",r"\g<1>1",s)
r("i:'🏹',cd:4,mp:10","i:'🏹',cd:6,mp:10")
for a,b in [("화살마다 공격력 ×1.8 피해 (궁수 보너스 포함)","화살마다 공격력 ×1 피해"),("공격력 ×7.8 (궁수 보너스 포함)","공격력 ×7.8"),("공격력 ×2.4 × 8회 (궁수 보너스 포함)","공격력 ×2.4 × 8회"),("검기를 남깁니다. 피해: 공격력 ×4.5","검기를 남깁니다. 피해: 공격력 ×5.5"),("공격력 ×2.2 × 4회","공격력 ×2.5 × 4회"),("일으킵니다. 피해: 공격력 ×15","일으킵니다. 피해: 공격력 ×18"),("주변에 공격력 ×4.2 피해","주변에 공격력 ×4.5 피해"),("공격력 ×3.6 (적마다)","공격력 ×5 (적마다)"),("공격력 ×18 + 충격파","공격력 ×20 + 충격파"),("장마다 공격력 ×1.4 피해","장마다 공격력 ×1.6 피해"),("넓은 범위에 공격력 ×12 피해","넓은 범위에 공격력 ×20 피해")]:r(a,b)
r("p3:21.8,w1:8.8,w2:15.7,w3:19.8,m1:5.5,m2:5.2,m3:32,a1:21.6,a2:12.4,a3:30.8,","p3:36.3,w1:10.8,w2:17.8,w3:23.8,m1:5.9,m2:7.2,m3:35.6,a1:12,a2:12.4,a3:30.8,");r("f1:9.9,","f1:11.3,")
open('new3d.html','w',encoding='utf-8').write(s);print(len(s.encode())>>10,'KB')
