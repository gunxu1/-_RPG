/* ===== 펫 대격돌: 규칙 (그림·화면 없음). 저장할 수 있게 상태는 모두 단순한 값 ===== */
const TFC=(()=>{
const SP={g:['흙친구','🥔','#c98d4e'],y:['대나무숲','🎋','#6cc04a'],k:['응원단','🚩','#ff6a5a'],d:['코인단','🪙','#ffc93a'],o:['오목판','⚫','#a9b4c8'],m:['포자단','🍄','#d86ae8']};
const RO={W:['전사','⚔️','#ff7a5a'],T:['수호자','🛡️','#6aa8ff'],A:['궁수','🏹','#8fe06a'],M:['마법사','🔮','#b58aff'],S:['자객','🗡️','#ff5a9a'],P:['사제','✨','#ffe58a']};
const BP=[2,3,5];/* 시너지 단계 */
const SV={g:[20,35,60],y:[2,3.5,6],k:[10,18,35],d:[10,22,45],dg:[1,2,4],o:[120,220,450],m:[.8,1.5,3],W:[15,30,60],Wv:[10,15,25],T:[25,50,110],A:[4,7,13],M:[25,50,110],S:[15,30,60],Sd:[10,25,60],P:[8,16,35]};
const TD={g:v=>`감자욱들이 전투를 시작할 때 최대 체력의 ${v}% 보호막을 얻어요`,y:v=>`용바오들이 매초 최대 체력의 ${v}%를 회복해요`,k:v=>`모든 아군의 공격 속도 +${v}%`,d:(v,i)=>`도지들의 피해량 +${v}%. 이기면 골드 +${SV.dg[i]}`,o:v=>`오목재훈들의 다섯 번째 공격마다 공격력의 ${v}%만큼 막을 수 없는 피해`,m:v=>`버섯재형들에게 맞은 적은 3초 동안 매초 최대 체력의 ${v}% 피해를 입어요`,W:(v,i)=>`전사의 공격력 +${v}%, 준 피해의 ${SV.Wv[i]}% 회복`,T:v=>`수호자의 방어력·마법 저항력 +${v}. 다른 아군은 3분의 1만큼`,A:v=>`궁수가 공격할 때마다 공격 속도 +${v}% (10번까지)`,M:v=>`마법사의 주문력 +${v}`,S:(v,i)=>`자객의 치명타 확률 +${v}%, 치명타 피해 +${SV.Sd[i]}%`,P:v=>`모든 아군이 마나 ${v}을 더 갖고 시작해요`};
/* 유닛: 이름, 종, 역할, 값, 마나[처음,최대], 스킬{종류,이름,값[1★,2★,3★]…} */
const U0=[
['gT','흙투성이 감자욱','g','T',1,[30,70],{k:'sh',n:'흙 갑옷',v:[260,360,520],r:1,d:[70,105,160]}],
['gP','새싹 감자욱','g','P',1,[20,60],{k:'hl',n:'새싹 주스',v:[220,320,490],c:1}],
['yW','주먹 용바오','y','W',1,[0,50],{k:'sm',n:'대나무 휘두르기',v:[190,285,430],st:.5}],
['kA','새총 끼르새','k','A',1,[0,60],{k:'ml',n:'씨앗 세 발',v:[95,140,215],c:3}],
['dS','소매치기 도지','d','S',1,[0,50],{k:'sm',n:'슬쩍 베기',v:[210,315,480],st:0}],
['oM','초보 오목재훈','o','M',1,[0,60],{k:'ln',n:'한 줄 긋기',v:[240,360,540]}],
['mM','포자 버섯재형','m','M',1,[10,65],{k:'ao',n:'포자 뿌리기',v:[215,320,480],r:1}],
['mP','약초 버섯재형','m','P',1,[20,65],{k:'hl',n:'약초 달이기',v:[120,175,270],c:2}],
['gW','삽질 감자욱','g','W',2,[0,60],{k:'ao',n:'삽으로 내리치기',v:[250,375,560],r:1,st:.6,me:1}],
['yP','찻집 용바오','y','P',2,[30,80],{k:'hs',n:'따뜻한 차',v:[140,205,320],c:3}],
['yA','대포 용바오','y','A',2,[0,70],{k:'ao',n:'죽순 대포',v:[320,480,720],r:1}],
['kM','폭풍 끼르새','k','M',2,[0,60],{k:'ch',n:'돌풍 부르기',v:[150,225,340],c:4}],
['dA','동전 던지기 도지','d','A',2,[0,50],{k:'ml',n:'동전 다섯 닢',v:[85,125,195],c:5}],
['oT','바둑판 오목재훈','o','T',2,[40,90],{k:'sh',n:'판 세우기',v:[360,500,740],r:1,d:[80,120,180],st:1.2}],
['oS','묘수 오목재훈','o','S',2,[0,45],{k:'sm',n:'급소 찌르기',v:[235,350,530],st:0}],
['gM','지진 감자욱','g','M',3,[30,90],{k:'ao',n:'우르르 지진',v:[250,375,600],r:2,st:1}],
['yT','먹보 용바오','y','T',3,[40,85],{k:'eat',n:'폭풍 먹방',v:[600,880,1400],d:[210,315,500]}],
['kS','급강하 끼르새','k','S',3,[0,50],{k:'ds',n:'하늘에서 콕',v:[270,405,650]}],
['dW','용병 도지','d','W',3,[0,60],{k:'sp',n:'빙글 칼춤',v:[95,142,230],r:1,c:6}],
['oA','돌팔매 오목재훈','o','A',3,[0,65],{k:'ln',n:'검은 돌 흰 돌',v:[340,510,820]}],
['mS','독침 버섯재형','m','S',3,[0,45],{k:'ps',n:'독침',v:[300,450,720]}],
['mT','팽이 버섯재형','m','T',3,[30,80],{k:'sp',n:'팽이 돌기',v:[60,90,145],r:1,c:6,sh:[260,380,600]}],
['gS','두더지 감자욱','g','S',4,[0,60],{k:'ds',n:'땅속 기습',v:[330,495,1200],st:1.2,r:1}],
['kP','응원단장 끼르새','k','P',4,[30,90],{k:'as',n:'다 같이 외쳐',v:[35,50,110],h:[200,300,700]}],
['dT','금고 도지','d','T',4,[50,110],{k:'sh',n:'금고 문 닫기',v:[750,1100,2600],r:2,d:[200,300,700],st:1.2}],
['oW','다섯줄 오목재훈','o','W',4,[0,60],{k:'ln',n:'오목 완성',v:[560,840,2300],st:1}],
['mA','폭죽 버섯재형','m','A',4,[0,70],{k:'ml',n:'버섯 폭죽',v:[170,255,650],c:7,r:1}],
['yM','신선 용바오','y','M',5,[40,110],{k:'mt',n:'대나무 숲이 내린다',v:[290,435,1800],c:7,st:.5}],
['kW','태양 끼르새','k','W',5,[30,70],{k:'nv',n:'작은 태양',v:[520,780,3200],r:2,st:1}],
['dP','황금신 도지','d','P',5,[40,110],{k:'gd',n:'황금 비',v:[380,570,2300],h:[380,570,2300]}]];
const RB={W:[740,60,.75,45,1],T:[820,50,.65,55,1],A:[480,55,.75,20,4],M:[500,40,.7,20,4],S:[560,52,.78,28,1],P:[550,40,.7,25,3]},CH=[1,1.1,1.22,1.42,1.65],CA=[1,1.08,1.18,1.32,1.5];
const U={};for(const [id,n,sp,ro,c,mn,ab] of U0){const b=RB[ro];U[id]={id,n,sp,ro,c,mn,ab,hp:Math.round(b[0]*CH[c-1]/10)*10,ad:Math.round(b[1]*CA[c-1]),as:b[2],ar:b[3],mr:b[3],rg:b[4]}}
const IDS=Object.keys(U),BYC=[0,1,2,3,4,5].map(c=>IDS.filter(i=>U[i].c===c));
/* 몬스터 (게임에 있는 모습을 그대로 씀) */
const MO={s:['슬라임',420,28,.6,10,1,.8],w:['야생 늑대',620,42,.75,20,1,.85],g:['골렘',1900,85,.55,45,1,.9],o:['오우거',2500,120,.6,45,1,.95],d:['화염 드래곤',5200,170,.7,60,2,1.15],q:['고대의 수호자',4200,150,.65,60,1,1],b:['타락한 용',9000,260,.75,80,2,1.3]};
const PV={'1-1':[['s',4,2],['s',4,4]],'1-2':[['s',4,2],['s',4,4],['s',5,3]],'1-3':[['w',4,2],['w',4,4],['s',5,3]],2:[['g',4,2],['g',4,4],['w',5,3]],3:[['w',4,1],['w',4,2],['w',4,3],['w',4,4],['w',4,5],['o',5,3]],4:[['o',4,2],['o',4,4],['q',5,3]],5:[['d',5,3]],6:[['q',4,2],['q',4,4],['d',5,3]],7:[['b',5,3]]};
/* 재료와 완성품 */
const CP={a:['목검','🗡️',{ad:10}],b:['새총','🏹',{as:10}],p:['유리구슬','🔮',{ap:10}],m:['이슬','💧',{mn:15}],d:['나무 방패','🛡️',{df:20}],h:['도토리','🌰',{hp:150}]};
const IT={aa:['왕대검','⚔️','공격력이 크게 올라요',{ad:55}],ab:['연발 새총','🎯','공격할 때마다 공격력 +3% (15번까지)',{ad:15,as:20,ramp:3}],ap:['흡혈 송곳니','🦷','준 피해의 20%를 회복해요',{ad:15,ap:20,vp:20}],am:['번개 창','🔱','공격할 때마다 마나 +6',{ad:20,mn:15,am:6}],ad:['불사조 깃털','🪶','한 번 쓰러지면 체력 40%로 다시 일어나요',{ad:10,df:20,rv:1}],ah:['거인 사냥꾼','🪓','체력이 1,800보다 많은 적에게 피해 +25%',{ad:20,hp:150,gs:25}],
bb:['바람 활','🌪️','공격 속도가 크게 오르고 사거리 +1',{as:50,rg:1}],bp:['광란의 지팡이','🌀','공격할 때마다 공격 속도 +5% (끝없이)',{as:15,ap:10,fr:5}],bm:['전기 목걸이','⚡','세 번째 공격마다 적 4명에게 번개',{as:20,mn:15,zp:1}],bd:['버티는 힘','💪','맞거나 때릴 때 공격력·주문력 +2% (25번까지)',{as:15,df:20,ti:1}],bh:['포도당 사탕','🍬','매초 최대 체력의 2.5% 회복',{as:15,hp:200,rg_:2.5}],
pp:['대마법사 모자','🎩','주문력이 크게 올라요',{ap:75}],pm:['자라는 책','📖','4초마다 주문력 +20',{ap:20,mn:15,gr:20}],pd:['수정 방패','💠','체력이 40% 아래로 내려가면 큰 보호막',{ap:20,df:25,cs:1}],ph:['불씨 목걸이','🔥','스킬에 맞은 적이 4초 동안 타요. 회복도 절반',{ap:25,hp:150,bn:1}],
mm:['맑은 샘물','⛲','마나 40을 갖고 시작하고 매초 마나 +2',{mn:40,mr_:2}],md:['얼음 심장','🧊','주변 2칸 적의 공격 속도 -25%',{mn:15,df:45,ic:1}],mh:['구원의 종','🔔','체력이 50% 아래가 되면 주변 아군을 20% 회복',{mn:15,hp:250,rd:1}],
dd:['가시 갑옷','🌵','기본 공격을 맞으면 주변 적에게 피해',{df:70,th:1}],dh:['태양 망토','☀️','주변 2칸 적을 계속 태워요',{df:25,hp:300,sf:1}],hh:['황금 도토리','🏆','체력이 크게 늘어요',{hp:750}]};
const CK=Object.keys(CP),mix=(x,y)=>IT[x+y]?x+y:IT[y+x]?y+x:null,isC=i=>i.length===1,itn=i=>isC(i)?CP[i]:IT[i],ist=i=>isC(i)?CP[i][2]:IT[i][3];
/* 증강. t: 나오는 때(0 언제나, 2 후반만) */
const AU={gold:['두둑한 주머니','💰',(p,G)=>`지금 골드 +${[14,22,36][aN(G)]}`,(p,G)=>{p.g+=[14,22,36][aN(G)]}],int:['복리 통장','🏦',()=>'이자를 7골드까지 받아요. 지금 골드 +6',p=>{p.g+=6}],xp:['공부벌레','📚',(p,G)=>`지금 경험치 +${[8,16,30][aN(G)]}`,(p,G)=>addXp(p,[8,16,30][aN(G)])],roll:['공짜 구경','🎲',()=>'라운드마다 상점 새로고침 2번이 공짜예요',p=>{p.fr=2}],
comp:['재료 상자','📦',(p,G)=>`재료 ${2+aN(G)}개`,(p,G)=>{for(let i=0;i<2+aN(G);i++)p.it.push(pick(G,CK))}],item:['완성품 상자','🎁',(p,G)=>`완성 아이템 ${aN(G)>1?2:1}개`,(p,G)=>{for(let i=0;i<(aN(G)>1?2:1);i++)p.it.push(pick(G,Object.keys(IT)))}],
df:['함께 단단하게','🧱',()=>'모든 아군의 방어력·마법 저항력 +25',0],pw:['함께 세게','🔥',()=>'모든 아군의 공격력 +14%, 주문력 +14',0],sp:['함께 빠르게','💨',()=>'모든 아군의 공격 속도 +14%',0],hp:['쑥쑥 자라기','🌱',()=>'모든 아군의 체력 +12%',0],vp:['든든한 간식','🍖',()=>'모든 아군이 준 피해의 10%를 회복해요',0],mn:['기분 좋은 출발','🎺',()=>'모든 아군이 마나 15를 더 갖고 시작해요',0],lo:['끝까지 버티기','🫂',()=>'체력이 절반보다 적은 아군은 피해를 20% 덜 받아요',0],
sq:['한 자리 더','➕',()=>'펫을 한 마리 더 놓을 수 있어요',0,2],heal:['회복 물약','🧪',()=>'내 체력 +20',p=>{p.hp=Math.min(100,p.hp+20)}],pal:['든든한 친구','🤝',(p,G)=>`${aN(G)+2}골드짜리 ★★ 펫 한 마리`,(p,G)=>{const u=pick(G,BYC[aN(G)+2]);give(G,p,u,2)}]};
for(const k in SP)AU['e'+k]=[SP[k][0]+' 표식',SP[k][1],()=>`${SP[k][0]} 시너지 +1`,0];for(const k in RO)AU['e'+k]=[RO[k][0]+' 표식',RO[k][1],()=>`${RO[k][0]} 시너지 +1`,0];
const aN=G=>Math.max(0,Math.min(2,G.st-2));
const ODD={1:[100,0,0,0,0],2:[100,0,0,0,0],3:[75,25,0,0,0],4:[55,30,15,0,0],5:[45,33,20,2,0],6:[30,40,25,5,0],7:[19,30,40,10,1],8:[17,24,32,24,3],9:[15,18,25,30,12]},XPN={2:6,3:10,4:20,5:36,6:48,7:76,8:84},PC=[0,27,22,17,10,9],MAXL=9;
/* 씨앗이 있는 난수 */
function R(G){G.sd=(G.sd+0x6D2B79F5)|0;let t=Math.imul(G.sd^G.sd>>>15,1|G.sd);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}
const pick=(G,a)=>a[Math.floor(R(G)*a.length)],shuf=(G,a)=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(R(G)*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const BN=['밭 갈던 농부','대숲 도사','깃발 든 참새','동전 수집가','바둑 두는 곰','버섯 박사','잠꾸러기 기사','떡볶이 대장','달빛 여우','번개 두더지'];
function create(seed,name){const G={v:1,sd:seed|0,st:1,rd:1,ph:'plan',uid:1,pool:{},pl:[],lastV:{}};for(const i of IDS)G.pool[i]=PC[U[i].c];const nm=shuf(G,BN.slice());for(let i=0;i<8;i++){const p={i,n:i?nm[i-1]:name||'나',bot:i?1:0,hp:100,g:3,lv:2,xp:0,sk:0,bd:[],bn:Array(9).fill(null),shop:[],lock:0,it:[],au:[],fr:0,fl:0,pos:0,dm:0};if(i){p.ls=pick(G,Object.keys(SP));p.lr=pick(G,Object.keys(RO));p.gr=.4+R(G)*.6;p.sl=[0,.1,.2,.3,.4,.5,.55][i-1]}/* sl: 살 만한 펫을 놓치는 비율. 컴퓨터마다 실력이 다름 */G.pl.push(p);give(G,p,pick(G,BYC[1]),1);roll(G,p)}return G}
const all=p=>p.bd.concat(p.bn.filter(Boolean)),worth=u=>{const n=3**(u.s-1),c=U[u.u].c;return u.s>1&&c>1?n*c-1:n*c};
const cap=p=>p.lv+(p.au.includes('sq')?1:0);
function give(G,p,u,s){const i=p.bn.indexOf(null);G.pool[u]=Math.max(0,G.pool[u]-3**(s-1));const o={id:G.uid++,u,s,it:[]};if(i<0){const a=all(p).filter(q=>q.u===u&&q.s===s);if(a.length>=2){merge2(p,a.concat(o));return o}p.g+=worth(o);G.pool[u]+=3**(s-1);return null}p.bn[i]=o;merge(p);return o}
function merge2(p,L){L.sort((a,b)=>(p.bd.includes(b)-p.bd.includes(a))||b.it.length-a.it.length);const [k,...x]=L.slice(0,3);k.s++;for(const o of x){for(const i of o.it){if(k.it.length<3)k.it.push(i);else p.it.push(i)}let j=p.bd.indexOf(o);if(j>=0)p.bd.splice(j,1);j=p.bn.indexOf(o);if(j>=0)p.bn[j]=null}fixIt(p,k);p.mg=k.id;return k}
function fixIt(p,k){for(let i=0;i<k.it.length;i++)for(let j=i+1;j<k.it.length;j++)if(isC(k.it[i])&&isC(k.it[j])){const m=mix(k.it[i],k.it[j]);k.it.splice(j,1);k.it[i]=m;i=-1;break}}
function merge(p){for(;;){const c={};let hit=0;for(const o of all(p)){if(o.s>2)continue;const k=o.u+o.s;(c[k]=c[k]||[]).push(o);if(c[k].length===3){merge2(p,c[k]);hit=1;break}}if(!hit)return}}
function draw1(G,p){const o=ODD[p.lv];let r=R(G)*100,c=1;for(let i=0;i<5;i++){if(r<o[i]){c=i+1;break}r-=o[i]}let L=BYC[c].filter(i=>G.pool[i]>0),n=L.reduce((a,i)=>a+G.pool[i],0);if(!n){L=IDS.filter(i=>G.pool[i]>0&&U[i].c<=c+1);n=L.reduce((a,i)=>a+G.pool[i],0);if(!n)return null}let q=R(G)*n;for(const i of L){q-=G.pool[i];if(q<0)return i}return L[0]}
function roll(G,p){for(const i of p.shop)if(i)G.pool[i]++;p.shop=[];for(let i=0;i<5;i++){const u=draw1(G,p);if(u)G.pool[u]--;p.shop.push(u)}}
function reroll(G,p){if(p.fl>0)p.fl--;else{if(p.g<2)return 0;p.g-=2}p.lock=0;roll(G,p);return 1}
function addXp(p,n){if(p.lv>=MAXL)return;p.xp+=n;while(p.lv<MAXL&&p.xp>=XPN[p.lv]){p.xp-=XPN[p.lv];p.lv++}if(p.lv>=MAXL)p.xp=0}
function buyXp(p){if(p.g<4||p.lv>=MAXL)return 0;p.g-=4;addXp(p,4);return 1}
function buy(G,p,i){const u=p.shop[i];if(!u||p.g<U[u].c)return 0;const same=all(p).filter(o=>o.u===u&&o.s===1);if(p.bn.indexOf(null)<0&&same.length<2)return -1;p.g-=U[u].c;p.shop[i]=null;G.pool[u]++;give(G,p,u,1);return 1}
function sell(G,p,id){const o=all(p).find(q=>q.id===id);if(!o)return 0;p.g+=worth(o);G.pool[o.u]+=3**(o.s-1);p.it.push(...o.it);let j=p.bd.indexOf(o);if(j>=0)p.bd.splice(j,1);j=p.bn.indexOf(o);if(j>=0)p.bn[j]=null;return 1}
/* 옮기기: to={b:칸} 대기석 또는 {r,c} 판 */
function move(p,id,to,noB){const o=all(p).find(q=>q.id===id);if(!o)return 0;const fb=p.bn.indexOf(o),on=fb<0;if(noB&&(on||to.b==null))return 0;if(to.b!=null){if(to.b<0||to.b>8)return 0;const x=p.bn[to.b];if(x===o)return 0;if(on){if(x){x.r=o.r;x.c=o.c;p.bd.push(x)}p.bd.splice(p.bd.indexOf(o),1);delete o.r;delete o.c}else p.bn[fb]=x;p.bn[to.b]=o;return 1}
 if(!(to.r>=0&&to.r<4&&to.c>=0&&to.c<7))return 0;const x=p.bd.find(q=>q.r===to.r&&q.c===to.c);if(x===o)return 0;if(x){if(on){x.r=o.r;x.c=o.c}else{p.bd.splice(p.bd.indexOf(x),1);delete x.r;delete x.c;p.bn[fb]=x}}else if(!on){if(p.bd.length>=cap(p))return -1;p.bn[fb]=null}if(!on)p.bd.push(o);o.r=to.r;o.c=to.c;return 1}
function equip(p,k,id){const i=p.it[k],o=all(p).find(q=>q.id===id);if(!i||!o)return 0;if(isC(i)){const j=o.it.findIndex(isC);if(j>=0){o.it[j]=mix(o.it[j],i);p.it.splice(k,1);return 2}}if(o.it.length>=3)return -1;o.it.push(i);p.it.splice(k,1);return 1}
const mixInv=(p,a,b)=>{const x=p.it[a],y=p.it[b];if(a===b||!x||!y||!isC(x)||!isC(y))return 0;p.it[a]=mix(x,y);p.it.splice(b,1);return 1};
function traits(p){const s={},c={};for(const o of p.bd)s[o.u]=1;for(const u in s){c[U[u].sp]=(c[U[u].sp]||0)+1;c[U[u].ro]=(c[U[u].ro]||0)+1}for(const a of p.au)if(a[0]==='e'&&a.length===2)c[a[1]]=(c[a[1]]||0)+1;return Object.keys(c).map(k=>{let l=0;BP.forEach((b,i)=>{if(c[k]>=b)l=i+1});return{k,n:c[k],l,nx:BP[l]||BP[2]}}).sort((a,b)=>b.l-a.l||b.n-a.n)}
/* ---- 라운드 ---- */
const key=G=>G.st+'-'+G.rd,kind=G=>G.st===1||G.rd===7?'pve':G.rd===4?'pick':'pvp',augR=G=>({'2-1':1,'3-2':1,'4-2':1})[key(G)]||0;
const intr=p=>Math.min(p.au.includes('int')?7:5,Math.floor(p.g/10)),stk=p=>{const n=Math.abs(p.sk);return n>=6?3:n>=5?2:n>=2?1:0};
function income(G,p){const b=G.st===1?3:5;const o={b,i:intr(p),s:G.st>1?stk(p):0};p.g+=o.b+o.i+o.s;p.inc=o;p.fl=p.fr;addXp(p,2)}
/* 다음 라운드로. 상점 새로 깔고 돈 주기 */
function next(G){G.rd++;if(G.rd>(G.st===1?3:7)){G.st++;G.rd=1}for(const p of G.pl){if(p.hp<=0)continue;income(G,p);if(p.lock)p.lock=0;else roll(G,p);merge(p)}G.ph='plan';if(augR(G))G.au=augs(G);else delete G.au;for(const p of G.pl)if(p.bot&&p.hp>0){if(G.au)takeAug(G,p,pick(G,augs(G)));bot(G,p)}}
function augs(G){const L=shuf(G,Object.keys(AU).filter(k=>!(AU[k][4]&&G.st<AU[k][4]+2)&&!G.pl[0].au.includes(k)&&!(k==='heal'&&G.st<3)));const e=L.filter(k=>k[0]==='e'&&k.length===2),n=L.filter(k=>!(k[0]==='e'&&k.length===2));return shuf(G,[n[0],n[1],R(G)<.6?e[0]:n[2]])}
function takeAug(G,p,k){p.au.push(k);const f=AU[k][3];if(f)f(p,G)}
/* 함께 고르기: 체력이 적은 순서 */
function pickNew(G){const C=G.st<3?[1,1,1,2,2,2,3,3,1]:G.st<4?[1,2,2,2,3,3,3,4,2]:G.st<5?[2,2,3,3,3,4,4,4,3]:[3,3,4,4,4,5,5,4,3];const it=shuf(G,CK.concat(CK.slice(0,3)));return{of:shuf(G,C.map((c,i)=>({u:pick(G,BYC[c]),i:G.st>=5&&i%3===0?pick(G,Object.keys(IT)):it[i],by:-1}))),od:G.pl.filter(p=>p.hp>0).sort((a,b)=>a.hp-b.hp||R(G)-.5).map(p=>p.i),n:0}}
function pickDo(G,K,j){const o=K.of[j],p=G.pl[K.od[K.n]];if(!o||o.by>=0||!p)return 0;o.by=p.i;K.n++;const u=give(G,p,o.u,1);if(u)p.it.push(o.i);else p.it.push(o.i);return 1}
function pickBot(G,K){const p=G.pl[K.od[K.n]];let b=-1,v=-1;K.of.forEach((o,j)=>{if(o.by>=0)return;const s=want(p,o.u)+U[o.u].c+R(G)*2+(isC(o.i)?0:4);if(s>v){v=s;b=j}});return pickDo(G,K,b)}
function pairs(G){const A=shuf(G,G.pl.filter(p=>p.hp>0).map(p=>p.i));let L=null;for(let k=0;k<12;k++){const B=shuf(G,A.slice());let bad=0;for(let i=0;i+1<B.length;i+=2)if(G.lastV[B[i]]===B[i+1])bad++;if(!L||bad<L.bad)L={bad,B};if(!bad)break}const o=[],B=L.B;for(let i=0;i+1<B.length;i+=2){o.push([B[i],B[i+1],0]);G.lastV[B[i]]=B[i+1];G.lastV[B[i+1]]=B[i]}if(B.length%2){const a=B[B.length-1];let g=pick(G,B.slice(0,-1).concat(B.length>1?[]:[a]));o.push([a,g,1]);G.lastV[a]=g}return o}
const PD=[0,0,2,5,8,10,12,17];
function hurt(G,p,n){p.hp=Math.max(0,p.hp-n);p.ld=n;if(p.hp<=0&&!p.pos)p.nd=1}
/* 진 사람·이긴 사람 정리. w: 0 앞쪽 승, 1 뒤쪽 승, -1 비김 */
function settle(G,a,b,gh,w,left){const d=n=>PD[Math.min(7,G.st)]+n,W=p=>{p.sk=p.sk>0?p.sk+1:1;p.g+=1;const t=traits(p).find(q=>q.k==='d');if(t&&t.l)p.g+=SV.dg[t.l-1];p.lw=1},L=(p,n)=>{p.sk=p.sk<0?p.sk-1:-1;p.lw=0;hurt(G,p,d(n))};if(w===0){W(a);if(!gh)L(b,left)}else if(w===1){L(a,left);if(!gh)W(b)}else{L(a,1);if(!gh)L(b,1)}}
function deaths(G){const al=G.pl.filter(p=>p.hp>0).length,D=G.pl.filter(p=>p.nd);D.sort((a,b)=>a.ld-b.ld);D.forEach((p,i)=>{p.pos=al+D.length-i-0;delete p.nd;for(const o of all(p))G.pool[o.u]+=3**(o.s-1);for(const u of p.shop)if(u)G.pool[u]++;p.shop=[];p.bot&&(p.bn=Array(9).fill(null))});D.sort((a,b)=>b.ld-a.ld);D.forEach((p,i)=>p.pos=al+D.length-i);if(al===1)G.pl.find(p=>p.hp>0).pos=1;return D.length}
function loot(G,p){const o={g:0,it:[]},n=G.st===1?1:G.st<4?3:4;for(let i=0;i<n;i++)o.it.push(pick(G,CK));o.g=G.st===1?G.rd:2+G.st;p.g+=o.g;p.it.push(...o.it);return o}
/* ---- 컴퓨터 상대 ---- */
function want(p,u){const q=U[u],n=all(p).filter(o=>o.u===u).reduce((a,o)=>a+3**(o.s-1),0);if(n>=9)return -5;return(n?3+Math.min(n,4)*.9:0)+(q.sp===p.ls?3:0)+(q.ro===p.lr?3:0)+q.c*.35}
const pwr=o=>U[o.u].c**.75*[1,2.3,5.4][o.s-1]+o.it.length*.6;
function bot(G,p){const T=G.st+G.rd/10,LV=T>=6.1?9:T>=5.1?8:T>=4.1?7:T>=3.2?6:T>=2.5?5:T>=2.1?4:3,low=p.hp<45||G.st>=5,keep=G.st<2?0:low?8:Math.min(50,10*Math.floor((G.st-1)*1.7+p.gr*2));
 const shop=()=>{for(let k=0;k<5;k++){const u=p.shop[k];if(!u||p.g<U[u].c||R(G)<p.sl)continue;const w=want(p,u);if(w>(G.st<3?1.3:3)&&(p.g-U[u].c>=keep-4||w>4||G.st<3)){if(buy(G,p,k)<0){const x=p.bn.filter(Boolean).sort((a,b)=>want(p,a.u)+pwr(a)-want(p,b.u)-pwr(b))[0];if(x&&want(p,x.u)<w){sell(G,p,x.id);buy(G,p,k)}}}}};
 shop();while(p.lv<LV&&p.g-4>=(low?4:Math.min(keep,20)))if(!buyXp(p))break;let n=0;while(p.g-2>=keep+(low?0:8)&&n++<(low?14:5)&&G.st>1){reroll(G,p);shop()}
 field(G,p);
 /* 남는 펫 팔기 */for(const o of p.bn)if(o&&p.bn.filter(Boolean).length>5&&want(p,o.u)<4&&o.s<2)sell(G,p,o.id);
 /* 아이템 */const S=p.bd.slice().sort((a,b)=>pwr(b)-pwr(a));let g=0;while(p.it.length&&g++<20){const i=p.it[0],t=ist(i),df=(t.df||0)+(t.hp||0)/6>20,o=S.find(o=>(df?'TW':'AMSWP').includes(U[o.u].ro)&&(o.it.length<3||isC(i)&&o.it.some(isC)))||S.find(o=>o.it.length<3);if(!o||equip(p,0,o.id)<1)break}}
/* 가장 센 조합을 골라 자리에 놓기 (컴퓨터 상대, 그리고 '자동 배치') */
function field(G,p){const A=all(p),B=[],C=cap(p),fake={bd:B,au:p.au};const L=A.slice();while(B.length<C&&L.length){let b=0,v=-1;L.forEach((o,i)=>{if(B.some(q=>q.u===o.u)&&L.some(q=>!B.some(z=>z.u===q.u))){const s=pwr(o)*.5;if(s>v){v=s;b=i}return}B.push(o);const s=pwr(o)+traits(fake).reduce((a,t)=>a+t.l*1.5,0);B.pop();if(s>v){v=s;b=i}});B.push(L.splice(b,1)[0])}
 p.bd=B;p.bn=Array(9).fill(null);L.slice(0,9).forEach((o,i)=>{delete o.r;delete o.c;p.bn[i]=o});for(const o of L.slice(9))sellX(G,p,o);place(p)}
function sellX(G,p,o){p.g+=worth(o);G.pool[o.u]+=3**(o.s-1);p.it.push(...o.it)}
function place(p){const mid=[3,2,4,1,5,0,6],T={};const put=(o,rs)=>{for(const r of rs)for(const c of mid)if(!T[r+','+c]){T[r+','+c]=1;o.r=r;o.c=c;return}};const O={T:[3,2,1,0],W:[3,2,1,0],S:[2,1,3,0],P:[1,0,2,3],M:[0,1,2,3],A:[0,1,2,3]},W='TWSPMA';p.bd.sort((a,b)=>W.indexOf(U[a.u].ro)-W.indexOf(U[b.u].ro)).forEach(o=>put(o,O[U[o.u].ro]))}
/* 자리가 남으면 대기석에서 채움 */
function fill(p){let n=0;while(p.bd.length<cap(p)){const o=p.bn.filter(Boolean).sort((a,b)=>pwr(b)-pwr(a))[0];if(!o)break;const f=U[o.u].rg<2,rs=f?[3,2,1,0]:[0,1,2,3];let ok=0;for(const r of rs){for(const c of[3,2,4,1,5,0,6])if(!p.bd.some(q=>q.r===r&&q.c===c)){move(p,o.id,{r,c});ok=1;break}if(ok)break}if(!ok)break;n++}return n}

/* ================= 전투 ================= */
const cub=(r,c)=>{const q=c-(r-(r&1))/2;return[q,r]},dist=(a,b)=>{const A=cub(a.r,a.c),B=cub(b.r,b.c),x=A[0]-B[0],z=A[1]-B[1];return Math.max(Math.abs(x),Math.abs(z),Math.abs(x+z))},NB=(r,c)=>{const o=r&1?[[0,-1],[0,1],[-1,0],[-1,1],[1,0],[1,1]]:[[0,-1],[0,1],[-1,-1],[-1,0],[1,-1],[1,0]];return o.map(d=>[r+d[0],c+d[1]]).filter(q=>q[0]>=0&&q[0]<8&&q[1]>=0&&q[1]<7)};
function cu(F,o,sd,r,c){const u=U[o.u],hm=[1,1.8,3.24][o.s-1],am=[1,1.5,2.25][o.s-1];const x={id:F.n++,oid:o.id,sd,u:o.u,sp:u.sp,ro:u.ro,s:o.s,it:o.it.slice(),r,c,hp:u.hp*hm,mhp:u.hp*hm,ad:u.ad*am,ap:100,as:u.as,ar:u.ar,mr:u.mr,rg:u.rg,cr:.25,cd:1.4,mn:u.mn[0],mx:u.mn[1],vp:0,amp:0,dr:0,sh:[],stun:0,atk:0,bf:[],dot:[],n:0,rs:0,ds:0,tk:0,ab:u.ab,z:1};return x}
function mon(F,k,r,c,st){const m=MO[k],q=1+Math.max(0,st-6)*.35;return{id:F.n++,sd:1,mo:k,s:1,it:[],r,c,hp:m[1]*q,mhp:m[1]*q,ad:m[2]*q,ap:100,as:m[3],ar:m[4],mr:m[4],rg:m[5],cr:.1,cd:1.4,mn:0,mx:1e9,vp:0,amp:0,dr:0,sh:[],stun:0,atk:0,bf:[],dot:[],n:0,rs:0,ds:0,tk:0,z:m[6]}}
function stat(x,t){if(t.ad)x.ad*=1+t.ad/100;if(t.as)x.as_=(x.as_||0)+t.as;if(t.ap)x.ap+=t.ap;if(t.mn)x.mn+=t.mn;if(t.df){x.ar+=t.df;x.mr+=t.df}if(t.hp){x.hp+=t.hp;x.mhp+=t.hp}if(t.rg&&x.rg>1)x.rg+=t.rg;if(t.vp)x.vp+=t.vp;for(const k of['ramp','am','rv','gs','fr','zp','ti','rg_','gr','cs','bn','mr_','ic','rd','th','sf'])if(t[k])x[k]=(x[k]||0)+t[k]}
function side(F,p,sd){const L=[],T={};for(const t of traits(p))T[t.k]=t.l;for(const o of p.bd){const r=sd?7-o.r:o.r,c=sd?6-o.c:o.c;L.push(cu(F,o,sd,r,c))}const v=(k,a)=>SV[a||k][T[k]-1],A=k=>p.au.includes(k);
 for(const x of L){x.as_=0;for(const i of x.it)stat(x,ist(i));if(T.g&&x.sp==='g')x.sh.push([x.mhp*v('g')/100,12]);if(T.y&&x.sp==='y')x.rg_=(x.rg_||0)+v('y');if(T.k)x.as_+=v('k');if(T.d&&x.sp==='d')x.amp+=v('d');if(T.o&&x.sp==='o')x.o5=v('o');if(T.m&&x.sp==='m')x.po=v('m');if(T.W&&x.ro==='W'){x.ad*=1+v('W')/100;x.vp+=v('W','Wv')}if(T.T){const q=v('T')*(x.ro==='T'?1:1/3);x.ar+=q;x.mr+=q}if(T.A&&x.ro==='A')x.a10=v('A');if(T.M&&x.ro==='M')x.ap+=v('M');if(T.S&&x.ro==='S'){x.cr+=v('S')/100;x.cd+=v('S','Sd')/100}if(T.P)x.mn+=v('P');
  if(A('df')){x.ar+=25;x.mr+=25}if(A('pw')){x.ad*=1.14;x.ap+=14}if(A('sp'))x.as_+=14;if(A('hp')){x.hp*=1.12;x.mhp*=1.12}if(A('vp'))x.vp+=10;if(A('mn'))x.mn+=15;if(A('lo'))x.lo=1;if(x.mx<1e8)x.mn=Math.min(x.mn,x.mx)}return L}
function fight(G,a,b,rng){const F={n:1,t:0,us:[],oc:{},ev:[],q:[],pj:[],end:0,w:-1,sd:rng||((G.sd^0x5bd1)+G.st*977+G.rd*131+a.i*7)};F.us=side(F,a,0);if(b)F.us.push(...side(F,b,1));else for(const [k,r,c] of PV[key(G)]||PV[Math.min(7,G.st)])F.us.push(mon(F,k,r,c,G.st));for(const u of F.us)F.oc[u.r*7+u.c]=u;
 /* 자객은 뒤로 뛰어듦 */for(const u of F.us)if(u.ro==='S'){let bst=null,bd=1e9;const rows=u.sd?[0,1,2]:[7,6,5];for(const r of rows){for(let c=0;c<7;c++)if(!F.oc[r*7+c]){const d=Math.abs(c-(u.c))+Math.abs(r-rows[0])*2;if(d<bd){bd=d;bst=[r,c]}}if(bst)break}if(bst){F.q.push({t:.25,f:()=>{if(F.oc[bst[0]*7+bst[1]]||u.dead)return;leave(F,u);u.fr=null;const f=[u.r,u.c];u.r=bst[0];u.c=bst[1];F.oc[u.r*7+u.c]=u;u.jm={r:f[0],c:f[1],t:0,T:.5};u.stun=Math.max(u.stun,.55);ev(F,'jump',u)}})}}return F}
const ev=(F,k,a,o)=>{if(F.ev.length<400)F.ev.push(Object.assign({k,a:a&&a.id,t:F.t},o))};
const al=(F,sd)=>F.us.filter(u=>u.sd===sd&&!u.dead),foe=(F,u)=>al(F,1-u.sd);const leave=(F,u)=>{if(F.oc[u.r*7+u.c]===u)delete F.oc[u.r*7+u.c]};
const near=(F,u,L)=>{let b=null,d=1e9;for(const x of L){const q=dist(u,x)+((x.id*7+u.id)%10)*.01;if(q<d){d=q;b=x}}return b};
const asp=(F,u)=>{let k=1+(u.as_||0)/100+(u.fst||0)/100;for(const b of u.bf)if(b.k==='as')k+=b.v/100;if(u.cold>0)k*=.75;return Math.min(5,u.as*k*(F.t>30?2.5:1))};
function shd(u,v,t){u.sh.push([v,t])}
function heal(F,s,u,v){if(u.dead)return;if(u.wd>0)v*=.5;const h=Math.min(v,u.mhp-u.hp);u.hp+=h;if(v>40)ev(F,'heal',u,{v:Math.round(v)})}
function hit(F,a,b,v,ty,o={}){if(b.dead||F.end)return 0;let cr=0;if(!o.no){v*=1+(a.amp||0)/100;if(a.gs&&b.mhp>1800)v*=1.25;if((!o.ab||a.cab)&&R(F)<a.cr){cr=1;v*=a.cd}if(F.t>30)v*=1+(F.t-30)*.12}const raw=v;if(ty!=='t'){v*=100/(100+(ty==='p'?b.ar:b.mr))}if(b.lo&&b.hp<b.mhp/2)v*=.8;v*=1-(b.dr||0);
 let L=v;for(const s of b.sh){const q=Math.min(s[0],L);s[0]-=q;L-=q;if(L<=0)break}b.sh=b.sh.filter(s=>s[0]>1);b.hp-=L;a.ds+=v;b.tk+=v;if(b.mx<1e8&&!(b.lk>0))b.mn=Math.min(b.mx,b.mn+Math.min(20,raw/b.mhp*30+ (o.dot?0:1)));
 if(!o.dot){ev(F,'dmg',b,{v:Math.round(v),ty,cr,ab:o.ab?1:0,by:a.id});if(a.vp&&!a.dead)heal(F,a,a,v*a.vp/100);if(a.po)dot(b,a,'po',b.mhp*a.po/100,3);if(o.ab&&a.bn){dot(b,a,'bn',b.mhp*.012+12,4);b.wd=4}if(b.th&&o.aa&&!(b.thT>F.t)){b.thT=F.t+1.2;for(const x of foe(F,b))if(dist(x,b)<=1)hit(F,b,x,60+b.s*30,'m',{no:1});ev(F,'thorn',b)}if(b.ti)tit(b)}
 if(b.hp<b.mhp*.4&&b.cs&&!b.csU){b.csU=1;shd(b,b.mhp*.35,6);ev(F,'shield',b)}if(b.hp<b.mhp*.5&&b.rd&&!b.rdU){b.rdU=1;for(const x of al(F,b.sd))if(dist(x,b)<=2)heal(F,b,x,x.mhp*.2);ev(F,'ring',b,{r:2,c:'#fff2a0'})}
 if(b.hp<=0){if(b.rv&&!b.rvU){b.rvU=1;b.hp=b.mhp*.4;b.stun=1.4;b.dot=[];b.gho=1.4;ev(F,'revive',b)}else{b.dead=1;b.hp=0;b.dt=F.t;leave(F,b);ev(F,'die',b)}}return v}
const tit=u=>{if((u.tiN||0)<25){u.tiN=(u.tiN||0)+1;u.ad*=1.02;u.ap+=2}};
function dot(b,a,k,v,t){const d=b.dot.find(q=>q.k===k&&q.a===a);if(d){d.t=t;d.v=Math.max(d.v,v)}else b.dot.push({k,a,v,t})}
const stun=(F,b,t)=>{if(!t||b.dead)return;b.stun=Math.max(b.stun,t);ev(F,'stun',b,{t})};
/* 스킬 */
function cast(F,u){const A=u.ab,i=u.s-1,k=u.ap/100,V=A.v[i],tg=u.tg&&!u.tg.dead?u.tg:near(F,u,foe(F,u));if(!tg)return;u.mn=0;u.lk=1;u.cst=.45;const c=SP[u.sp][2],pw=v=>v*(u.ro==='W'||u.ro==='S'||u.ro==='A'?u.ad/(U[u.u].ad)*.65+k*.35:k)/1;/* 별에 따른 공격력은 값에 이미 들어 있음 */const am=[1,1.5,2.25][i],P=v=>(u.ro==='W'||u.ro==='S'||u.ro==='A'?v*(u.ad/(U[u.u].ad*am)*.7+k*.3):v*k),ty=u.ro==='W'||u.ro==='S'||u.ro==='A'?'p':'m',o={ab:1};ev(F,'cast',u,{n:A.n,tg:tg.id,ab:A.k});const at=(t,f)=>F.q.push({t:F.t+t,f:()=>{if(!F.end)f()}});
 const aoe=(x,r,v,s)=>{for(const e of foe(F,u))if(dist(e,x)<=r){hit(F,u,e,P(v),ty,o);stun(F,e,s)}};
 switch(A.k){
 case'sh':shd(u,V*k,5);ev(F,'shield',u);at(.2,()=>{ev(F,'ring',u,{r:A.r,c});for(const e of foe(F,u))if(dist(e,u)<=A.r){if(A.d[i])hit(F,u,e,A.d[i]*k,'m',o);stun(F,e,A.st);if(!e.dead)e.tg=u}});break;
 case'hl':{const L=al(F,u.sd).sort((a,b)=>a.hp/a.mhp-b.hp/b.mhp).slice(0,A.c);for(const x of L){ev(F,'orb',u,{to:x.id,c:'#a8ffb0'});at(.3,()=>heal(F,u,x,V*k))}break}
 case'hs':{const L=al(F,u.sd).sort((a,b)=>a.hp/a.mhp-b.hp/b.mhp).slice(0,A.c);for(const x of L){ev(F,'orb',u,{to:x.id,c:'#c8ffb0'});at(.3,()=>{heal(F,u,x,V*k*.6);if(!x.dead){shd(x,V*k,4);ev(F,'shield',x)}})}break}
 case'sm':at(.18,()=>{if(tg.dead)return;ev(F,'slash',u,{to:tg.id,c});hit(F,u,tg,P(V),ty,o);stun(F,tg,A.st)});break;
 case'ps':at(.18,()=>{if(tg.dead)return;ev(F,'slash',u,{to:tg.id,c});hit(F,u,tg,P(V)*.35,ty,o);dot(tg,u,'ps',P(V)*.65/4,4)});break;
 case'ao':ev(F,'throw',u,{to:tg.id,c,r:A.r,me:A.me||0});at(A.me?.2:.4,()=>{ev(F,'boom',tg,{r:A.r,c});aoe(tg,A.r,V,A.st)});break;
 case'ml':{const L=foe(F,u).sort((a,b)=>dist(u,a)-dist(u,b));for(let n=0;n<A.c;n++){const x=L[n%L.length];at(.06*n,()=>ev(F,'shot',u,{to:x.id,c,ab:1,T:.3}));at(.06*n+.3,()=>{if(A.r){ev(F,'boom',x,{r:.8,c});for(const e of foe(F,u))if(dist(e,x)<=A.r)hit(F,u,e,P(V)*(e===x?1:.35),ty,o)}else hit(F,u,x,P(V),ty,o)})}break}
 case'ch':{let x=tg;const S=new Set();for(let n=0;n<A.c&&x;n++){const y=x,fr=n?[...S].pop():u;S.add(y);at(.12*n+.1,()=>{ev(F,'bolt',fr,{to:y.id,c:'#9ee8ff'});hit(F,u,y,P(V)*(1-n*.1),ty,o)});x=near(F,y,foe(F,u).filter(e=>!S.has(e)))}break}
 case'ln':{const p0=pos(u),p1=pos(tg),dx=p1[0]-p0[0],dz=p1[1]-p0[1],l=Math.hypot(dx,dz)||1;ev(F,'line',u,{x:dx/l,z:dz/l,c});at(.22,()=>{for(const e of foe(F,u)){const q=pos(e),a=(q[0]-p0[0])*dx/l+(q[1]-p0[1])*dz/l,b=Math.abs((q[0]-p0[0])*dz/l-(q[1]-p0[1])*dx/l);if(a>-.2&&b<.85){hit(F,u,e,P(V),ty,o);stun(F,e,A.st)}}});break}
 case'eat':heal(F,u,u,V*k);u.dr=.3;at(3,()=>{u.dr=0});ev(F,'ring',u,{r:1,c});at(.3,()=>aoe(u,1,A.d[i],0));break;
 case'sp':if(A.sh)shd(u,A.sh[i]*k,4);u.spin=1.8;for(let n=0;n<A.c;n++)at(.25+n*.28,()=>{if(u.dead)return;aoe(u,A.r,V,0)});ev(F,'spin',u,{c});break;
 case'ds':{const L=foe(F,u).sort((a,b)=>a.hp-b.hp),x=L.find(e=>U[e.u]&&'AMP'.includes(e.ro))||L[0];const s=NB(x.r,x.c).filter(q=>!F.oc[q[0]*7+q[1]])[0];if(s){leave(F,u);u.jm={r:u.r,c:u.c,t:0,T:.35};u.r=s[0];u.c=s[1];F.oc[u.r*7+u.c]=u}u.mv=null;u.tg=x;at(.36,()=>{if(x.dead)return;ev(F,'boom',x,{r:.9,c});if(A.r)aoe(x,A.r,V,A.st);else hit(F,u,x,P(V),ty,o)});break}
 case'as':for(const x of al(F,u.sd)){x.bf.push({k:'as',v:V*k,t:5});heal(F,u,x,A.h[i]*k);ev(F,'orb',u,{to:x.id,c:'#ffb0a0'})}ev(F,'ring',u,{r:4,c});break;
 case'mt':for(let n=0;n<A.c;n++)at(.2+n*.16,()=>{const L=foe(F,u);if(!L.length)return;const x=L[Math.floor(R(F)*L.length)];ev(F,'fall',x,{c});at(.32,()=>{ev(F,'boom',x,{r:1,c});hit(F,u,x,P(V),ty,o);stun(F,x,A.st)})});break;
 case'nv':u.spin=.6;ev(F,'sun',u,{r:A.r,to:tg.id});at(.55,()=>{ev(F,'boom',tg,{r:A.r+.6,c:'#ffb03a'});aoe(tg,A.r,V,A.st);heal(F,u,u,V*.4)});break;
 case'gd':ev(F,'rain',u,{c:'#ffd84a'});for(let n=0;n<3;n++)at(.3+n*.3,()=>{for(const e of foe(F,u))hit(F,u,e,P(V)/3,ty,o);for(const x of al(F,u.sd))heal(F,u,x,A.h[i]*k/3)});break}}
const HX=1.6,HZ=1.4,cell=(r,c)=>[(c-3.25+(r&1)*.5)*HX,(3.5-r)*HZ],pos=u=>{const p=cell(u.r,u.c);if(u.mv){const q=cell(u.mv.r,u.mv.c),k=u.mv.t/u.mv.T;return[q[0]+(p[0]-q[0])*k,q[1]+(p[1]-q[1])*k]}if(u.jm){const q=cell(u.jm.r,u.jm.c),k=Math.min(1,u.jm.t/u.jm.T);return[q[0]+(p[0]-q[0])*k,q[1]+(p[1]-q[1])*k]}return p};
function step(F,u,tg){/* 사거리 안 빈 칸까지 가장 짧은 길의 첫 칸 */const S=u.r*7+u.c,Q=[[u.r,u.c]],pv={[S]:-1};let g=-1,bd=1e9,bn=-1;for(let i=0;i<Q.length;i++){const [r,c]=Q[i],k=r*7+c,d=dist({r,c},tg);if(d<=u.rg&&k!==S){g=k;break}if(d<bd&&k!==S){bd=d;bn=k}for(const [a,b] of NB(r,c)){const n=a*7+b;if(pv[n]!==undefined||F.oc[n])continue;pv[n]=k;Q.push([a,b])}}if(g<0){if(bn<0||bd>=dist(u,tg))return 0;g=bn}while(pv[g]!==S)g=pv[g];leave(F,u);u.mv={r:u.r,c:u.c,t:0,T:.42};u.r=Math.floor(g/7);u.c=g%7;F.oc[g]=u;return 1}
function swing(F,u,tg){u.n++;u.an=.32;let v=u.ad;const o={aa:1},land=()=>{hit(F,u,tg,v,'p',o);if(u.o5&&u.n%5===0){ev(F,'five',tg);hit(F,u,tg,u.ad*u.o5/100,'t',{no:1})}if(u.zp&&u.n%3===0){for(const e of foe(F,u).sort((a,b)=>dist(tg,a)-dist(tg,b)).slice(0,4)){ev(F,'bolt',tg,{to:e.id,c:'#ffe96a'});hit(F,u,e,45+u.s*20,'m',{no:1})}}};
 if(u.mx<1e8&&!(u.lk>0))u.mn=Math.min(u.mx,u.mn+10+(u.am||0));if(u.ramp&&u.n<=15)u.ad*=1.03;if(u.fr)u.fst=(u.fst||0)+5*u.fr/5;if(u.a10&&u.n<=10)u.fst=(u.fst||0)+u.a10;if(u.ti)tit(u);
 if(u.rg>1){const T=.12+dist(u,tg)*.05;ev(F,'shot',u,{to:tg.id,c:u.sp?SP[u.sp][2]:'#ff9a4a',T});F.q.push({t:F.t+T,f:land})}else{ev(F,'poke',u,{to:tg.id});F.q.push({t:F.t+.12,f:land})}}
function tick(F,dt){if(F.end)return;F.t+=dt;if(F.q.length){const L=F.q.filter(q=>q.t<=F.t);if(L.length){F.q=F.q.filter(q=>q.t>F.t);for(const q of L)q.f()}}
 for(const u of F.us){if(u.dead)continue;if(u.jm&&(u.jm.t+=dt)>=u.jm.T)u.jm=null;for(const s of u.sh)s[1]-=dt;if(u.sh.length)u.sh=u.sh.filter(s=>s[1]>0);if(u.bf.length){for(const b of u.bf)b.t-=dt;u.bf=u.bf.filter(b=>b.t>0)}for(const k of['wd','cold','cst','an','gho','spin'])if(u[k]>0)u[k]-=dt;if(u.lk>0)u.lk-=dt;
  u.s1=(u.s1||0)+dt;if(u.s1>=1){u.s1-=1;for(const d of u.dot){d.t-=1;hit(F,d.a,u,d.v,'t',{no:1,dot:1});if(u.dead)break}if(u.dead)continue;u.dot=u.dot.filter(d=>d.t>0);if(u.rg_)heal(F,u,u,u.mhp*u.rg_/100);if(u.mr_&&u.mx<1e8)u.mn=Math.min(u.mx,u.mn+u.mr_);if(u.gr&&Math.floor(F.t)%4===0)u.ap+=u.gr;if(u.ic||u.sf)for(const e of foe(F,u))if(dist(e,u)<=2){if(u.ic)e.cold=1.2;if(u.sf){dot(e,u,'sf',e.mhp*.012+10,2);e.wd=2}}}
  if(u.dead)continue;if(u.stun>0){u.stun-=dt;continue}if(u.mv){u.mv.t+=dt;if(u.mv.t>=u.mv.T)u.mv=null;continue}if(u.cst>0)continue;if(!u.tg||u.tg.dead||dist(u,u.tg)>u.rg&&!(u.stk>0)){const L=foe(F,u);if(!L.length)continue;u.tg=near(F,u,L)}u.stk=(u.stk||0)-dt;u.atk-=dt;
  if(dist(u,u.tg)<=u.rg){if(u.ab&&u.mn>=u.mx&&!(u.lk>0)){cast(F,u);continue}if(u.atk<=0){swing(F,u,u.tg);u.atk=1/asp(F,u)}}else if((u.wt=(u.wt||0)-dt)<=0){if(!step(F,u,u.tg)){u.wt=.2;const L=foe(F,u).filter(e=>dist(u,e)<=u.rg);if(L.length)u.tg=near(F,u,L)}}}
 const a=al(F,0).length,b=al(F,1).length;if(!a||!b||F.t>=45){F.end=F.t;F.w=a&&!b?0:b&&!a?1:-1;F.left=F.w===0?a:b}}
function sim(F){let n=0;while(!F.end&&n++<1000){tick(F,.05);F.ev.length=0}return F}
return{SP,RO,BP,SV,TD,U,IDS,BYC,MO,CP,IT,AU,ODD,XPN,PC,MAXL,R,pick,create,all,worth,cap,give,merge,roll,reroll,addXp,buyXp,buy,sell,move,equip,mixInv,mix,isC,itn,ist,traits,key,kind,augR,intr,stk,next,augs,takeAug,pickNew,pickDo,pickBot,pairs,settle,deaths,loot,bot,field,fill,fight,tick,sim,cell,pos,dist,hurt,HX,HZ}})();
