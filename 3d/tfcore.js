/* ===== 패왕의 전장: 규칙 (그림·화면 없음). 저장할 수 있게 상태는 모두 단순한 값 ===== */
const TFC=(()=>{
const SP={g:['흙친구','🥔','#c98d4e'],y:['대나무숲','🎋','#6cc04a'],k:['응원단','🚩','#ff6a5a'],d:['코인단','🪙','#ffc93a'],o:['오목판','⚫','#a9b4c8'],m:['포자단','🍄','#d86ae8']};
const RO={W:['전사','⚔️','#ff7a5a'],T:['수호자','🛡️','#6aa8ff'],A:['궁수','🏹','#8fe06a'],M:['마법사','🔮','#b58aff'],S:['자객','🗡️','#ff5a9a'],P:['사제','✨','#ffe58a']};
const BP=[2,3],NC=8,NR=6,NB0=5,HP0=10,HPN=[0,0,16,12,10]/* 인원별 시작 하트: 적을수록 많게 해서 한 판 길이를 비슷하게 */;/* 시너지 단계 */
const SV={g:[18,50],y:[2.2,6],k:[13,32],d:[17,50],o:[120,420],m:[1,2.2],W:[12,38],Wv:[8,20],T:[12,55],A:[4,12],M:[60,160],S:[38,80],Sd:[35,90],P:[12,38]};
const TD={g:v=>`감자욱들이 전투를 시작할 때 최대 체력의 ${v}% 보호막을 얻어요`,y:v=>`용바오들이 매초 최대 체력의 ${v}%를 회복해요`,k:v=>`모든 아군의 공격 속도 +${v}%`,d:v=>`도지들의 피해량 +${v}%`,o:v=>`오목재훈들의 다섯 번째 공격마다 공격력의 ${v}%만큼 막을 수 없는 피해`,m:v=>`버섯재형들에게 맞은 적은 3초 동안 매초 최대 체력의 ${v}% 피해를 입어요`,W:(v,i)=>`전사의 공격력 +${v}%, 준 피해의 ${SV.Wv[i]}% 회복`,T:v=>`수호자의 방어력·마법 저항력 +${v}. 다른 아군은 3분의 1만큼`,A:v=>`궁수가 공격할 때마다 공격 속도 +${v}% (10번까지)`,M:v=>`마법사의 주문력 +${v}`,S:(v,i)=>`자객의 치명타 확률 +${v}%, 치명타 피해 +${SV.Sd[i]}%`,P:v=>`모든 아군이 마나 ${v}을 더 갖고 시작해요`};
/* 유닛: 이름, 종, 역할, 값, 마나[처음,최대], 스킬{종류,이름,값[1★,2★,3★]…} */
const U0=[
['gT','흙투성이 감자욱','g','T',1,[30,70],{k:'sh',n:'흙 갑옷',v:[260,360,520],r:1,d:[70,105,160]}],
['yW','주먹 용바오','y','W',1,[0,50],{k:'sm',n:'대나무 휘두르기',v:[190,285,430],st:.5}],
['kA','새총 끼르새','k','A',1,[0,60],{k:'ml',n:'씨앗 세 발',v:[95,140,215],c:3}],
['dS','소매치기 도지','d','S',1,[0,50],{k:'sm',n:'슬쩍 베기',v:[210,315,480],st:0}],
['oM','초보 오목재훈','o','M',1,[0,60],{k:'ln',n:'한 줄 긋기',v:[240,360,540]}],
['mP','약초 버섯재형','m','P',1,[20,65],{k:'hl',n:'약초 달이기',v:[120,175,270],c:2}],
['gW','삽질 감자욱','g','W',2,[0,60],{k:'ao',n:'삽으로 내리치기',v:[250,375,560],r:1,st:.6,me:1}],
['yA','대포 용바오','y','A',2,[0,70],{k:'ao',n:'죽순 대포',v:[320,480,720],r:1}],
['kM','폭풍 끼르새','k','M',2,[0,60],{k:'ch',n:'돌풍 부르기',v:[150,225,340],c:4}],
['oT','바둑판 오목재훈','o','T',2,[40,90],{k:'sh',n:'판 세우기',v:[360,500,740],r:1,d:[80,120,180],st:1.2}],
['oS','묘수 오목재훈','o','S',2,[0,45],{k:'sm',n:'급소 찌르기',v:[235,350,530],st:0}],
['dW','용병 도지','d','W',3,[0,60],{k:'sp',n:'빙글 칼춤',v:[95,142,230],r:1,c:6}],
['mT','팽이 버섯재형','m','T',3,[30,80],{k:'sp',n:'팽이 돌기',v:[60,90,145],r:1,c:6,sh:[260,380,600]}],
['gS','두더지 감자욱','g','S',4,[0,60],{k:'ds',n:'땅속 기습',v:[330,495,1200],st:1.2,r:1}],
['kP','응원단장 끼르새','k','P',4,[30,90],{k:'as',n:'다 같이 외쳐',v:[35,50,110],h:[200,300,700]}],
['mA','폭죽 버섯재형','m','A',4,[0,70],{k:'ml',n:'버섯 폭죽',v:[170,255,650],c:7,r:1}],
['yM','신선 용바오','y','M',5,[40,110],{k:'mt',n:'대나무 숲이 내린다',v:[290,435,1800],c:7,st:.5}],
['dP','황금신 도지','d','P',5,[40,110],{k:'gd',n:'황금 비',v:[380,570,2300],h:[380,570,2300]}]];
const has=(p,k)=>!!p.cd&&p.cd.includes(k);
const RB={W:[740,60,.75,45,1],T:[820,50,.65,55,1],A:[480,55,.75,20,4],M:[500,40,.7,20,4],S:[560,52,.78,28,1],P:[550,40,.7,25,3]},CH=[1,1.1,1.22,1.42,1.65],CA=[1,1.08,1.18,1.32,1.5];
const PRC=[0,5,6,8,10,13];/* 등급별 값 */const U={};for(const [id,n,sp,ro,c,mn,ab] of U0){const b=RB[ro];U[id]={id,n,sp,ro,c,pr:PRC[c],mn,ab,hp:Math.round(b[0]*CH[c-1]/10)*10,ad:Math.round(b[1]*CA[c-1]),as:b[2],ar:b[3],mr:b[3],rg:b[4]}}
const IDS=Object.keys(U),BYC=[0,1,2,3,4,5].map(c=>IDS.filter(i=>U[i].c===c));
/* 라운드별로 나오는 등급(%) */
const ODD=rd=>rd<3?[70,30,0,0,0]:rd<5?[45,30,20,5,0]:rd<7?[30,28,22,16,4]:[20,25,22,20,13];
const ist=()=>({}),INC=10;
/* 씨앗이 있는 난수 */
function R(G){G.sd=(G.sd+0x6D2B79F5)|0;let t=Math.imul(G.sd^G.sd>>>15,1|G.sd);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}
const pick=(G,a)=>a[Math.floor(R(G)*a.length)],shuf=(G,a)=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(R(G)*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const BN=['밭 갈던 농부','대숲 도사','깃발 든 참새','동전 수집가','바둑 두는 곰','버섯 박사','잠꾸러기 기사','떡볶이 대장','달빛 여우','번개 두더지'];
function create(seed,name,n){n=n===2||n===3?n:4;const G={v:2,sd:seed|0,rd:1,uid:1,pl:[],lastV:{},hp0:HPN[n]};const nm=shuf(G,BN.slice());for(let i=0;i<n;i++){const p={i,n:i?nm[i-1]:name||'나',bot:i?1:0,hp:G.hp0,g:INC,sk:0,bd:[],bn:Array(NB0).fill(null),shop:[],pos:0,au:[]};if(i){p.ls=pick(G,Object.keys(SP));p.lr=pick(G,Object.keys(RO));p.sl=[0,.25,.45][i-1]}G.pl.push(p);give(G,p,pick(G,BYC[1]));p.cap=capR(1);fill(p);deal(G,p)}return G}
const capR=rd=>Math.min(6,2+Math.ceil(rd/2)),cap=p=>(p.cap||3)+(has(p,'seat')?1:0);
const all=p=>p.bd.concat(p.bn.filter(Boolean)),worth=u=>U[u.u].pr*2**(u.s-1)-1;
/* 같은 펫, 같은 별 2마리면 바로 합쳐짐 */
function give(G,p,u){const o={id:G.uid++,u,s:1,it:[]},i=p.bn.indexOf(null);if(i<0){const m=all(p).find(q=>q.u===u&&q.s===1);if(!m)return null;m.s=2;p.mg=m.id;merge(p);return m}p.bn[i]=o;merge(p);return o}
function merge(p){for(;;){const c={};let hit=0;for(const o of all(p)){if(o.s>2)continue;const k=o.u+o.s;if(c[k]){const a=c[k];a.s++;let j=p.bd.indexOf(o);if(j>=0)p.bd.splice(j,1);j=p.bn.indexOf(o);if(j>=0)p.bn[j]=null;p.mg=a.id;hit=1;break}c[k]=o}if(!hit)return}}
/* 가진 펫은 3배 잘 나옴 (합치기 쉽게) */
function draw1(G,p){const o=ODD(G.rd);let r=R(G)*100,c=1;for(let i=0;i<5;i++){if(r<o[i]){c=i+1;break}r-=o[i]}const A=all(p),W=BYC[c].map(u=>p.shop.includes(u)?0:A.some(q=>q.u===u&&q.s<3)?3:1),n=W.reduce((a,b)=>a+b,0);let q=R(G)*n;for(let i=0;i<W.length;i++){q-=W[i];if(q<0)return BYC[c][i]}return pick(G,BYC[1])}
function deal(G,p){p.shop=[];for(let i=0;i<3;i++)p.shop.push(draw1(G,p))}
function reroll(G,p){if(p.fr>0)p.fr--;else{if(p.g<1)return 0;p.g--}deal(G,p);return 1}
/* 한 장 사면 카드 3장이 모두 새로 나옴 */
function buy(G,p,i){const u=p.shop[i];if(!u||p.g<U[u].pr)return 0;if(p.bn.indexOf(null)<0&&!all(p).some(o=>o.u===u&&o.s===1))return -1;p.g-=U[u].pr;give(G,p,u);deal(G,p);return 1}
function sell(G,p,id){const o=all(p).find(q=>q.id===id);if(!o)return 0;p.g+=worth(o);let j=p.bd.indexOf(o);if(j>=0)p.bd.splice(j,1);j=p.bn.indexOf(o);if(j>=0)p.bn[j]=null;return 1}
/* 옮기기: to={b:칸} 대기석 또는 {r,c} 판 */
function move(p,id,to,noB){const o=all(p).find(q=>q.id===id);if(!o)return 0;const fb=p.bn.indexOf(o),on=fb<0;if(noB&&(on||to.b==null))return 0;if(to.b!=null){if(to.b<0||to.b>=NB0)return 0;const x=p.bn[to.b];if(x===o)return 0;if(on){if(x){x.r=o.r;x.c=o.c;p.bd.push(x)}p.bd.splice(p.bd.indexOf(o),1);delete o.r;delete o.c}else p.bn[fb]=x;p.bn[to.b]=o;return 1}
 if(!(to.r>=0&&to.r<NR&&to.c>=0&&to.c<NC))return 0;const x=p.bd.find(q=>q.r===to.r&&q.c===to.c);if(x===o)return 0;if(x){if(on){x.r=o.r;x.c=o.c}else{p.bd.splice(p.bd.indexOf(x),1);delete x.r;delete x.c;p.bn[fb]=x}}else if(!on){if(p.bd.length>=cap(p))return -1;p.bn[fb]=null}if(!on)p.bd.push(o);o.r=to.r;o.c=to.c;return 1}
function traits(p){const s={},c={};for(const o of p.bd)s[o.u]=1;for(const u in s){c[U[u].sp]=(c[U[u].sp]||0)+1;c[U[u].ro]=(c[U[u].ro]||0)+1}return Object.keys(c).map(k=>{let l=0;BP.forEach((b,i)=>{if(c[k]>=b)l=i+1});return{k,n:c[k],l}}).sort((a,b)=>b.l-a.l||b.n-a.n)}
/* ---- 랜덤 카드: 정해진 라운드마다 3장 중 하나. 셋째 값 1 = 바로 받는 것, 0 = 끝까지 유지 ---- */
const CDR=[2,4,6,8],CD={gold:['용돈 봉투','골드 9개를 받아요',1],box:['두근두근 상자','골드 1개부터 20개까지 무작위로 나와요',1],gift:['깜짝 선물','별 2개짜리 펫 한 마리가 와요',1],twin:['쌍둥이 마법','내 펫 하나의 별이 1개 늘어요',1],free:['공짜 구경','다른 카드 보기 6번이 공짜예요',1],chg:['변신 물약','내 펫 하나가 더 비싼 펫으로 변해요',1],
seat:['한 자리 더','펫을 1마리 더 놓을 수 있어요',0],hp:['든든한 도시락','모든 내 펫의 체력 +12%',0],ad:['매운 떡볶이','모든 내 펫의 공격력 +12%',0],as:['번개 팽이','모든 내 펫의 공격 속도 +15%',0],df:['솜이불','모든 내 펫의 방어력·마법 저항력 +18',0],sh:['물풍선 막','전투를 시작할 때 체력의 12%만큼 보호막',0],mn:['낮잠 베개','모든 내 펫이 마나 20을 더 갖고 시작해요',0],cr:['뾰족 고깔','모든 내 펫의 치명타 확률 +15%',0],rv:['두 번째 기회','가장 센 내 펫이 쓰러지면 한 번 되살아나요',0],boom:['깜짝 폭죽','전투를 시작하면 모든 적의 체력이 8% 줄어요',0],nap:['자장가','전투를 시작하면 가까운 적 2마리가 2.5초 잠들어요',0],sav:['돼지 저금통','라운드마다 2골드를 더 받아요',0]},CDP=Object.keys(CD).filter(k=>!CD[k][2]);
function offer(G,p){const A=all(p);return shuf(G,Object.keys(CD).filter(k=>!has(p,k)&&(k!=='twin'||A.some(o=>o.s<3))&&(k!=='chg'||A.some(o=>U[o.u].c<5)))).slice(0,3)}
function take(G,p,k){const A=all(p);let m='';p.cr=G.rd;p.of=null;if(!CD[k][2]){(p.cd=p.cd||[]).push(k);return m}
 if(k==='gold')p.g+=9;else if(k==='box'){const n=1+Math.floor(R(G)*20);p.g+=n;m=n+'골드가 나왔어요'}else if(k==='free')p.fr=(p.fr||0)+6;
 else if(k==='gift'){const c=1+Math.floor(R(G)*Math.min(3,1+G.rd/3)),u=pick(G,BYC[c]);const i=p.bn.indexOf(null);if(i<0&&!A.some(o=>o.u===u&&o.s===2)){p.g+=U[u].pr*2-1;m='자리가 없어 '+(U[u].pr*2-1)+'골드로 받았어요'}else{const o={id:G.uid++,u,s:2,it:[]};if(i>=0)p.bn[i]=o;else{const q=A.find(o=>o.u===u&&o.s===2);q.s=3;p.mg=q.id}merge(p);m=U[u].n}}
 else if(k==='twin'){const o=pick(G,A.filter(o=>o.s<3));if(o){o.s++;p.mg=o.id;m=U[o.u].n;merge(p)}}
 else if(k==='chg'){const o=pick(G,A.filter(o=>U[o.u].c<5));if(o){const a=U[o.u].n;o.u=pick(G,BYC[U[o.u].c+1]);m=a+' → '+U[o.u].n;merge(p)}}return m}
/* ---- 라운드 ---- */
function next(G){G.rd++;for(const p of G.pl){if(p.hp<=0)continue;p.g+=INC+(has(p,'sav')?2:0);p.cap=capR(G.rd);if(p.hu)continue;if(p.bot&&CDR.includes(G.rd)&&p.cr!==G.rd){const L=CDP.filter(k=>!has(p,k));take(G,p,R(G)<.7?pick(G,L):pick(G,['gold','twin','gift']))}deal(G,p);if(p.bot)bot(G,p);else fill(p)}}
function pairs(G){let A=G.pl.filter(p=>p.hp>0).map(p=>p.i);const o=[];/* 홀수면 한 명은 분신과 싸움: 덜 해 본 사람부터 돌아가며 */if(A.length%2&&A.length>1){const m=Math.min(...A.map(i=>G.pl[i].gc||0)),a=pick(G,A.filter(i=>(G.pl[i].gc||0)===m)),O=A.filter(i=>i!==a),N=O.filter(i=>G.lastV[a]!==i),g=pick(G,N.length?N:O);G.pl[a].gc=(G.pl[a].gc||0)+1;o.push([a,g,1]);G.lastV[a]=g;A=O}
 let L=null;for(let k=0;k<12;k++){const B=shuf(G,A.slice());let bad=0;for(let i=0;i+1<B.length;i+=2)if(G.lastV[B[i]]===B[i+1])bad++;if(!L||bad<L.bad)L={bad,B};if(!bad)break}const B=L.B,q=[];for(let i=0;i+1<B.length;i+=2){q.push([B[i],B[i+1],0]);G.lastV[B[i]]=B[i+1];G.lastV[B[i+1]]=B[i]}return q.concat(o)}
/* w: 0 앞쪽 승, 1 뒤쪽 승, -1 비김. 진 쪽은 하트 1 + 살아남은 적 2마리마다 1 */
function settle(G,a,b,gh,w,left){const W=p=>{p.sk=p.sk>0?p.sk+1:1},L=(p,n)=>{p.sk=p.sk<0?p.sk-1:-1;p.hp=Math.max(0,p.hp-n);p.ld=n;if(p.hp<=0&&!p.pos)p.nd=1},d=1+Math.ceil(left/2);if(w===0){W(a);if(!gh)L(b,d)}else if(w===1){L(a,d);if(!gh)W(b)}else{L(a,1);if(!gh)L(b,1)}}
function deaths(G){const al=G.pl.filter(p=>p.hp>0).length,D=G.pl.filter(p=>p.nd).sort((a,b)=>b.ld-a.ld||b.i-a.i);D.forEach((p,i)=>{p.pos=al+D.length-i;delete p.nd});if(al===1)G.pl.find(p=>p.hp>0).pos=1;return D.length}
/* ---- AI 상대 ---- */
function want(p,u){const q=U[u],A=all(p),n=A.filter(o=>o.u===u&&o.s<3).length;if(!n&&A.some(o=>o.u===u))return -5;return(n?4:0)+(q.sp===p.ls?2:0)+(q.ro===p.lr?2:0)+q.c*.7}
const pwr=o=>U[o.u].c**.6*[1,2.3,5.4][o.s-1];
function bot(G,p){let n=0;while(n++<12){let b=-1,v=-1;p.shop.forEach((u,i)=>{if(p.g<U[u].pr||R(G)<p.sl)return;const w=want(p,u);if(w>v){v=w;b=i}});if(b>=0&&(v>2.2||all(p).length<cap(p)||p.g>9)){if(buy(G,p,b)<0){const x=p.bn.slice().sort((a,b)=>pwr(a)-pwr(b))[0];sell(G,p,x.id);if(buy(G,p,b)<1)break}}else if(p.g>=5)reroll(G,p);else break}field(G,p)}
function field(G,p){const A=all(p),B=[],C=cap(p),fake={bd:B},L=A.slice();while(B.length<C&&L.length){let b=0,v=-1;L.forEach((o,i)=>{B.push(o);const s=pwr(o)+traits(fake).reduce((a,t)=>a+t.l*1.2,0);B.pop();if(s>v){v=s;b=i}});B.push(L.splice(b,1)[0])}p.bd=B;p.bn=Array(NB0).fill(null);for(const o of L){delete o.r;delete o.c;const i=p.bn.indexOf(null);if(i>=0)p.bn[i]=o;else p.g+=worth(o)}place(p)}
const MID=[3,5,1,7,2,4,6,0],ROW={T:[5,4,3],W:[5,4,3],S:[3,4,2],P:[1,2,0],M:[3,2,1],A:[2,1,3]};
/* 다른 펫과 겹쳐 보이지 않게 벌려서 놓음 */
const spot=(p,o)=>{let b=null,v=1e9;ROW[U[o.u].ro].forEach((r,i)=>MID.forEach((c,j)=>{let s=i*1.5+j*.12;for(const q of p.bd)if(q!==o&&q.r!=null){const x=Math.abs(q.c-c+((q.r&1)-(r&1))*.5),y=Math.abs(q.r-r);if(!y&&q.c===c)return;s+=Math.max(0,2-x)*Math.max(0,3-y)*1.2}if(s<v){v=s;b={r,c}}}));return b};
function place(p){const L=p.bd,W='TWSPMA';p.bd=[];L.sort((a,b)=>W.indexOf(U[a.u].ro)-W.indexOf(U[b.u].ro)).forEach(o=>{Object.assign(o,spot(p,o));p.bd.push(o)})}
/* 자리가 남으면 대기석에서 채움 */
function fill(p){let n=0;while(p.bd.length<cap(p)){const o=p.bn.filter(Boolean).sort((a,b)=>pwr(b)-pwr(a))[0];if(!o)break;if(move(p,o.id,spot(p,o))<1)break;n++}return n}

/* ================= 전투 ================= */
const cub=(r,c)=>{const q=c-(r-(r&1))/2;return[q,r]},dist=(a,b)=>{const A=cub(a.r,a.c),B=cub(b.r,b.c),x=A[0]-B[0],z=A[1]-B[1];return Math.max(Math.abs(x),Math.abs(z),Math.abs(x+z))},NB=(r,c)=>{const o=r&1?[[0,-1],[0,1],[-1,0],[-1,1],[1,0],[1,1]]:[[0,-1],[0,1],[-1,-1],[-1,0],[1,-1],[1,0]];return o.map(d=>[r+d[0],c+d[1]]).filter(q=>q[0]>=0&&q[0]<NR*2&&q[1]>=0&&q[1]<NC)};
function cu(F,o,sd,r,c){const u=U[o.u],hm=[1,1.8,3.24][o.s-1],am=[1,1.5,2.25][o.s-1];const x={id:F.n++,oid:o.id,sd,u:o.u,sp:u.sp,ro:u.ro,s:o.s,it:o.it.slice(),r,c,hp:u.hp*hm,mhp:u.hp*hm,ad:u.ad*am,ap:100,as:u.as,ar:u.ar,mr:u.mr,rg:u.rg,cr:.25,cd:1.4,mn:u.mn[0],mx:u.mn[1],vp:0,amp:0,dr:0,sh:[],stun:0,atk:0,bf:[],dot:[],n:0,rs:0,ds:0,tk:0,ab:u.ab,z:1};return x}
function stat(x,t){if(t.ad)x.ad*=1+t.ad/100;if(t.as)x.as_=(x.as_||0)+t.as;if(t.ap)x.ap+=t.ap;if(t.mn)x.mn+=t.mn;if(t.df){x.ar+=t.df;x.mr+=t.df}if(t.hp){x.hp+=t.hp;x.mhp+=t.hp}if(t.rg&&x.rg>1)x.rg+=t.rg;if(t.vp)x.vp+=t.vp;for(const k of['ramp','am','rv','gs','fr','zp','ti','rg_','gr','cs','bn','mr_','ic','rd','th','sf'])if(t[k])x[k]=(x[k]||0)+t[k]}
function side(F,p,sd){const L=[],T={};for(const t of traits(p))T[t.k]=t.l;for(const o of p.bd){const r=sd?NR*2-1-o.r:o.r,c=sd?NC-1-o.c:o.c;L.push(cu(F,o,sd,r,c))}const v=(k,a)=>SV[a||k][T[k]-1];
 for(const x of L){x.as_=0;for(const i of x.it)stat(x,ist(i));if(T.g&&x.sp==='g')x.sh.push([x.mhp*v('g')/100,12]);if(T.y&&x.sp==='y')x.rg_=(x.rg_||0)+v('y');if(T.k)x.as_+=v('k');if(T.d&&x.sp==='d')x.amp+=v('d');if(T.o&&x.sp==='o')x.o5=v('o');if(T.m&&x.sp==='m')x.po=v('m');if(T.W&&x.ro==='W'){x.ad*=1+v('W')/100;x.vp+=v('W','Wv')}if(T.T){const q=v('T')*(x.ro==='T'?1:1/3);x.ar+=q;x.mr+=q}if(T.A&&x.ro==='A')x.a10=v('A');if(T.M&&x.ro==='M')x.ap+=v('M');if(T.S&&x.ro==='S'){x.cr+=v('S')/100;x.cd+=v('S','Sd')/100}if(T.P)x.mn+=v('P');if(x.mx<1e8)x.mn=Math.min(x.mn,x.mx)}cards(p,L);return L}
function cards(p,L){if(!p.cd||!L.length)return;for(const x of L){if(has(p,'hp')){x.hp*=1.12;x.mhp*=1.12}if(has(p,'ad'))x.ad*=1.12;if(has(p,'as'))x.as_+=15;if(has(p,'df')){x.ar+=18;x.mr+=18}if(has(p,'sh'))x.sh.push([x.mhp*.12,12]);if(has(p,'mn')&&x.mx<1e8)x.mn=Math.min(x.mx,x.mn+20);if(has(p,'cr'))x.cr+=.15}if(has(p,'rv')){let b=L[0];for(const x of L)if(pwr({u:x.u,s:x.s})>pwr({u:b.u,s:b.s}))b=x;b.rv=1}}
function fight(G,a,b,rng){const F={n:1,t:0,us:[],oc:{},ev:[],q:[],pj:[],end:0,w:-1,sd:rng||((G.sd^0x5bd1)+G.rd*131+a.i*7)};F.us=side(F,a,0);F.us.push(...side(F,b,1));for(const u of F.us)F.oc[u.r*NC+u.c]=u;
 [a,b].forEach((p,sd)=>{if(has(p,'boom'))F.q.push({t:.5,f:()=>{for(const e of al(F,1-sd)){ev(F,'boom',e,{r:.4,c:'#ffb03a'});e.hp=Math.max(1,e.hp-e.mhp*.08)}}});if(has(p,'nap'))F.q.push({t:.6,f:()=>{const L=al(F,1-sd).sort((x,y)=>sd?y.r-x.r:x.r-y.r).slice(0,2);for(const e of L)stun(F,e,2.5)}})});
 /* 자객은 뒤로 뛰어듦 */for(const u of F.us)if(u.ro==='S'){let bst=null,bd=1e9;const rows=u.sd?[0,1,2]:[NR*2-1,NR*2-2,NR*2-3];for(const r of rows){for(let c=0;c<NC;c++)if(!F.oc[r*NC+c]){const d=Math.abs(c-(u.c))+Math.abs(r-rows[0])*2;if(d<bd){bd=d;bst=[r,c]}}if(bst)break}if(bst){F.q.push({t:.25,f:()=>{if(F.oc[bst[0]*NC+bst[1]]||u.dead)return;leave(F,u);u.fr=null;const f=[u.r,u.c];u.r=bst[0];u.c=bst[1];F.oc[u.r*NC+u.c]=u;u.jm={r:f[0],c:f[1],t:0,T:.5};u.stun=Math.max(u.stun,.55);ev(F,'jump',u)}})}}return F}
const ev=(F,k,a,o)=>{if(F.ev.length<400)F.ev.push(Object.assign({k,a:a&&a.id,t:F.t},o))};
const al=(F,sd)=>F.us.filter(u=>u.sd===sd&&!u.dead),foe=(F,u)=>al(F,1-u.sd);const leave=(F,u)=>{if(F.oc[u.r*NC+u.c]===u)delete F.oc[u.r*NC+u.c]};
const near=(F,u,L)=>{let b=null,d=1e9;for(const x of L){const q=dist(u,x)+((x.id*NC+u.id)%10)*.01;if(q<d){d=q;b=x}}return b};
const asp=(F,u)=>{let k=1+(u.as_||0)/100+(u.fst||0)/100;for(const b of u.bf)if(b.k==='as')k+=b.v/100;if(u.cold>0)k*=.75;return Math.min(5,u.as*k*(F.t>14?2.5:1))};
function shd(u,v,t){u.sh.push([v,t])}
function heal(F,s,u,v){if(u.dead)return;if(u.wd>0)v*=.5;const h=Math.min(v,u.mhp-u.hp);u.hp+=h;if(v>40)ev(F,'heal',u,{v:Math.round(v)})}
function hit(F,a,b,v,ty,o={}){if(b.dead||F.end)return 0;let cr=0;if(!o.no){v*=1+(a.amp||0)/100;if(a.gs&&b.mhp>1800)v*=1.25;if((!o.ab||a.cab)&&R(F)<a.cr){cr=1;v*=a.cd}if(F.t>14)v*=1+(F.t-14)*.12}const raw=v;if(ty!=='t'){v*=100/(100+(ty==='p'?b.ar:b.mr))}if(b.lo&&b.hp<b.mhp/2)v*=.8;v*=1-(b.dr||0);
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
 case'ds':{const L=foe(F,u).sort((a,b)=>a.hp-b.hp),x=L.find(e=>U[e.u]&&'AMP'.includes(e.ro))||L[0];const s=NB(x.r,x.c).filter(q=>!F.oc[q[0]*NC+q[1]])[0];if(s){leave(F,u);u.jm={r:u.r,c:u.c,t:0,T:.35};u.r=s[0];u.c=s[1];F.oc[u.r*NC+u.c]=u}u.mv=null;u.tg=x;at(.36,()=>{if(x.dead)return;ev(F,'boom',x,{r:.9,c});if(A.r)aoe(x,A.r,V,A.st);else hit(F,u,x,P(V),ty,o)});break}
 case'as':for(const x of al(F,u.sd)){x.bf.push({k:'as',v:V*k,t:5});heal(F,u,x,A.h[i]*k);ev(F,'orb',u,{to:x.id,c:'#ffb0a0'})}ev(F,'ring',u,{r:4,c});break;
 case'mt':for(let n=0;n<A.c;n++)at(.2+n*.16,()=>{const L=foe(F,u);if(!L.length)return;const x=L[Math.floor(R(F)*L.length)];ev(F,'fall',x,{c});at(.32,()=>{ev(F,'boom',x,{r:1,c});hit(F,u,x,P(V),ty,o);stun(F,x,A.st)})});break;
 case'nv':u.spin=.6;ev(F,'sun',u,{r:A.r,to:tg.id});at(.55,()=>{ev(F,'boom',tg,{r:A.r+.6,c:'#ffb03a'});aoe(tg,A.r,V,A.st);heal(F,u,u,V*.4)});break;
 case'gd':ev(F,'rain',u,{c:'#ffd84a'});for(let n=0;n<3;n++)at(.3+n*.3,()=>{for(const e of foe(F,u))hit(F,u,e,P(V)/3,ty,o);for(const x of al(F,u.sd))heal(F,u,x,A.h[i]*k/3)});break}}
const HX=1.6,HZ=1.4,cell=(r,c)=>[(c-3.75+(r&1)*.5)*HX,(5.5-r)*HZ],pos=u=>{const p=cell(u.r,u.c);if(u.mv){const q=cell(u.mv.r,u.mv.c),k=u.mv.t/u.mv.T;return[q[0]+(p[0]-q[0])*k,q[1]+(p[1]-q[1])*k]}if(u.jm){const q=cell(u.jm.r,u.jm.c),k=Math.min(1,u.jm.t/u.jm.T);return[q[0]+(p[0]-q[0])*k,q[1]+(p[1]-q[1])*k]}return p};
function step(F,u,tg){/* 사거리 안 빈 칸까지 가장 짧은 길의 첫 칸 */const S=u.r*NC+u.c,Q=[[u.r,u.c]],pv={[S]:-1};let g=-1,bd=1e9,bn=-1;for(let i=0;i<Q.length;i++){const [r,c]=Q[i],k=r*NC+c,d=dist({r,c},tg);if(d<=u.rg&&k!==S){g=k;break}if(d<bd&&k!==S){bd=d;bn=k}for(const [a,b] of NB(r,c)){const n=a*NC+b;if(pv[n]!==undefined||F.oc[n])continue;pv[n]=k;Q.push([a,b])}}if(g<0){if(bn<0||bd>=dist(u,tg))return 0;g=bn}while(pv[g]!==S)g=pv[g];leave(F,u);u.mv={r:u.r,c:u.c,t:0,T:.42};u.r=Math.floor(g/NC);u.c=g%NC;F.oc[g]=u;return 1}
function swing(F,u,tg){u.n++;u.an=.32;let v=u.ad;const o={aa:1},land=()=>{hit(F,u,tg,v,'p',o);if(u.o5&&u.n%5===0){ev(F,'five',tg);hit(F,u,tg,u.ad*u.o5/100,'t',{no:1})}if(u.zp&&u.n%3===0){for(const e of foe(F,u).sort((a,b)=>dist(tg,a)-dist(tg,b)).slice(0,4)){ev(F,'bolt',tg,{to:e.id,c:'#ffe96a'});hit(F,u,e,45+u.s*20,'m',{no:1})}}};
 if(u.mx<1e8&&!(u.lk>0))u.mn=Math.min(u.mx,u.mn+10+(u.am||0));if(u.ramp&&u.n<=15)u.ad*=1.03;if(u.fr)u.fst=(u.fst||0)+5*u.fr/5;if(u.a10&&u.n<=10)u.fst=(u.fst||0)+u.a10;if(u.ti)tit(u);
 if(u.rg>1){const T=.12+dist(u,tg)*.05;ev(F,'shot',u,{to:tg.id,c:u.sp?SP[u.sp][2]:'#ff9a4a',T});F.q.push({t:F.t+T,f:land})}else{ev(F,'poke',u,{to:tg.id});F.q.push({t:F.t+.12,f:land})}}
function tick(F,dt){if(F.end)return;F.t+=dt;if(F.q.length){const L=F.q.filter(q=>q.t<=F.t);if(L.length){F.q=F.q.filter(q=>q.t>F.t);for(const q of L)q.f()}}
 for(const u of F.us){if(u.dead)continue;if(u.jm&&(u.jm.t+=dt)>=u.jm.T)u.jm=null;for(const s of u.sh)s[1]-=dt;if(u.sh.length)u.sh=u.sh.filter(s=>s[1]>0);if(u.bf.length){for(const b of u.bf)b.t-=dt;u.bf=u.bf.filter(b=>b.t>0)}for(const k of['wd','cold','cst','an','gho','spin'])if(u[k]>0)u[k]-=dt;if(u.lk>0)u.lk-=dt;
  u.s1=(u.s1||0)+dt;if(u.s1>=1){u.s1-=1;for(const d of u.dot){d.t-=1;hit(F,d.a,u,d.v,'t',{no:1,dot:1});if(u.dead)break}if(u.dead)continue;u.dot=u.dot.filter(d=>d.t>0);if(u.rg_)heal(F,u,u,u.mhp*u.rg_/100);if(u.mr_&&u.mx<1e8)u.mn=Math.min(u.mx,u.mn+u.mr_);if(u.gr&&Math.floor(F.t)%4===0)u.ap+=u.gr;if(u.ic||u.sf)for(const e of foe(F,u))if(dist(e,u)<=2){if(u.ic)e.cold=1.2;if(u.sf){dot(e,u,'sf',e.mhp*.012+10,2);e.wd=2}}}
  if(u.dead)continue;if(u.stun>0){u.stun-=dt;continue}if(u.mv){u.mv.t+=dt;if(u.mv.t>=u.mv.T)u.mv=null;continue}if(u.cst>0)continue;if(!u.tg||u.tg.dead||dist(u,u.tg)>u.rg&&!(u.stk>0)){const L=foe(F,u);if(!L.length)continue;u.tg=near(F,u,L)}u.stk=(u.stk||0)-dt;u.atk-=dt;
  if(dist(u,u.tg)<=u.rg){if(u.ab&&u.mn>=u.mx&&!(u.lk>0)){cast(F,u);continue}if(u.atk<=0){swing(F,u,u.tg);u.atk=1/asp(F,u)}}else if((u.wt=(u.wt||0)-dt)<=0){if(!step(F,u,u.tg)){u.wt=.2;const L=foe(F,u).filter(e=>dist(u,e)<=u.rg);if(L.length)u.tg=near(F,u,L)}}}
 const a=al(F,0).length,b=al(F,1).length;if(!a||!b||F.t>=32){F.end=F.t;F.w=a&&!b?0:b&&!a?1:-1;F.left=F.w===0?a:b}}
function sim(F,dt){let n=0;while(!F.end&&n++<4000){tick(F,dt||.05);F.ev.length=0}return F}
return{BN,CD,CDR,CDP,offer,take,SP,RO,BP,NC,NR,NB0,HP0,HPN,INC,SV,TD,U,IDS,BYC,ODD,R,pick,create,all,worth,cap,give,merge,deal,reroll,buy,sell,move,traits,next,pairs,settle,deaths,bot,field,fill,fight,tick,sim,cell,pos,dist,HX,HZ}})();
