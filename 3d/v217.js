/* ===== v217: 피드백 반영 — 고급 뽑기 천장 · 강화 실패 보정 · 던전 예상과 최고 기록 · 전투력 · 끝까지 이어지는 다음 할 일 · 돌아온 분 안내 ===== */
/* 확정 뽑기 (v220·v223): 정해진 횟수 안에 전설급 이상이 없으면 그 번째는 고급은 전설급 이상, 일반은 신화급 이상 확정. 고급 300번(P.pg)·일반 2000번(P.pgn), 드는 골드는 거의 같음. 눈송이·무료 뽑기도 같이 셈
   확정 때 등급 확률은 pgW */
const PITY=300,PITN=2000,pgT=pr=>pr?PITY-ttV('pit'):PITN,pgN=pr=>Math.max(0,Math.min((pr?PITY:PITN)-1,(pr?P.pg:P.pgn)|0));
const pgW=pr=>pr?[0,75,24,1]:[90,9,.9,.1],pgS=pr=>pr?'전설급 이상':'신화급 이상';/* 확정 때 확률(%): 신화·전설·종결·레전드종결. 평소 뽑기 확률은 그대로 */function pgG(pr){const w=pgW(pr);let r=rint(1000);for(let i=0;i<3;i++)if((r-=Math.round(w[i]*10))<0)return 6+i;return 9}
function pgRoll(n,pr){let c=pgN(pr),hit=0;const T=pgT(pr);const it=[];for(let i=0;i<n;i++){let q=roll(pr);if(q.g>=7)c=0;else if(++c>=T){q=mk(q.t,pgG(pr),q.b,q.l);c=0;hit=q.g}it.push(q)}return{it,c,hit}}
function pgSay(g){const t=setInterval(()=>{if(pulling)return;clearInterval(t);toast('👑 확정 뽑기! '+G[g]+' 장비를 받았어요',GC[g]);log('👑 확정 뽑기: '+G[g],GC[g])},300)}
function pgBar(pr){const T=pgT(pr),n=Math.min(pgN(pr),T-1),w=pgW(pr);return'<div class=pgb><div><span>👑 '+pgS(pr)+' 확정까지</span><b>'+(T-n).toLocaleString()+'번</b></div><i><u style="width:'+(n/T*100).toFixed(1)+'%"></u></i><div class=pgo><small>확정 때 나오는 확률</small>'+[3,2,1,0].filter(k=>w[k]).map(k=>'<span style="color:'+GC[6+k]+'">'+G[6+k]+' <b>'+w[k].toFixed(2)+'%</b></span>').join('')+'</div><small>'+T.toLocaleString()+'번 안에 전설급 이상이 안 나오면 '+T.toLocaleString()+'번째는 '+pgS(pr)+' 확정이에요. 전설급 이상이 나오면 다시 세요. 검, 도끼, 망치, 갑옷, 투구, 신발은 같은 확률로 나와요</small></div>'}
/* 강화: 그 단계에서 실패할 때마다 기본 확률의 5%씩 더함. 성공하면 그 단계만 처음으로. 연출 중에는 결과가 미리 보이지 않게 예전 값을 씀 */
const FBK=.05,fFb=e=>F.an&&F.an.from===e&&F.an.fb!=null?F.an.fb:Math.max(0,Math.min(999,(P.ffb&&P.ffb[e])|0)),fRb=i=>{const b=fRate(i);return b>=.95?b:Math.min(.95,b*(1+FBK*fFb(i.e))+(i.e>=15?ttV('hi')/100:0))},fPc=p=>+(p*100).toFixed(1)+'%';
function fFbSet(e,n){const a=P.ffb||(P.ffb={});if(n>0)a[e]=n;else delete a[e]}
/* 던전 예상: 전투력 × 치명타 × (기본 공격 + 낀 스킬)의 70%를 맞힌다고 보고 계산. 숫자는 스킬 한 번의 한 마리 기준 실측 배율(치명 65%) */
const SKX={u_burst:5,p3:21.8,w1:8.8,w2:15.7,w3:19.8,m1:5.5,m2:5.2,m3:32,a1:21.6,a2:12.4,a3:30.8,t1:9,t2:8.9,t3:14.8,f1:9.9,f2:4.5,f3:23.3,b1:8.8,b2:12.6,b3:10,b4:11.9,b5:24.7,b6:29.9,b7:38.1,b8:37.1,b9:67.3,b10:80.4,b11:126,b12:186.4};
function dgDps(){const w=WS[P.w?P.w.t:'검']||WS.검;let x=w.m/w.cd;for(const id of(P.sk&&P.sk.slots)||[])if(id&&SKM[id])x+=(SKX[id]||0)/1.65/SKM[id].cd;return CP()*(1+CRT())*x*.7}
const DGOK=1.2,dgR=n=>dgDps()*DGT[n-1]/DS[n-1].hp,dgCp=n=>Math.max(CP()+10,Math.ceil(CP()*DGOK/dgR(n)/10)*10);
/* 버티는 힘: 보스에게 몇 번 맞아야 쓰러지는지. 3번을 못 버티면 위험 (13단계부터는 최대 체력 비례라 따지지 않음) */const DGHT=3,dgHit=n=>n>=13?9:MHP()/Math.max(1,DS[n-1].atk-DEF()*.5),dgHpN=n=>Math.max(MHP()+10,Math.ceil(DGHT*(DS[n-1].atk-DEF()*.5)/10)*10),dgRdy=n=>dgR(n)>=DGOK&&dgHit(n)>=DGHT;
function dgTag(n){const r=dgR(n),a=r>=DGOK&&dgHit(n)<DGHT?['맞으면 위험','#ffab5e']:r>=4?['여유','#8fe39a']:r>=DGOK?['깰 만해요','#ffd34d']:r>=.7?['빠듯해요','#ffab5e']:['아직 멀어요','#ff8f8f'],b=(P.dgb&&P.dgb[n])||[];return'<br><b style="color:'+a[1]+';font-size:11px">'+a[0]+'</b>'+(b[0]>0?'<br><span class=dgr>⏱ '+b[0]+'초</span>':'')+(b[1]>0?'<br><span class=dgr>👥 '+b[1]+'초</span>':'')}
function dgHead(){const N=(P.tt.dmax||0)+1,c='⚔️ 내 전투력 <b>'+CP().toLocaleString()+'</b>';return'<div class=dgp>'+c+(N>DS.length?'':dgRdy(N)?' · '+ROM[N-1]+'단계를 깰 만해요':dgR(N)>=DGOK?'<br>'+ROM[N-1]+'단계는 공격은 충분하고 체력이 <b>'+dgHpN(N).toLocaleString()+'</b>쯤 필요해요':' · '+ROM[N-1]+'단계는 <b>'+dgCp(N).toLocaleString()+'</b>쯤 필요해요')+'</div>'}
function dgRec(n){if(typeof DG==='undefined'||!DG)return;const s=Math.round((DGT[n-1]-DG.t)*10)/10;if(!(s>0&&s<=DGT[n-1]))return;const k=DG.pt&&DG.pt.mem.length>1?1:0,a=P.dgb||(P.dgb={}),r=Array.isArray(a[n])?[+a[n][0]||0,+a[n][1]||0]:[0,0],o=r[k];if(o&&s>=o)return;r[k]=s;a[n]=r;if(o)setTimeout(()=>toast('⏱️ '+ROM[n-1]+'단계 최고 기록! '+o+'초 → '+s+'초','#9fe0ff'),1300)}
/* 왼쪽 위 전투력: 바뀌면 4초 동안 얼마나 올랐는지 같이 보임 */
const CPH={v:null,d:0,t:0};
function cpHud(){const n=performance.now(),c=CP();if(!F.busy&&!pulling){if(CPH.v!==null&&c!==CPH.v){CPH.d=(n<CPH.t?CPH.d:0)+c-CPH.v;CPH.t=n+4000}CPH.v=c}if(CPH.v===null)return;const on=n<CPH.t&&CPH.d;cx.textAlign='right';cx.font='bold 12px JGF,sans-serif';cx.fillStyle=on?(CPH.d>0?'#8fe39a':'#ff9b9b'):'#ffcf6a';cx.fillText('⚔️'+CPH.v.toLocaleString()+(on?(CPH.d>0?' ▲':' ▼')+Math.abs(CPH.d).toLocaleString():''),186,98);cx.textAlign='left'}
/* Lv 10 뒤에도 끝까지 이어지는 다음 할 일 (7 포인트 · 8 장비 · 9 던전 · 10 전투력 · 11 만렙 · 12 강화 · 13 Lv 5 · 14 체력 · 15 시련의 탑 · 16 수련) */
const GDP={t:0,v:null};
function gdPlan(){const n=performance.now();if(GDP.v&&n-GDP.t<900)return GDP.v;GDP.t=n;return GDP.v=gdPlan0()}
function gdPlan0(){const N=(P.tt.dmax||0)+1,R=(n,s)=>({n,s});if(P.lv<5)return R(13,'Lv 5 만들기');if(P.pts>=9)return R(7,'스탯 포인트 '+P.pts+'개 찍기');
 for(const i of P.inv||[])if(i&&P.lv>=(i.l||0)){const c=P[SL(i.t)];if(!c||iv(i)>iv(c))return R(8,'가방에 있는 더 좋은 '+i.t+' 끼기')}
 if(P.lv>=TWMN&&SRVD){twDay();const w=twS();if(w.l.some(x=>x<TWL&&(w.m|0)>=twCost(x)))return R(16,'시련의 탑에서 수련 올리기');if((w.t|0)>0&&(w.c|0)>0)return R(15,'시련의 탑 오르기 (입장권 '+w.t+'장)')}
 if(N<=DS.length)return dgRdy(N)?R(9,'던전 '+N+'단계 깨기'):dgR(N)>=DGOK?R(14,'최대 체력 '+dgHpN(N).toLocaleString()+' 만들기 (지금 '+MHP().toLocaleString()+')'):R(10,'전투력 '+dgCp(N).toLocaleString()+' 만들기 (지금 '+CP().toLocaleString()+')');
 if(P.lv<MAXLV)return R(11,'Lv '+MAXLV+' 만들기');if(P.w&&P.w.e<EMAX)return R(12,'무기 +'+(P.w.e+1)+' 강화하기');return R(0,'')}
