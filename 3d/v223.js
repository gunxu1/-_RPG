/* ===== v223: 시간술사 없앰 — 이미 고른 사람은 전사로. 스킬 칸은 같은 자리의 전사 스킬로, 나머지는 건드리지 않음 ===== */
function tmWar(){if(!P||P.cls!=='time')return;const f=id=>/^t[123]$/.test(id)?'w'+id[1]:id,u=a=>a.filter((x,i)=>x===null||a.indexOf(x)===i);P.cls='warrior';P.sk.slots=P.sk.slots.map(f).map((x,i,a)=>x&&a.indexOf(x)!==i?null:x);P.sk.seen=u(P.sk.seen.map(f));
 const t=setInterval(()=>{if(!started||CIN||!P)return;clearInterval(t);save();log('시간술사가 없어져서 전사로 바뀌었어요','#b9f2a1');toast('⚔️ 시간술사가 없어져서 전사로 바뀌었어요. 레벨과 장비는 그대로예요','#b9f2a1')},700)}
