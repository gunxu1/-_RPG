/* ===== v218: 시련의 탑 — 하루 3번(3일치까지 모임), 5층 묶음부터 다시 시작, 날마다 바뀌는 규칙 1개, 재료로 수련을 올림(실패 없음) =====
   P.tw = {f 최고 층, t 입장권, c 오늘 더 받을 수 있는 재료, m 재료, d 받은 날, l:[공격,방어,체력] 수련 단계} */
const TWT=3,TWC=100,TWD=3,TWL=50,TWS=180,TWB=30,TWMN=10;
const TWR=[['성급한 보스','보스가 빠르지만 체력이 적어요',{bsp:1.5,bhp:.65}],['주먹의 날','기본 공격 피해 2배, 스킬 피해 절반',{dm:(m,s)=>s?.5:2}],['스킬의 날','스킬 피해 1.6배, 기본 공격 피해 절반',{dm:(m,s)=>s?1.6:.5}],['떼로 몰려와요','몬스터가 2배로 많고 체력은 절반',{cnt:2,mhp:.5}],['위험한 적','적 공격 1.5배, 대신 제한 시간 +40초',{atk:1.5,tm:40}],['회복의 탑','층을 깰 때마다 체력 25% 회복, 적 공격 1.3배',{heal:.25,atk:1.3}],['벼랑 끝','내 체력이 절반 아래면 주는 피해 1.7배',{dm:()=>P.hp<MHP()*.5?1.7:1}],['느린 거인','적이 느리지만 체력이 1.3배',{sp:.6,bhp:1.3,mhp:1.3}],['달아오르는 몸','2초마다 주는 피해 +1% (최대 +80%)',{dm:()=>1+Math.min(.8,(DG.tw.el||0)/200)}],['시간 사냥','130초로 시작, 몬스터를 잡으면 +2초, 보스는 +8초',{tm:-50,kt:2}],['기습','체력이 가득 찬 적에게 주는 피해 3배',{dm:m=>m.hp>=m.mhp?3:1}],['마무리','체력이 30% 아래인 적에게 주는 피해 2.5배',{dm:m=>m.hp<m.mhp*.3?2.5:1}],['성난 보스','보스 공격 1.5배, 보스 체력 0.6배',{batk:1.5,bhp:.6}],['단단한 몸','적 공격 0.6배, 적 체력 1.3배',{atk:.6,bhp:1.3,mhp:1.3}],['보스 사냥꾼','보스에게 주는 피해 1.5배, 몬스터 체력 1.5배',{dm:m=>m.boss?1.5:1,mhp:1.5}]];
let TWE=null;
function twS(){let w=P.tw;if(!w||typeof w!=='object'){P.tw={f:0,t:0,c:0,m:0,d:'',l:[0,0,0]};w=P.tw}if(!Array.isArray(w.l))w.l=[0,0,0];return w}
/* 서버 날짜(오전 9시 기준)로 입장권과 재료 한도를 채움. 쉬다 와도 3일치까지 모임 */
function twDay(){if(!P||!SRVD)return;const w=twS(),t=dayNow();if(w.d===t)return;if(w.d&&w.d>t){if(SRV)w.d=t;return}const n=w.d?Math.max(1,Math.min(TWD,Math.round((Date.parse(t)-Date.parse(w.d))/864e5))):1;w.t=Math.min(TWT*TWD,(w.t|0)+TWT*n);w.c=Math.min(TWC*TWD,(w.c|0)+TWC*n);w.d=t;save()}
const twRule=()=>TWR[Math.floor(Date.parse(dayNow())/864e5)%TWR.length];
function twM(i){const w=typeof P!=='undefined'&&P&&P.tw,l=w&&w.l;return 1+Math.max(0,Math.min(50,(l&&l[i])|0))*.005}
const twCost=l=>Math.round(8+1.3*l),twHp=f=>1500*Math.pow(1.03,f-1),twAk=f=>22*Math.pow(twHp(f)/1500,.5),twTh=f=>Math.floor((f-1)/5)%12+1,twSt=()=>Math.floor((twS().f|0)/5)*5+1;
function twGive(n){if(mcNoRw())return 0;const w=twS(),g=Math.max(0,Math.min(n,w.c|0));w.m=(w.m|0)+g;w.c-=g;if(DG&&DG.tw)DG.tw.g+=g;return g}
function twUp(i){i=i|0;if(!(i>=0&&i<3))return;const w=twS(),l=w.l[i]|0;if(l>=TWL)return;const c=twCost(l);if((w.m|0)<c){toast('수련의 조각이 '+(c-(w.m|0))+'개 모자라요','#ffb3b3');return}w.m-=c;w.l[i]=l+1;P.hp=Math.min(P.hp,MHP());GDP.v=null;snd(880,.15,'triangle',.08);snd(1320,.2,'triangle',.06);save();tck();dgRen()}
function twTab(k){PTY.tab=k?1:0;TWE=null;const b=$('dgmb');b._h='';dgRen();const e=b.querySelector('.pls');if(e)e.scrollTop=0}
function twIn(){if(DG||!started||PTY.me)return;const o=mxG();if(o.ab){toast('⛔ 관리자가 보상을 정지해서 들어갈 수 없어요','#ffb3b3');return}if(MC.block){toast('🤖 자동사냥 확인을 먼저 통과해 주세요','#ffb3b3');mcStart('시련의 탑 입장 전 확인');return}if(P.lv<TWMN){toast('시련의 탑은 Lv '+TWMN+'부터 들어갈 수 있어요','#ffb3b3');return}
 twDay();const w=twS();if(!((w.t|0)>0)){toast(SRVD?'오늘 입장권을 다 썼어요. 매일 오전 9시에 '+TWT+'장 받아요':'서버 시간을 확인하고 있어요. 잠시 뒤에 다시 눌러 주세요','#ffd34d');return}
 dgClose();if(PR.on)prOut();w.t--;const f=twSt(),R=twRule();ZG[DZ]=1;DG={st:twTh(f),t:TWS+(R[2].tm||0),ph:'b',bt:2,rx:P.x,ry:P.y,pt:null,tw:{f,s:f,n:0,g:0,el:0,b:0,R:R[2]}};P.dead=0;P.x=DX+200;P.y=500;P.hp=MHP();ui=0;ren();for(const k in keys)keys[k]=0;
 big={s:'🗼 시련의 탑 '+f+'층',c:'#9fe0ff',t:2.5};fl={c:'#2a5a8a',t:.4};snd(70,.8,'sawtooth',.12);log('🗼 오늘의 규칙: '+R[0]+' · '+R[1],'#9fe0ff');toast('📜 '+R[0]+': '+R[1],'#9fe0ff');save(1)}