const gdLbl=n=>n<7?GDG[n]:gdPlan().s;
function gdWay2(n){const fg=()=>({a:gdSel(ui===6?'#fgo':'#tpF')}),hunt=()=>pz()<0&&P.lv>=20?{w:{x:TPS[0][0],y:TPS[0][1]}}:gdHunt();if(n===7||n===8)return{a:gdSel('#tpB')};if(n===9||n===15||n===16)return gdWay(5);if(n===12||n===10&&!gdPoor()&&P.w.e<EMAX)return fg();return hunt()}
/* 3일 넘게 쉬다 온 사람: 긴 공지 대신 바뀐 것 3줄과 지금 할 일 1개 */
function rtAway(){const l=+P.lpd||+((__ld0||{}).svt)||0;return l>0?Date.now()-l:0}
function rtShow(next){const d=Math.floor(rtAway()/864e5);P.lpd=Date.now();if(d<3||P.lv<2)return false;const n=gdNext(),s=n?gdLbl(n):'';
 gdDlg('<h3>다시 오셨네요!<br>'+d+'일 만이에요</h3><div class=gl2><p><b>그동안 바뀐 것</b></p><p>· 화면을 2D와 3D 중에 고를 수 있어요. 설정에서 바꿔요</p><p>· 사냥터가 넓어지고 마을 건물 자리가 바뀌었어요. 이름표를 보고 찾아요</p><p>· 고급 뽑기 천장과 강화 실패 보정이 생겨서 운이 나빠도 강해져요</p>'+(s?'<p class=rtn><b>🎯 지금 할 일</b><br>'+esc(s)+'</p>':'')+'</div>',
  s?[['닫기',next],['바로 하기',()=>{next();let k=0;const t=setInterval(()=>{if(++k>80)return clearInterval(t);if(!GDRD||ui||gdOpen()||P.dead)return;clearInterval(t);if(P.tut&&P.tut.gx)gdGoal(1);GDA=0;gdAsk()},400)},1]]:[['알겠어요',next,1]]);return true}
