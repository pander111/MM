/* gt.py tools/e25/ammot.js（v617）：離線 48 小時換箭不能變多。每行最後要是 OK */
(async()=>{const out=[];const wait=ms=>new Promise(r=>setTimeout(r,ms));
 const tot=(c,k)=>(c.inv[k]||0)+(c.ammo&&c.ammo.id===k?c.ammo.n:0)+(ROOT.stor[k]||0);
 const run=async(nm,set)=>{while(FF)await wait(100);halt();S.job='hunter';S.lv=99;S.jlv=50;Object.assign(S.st||(S.st={}),{str:50,agi:90,dex:99,vit:60,int:30,luk:30});S.zeny=5e6;const c=C();
  S.inv={};ROOT.stor={};S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].wc==='bow'&&!(ITEMS[k].lv>50)&&canWield(ITEMS[k])&&(ITEMS[k].atk||0)>60);S.eq.shield=null;
  c.map=MAPS.findIndex(m=>new Set((m.mons||[]).map(x=>eleBase((MON[x.id]||x).ele||'無1'))).size>=4&&(m.mons||[]).every(x=>((MON[x.id]||x).lv||99)<60)&&(m.mons||[]).length);
  c.arrows={on:true,n:500,type:'i1774',anyInv:true,openQ:false,ele:{水:'i1755',地:'fire_arrow',火:'ice_arrow',風:'i1756'},mob:{}};c.arrows.type='i1774'in ITEMS&&'i1774';
  c.deathStop=0;c.autoRevive=true;c.stop90=false;S.sts={};S.auto=true;S.trans=0;EBV++;S.hp=D().maxHp;S.sp=D().maxSp;S.ammo={id:'arrow',n:10};c.arrows.type='arrow';set(c);
  const ks=['arrow','i1755','fire_arrow','ice_arrow','i1756'],b=ks.map(k=>tot(S,k)),z=S.zeny,u0={...(S.stats.used||{})},kl=()=>Object.values(S.stats.kills).reduce((a,b)=>a+b,0),k0=kl();
  offlineRun(48*3600000);const t=Date.now();while(FF&&Date.now()-t<200000)await wait(200);halt();const a=ks.map(k=>tot(S,k));$('ovl').hidden=true;
  const lim=b.map(x=>x+3000*12);out.push([nm,MAPS[c.map].n||c.map,'擊殺 '+(kl()-k0),'前 '+b,'後 '+a,a.every((x,i)=>x<=lim[i])&&kl()>k0?'OK':'✗✗✗'].join('｜'))};
 await run('身上 3 萬支',c=>{S.ammo={id:'arrow',n:30000}});
 await run('箭在倉庫',c=>{S.ammo={id:null,n:0};ROOT.stor.arrow=30000;ROOT.stor.i1755=20000;ROOT.stor.ice_arrow=20000});
 await run('開箭矢筒',c=>{c.arrows.openQ=true;S.ammo={id:null,n:0};ROOT.stor.i12004=60;S.inv.i12010=20});
 await run('自動存倉',c=>{S.ammo={id:'arrow',n:30000};c.storeOn=true;c.storeAt=1;c.ih=c.ih||{};for(const k of ['arrow','i1755','ice_arrow','fire_arrow','i1756'])c.ih[k]=Object.assign({pick:true,keep:0},c.ih[k],{act:'store'})});
 if(typeof amFix==='function'){const x={arrow:77818343192034080,i1755:37802,i1774:'壞',i501:9e9};amFix(x,1e7,1e5);out.push('修正存檔｜'+JSON.stringify(x)+'｜'+(x.arrow===1e5&&x.i1755===37802&&x.i1774===1e5&&x.i501===9e9?'OK':'✗✗✗'))}
 out.push('商店有賣：'+['arrow','i1755','fire_arrow','ice_arrow','i1756','i1774','silver_arrow','i1767'].map(k=>ITEMS[k].n+(SHOP.tool.includes(k)?'○':'✗')).join('、'));
 return out.join('\n')})()