function twSpawn(){HZ=[];const T=DG.tw,f=T.f,R=T.R,n=twTh(f),bo=f%5===0,H=twHp(f),A=twAk(f)*(R.atk||1);DG.st=n;
 if(bo){const S=DS[n-1],h=Math.round(H*(R.bhp||1)),d={n:S.n,e:S.e,z:DZ,hp:h,atk:Math.round(A*(R.batk||1)),sp:S.sp*(R.bsp||1)*(R.sp||1),xp:0,g:0,b:1},m=spawn(d);
  Object.assign(m,{hp:h,mhp:h,dg:1,r:40+n*2,n,ph:n===12?1:0,si:(n>=10?[2.3,2.1,2][n-10]:Math.max(2.2,4.2-n*.2))/(R.bsp||1),ski:0,ar:170+n*12,wt0:Math.max(.55,1-n*.05),dbl:n>=7,sum:0,sumt:0,ap:1,st:2});m.x=DX+Math.max(150,Math.min(850,P.x-DX+(P.x-DX<500?330:-330)));m.y=500;Ms.push(m)}
 else{const pool=D.filter(q=>q.z===Math.min(7,n-1)),c=6*(R.cnt||1);for(let i=0;i<c;i++){const b=pool[(i+f)%pool.length],m=spawn(Object.assign({},b,{z:DZ,g:0,xp:0,atk:Math.max(1,Math.round(A*.4)),sp:b.sp*(R.sp||1)}));let x,y,k=0;do{x=DX+rnd(120,880);y=rnd(150,850)}while(Math.hypot(x-P.x,y-P.y)<170&&++k<20);m.x=x;m.y=y;m.hp=m.mhp=Math.max(1,Math.round(H*.1*(R.mhp||1)));m.dg=1;m.ap=1;Ms.push(m)}}
 DG.ph='f';big={s:'🗼 '+f+'층'+(bo?' · '+DS[n-1].n:''),c:bo?'#ff9b6a':'#9fe0ff',t:1.4};if(bo){shake=.25;snd(60,.7,'sawtooth',.12)}}
