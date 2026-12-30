/* gt.py tools/e25/ammos.js（v618）：買來的箭不能不見、不能一直重買。每行最後要是 OK */
(()=>{const o=[];const b0=JSON.parse(JSON.stringify(ROOT.chars[CUR]));while(ROOT.chars.length<3){const c=JSON.parse(JSON.stringify(b0));c.name='隊'+ROOT.chars.length;ROOT.chars.push(c)}
 const E=['水','地','火','風'],K={水:'i1755',地:'fire_arrow',火:'ice_arrow',風:'i1756'},all=['arrow',...Object.values(K)];
 const go=(nm,n,act,ini)=>{let S0;ROOT.stor={};ROOT.chars.forEach((c,i)=>withChar(i,()=>{halt();S.job='hunter';S.lv=99;S.zeny=5e7;S.inv={};S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].wc==='bow'&&canWield(ITEMS[k]));S.eq.shield=null;S.ammo={id:'arrow',n:3000};S.stats.zout={};S.stats.zin={};const g=C();g.arrows={on:true,n,type:'arrow',anyInv:true,openQ:false,ele:{...K},mob:{}};g.storeOn=true;g.ih={};for(const k of all)g.ih[k]={act,keep:0};for(const k in g.restock)g.restock[k].on=false}));if(ini)ini();
  const tot=()=>all.reduce((s,k)=>s+(ROOT.stor[k]||0)+ROOT.chars.reduce((a,c)=>a+(c.inv[k]||0)+(c.ammo.id===k?c.ammo.n:0),0),0);let used=0;const t0=tot(),z0=ROOT.chars.reduce((a,c)=>a+c.zeny,0);
  for(let r=0;r<400;r++)ROOT.chars.forEach((c,i)=>withChar(i,()=>{autoAmmo(true,{n:'測',ele:E[(r+i)%4]+'1'});const u=Math.min(S.ammo.n,20);S.ammo.n-=u;used+=u;if(r%5===4){townQ='負重 存倉';mode='town';townStep();halt()}}));
  const buy=ROOT.chars.reduce((a,c)=>a+(c.stats.zout['箭矢／子彈']||0),0),lost=t0+buy/3-used-tot(),fee=z0-ROOT.chars.reduce((a,c)=>a+c.zeny,0)-buy;
  o.push([nm,'用 '+used,'買 '+buy/3+' 支（'+buy+'z）','不見 '+Math.round(lost),'其他花費 '+fee,(act==='sell'?lost>=0&&lost<=9000:Math.abs(lost)<1)&&buy/3<=used+n*4*3?'OK':'✗✗✗'].join('｜'))};
 for(const [n,l] of [[500,'買 500'],[50000,'買 5 萬']])for(const a of ['none','store','sell'])go(l+'・'+a,n,a);
 go('倉庫有箭',500,'store',()=>{for(const k of all)ROOT.stor[k]=30000});return o.join('\n')})()
