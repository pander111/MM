/* v635：離線掛機時 花葉：紫水晶 要維持 1：5（借低等地圖的怪暫時加花葉掉落） */
(async()=>{const out=[],wait=ms=>new Promise(r=>setTimeout(r,ms)),H=36e5,rn=Date.now.bind(Date);while(FF)await wait(100);
for(const gap of [1,24]){halt();S.job='hunter';S.lv=99;S.jlv=50;S.trans=0;Object.assign(S.st,{str:50,agi:90,dex:99,vit:60,int:30,luk:30});S.zeny=5e6;const c=C();S.inv={};
S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].wc==='bow'&&!(ITEMS[k].lv>50)&&canWield(ITEMS[k])&&(ITEMS[k].atk||0)>60);S.eq.shield=null;S.ammo={id:'arrow',n:200000};
c.map=MAPS.findIndex(m=>(m.mons||[]).length>2&&m.mons.every(x=>{const q=MON[x.id]||x;return(q.lv||99)<45&&!q.mvp&&!q.boss}));for(const m of MAPS[c.map].mons)if(!m.drops.some(d=>d[0]==='i1000608'))m.drops=[...m.drops,['i1000608',20]];
c.deathStop=0;c.autoRevive=true;c.stop90=false;S.sts={};S.auto=true;EBV++;S.hp=D().maxHp;S.sp=D().maxSp;ROOT.stor={};
lastLive=rn();offlineRun(gap*H);const t=rn();while(FF&&rn()-t<240000)await wait(100);halt();$('ovl').hidden=true;
const p=qHave('i1000608'),a=qHave('i1000405');out.push(`離線 ${gap} 小時 花葉 ${p} 紫水晶 ${a} ${p>50&&Math.abs(a/p-5)<.15?'OK':'✗'}`)}return out.join('\n')})()
