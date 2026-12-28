# 2D 화면: 넓어진 로비·훈련장·사냥터에 맞춰 그림을 새로 배치 (p3d.py 안에서 실행)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
# 길: 광장에서 사냥터·훈련장·던전·명예의 전당·부화소·텔레포트·선물 코드로
cut("const XMPX=SAFE*.45,XMLP=","XMGF=[[","""const XMPX=LBX,XMPY=LBY,XMPR=250,
 XMRD=[[1140,850,1512,1000],[330,835,-20,840],[675,560,675,380],[675,1200,675,1540],[500,1390,262,1385],[900,1010,1120,1240],[860,1230,1085,1545]].map(q=>{const p=[];let l=0,ox=XMPX,oy=XMPY;for(let i=0;i<=200;i++){const u=i/200,v=1-u,x=v*v*XMPX+2*u*v*q[0]+u*u*q[2],y=v*v*XMPY+2*u*v*q[1]+u*u*q[3];l+=Math.hypot(x-ox,y-oy);ox=x;oy=y;if(l>=13||!i){p.push([x,y]);l=0}}return p}),
 xmRn=(a,b,m)=>XMRD.some(p=>p.some(q=>(q[0]-a)**2+(q[1]-b)**2<m*m)),
 XMLP=[[1005,680],[815,490],[535,490],[345,680],[345,960],[535,1150],[815,1150],[1005,960],[1195,800],[1195,985],[1410,870],[1410,1075],[170,765],[170,925],[595,1330],[755,1330],[985,1250],[470,1330]],
 XMCB=[[330,345,0,1.12],[1010,335,1,1.12],[1315,380,2,1.1],[130,640,1,1.08],[115,1085,0,1],[1330,725,0,1.12],[1335,1420,1,1.12],[190,1650,2,1.1],[1330,1690,0,1.05]],
 XMSN=[[245,530,'#2a3448','#3f86e0',0],[455,415,'#1f8a55','#ffc93c',1],[905,430,'#5a3a8a','#ff8ad0',0],[1190,665,'#3f78d8','#d8344a',1],[1225,1130,'#d8344a','#2fa06a',1],[455,1500,'#2a3448','#ff8ad0',0],[880,1560,'#1f8a55','#ffc93c',1],[560,1690,'#5a3a8a','#2fa06a',0],[1200,520,'#2a3448','#ffc93c',1]],
 XMCN=[[590,455,0],[762,455,0],[1100,790,1],[1100,975,0],[255,770,1],[255,915,0],[600,1235,0],[752,1235,1],[600,1430,1],[752,1430,0],[1300,850,0],[1300,1050,1],[1010,1420,1],[395,1160,0]],
 XMTR=[[50,215,1.05],[165,195,.8],[215,350,.9],[480,205,.95],[850,200,.95],[1150,215,1],[1455,215,1.05],[40,440,.95],[260,650,.85],[455,600,.7],[905,600,.7],[1455,520,1],[1460,820,.8],[45,1230,1],[40,1450,1.05],[215,1050,.75],[1455,1240,.95],[1215,1400,.9],[1455,1580,1.05],[1210,1610,.95],[330,1580,.95],[450,1690,1],[780,1690,1],[1140,1700,1.05],[500,1240,.75],[930,1420,.85],[330,1470,.8],[60,1700,1]],
 """)
