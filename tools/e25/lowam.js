/* gt.py tools/e25/lowam.js（v629）：箭矢／子彈少於設定就補、技能消耗品不夠時戰鬥中當場補。每行最後要是 OK（舊版會有 ✗） */
(async()=>{const o=[];const ok=(n,c,x)=>o.push(n+'｜'+(x??'')+'｜'+(c?'OK':'✗✗✗'));const wait=ms=>new Promise(r=>setTimeout(r,ms));
 while(FF)await wait(100);
 const id=(c,j)=>[].concat(SKBY[c]).find(i=>!j||(SK[i].j||SK[i].job)===j)||[].concat(SKBY[c])[0];
 const setup=(job,wc,cs,fn)=>{halt();S.job=job;S.lv=250;S.jlv=50;S.trans=0;S.st={str:120,agi:110,dex:120,vit:110,int:110,luk:90};S.zeny=5e7;S.inv={};ROOT.stor={};S.sts={};S.buffs={};S.why={};S.cdU={};S.coins=10;S.stats.used={};S.sk={};S.restockCD=0;
  S.eq.shield=null;if(wc)S.eq.weapon=Object.keys(ITEMS).filter(k=>ITEMS[k].wc===wc&&ITEMS[k].slot==='weapon'&&canWield(ITEMS[k])).sort((a,b)=>(ITEMS[b].atk||0)-(ITEMS[a].atk||0))[0];
  const c=C();c.restock={};c.buffs={};c.skNoAutoRs=false;c.keepZeny=0;c.ih={};c.atk.onlySkill=true;c.atk.rules=cs.map(x=>{const i=id(x,job);S.sk[i]=5;return{sk:i,lv:5}});c.arrows={on:true,n:500,min:50,type:null,anyInv:false,openQ:true,ele:{},mob:{}};c.deathStop=0;c.autoRevive=true;c.stop90=false;c.rest.on=false;c.rest.spOn=false;S.ammo={id:null,n:0};S.auto=true;fn&&fn(c);EBV++;S.hp=D().maxHp;S.sp=D().maxSp};
 const T=()=>({n:'測試怪',ele:'水1',cur:1e9,hp:1e9});
 const low=()=>typeof ammoLow==='function'?ammoLow(T()):autoAmmo(true,T());
 const BU=SHOP.tool.find(k=>ITEMS[k].n==='子彈');/* 1 規則 */
 setup('night_watch','gun',['NW_SPIRAL_SHOOTING','NW_MIDNIGHT_FALLEN'],c=>{c.arrows.type=BU;S.ammo={id:BU,n:49}});
 low();ok('子彈剩 49：買 500',S.ammo.n===549,S.ammo.n);S.ammo.n=50;low();ok('剩 50：不動',S.ammo.n===50,S.ammo.n);
 S.ammo.n=4;ROOT.stor[BU]=300;let z=S.zeny;low();ok('倉庫有：先拿倉庫、不花錢',S.ammo.n===304&&S.zeny===z,S.ammo.n);
 S.ammo.n=4;ROOT.stor[BU]=5;low();ok('倉庫只有 5：再買',S.ammo.n>=50,S.ammo.n);
 S.ammo.n=4;C().arrows.min=200;low();ok('設定 200',S.ammo.n===504,S.ammo.n);C().arrows.min=50;
 S.ammo.n=30;C().arrows.on=false;low();ok('沒勾購買：不買',S.ammo.n===30,S.ammo.n);C().arrows.on=true;S.zeny=0;S.ammo.n=30;low();ok('沒錢：照用',S.ammo.n===30,S.ammo.n);S.zeny=5e7;
 const el=SHOP.tool.find(k=>ITEMS[k].n==='電擊彈'),ns=Object.keys(ITEMS).find(k=>ITEMS[k].t==='bullet'&&!SHOP.tool.includes(k)&&!quivOf(k));
 C().arrows.ele={水:el};S.inv={[el]:4};S.ammo={id:BU,n:300};autoAmmo(true,T());low();ok('屬性彈剩 4：換上並補滿',S.ammo.id===el&&S.ammo.n===504&&S.inv[BU]===300,S.ammo.id+' '+S.ammo.n);
 if(ns){C().arrows.ele={水:ns};S.inv={[ns]:4};S.ammo={id:BU,n:300};let sw=0,p='';for(let i=0;i<20;i++){autoAmmo(true,T());low();if(S.ammo.id!==p){sw++;p=S.ammo.id}}ok('商店沒賣的剩 4：用普通的、不來回換',S.ammo.id===BU&&sw===1,ITEMS[ns].n+' 換 '+sw);
  C().arrows.ele={};C().arrows.type=ns;S.inv={};S.ammo={id:ns,n:4};low();ok('預設是商店沒賣的、剩 4：改買普通的',ITEMS[S.ammo.id].t==='bullet'&&S.ammo.id!==ns&&S.ammo.n>=500&&S.inv[ns]===4,S.ammo.id+' '+S.ammo.n)}
 C().restock={};setup('night_watch','gun',['NW_GRENADES_DROPPING']);const gk=SK[id('NW_GRENADES_DROPPING')].items[0][0];C().restock[gk]={on:true,min:10,to:50};S.inv[gk]=12;
 skItemWarn(SK[id('NW_GRENADES_DROPPING')],gk);ok('手榴彈設 10／50、一次要 15：調高並補滿',S.inv[gk]>=15&&C().restock[gk].min>=15,JSON.stringify(C().restock[gk])+' 身上 '+S.inv[gk]);
 setup('shiranui',null,[]);S.inv={i13259:3};ok('飛刀剩 3 支別種：5 支的技能不選它',skItems(SK[id('SS_KUNAIKAITEN')],5)[0][0]!=='i13259'||SK[id('SS_KUNAIKAITEN')]==null,skItems(SK[id('SS_KUNAIKAITEN')],5)[0]);
 C().restock.i1220001={on:false,min:1,to:5};C().skNoAutoRs=true;skItemWarn(SK[id('SS_KUNAIKAITEN')],'i1220001');ok('關掉自動補：不買',!S.inv.i1220001,'');
 /* 2 真的掛機 2 小時（只用技能） */
 const map=MAPS.findIndex(m=>(m.mons||[]).length>2&&m.mons.every(x=>{const l=(MON[x.id]||x).lv||0;return l>40&&l<95}));
 const run=async(nm,job,wc,cs,fn,chk)=>{setup(job,wc,cs,c=>{c.map=map;c.spPot.on=true;fn&&fn(c)});const inf=setInterval(()=>{S.sp=D().maxSp;S.hp=D().maxHp},5);const kl=()=>Object.values(S.stats.kills).reduce((a,b)=>a+b,0),k0=kl();
  offlineRun(2*3600000);const t=Date.now();while(FF&&Date.now()-t<90000)await wait(100);clearInterval(inf);halt();$('ovl').hidden=true;const u=S.stats.used||{},y=Object.entries(u).filter(([k])=>ITEMS[k]).map(([k,n])=>ITEMS[k].n+n).join('、');
  const w=Object.entries(S.why||{}).map(([k,v])=>SK[k].n+'：'+v[0]).join('／');ok(nm,(kl()-k0>20||cs[0]==='KO_MAKIBISHI'&&u.x5>1000)&&!/不足（每次|缺少/.test(w),'擊殺 '+(kl()-k0)+'　用掉 '+y+'　'+w)};
 const am=n=>c=>{const k=needAmmo(wcls());S.ammo={id:k==='bullet'?BU:'arrow',n};c.arrows.type=S.ammo.id};
 await run('夜行者 螺旋射擊＋午夜殞落','night_watch','gun',['NW_SPIRAL_SHOOTING','NW_MIDNIGHT_FALLEN'],am(4));
 await run('遊俠 箭雨風暴','ranger','bow',['RA_ARROWSTORM'],am(4));
 await run('風鷹狩獵者 毀滅風暴','windhawk','bow',['WH_GALESTORM'],am(4));
 await run('深淵追跡者 連鎖射擊','abyss_chaser','bow',['ABC_CHAIN_REACTION_SHOT'],am(6));
 await run('宮廷樂師 大暴雨','minstrel','instrument',['WM_SEVERE_RAINSTORM'],am(9));
 await run('夜行者 落空手榴彈（設定 10／50）','night_watch','gun',['NW_GRENADES_DROPPING'],c=>{am(100)(c);S.inv[gk]=12;c.restock[gk]={on:true,min:10,to:50}});
 await run('影狼 三角釘','kagerou','dagger',['KO_MAKIBISHI'],c=>{});
 await run('靈魂 四方神符（設定 2／5）','soul_ascetic',null,['SOA_TALISMAN_OF_FOUR_BEARING_GOD','SOA_TALISMAN_OF_BLUE_DRAGON'],c=>{const k=SK[id('SOA_TALISMAN_OF_BLUE_DRAGON')].items[0][0];c.restock[k]={on:true,min:2,to:5};S.inv[k]=2});
 return o.join('\n')})()
