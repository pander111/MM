/* gt.py tools/e25/xmt.js：聖誕襪截止時間（假時鐘）。跨過 2027/1/1 00:00 的離線掛機只能算活動內的時間。每行最後要是 OK */
(async()=>{const out=[],wait=ms=>new Promise(r=>setTimeout(r,ms)),H=36e5,rn=Date.now.bind(Date);let off=0;Date.now=()=>rn()+off;
 while(FF)await wait(100);
 /* v628：這支只測手機時間（抓不到網路時間）；網路時間看 ntt.js */ntSync=()=>null;NT.t=null;delete ROOT.ui.lastNet;
 const at=t=>{off=t-rn()},sk=()=>ROOT.stor.xsock||0,kl=()=>Object.values(S.stats.kills).reduce((a,b)=>a+b,0);
 ROOT.stor=ROOT.stor||{};
 /* 1. 正在玩的時候：差 1 秒內、剛好 0 點 */
 const live=t=>{halt();at(t);ROOT.stor.xsock=0;for(let i=0;i<50;i++)xmKill({n:'測試',mvp:1});return sk()};
 for(const [n,t,w] of [['23:59:58 還會掉',XM.end-2000,500],['00:00:00 不掉',XM.end,0],['1/1 12:00 不掉',XM.end+12*H,0]]){const g=live(t);out.push(`即時｜${n}｜${g} 隻｜${g===w?'OK':'✗✗✗'}`)}
 /* 2. 離線：a＝離開時間（離截止幾小時，負＝之前）、gap＝離線幾小時、act＝應該算幾小時 */
 let late=0;const k0=xmKill;xmKill=t=>{const b=sk();k0(t);if(sk()>b&&FF&&FF.t0+FF.now>=XM.end)late++};
 const run=async(a,gap)=>{halt();S.job='hunter';S.lv=99;S.jlv=50;S.trans=0;Object.assign(S.st||(S.st={}),{str:50,agi:90,dex:99,vit:60,int:30,luk:30});S.zeny=5e6;const c=C();S.inv={};
  S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].wc==='bow'&&!(ITEMS[k].lv>50)&&canWield(ITEMS[k])&&(ITEMS[k].atk||0)>60);S.eq.shield=null;S.ammo={id:'arrow',n:200000};
  c.map=MAPS.findIndex(m=>(m.mons||[]).length>2&&(m.mons||[]).every(x=>{const q=MON[x.id]||x;return(q.lv||99)<45&&!q.mvp&&!q.boss}));
  c.deathStop=0;c.autoRevive=true;c.stop90=false;S.sts={};S.auto=true;EBV++;S.hp=D().maxHp;S.sp=D().maxSp;
  ROOT.stor={xsock:0};late=0;const kk=kl();at(XM.end+(a+gap)*H);offlineRun(gap*H);const t=rn();while(FF&&rn()-t<240000)await wait(100);halt();const m=/聖誕襪<b>\+([\d,]+)/.exec($('ovlB').innerHTML);$('ovl').hidden=true;
  return{s:sk(),k:kl()-kk,late,ui:m?+m[1].replace(/,/g,''):0}};
 for(const [n,a,gap,act] of [['全部在活動內 24 小時',-30,24,24],['跨 0 點、短 5 小時',-3,5,3],['跨 0 點 24 小時',-12,24,12],['20:30 離開、12 小時',-3.5,12,3.5],['23:50 離開、10 小時',-1/6,10,1/6],['離開 60 小時（上限 48）',-24,60,24],['離開 100 小時、全在上限內',-50,100,48],['0 點後才離開 24 小時',0.01,24,0]]){
  const r=await run(a,gap),h=Math.min(gap,48),want=r.k/h*act*.1,tol=Math.max(6,want*.12,5*Math.sqrt(want*3));
  const ok=r.k>100&&!r.late&&r.ui===r.s&&(act?Math.abs(r.s-want)<=tol:r.s===0);
  out.push(`離線｜${n}｜應算 ${act.toFixed(2)} 小時｜擊殺 ${r.k}｜聖誕襪 ${r.s}（預期約 ${want.toFixed(0)}）｜超時掉落 ${r.late}｜${ok?'OK':'✗✗✗'}`)}
 xmKill=k0;Date.now=rn;return out.join('\n')})()