r("XMPX,518,1,240,196);","XMPX,XMPY+24,1.3,312,255);")
r("if(q===XMCB[2]&&ptBld())continue;","");r("if(q!==XMCB[2]||!ptBld())xmSmoke","xmSmoke")
r("a(xmGing(),800,276,.92,124,120);a(xmSled(),786,1034,1,92,140)","a(xmGing(),1120,610,.95,124,120);a(xmGing(),70,860,0,0,0);a(xmSled(),965,1680,1.05,96,146)")
r("a(xmGing(),70,860,0,0,0);","")
r("XMPX+g[0],500+g[1],1,0,0)","XMPX+g[0]*1.3,XMPY+g[1]*1.3,1.2,0,0)")
r("c(XMPX,500,192)","c(XMPX,XMPY,XMPR+22)")
r("(Math.abs(b-622)<62&&a>560)||(b>620&&b<694&&Math.abs(a-XMPX)<110)||(b>425&&b<520&&a<150)||c(SAFE*.8,330,34)||c(SAFE*.2,1080,34)","xmRn(a,b,68)||(b>1070&&b<1140&&Math.abs(a-XMPX)<110)||(b>660&&b<770&&a<150)||c(TFX,TFY,70)||c(1130,905,34)")
r("xmLS=o=>o.y<=980&&o.x<850;","xmLS=o=>o.y<=LH-175&&o.x<SAFE-30&&o.x>30;")
r("i<24;i++){const t=i/24*6.283,a=XMPX+Math.cos(t)*173,b=500+Math.sin(t)*173","i<34;i++){const t=i/34*6.283,a=XMPX+Math.cos(t)*(XMPR+3),b=XMPY+Math.sin(t)*(XMPR+3)")
cut(" const T=i=>[XMLP[i][0],XMLP[i][1]-112],E="," for(let a=20;a<SAFE-20;a+=120)xmStr(a,48"," const T=i=>[XMLP[i][0],XMLP[i][1]-112],S=(i,j,g,n)=>{const a=T(i),b=T(j);if(Math.max(a[0],b[0])>cam.x-20&&Math.min(a[0],b[0])<cam.x+w+20)xmStr(a[0],a[1],b[0],b[1],g,n)};\n S(0,1,22,11);S(2,3,22,11);S(4,5,22,11);S(6,7,22,11);S(0,8,20,9);S(7,9,20,9);S(8,10,20,10);S(9,11,20,10);S(3,12,18,8);S(4,13,18,8);S(5,14,24,8);S(6,15,24,8);\n")
# 바닥
r("i<74;i++)xmPatch(x,R,70+R()*(W-140),40+R()*(H-60),40+R()*60,XMS,XMSH)","i<190;i++)xmPatch(x,R,70+R()*(W-140),40+R()*(H-60),42+R()*66,XMS,XMSH)")
cut("x.lineCap='round';x.strokeStyle='#6d7ea2';x.lineWidth=78;","\n  /* 눈 덮인 돌바닥 광장","""xmRoad(x,R,XMRD);""")
s=s.replace("function xmGround(z){","""function xmRoad(x,R,P){x.lineCap=x.lineJoin='round';for(const[w,c]of[[100,'#dfe9f8'],[92,'#a9bedd'],[82,'#6d7ea2']]){x.strokeStyle=c;x.lineWidth=w;for(const p of P){x.beginPath();p.forEach((q,i)=>i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]));x.stroke()}}
 for(const p of P)p.forEach((q,i)=>{const n=p[i+1]||q,m=p[i-1]||q,dx=n[0]-m[0],dy=n[1]-m[1],l=Math.hypot(dx,dy)||1;for(let j=0;j<5;j++){const o=(j-2)*15.5,k=(j%2)*6;xmEl(x,q[0]-dy/l*o+dx/l*k,q[1]+dx/l*o+dy/l*k,6.3,6.9,['#a3b2ce','#93a3c2','#b4c1d9'][(i*7+j*3)%3])}if(i%7==3){const d=R()<.5?-1:1;xmPatch(x,R,q[0]-dy/l*46*d,q[1]+dx/l*46*d,12+R()*13,'#eaf1fb','#a9bedd')}})}
function xmGround(z){""",1)
i=s.index("const px=XMPX,py=500;");j=s.index("xmPool(x,px,py-30,230",i);t=s[i:j]
for a,b in(("py=500","py=XMPY"),(",178,0,7",",XMPR+8,0,7"),(",174,0,7",",XMPR+4,0,7"),(",168,0,7",",XMPR-2,0,7"),("r<172","r<XMPR+4"),(",173,0,7",",XMPR+3,0,7"),("i<15;","i<26;"),("r=50+R()*110","r=70+R()*(XMPR-90)")):
    assert a in t,a; t=t.replace(a,b)
s=s[:i]+t+s[j:]
r("xmPool(x,px,py-30,230,","xmPool(x,px,py-40,320,")
r("i<2600&&F.length<150;i++){const a=16","i<9000&&F.length<400;i++){const a=16")
# 광장 이름표 · 훈련장 표지판 · 게시판
r("cx.fillRect(SAFE*.45-90,640,180,36)","cx.fillRect(LBX-90,LBY+264,180,36)");r("cx.fillText('🏡 안전 지대 → 사냥터',SAFE*.45,658)","cx.fillText('🏡 안전 지대 → 사냥터',LBX,LBY+282)")
cut("cx.fillStyle='#5a3b1e';cx.fillRect(38,452,8,60);","}\n// zone-specific","cx.fillStyle='#5a3b1e';cx.fillRect(38,697,8,60);cx.fillStyle='#e8cf8f';cx.fillRect(10,685,120,32);cx.strokeStyle='#5a3b1e';cx.lineWidth=2;cx.strokeRect(10,685,120,32);cx.fillStyle='#5a3b1e';cx.font='bold 15px JGF,sans-serif';cx.textAlign='center';cx.textBaseline='middle';cx.fillText('← 🎯 훈련장',70,701)")
r("{x:SAFE*.2,y:1080,e:'🔥',sz:40},{x:SAFE*.8,y:330,e:'🪧',sz:46}","{x:-650,y:1420,e:'🔥',sz:46},{x:1130,y:905,e:'🪧',sz:46}")
r("{x:SAFE*.25,y:250,e:'🏠',sz:84},{x:SAFE*.62,y:220,e:'🏡',sz:84},{x:SAFE*.3,y:780,e:'🏘️',sz:84},{x:SAFE*.45,y:500,e:'⛲',sz:70}","{x:330,y:270,e:'🏠',sz:110},{x:1010,y:260,e:'🏡',sz:110},{x:1315,y:320,e:'🏠',sz:110},{x:130,y:580,e:'🏡',sz:110},{x:1330,y:660,e:'🏡',sz:110},{x:1335,y:1350,e:'🏠',sz:110},{x:190,y:1590,e:'🏡',sz:110},{x:LBX,y:LBY,e:'⛲',sz:96}")
s=s.replace("cx.arc(SAFE*.45,500,","cx.arc(LBX,LBY,");r("createRadialGradient(SAFE*.45,500,10,SAFE*.45,500,420)","createRadialGradient(LBX,LBY,10,LBX,LBY,420)");r("cx.fillRect(0,0,SAFE,1000)}","cx.fillRect(0,0,SAFE,1400)}")
r("let y=R()*960+20;","let y=R()*(z<0?LH-240:960)+20;")
# 훈련장
r("cx.strokeRect(-TRW+60,200,TRW-120,600)","cx.strokeRect(-TRW/2-450,690,900,560)")
i=s.index("cx.fillStyle='#5a3b1e';cx.fillRect(-TRW/2-110,90,220,62)");j=s.index("}\n",i);t=s[i:j]
for a,b in(("110,90,220","110,540,220"),("104,96,208","104,546,208"),("-TRW/2,121","-TRW/2,571"),("-TRW/2,178","-TRW/2,632")):
    assert t.count(a)==1,a; t=t.replace(a,b)
