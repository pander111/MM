/* gt.py tools/e25/ntt.js：活動用網路時間（v628）。手機時鐘和網路時間分開假造。每行最後要是 OK */
(async()=>{const out=[],wait=ms=>new Promise(r=>setTimeout(r,ms)),H=36e5,rn=Date.now.bind(Date);let dev=0,net=0,fail=0,slow=0;
 const add=(n,ok,x)=>out.push(`${n}｜${x}｜${ok?'OK':'✗✗✗'}`);
 while(FF||NT.run)await wait(100);
 add('GitHub 版真的抓到 Date',NT.t!=null&&Math.abs(ntNow()-rn())<2500,`差 ${Math.round(ntNow()-rn())} ms`);
 const g0=ntGet;Date.now=()=>rn()+dev;ntGet=async()=>{if(slow)await wait(slow);if(fail)throw 1;return{t:rn()+net,rt:0}};
 const set=async(d,n,f)=>{dev=d-rn();net=n-rn();fail=0;if(f){fail=1;NT.t=null}await ntSync()},sk=()=>ROOT.stor.xsock||0;
 ROOT.stor=ROOT.stor||{};
 const live=()=>{ROOT.stor.xsock=0;for(let i=0;i<20;i++)xmKill({n:'測試',mvp:1});return sk()};
 for(const [n,d,t,f,w] of [['手機往回調、真的已截止',-5,1,0,0],['手機快 1 天、真的還沒截止',20,-4,0,200],['抓不到、手機 12/31',-5,1,1,200],['抓不到、手機 1/1',1,-1,1,0]]){halt();delete ROOT.ui.lastNet;await set(XM.end+d*H,XM.end+t*H,f);const g=live();add('即時｜'+n,g===w,g+' 隻')}
 /* 抓到之後才往回調手機（還沒重新抓）、以及調完後斷網重開 */
 delete ROOT.ui.lastNet;await set(XM.end+H,XM.end+H);dev-=5*H;add('即時｜抓到後才往回調',live()===0,sk()+' 隻');
 lastLive=Date.now();save();NT.t=null;add('即時｜往回調再斷網重開',live()===0,sk()+' 隻');
 await set(XM.ex-H,XM.ex+H);add('兌換｜手機往回調、真的過期',!xmEx(),'不能換');await set(XM.ex+H,XM.ex-H);add('兌換｜手機快、真的沒過期',xmEx(),'可以換');
 {const h=xmView();add('畫面｜顯示網路時間',h.includes('時間判斷：網路時間，台灣 01/10 23:00'),'')}
 const ov=(a,b)=>Math.max(0,Math.min(b,XM.end)-Math.max(a,XM.st))/H;
 /* 離線：d＝手機現在、t＝真的現在（離截止幾小時）、gap＝手機算的離線時數、n0＝上次網路時間（null＝沒有） */
 const run=async(d,t,gap,n0,f,sl)=>{halt();S.job='hunter';S.lv=99;S.jlv=50;S.trans=0;Object.assign(S.st||(S.st={}),{str:50,agi:90,dex:99,vit:60,int:30,luk:30});S.zeny=5e6;const c=C();S.inv={};
  S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].wc==='bow'&&!(ITEMS[k].lv>50)&&canWield(ITEMS[k])&&(ITEMS[k].atk||0)>60);S.eq.shield=null;S.ammo={id:'arrow',n:200000};
  c.map=MAPS.findIndex(m=>(m.mons||[]).length>2&&(m.mons||[]).every(x=>{const q=MON[x.id]||x;return(q.lv||99)<45&&!q.mvp&&!q.boss}));
  c.deathStop=0;c.autoRevive=true;c.stop90=false;S.sts={};S.auto=true;EBV++;S.hp=D().maxHp;S.sp=D().maxSp;ROOT.stor={xsock:0};
  while(NT.run)await wait(20);dev=XM.end+d*H-rn();net=XM.end+t*H-rn();fail=f||0;slow=sl||0;NT.t=null;if(n0==null)delete ROOT.ui.lastNet;else ROOT.ui.lastNet=XM.end+n0*H;
  const k0=Object.values(S.stats.kills).reduce((a,b)=>a+b,0);offlineRun(gap*H);const z=rn();while(FF&&rn()-z<240000)await wait(100);halt();$('ovl').hidden=true;slow=0;return{s:sk(),k:Object.values(S.stats.kills).reduce((a,b)=>a+b,0)-k0}};
 for(const [n,d,t,gap,n0,act,f,sl] of [['正常：時鐘準、跨 0 點',2,2,5,-3,3],['手機往回調 10 小時、離線 5 小時都在截止後',-4,6,5,1,0],['手機快 1 天、離線 5 小時都在活動內',22,-2,5,-7,5],['手機往後調 48 小時（真的只離開 2 小時、截止後）',50,2,48,0,0],['手機往後調 3 小時（截止前真的離開 1 小時）',2,-1,4,-2,1],['手機往後調 30 小時：真的時段落在推算段，不給',29,-1,31,-2,0],['抓不到：照手機時間',2,9,5,null,3,1],['網路慢 2 秒：會等',-4,6,5,null,0,0,2000]]){
  const r=await run(d,t,gap,n0,f,sl),want=r.k/gap*act*.1,tol=Math.max(6,want*.12,5*Math.sqrt(want*3));
  add('離線｜'+n,r.k>100&&(act?Math.abs(r.s-want)<=tol:r.s===0),`擊殺 ${r.k}、聖誕襪 ${r.s}（預期約 ${want.toFixed(0)}）`)}
 ntGet=g0;Date.now=rn;return out.join('\n')})()
