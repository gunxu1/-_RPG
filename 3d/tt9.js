// 칭호 창 ??? · 시작화면 단추 · 상점 확인
const L=require('./lib');(async()=>{const b=await L.launch(),s=await L.serve('new3d.html'),u=await L.user(b,s,'t9',{live:false,ctx:{viewport:{width:390,height:844}}});await u.pg.goto(s.url);await u.pg.waitForTimeout(2500);console.log('시작화면',await u.pg.evaluate(()=>[...document.querySelectorAll('#ln button')].filter(e=>e.offsetWidth).map(e=>e.innerText.replace(/\s+/g,' '))));await u.pg.screenshot({path:'o9/t9_s.png'});await u.open();
console.log('칭호',await u.t("(()=>{P.tt.own=[0,1];return[1,2,5].map(k=>{const d=document.createElement('div');d.innerHTML=tdet(k);return d.innerText.replace(/\\s+/g,' ')})})()"));
console.log('패왕',await u.t("(()=>{P.x=TFX;P.y=TFY+20;tfOpen();const e=document.getElementById('tfw');const v=e&&e.offsetWidth>0;tfX();return v})()"));
console.log('소식',await u.pg.evaluate(()=>1),u.errs.slice(0,3));process.exit()})().catch(e=>{console.log('실패',String(e).slice(0,400));process.exit(1)})
