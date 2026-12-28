/* gt.py boostt.js：加成道具自動續用（v612） */
(()=>{const out=[],T=(n,v,ok)=>out.push(JSON.stringify([n,v,ok?'OK':'✗✗✗']));
const m0=ROOT.chars[CUR];while(ROOT.chars.length<2)ROOT.chars.push(normalize(JSON.parse(JSON.stringify({...m0,name:'隊友'})))||ROOT.chars[0]);
const run=(nm,set,{auto=true,mode:md='search',want=1}={})=>{halt();S.auto=auto;const c=C();c.supOnly=c.assistOnly=c.assist=false;c.rest.on=c.rest.spOn=false;c.storeOn=false;for(const k in c.restock)c.restock[k].on=false;c.boostAuto={iexp2:true};S.boost={};S.sts={};S.inv.iexp2=97;S.hp=D().maxHp;S.sp=D().maxSp;target=null;mode=md;sitting=false;set&&set(c);let e='';
  try{for(let i=0;i<3;i++){step();halt()}}catch(x){e=String(x)}const a=97-(S.inv.iexp2||0);S.boost.exp2=S.boost.exp2?S.clock-1:0;try{for(let i=0;i<3;i++){step();halt()}}catch(x){e+=String(x)}const b=97-(S.inv.iexp2||0);T(nm,[a,b,mode,(S.lastStep||[])[0],e],!e&&a===want&&b===want*2)};
const P0=P();P0.on=true;P0.members=[0,1];ROOT.chars[1].cfg.map=C().map;ROOT.chars[1].cfg.assistOnly=false;
run('純輔助',c=>{c.supOnly=true});run('只協助、等隊友引怪',c=>{c.assistOnly=true});run('坐下休息',c=>{c.rest.on=true;c.rest.hpTo=95;S.hp=D().maxHp*.3},{mode:'rest'});run('找怪',c=>{});run('沒掛機不喝',null,{auto:false,want:0});
run('沒勾不喝',c=>{c.boostAuto={}},{want:0});run('背包 0',c=>{S.inv.iexp2=0},{want:97/1});out.pop();
return out.join('\n')})()
