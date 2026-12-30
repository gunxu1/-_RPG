/* ===== v221: 직업마다 다른 무기 =====
   저장되는 종류(검·도끼·망치)는 그대로 두고, 보이는 모양·이름·동작만 든 사람의 직업에 맞춤 */
const WCK={warrior:'대검',priest:'십자가',mage:'마술봉',archer:'활',time:'시계',fate:'카드'},WCN={대검:'대검',십자가:'십자가 지팡이',마술봉:'마술봉',활:'활',시계:'시계 지팡이',카드:'카드 부채'},WCO=['대검','십자가','마술봉','활','시계','카드'];
const isWp=t=>t==='검'||t==='도끼'||t==='망치',wK=(t,c)=>isWp(t)?WCK[c===undefined?P&&P.cls:c]||'대검':'',wT=(t,c)=>WCN[wK(t,c)]||t;
/* 공격 간격은 직업마다 다르고 초당 피해는 같음(성직자만 1.25배, v224). 예전 검·도끼(초당 2.833)·망치(2.684, 사거리 95, 주변 전체)보다 낮아지는 사람이 없게 함 */
const WSC={};for(const[k,cd]of[['대검',.6],['십자가',.55],['마술봉',.45],['활',.4],['시계',.5],['카드',.35]])WSC[k]={cd,m:Math.round(cd*(k==='십자가'?3550:2840))/1000,rg:95,aoe:1};
const wS=()=>WSC[wK('검')];
/* 가방·2D 화면용 무기 그림 60장 */
const WPA=new Image();let WPOK=0;const wpaLoad=()=>new Promise(r=>{const f=()=>{WPOK=WPA.naturalWidth>0?1:0;r()};setTimeout(r,5000);WPA.onload=f;WPA.onerror=()=>r();WPA.src='@@WPA@@';if(WPA.complete&&WPA.naturalWidth)f()});
function wpSpr(c,k,g,x,y,s){const i=WCO.indexOf(k);c.drawImage(WPA,g*160,i*160,160,160,x,y,s,s)}
function wIcon(k,g){const W=96,H=112,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),q=GC6[g];if(g>=6){const l=x.createRadialGradient(48,56,4,48,56,50);l.addColorStop(0,q+'88');l.addColorStop(1,q+'00');x.fillStyle=l;x.fillRect(0,0,W,H)}x.translate(48,56);if(k!=='카드')x.rotate(k==='활'?.25:.5);x.imageSmoothingQuality='high';x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=5;x.shadowOffsetY=2;const s=k==='카드'?96:112;wpSpr(x,k,g,-s/2,-s/2,s);return c.toDataURL()}
/* 휘두르는 소리: 직업마다 다름 */
function wSnd(k,n){const r=[1,.94,1.06][n],sv=.6;if(k==='대검'){sfxP(n===2?'whm':'wax',.78,.9*r,.08)}
 else if(k==='십자가'){sfxP('wsw',.4,.8*r,.1);[784,1047,1568].forEach((f,i)=>sfxT(f*r,f*r,.5,.035,'sine',.8,i*.03));if(n===2)sfxP('bell',.2,1.3,.7)}
 else if(k==='마술봉'){[1319,1760,2349].forEach((f,i)=>sfxT(f*r,f*r*1.25,.16,.045,'triangle',.6,i*.035));sfxN(3000,7000,.14,.05,1.4,'bandpass',.4)}
 else if(k==='활'){const m=n===2?3:1;for(let i=0;i<m;i++){sfxT(300*r,120,.09,.2,'triangle',.15,i*.03);sfxN(5200,1400,.16,.13,1,'bandpass',.15,.02+i*.03)}}
 else if(k==='시계'){sfxT(2100,2100,.035,.09,'square',.2);sfxT(1500,1500,.035,.09,'square',.2,.08);sfxP('wsw',.42,.72*r,.1);if(n===1)sfxT(300,1200,.3,.05,'sine',.6)}
 else{for(let i=0;i<(n===2?5:3);i++)sfxN(2600+i*500,6400,.05,.17,1.1,'bandpass',.1,i*.032);sfxP('wsw',.22,1.35*r,.05)}}
/* 기존 유저: 한 번만, 가장 높은 등급 무기로 바꿔 듦. 지금 무기보다 약해지면 바꾸지 않음 */
function wBest(){if(!P||P.wcv)return;P.wcv=1;const N=s=>String(s).replace(/(검|도끼|망치)(?=( \+\d+)?$)/,wT('검'));if(P.fr){if(P.fr.best&&P.fr.best.w)P.fr.best.w=N(P.fr.best.w);for(const l of P.fr.log||[])if(l&&l.w)l.w=N(l.w)}if(Array.isArray(P.hist))for(let i=0;i<P.hist.length;i++)P.hist[i]=N(P.hist[i]);
 let b=-1;const I=P.inv||[];I.forEach((it,i)=>{if(!it||!isWp(it.t)||P.lv<it.l)return;const c=b<0?null:I[b];if(!c||it.g>c.g||it.g===c.g&&iv(it)>iv(c))b=i});const n=I[b],o=P.w;
 if(n&&(!o||n.g>=o.g&&iv(n)>iv(o))){P.w=n;if(o)I.splice(b,1,o);else I.splice(b,1);P.hp=Math.min(P.hp,MHP());toast('⚔️ 가장 좋은 무기로 바꿔 들었어요: '+nm(n),GC[n.g])}save();try{ren()}catch(e){}}