setInterval(()=>{try{if(started&&P&&GDRD)P.lpd=Date.now()}catch(e){}},30000);
/* ===== 칭호 효과: 장착한 칭호 1개만. 숫자는 여기서만 바꾸면 됨 (%). 뽑기 확률을 바꾸는 효과는 두지 않고, 대신 천장을 앞당김 =====
   atk def hp 공격·방어·체력 | low 체력 20% 이하일 때 공격·방어 | dr 던전에서 받는 피해 감소 | fb 사냥터 보스에게 주는 피해 | bcd 보스 스킬 쿨타임 감소
   gold 사냥 골드 | slx 슬라임 경험치 배수 | abx 심연 경험치 | fg 강화 골드 감소 | big 강화 대박 배수 | hi +15부터 성공 확률(%p) | keep 실패해도 단계를 지킬 확률 | vip +5까지 보호권 무료
   tk 고급 뽑기 가격 감소 | pit 천장 앞당김(번) | buf 강화 물약 시간(초) | dl 쓰러졌을 때 골드 손실 50%→25% | pt 파티원 모두 공격(2명부터) | p4 4인 파티일 때 파티원 모두 공격 */
const TTP={'슬라임 학살자':{slx:3},'사냥의 달인':{atk:3},'보스 브레이커':{fb:10},'강화의 신':{fg:7},'행운의 주인공':{pit:30},'무패의 전사':{def:3},'종결자':{atk:8,def:8,hp:8},'던전의 정복자':{dr:6},'죽음의 문턱에서':{low:10},'억만장자':{gold:10},'파괴의 화신':{atk:5},'고독한 생존자':{buf:10},'행운은 내 편':{pit:15},'강철의 의지':{big:2},'심연의 탐험가':{abx:20},'불사의 전설':{dl:1},'최후의 종결자':{atk:10,def:10,hp:10},'한계 돌파':{hi:.5},'21강의 전설':{hi:1},'부서진 꿈':{keep:2},'파괴를 견딘 자':{keep:5},'보호권 VIP':{vip:1},'고급 수집가':{tk:3},'황금 손':{tk:6},'함께라서 강하다':{pt:3},'최강의 파티':{p4:6},'보스 스킬 수집가':{bcd:5},'보스 스킬 마스터':{bcd:10},'공허를 가른 자':{atk:10,def:10},'영원의 종결자':{atk:12,def:12},'종언을 넘어선 자':{atk:15,def:15,hp:15}};
const ttOf=k=>k>=0&&TT[k]&&TTP[TT[k].n]||null;
function ttV(q){const t=P&&P.tt;if(!t||!(t.eq>=0))return 0;const o=ttOf(t.eq);return o&&o[q]||0}
const ttLow=()=>{const v=ttV('low');return v&&P.hp<=MHP()*.2?v:0};
/* 파티 칭호는 같은 파티에서 가장 높은 것 하나만 (여러 명이 껴도 안 겹침) */
const TTPC={t:-1e9,v:0};
function ttPt(){if(!DG||!DG.pt||DG.pt.mem.length<2)return 0;const n=performance.now();if(n-TTPC.t<500)return TTPC.v;TTPC.t=n;let v=0;for(const m of DG.pt.mem){const me=m.p===(RM&&RM.me),o=me?null:pm_(m.p),k=me?P.tt.eq:o&&o.presence?+o.presence.tt:-1,e=Number.isInteger(k)?ttOf(k):null;if(e)v=Math.max(v,e.pt||0,DG.pt.mem.length>=4&&e.p4||0)}return TTPC.v=v}
const ttAtk=()=>(1+(ttV('atk')+ttLow()+ttPt())/100)*twM(0),ttDef=()=>(1+(ttV('def')+ttLow())/100)*twM(1),ttHp=()=>(1+ttV('hp')/100)*twM(2),ttXp=d=>d.n==='슬라임'?ttV('slx')||1:d.z===6?1+ttV('abx')/100:1;
function ttTxt(k){const e=ttOf(k);if(!e)return'';const o=[],a=e.atk,p='%';if(a&&e.hp)o.push('공격 · 방어 · 체력 +'+a+p);else if(a&&e.def)o.push('공격 · 방어 +'+a+p);else if(a)o.push('공격 +'+a+p);else if(e.def)o.push('방어 +'+e.def+p);
 const m={low:v=>'체력 20% 이하일 때 공격 · 방어 +'+v+p,dr:v=>'던전에서 받는 피해 -'+v+p,fb:v=>'사냥터 보스에게 주는 피해 +'+v+p,bcd:v=>'보스 스킬 쿨타임 -'+v+p,gold:v=>'사냥 골드 +'+v+p,slx:v=>'슬라임 경험치 '+v+'배',abx:v=>'심연 지역 경험치 +'+v+p,fg:v=>'강화 골드 -'+v+p,big:v=>'강화 크리티컬 확률 '+v+'배',hi:v=>'+15부터 강화 성공 확률 +'+v+'%p',keep:v=>'강화에 실패해도 '+v+'% 확률로 단계 유지',vip:()=>'+5까지 강화할 때 보호권 무료',tk:v=>'고급 뽑기 가격 -'+v+p,pit:v=>'고급 뽑기 천장 '+v+'번 앞당김',buf:v=>'강화 물약 '+v+'초 더 지속',dl:()=>'사냥터에서 쓰러질 때 골드 손실 50% → 25%',pt:v=>'파티 던전에서 파티원 모두 공격 +'+v+p,p4:v=>'4인 파티 던전에서 파티원 모두 공격 +'+v+p};
 for(const q in m)if(e[q])o.push(m[q](e[q]));return o.join(' · ')}
const ttEff=k=>{const s=ttTxt(k);return'<p style="margin:4px 0">효과: <b style="color:'+(s?'#8fe39a':'#99a')+'">'+(s||'없음 (이름표만)')+'</b></p>'};
