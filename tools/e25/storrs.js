/* gt.py tools/e25/storrs.js（v627）：商店不賣的道具從倉庫自動補。每行最後要是 OK */
(async()=>{const out=[],w=ms=>new Promise(r=>setTimeout(r,ms));while(FF)await w(100);halt();
 const K='i578',ok=(n,b,x)=>out.push(`${n}｜${x==null?'':JSON.stringify(x)} ${b?'OK':'✗✗✗'}`);
 const setup=(stor,inv,r)=>{for(let i=0;i<ROOT.chars.length;i++)withChar(i,()=>halt());const c=freshChar('測');c.job='hunter';c.lv=85;c.jlv=50;Object.assign(c.st,{agi:80,dex:90,int:20});ROOT.chars=[c];ROOT.cur=0;for(const k in RT)delete RT[k];loadRT(0);ROOT.parties=[];normalize(S);S.zeny=1e7;ROOT.stor={[K]:stor};S.inv={[K]:inv,white:500};C().restock={[K]:r};C().ih={};S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].t==='eq'&&ITEMS[k].slot==='weapon'&&ITEMS[k].wc==='bow'&&ITEMS[k].atk>60&&canWield(ITEMS[k]));S.ammo={id:'arrow',n:1e6};EBV++;S.hp=D().maxHp;S.sp=D().maxSp;mode='search';target=null;timer=null};
 const R1={on:true,min:50,to:1000};
 setup(5000,0,{...R1});storRs();ok('身上 0 → 拿 1000',S.inv[K]===1000&&ROOT.stor[K]===4000&&S.zeny===1e7,[S.inv[K],ROOT.stor[K]]);
 S.inv[K]=60;storRs();ok('60 個不拿',S.inv[K]===60);S.inv[K]=49;storRs();ok('49 個補滿',S.inv[K]===1000&&ROOT.stor[K]===3049);
 ok('整理不會存回去',stoQty(K)===0&&sellQty(K)===0);
 setup(300,0,{...R1});storRs();ok('倉庫不夠就全拿',S.inv[K]===300&&ROOT.stor[K]===0);
 setup(0,0,{...R1});storRs();townQ='';townStep();halt();ok('倉庫空：不花錢買、不一直回城',S.zeny>=1e7-40&&!(S.inv[K]>0),S.zeny);
 setup(5000,0,{...R1,on:false});storRs();ok('沒勾不拿',!S.inv[K]&&ROOT.stor[K]===5000);
 setup(5000,0,{...R1});C().restock={white:{on:true,min:10,to:600}};S.inv.white=5;townStep();halt();ok('商店有賣的照舊用買的',S.inv.white===600&&S.zeny<1e7,S.inv.white);
 setup(5000,0,{...R1});C().spPot={on:true,pct:90};C().spList=[K];S.sp=1;usePotions(D());ok('戰鬥中拿出來並喝掉',S.inv[K]===999&&S.sp>1,[S.inv[K],Math.round(S.sp)]);
 for(const h of [3,24]){setup(1e6,0,{...R1});C().spPot={on:true,pct:95};C().spList=[K];S.sk.double=10;C().atk.rules=[{sk:'double',lv:10,mon:'',once:false,spPct:0,cond:'',ele:''}];C().map=MAPS.findIndex(m=>m.n==='巴西原野'&&!m.reb);S.auto=true;saveRT();
  offlineRun(h*3600000);while(FF)await w(20);$('ovl').hidden=true;halt();const used=1e6-(ROOT.stor[K]||0)-(S.inv[K]||0);ok(`離線 ${h} 小時：有吃、身上不超過 1000`,used>0&&(S.inv[K]||0)<=1000&&S.inv[K]>=0&&ROOT.stor[K]>0,[used,S.inv[K],ROOT.stor[K]])}
 return out.join('\n')})()
