/* gt.py tools/e25/offspd.js（v623）：組隊離線時，快取的能力值要和重新計算的一樣；順便量時間。每行最後要是 OK */
(async()=>{const out=[],wait=ms=>new Promise(r=>setTimeout(r,ms));while(FF)await wait(100);halt();
 const js=['windhawk','trouvere','troubadour','cardinal','arch_mage','elemental_master'];
 const PF=[/^(AC|HT|SN|RA|WH)_/,/^(DC|BD|CG|WM|WA|TR|AC)_/,/^(BA|BD|CG|WM|MI|TR|AC)_/,/^(AL|PR|HP|AB|CD)_/,/^(MG|WZ|HW|WL|AG)_/,/^(MG|SA|PF|SO|EM)_/];
 ROOT.chars=js.map((k,i)=>{const c=freshChar('測'+i);c.job=k;c.lv=230;c.jlv=48;c.trans=1;Object.assign(c.st,{str:60,agi:110,dex:120,vit:90,int:100,luk:40});return c});
 ROOT.parties=[{name:'T',members:js.map((_,i)=>i),expMode:'even',lootMode:'even'}];loadRT(0);ROOT.cur=0;
 for(let j=0;j<js.length;j++)withChar(j,()=>{normalize(S);for(const id in SKC)if(SK[id]&&PF[j].test(SKC[id]))S.sk[id]=SK[id].max;SKV++;S.auto=true;C().map=165;C().partySupport=true;C().deathStop=0;C().autoRevive=true;
  for(const id in S.sk)if(SK[id].sup||SK[id].song||SK[id].eff)C().buffs[id]={on:true,lv:SK[id].max};{const w=['bow','whip','instrument','mace','staff','staff'][j];S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].t==='eq'&&ITEMS[k].slot==='weapon'&&ITEMS[k].wc===w&&(ITEMS[k].atk||0)>60&&canWield(ITEMS[k]))||null;S.ammo={id:'arrow',n:50000}}S.zeny=1e9;EBV++;S.hp=D().maxHp;S.sp=D().maxSp});
 let n=0,bad=0,by=0;const why={},t=performance.now();offlineRun(3600000);
 while(FF&&performance.now()-t<200000){await wait(0);for(let j=0;j<js.length;j++)withChar(j,()=>{by=Math.max(by,Object.values(S.buffs).filter(b=>b.until>S.clock&&b.ps).length);const a=JSON.stringify(D()),b=JSON.stringify(D1());n++;if(a!==b){bad++;why[S.job]=1}})}
 const k=ROOT.chars.reduce((a,c)=>a+Object.values(c.stats.kills).reduce((x,y)=>x+y,0),0);
 out.push(`能力值｜比 ${n} 次、不同 ${bad} 次 ${Object.keys(why)}｜身上最多 ${by} 首歌｜${n>50&&!bad&&by>0?'OK':'✗✗✗'}`);
 out.push(`離線 1 小時 6 人｜${((performance.now()-t)/1000).toFixed(1)} 秒、擊殺 ${k}｜${!FF&&k>0?'OK':'✗✗✗'}`);$('ovl').hidden=true;return out.join('\n')})()
