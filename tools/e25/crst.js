/* gt.py tools/e25/crst.js（v631）：製作材料從倉庫拿。每行最後要是 OK */
(async()=>{const out=[],w=ms=>new Promise(r=>setTimeout(r,ms));while(FF)await w(100);halt();
 const ok=(n,b,x)=>out.push(`${n}｜${x==null?'':JSON.stringify(x)} ${b?'OK':'✗✗✗'}`),st=k=>ROOT.stor[k]||0,iv=k=>S.inv[k]||0;
 const M=['i937','i952','i939','i7033','i972','berserk_pot','i713'],EDP=CRAFTBY['ASC_CDP>i678'],ARR=CRAFT.find(r=>r.sk==='AC_MAKINGARROW'&&r.mats.length===1&&r.mats[0][1]===1),AM=ARR.mats[0][0];
 const setup=(job,sk,stor,inv)=>{for(let i=0;i<ROOT.chars.length;i++)withChar(i,()=>halt());const c=freshChar('測');c.job=job;c.lv=95;c.jlv=60;c.trans=true;Object.assign(c.st,{str:60,dex:90,int:60,vit:60});ROOT.chars=[c];ROOT.cur=0;for(const k in RT)delete RT[k];loadRT(0);ROOT.parties=[];normalize(S);S.zeny=1e7;S.sk={...S.sk,...sk};ROOT.stor={...stor};S.inv={...inv};C().ih={};C().restock={};C().craft=[];C().craftStor=false;ROOT.ui.craftStor=undefined;EBV++;S.hp=D().maxHp;S.sp=D().maxSp;mode='search';target=null;timer=null};
 const all=n=>Object.fromEntries(M.map(k=>[k,n]));
 setup('t_assassin',{asc_cdp:1},all(5),{i937:2});S.sp=50;ok('毒藥瓶：技能可用、能做 1（SP 50）',craftMax(EDP)===1,craftMax(EDP));
 doCraft(EDP,1);ok('先用身上的，其他從倉庫',iv('i937')===1&&st('i937')===5&&M.slice(1).every(k=>st(k)===4),ROOT.stor);
 S.sp=1e5;ROOT.ui.craftStor=false;ok('關掉開關：不能做',craftMax(EDP)===0);ROOT.ui.craftStor=true;S.hp=D().maxHp;doCraft(EDP,9999);ok('全做：做到材料用完、沒有負數',M.slice(1).every(k=>!(k in ROOT.stor))&&st('i937')+iv('i937')===2&&Object.values(ROOT.stor).every(v=>v>0)&&Object.values(S.inv).every(v=>v>=0),[ROOT.stor,S.inv]);
 ui.craftSk='ASC_CDP';ROOT.stor=all(3);const h=VIEWS.bag();ok('畫面：顯示倉庫數量、開關',/＋倉庫 3/.test(h)&&/data-a2="crstor" checked/.test(h));
 setup('t_alchemist',{am_pharmacy:10,lpotion:10,am_twilight1:1},{},{});const tw=twiNeed('AM_TWILIGHT1');for(const k in tw.need)ROOT.stor[k]=tw.need[k]+7;for(const k of tw.guide)ROOT.stor[k]=1;S.sp=500;
 twilight('AM_TWILIGHT1');ok('黃昏製藥：倉庫材料扣對、製作書不消耗',Object.keys(tw.need).every(k=>st(k)===7)&&tw.guide.every(k=>st(k)===1)&&iv('white')>50&&!st('white'),iv('white'));
 {const F=CRAFT.find(r=>r.g==='forge'&&ITEMS[r.out].w>=50),HV=Object.keys(ITEMS).find(k=>ITEMS[k].w===10);S.inv={[HV]:Math.floor(D().maxW/10)};S.ammo={id:'',n:0};const n0=iv(F.out);ok('太重：用了倉庫材料的成品進倉庫',crGive(F.out,1,1)===true&&st(F.out)===1&&iv(F.out)===n0);ok('太重：只用身上材料的照舊放身上',crGive(F.out,1,0)===false&&iv(F.out)===n0+1)}
 const auto=(cs,e,act,stor)=>{setup('hunter',{ac_makingarrow:1},{[AM]:1000,...stor},{});S.sp=1e5;C().craftStor=cs;C().craft=[{id:ARR.id,...e}];C().ih[ARR.out]={pick:true,act,keep:0};S.ammo={id:'',n:0};autoCraft()};
 auto(false,{min:0,to:500},'none');ok('自動：沒勾不動倉庫',st(AM)===1000&&!iv(ARR.out));
 auto(true,{min:0,to:500},'none');ok('自動：勾了做到 500',iv(ARR.out)>=500&&iv(ARR.out)<500+ARR.n&&st(AM)===1000-Math.ceil(500/ARR.n),[iv(ARR.out),st(AM)]);ok('CRST 有還原',CRST===null);
 auto(true,{min:0,to:0},'none');ok('自動：0／0 不動倉庫',st(AM)===1000);
 auto(true,{min:0,to:500},'sell');ok('自動：成品會賣掉的不動倉庫',st(AM)===1000);
 auto(true,{min:0,to:500},'store',{[ARR.out]:500});ok('自動：會存倉的，倉庫的也算',st(AM)===1000);
 for(const [hr,mat] of [[3,5],[24,5],[24,1000]]){auto(false,{min:100,to:500},'none');ROOT.stor[AM]=mat;C().craftStor=true;C().restock={};C().map=MAPS.findIndex(m=>m.n==='巴西原野'&&!m.reb);S.eq.weapon=null;S.auto=true;saveRT();
  offlineRun(hr*3600000);while(FF)await w(20);$('ovl').hidden=true;halt();const used=mat-st(AM),got=iv(ARR.out)+st(ARR.out);ok(`離線 ${hr} 小時、材料 ${mat}：成品沒有憑空變多`,used>0&&got===used*ARR.n,[used,got,ARR.n])}
 return out.join('\n')})()