s=s[:i]+t+s[j:]
r("for(let i=0;i<140;i++){const px=-TRW+","for(let i=0;i<360;i++){const px=-TRW+")
r("x.fillRect(0,0,TRW,LH);const F=[];for(let i=0;i<900&&F.length<44;i++)","x.fillRect(0,0,TRW,LH);{const p=[];for(let a=TRW+30;a>TRW/2+440;a-=13)p.push([a,840+(TRW-a)*.25]);xmRoad(x,R,[p])}const F=[];for(let i=0;i<4000&&F.length<120;i++)")
r("||(b<200&&Math.abs(a-TRW/2)<270))continue;","||(b>500&&b<680&&Math.abs(a-TRW/2)<290)||(a>TRW/2-420&&a<TRW/2+420&&b>700&&b<1240&&R()<.75)||(a>TRW/2+400&&Math.abs(b-840-(TRW-a)*.25)<78)||Math.hypot(a-880,b-250)<190)continue;")
r("x.ellipse(TRW/2,90,112,6,0,0,7)","x.ellipse(TRW/2,540,112,6,0,0,7)")
cut(" [[-790,166,.8],[-690,150,.95]","/* ---------- 사냥 구역"," [[-1240,190,1],[-1120,170,.85],[-990,195,1.05],[-850,165,.9],[-700,185,1],[-190,180,1],[-60,195,1.05],[-1245,470,.95],[-1160,640,.8],[-1240,820,1],[-1250,1090,.95],[-1170,1300,.85],[-1240,1500,1.05],[-1080,1620,1],[-880,1540,.9],[-400,1560,.95],[-210,1640,1],[-60,1500,.95],[-150,1240,.85],[-50,1090,.9],[-190,520,.85],[-60,600,.95],[-820,500,.85],[-480,500,.85]].forEach((q,i)=>{if(q[0]>cam.x-90&&q[0]<cam.x+w+90)xmD(xmTree(0,3,84,104,i%3),q[0],q[1],q[2])});\n [[-1060,420,'#3f78d8','#d8344a',1],[-790,585,'#1f8a55','#ffc93c',1],[-505,585,'#2a3448','#ff8ad0',0],[-1150,1010,'#5a3a8a','#2fa06a',0],[-170,1060,'#1f8a55','#ff8ad0',1],[-760,1440,'#2a3448','#ffc93c',0],[-540,1440,'#3f78d8','#2fa06a',1]].forEach(q=>xmD(xmMan(q[2],q[3],q[4]),q[0],q[1],.9));for(const q of[[-150,790],[-150,955]]);}\n")
r("for(const q of[[-150,790],[-150,955]]);","")
# 사냥터: 장식을 넓어진 만큼
r("n=z==4||z==8?80:z==5||z==6?115:z==2?150:185;","n=2.3*(z==4||z==8?80:z==5||z==6?115:z==2?150:185);")
r("i<2600&&P.length<150;","i<7000&&P.length<340;");r("i<4000&&D.length<240;","i<9000&&D.length<560;")
r("i<120;i++){const p=T.paths[","i<260;i++){const p=T.paths[")
r("const x=lo+150+i*250,y=200+((i*337)%1200)","const x=lo+240+i*395,y=300+((i*337)%1200)*1.6")
r("const x=lo+80+i*205;","const x=lo+130+i*328;");r("const x=lo+200+i*350,y=850+Math.sin(i)*420","const x=lo+320+i*560,y=FH/2+Math.sin(i)*670");r("const x=lo+120+i*240;","const x=lo+190+i*382;")
r("%ZW),y=150+i*150,","%ZW),y=200+i*250,")