/* 참여 재료: 한 층을 깨거나 60초 버티면 한 번 */
function twBase(){const T=DG.tw;if(T.b)return;T.b=1;twGive(TWB)}
function twUpd(dt){const T=DG.tw;if(DG.ph==='b'){DG.bt-=dt;if(DG.bt<=0)twSpawn();return}hzUpd(dt);if(!DG)return;DG.t-=dt;T.el+=dt;if(T.el>=60)twBase();
 const L=Ms.filter(m=>m.dg&&!m.dead),bs=L.find(m=>m.boss);
 if(!L.length){const w=twS(),f=T.f,bo=f%5===0,nw=f>(w.f|0);T.n++;twBase();let g=0;if(nw&&!mcNoRw()){w.f=f;g=twGive(bo?6:2)}if(T.R.heal)P.hp=Math.min(MHP(),P.hp+MHP()*T.R.heal);if(T.R.kt&&bo)DG.t=Math.min(TWS,DG.t+6);HZ=[];Ms=Ms.filter(m=>!m.dg||m.dead&&m.dth>0);T.f=f+1;DG.ph='b';DG.bt=bo?1.6:.7;if(bo)P.hp=Math.min(MHP(),P.hp+MHP()*.3);
  big={s:f+'층 통과!'+(nw&&g?'  🔹+'+g:''),c:nw?'#ffd34d':'#9fe0ff',t:1.2};[523,659,784].forEach((q,i)=>setTimeout(()=>snd(q,.18,'triangle',.07),i*70));if(nw||bo)save();return}
 if(bs&&bs.n>=5&&!bs.enr&&bs.hp<bs.mhp*.5){bs.enr=1;bs.d.sp*=1.3;bs.d.atk=Math.round(bs.d.atk*1.2);bs.si*=.75;big={s:'🔥 '+bs.d.n+' 광폭화!',c:'#f33',t:1.6};shake=.4}
 if(DG.t<=0)twEnd(0,'시간 끝')}
function twDm(m,d){const R=DG.tw.R;return R.dm?Math.max(1,Math.round(d*R.dm(m,!!(CURSK||HSK)))):d}
function twKill(m){const T=DG.tw;if(T.R.kt)DG.t=Math.min(TWS,DG.t+T.R.kt)}
function twEnd(ok,why){if(!DG||!DG.tw)return;const T=DG.tw;P.dead=0;HZ=[];Ms=Ms.filter(m=>!m.dg);P.x=DG.rx;P.y=DG.ry;P.hp=MHP();DG=null;TWE={w:why||'',s:T.s,e:T.f-1,n:T.n,g:T.g};log('🗼 시련의 탑: '+(T.n?T.s+'층부터 '+(T.f-1)+'층까지 통과':'통과한 층 없음')+' · 수련의 조각 +'+T.g,'#9fe0ff');save();
 setTimeout(()=>{if(DG||ui||!started||(typeof CIN!=='undefined'&&CIN))return;PTY.tab=1;$('dgmb')._h='';dgOpen();const e=$('dgmb').querySelector('.pls');if(e)e.scrollTop=0},900)}
function twTabs(){const w=twS(),n=P.lv>=TWMN?w.t|0:0;return'<div class=twt><button class="'+(PTY.tab?'':'on')+'" onclick="twTab(0)">🏰 종결의 던전</button><button class="'+(PTY.tab?'on':'')+'" onclick="twTab(1)">🗼 시련의 탑'+(n?' <b>'+n+'</b>':'')+'</button></div>'}
function twHtml(){twDay();const w=twS(),R=twRule(),s=twSt(),bs=s+4,n=twTh(s),lk=P.lv<TWMN,E=TWE,N=['⚔️ 공격','🛡️ 방어','❤️ 체력'],full=w.l.every(x=>x>=TWL);let h='';
 if(E)h+='<div class=twe><b>'+(E.n?E.s+'층 → '+E.e+'층 통과':'이번에는 통과한 층이 없어요')+'</b><span>'+(E.w==='사망'?'쓰러졌어요':E.w==='포기'?'나왔어요':E.w||'')+' · 수련의 조각 <b>+'+E.g+'</b></span></div>';
 h+='<div class=twh><div><small>최고 기록</small><b>'+(w.f|0)+'층</b></div><div><small>입장권</small><b>'+(w.t|0)+'장</b></div><div><small>수련의 조각</small><b>🔹'+(w.m|0)+'</b></div></div>'+
 '<div class=twr><small>📜 오늘의 규칙</small><b>'+R[0]+'</b><span>'+R[1]+'</span></div>'+
 '<div class=twf>'+[4,3,2,1,0].map(k=>{const f=s+k,b=f%5===0;return'<div class="'+(b?'b ':'')+(f<=(w.f|0)?'c':'')+'"><span>'+f+'층</span><b>'+(b?DS[n-1].e+' '+DS[n-1].n:'몬스터')+'</b><i>'+(f<=(w.f|0)?'통과':'🔹'+(b?6:2))+'</i></div>'}).join('')+'</div>'+
 '<button class=twg onclick="twIn()"'+(lk||!((w.t|0)>0)||PTY.me?' disabled':'')+'>'+(lk?'Lv '+TWMN+'부터 들어갈 수 있어요':PTY.me?'파티에서 나온 뒤 들어갈 수 있어요':(w.t|0)>0?s+'층부터 오르기':'오늘은 다 올랐어요 · 오전 9시에 '+TWT+'장')+'</button>'+
 '<p class=twn>'+(TWS+(R[2].tm||0))+'초 동안 오를 수 있는 데까지 올라요. 한 층을 깨거나 60초 버티면 조각 '+TWB+'개를 받아요. 오늘 더 받을 수 있는 조각은 <b>'+(w.c|0)+'개</b>예요.</p>'+
 '<div class=twv><b>💪 수련</b> <small>실패하거나 내려가지 않아요. 항상 적용돼요</small>'+N.map((t,i)=>{const l=w.l[i]|0,c=twCost(l);return'<div class=twl><span>'+t+'<b>+'+(l*.5).toFixed(1)+'%</b></span><i><u style="width:'+l/TWL*100+'%"></u></i><button onclick="twUp('+i+')"'+(l>=TWL||(w.m|0)<c?' disabled':'')+'>'+(l>=TWL?'최대':'+0.5%<br>🔹'+c)+'</button></div>'}).join('')+(full?'<p class=twn>수련을 모두 끝냈어요!</p>':'')+'</div>'+
 '<p class=twn>입장권은 매일 오전 9시에 '+TWT+'장, 최대 '+TWT*TWD+'장까지 모여요. 조각 한도도 같이 모여서 며칠 쉬다 와도 따라잡을 수 있어요.</p>';return h}
