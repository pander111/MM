/* gt.py autot.js：自動施放開關、吸氣攻、全氣注入（v603）。每行 [項目, 結果, 是否正確] */
(()=>{const out=[],T=(n,v,ok)=>out.push([n,v,ok?'OK':'✗✗✗']);S.auto=false;
const learn=(job,m)=>{S.job=job;S.lv=170;S.jlv=60;S.sk={};for(const [c,l] of Object.entries(m)){for(const id of SKBY[c]||[])S.sk[id]=l}SKV++;EBV++;S.st={str:50,agi:1,vit:80,int:80,dex:80,luk:1};S.buffs={};S.sts={};S.cdU={};S.spheres=0;delete C().autoSk;return D()};
const oldLog=log,cap=[];log=(k,t)=>{cap.push(t)};
const loop=(n,ms=800)=>{cap.length=0;for(let i=0;i<n;i++){careRes(D());S.clock+=ms}return cap.slice()};
const M={MO_CALLSPIRITS:5,MO_ABSORBSPIRITS:1,CH_SOULCOLLECT:1,SR_ASSIMILATEPOWER:1,SR_POWERVELOCITY:1,SR_RAISINGDRAGON:10};
let d=learn('sura',M);S.sp=Math.floor(d.maxSp*.1);let L=loop(20);T('預設：低 SP 跑 20 輪',L,!L.some(x=>/^吸氣/.test(x))&&L.length===1);
const ui1=autoUI();T('設定畫面',ui1.replace(/<[^>]+>/g,'|').replace(/\|+/g,'|'),/吸氣攻/.test(ui1)&&/吸氣</.test(ui1)&&/狂蓄氣/.test(ui1));
T('預設值',[asO('MO_ABSORBSPIRITS'),asO('SR_ASSIMILATEPOWER'),asO('CH_SOULCOLLECT')],!asO('MO_ABSORBSPIRITS').on&&!asO('SR_ASSIMILATEPOWER').on&&asO('CH_SOULCOLLECT').on);
C().autoSk.MO_ABSORBSPIRITS.on=true;S.sp=Math.floor(D().maxSp*.1);S.cdU={};L=loop(20);T('開吸氣：16 秒內次數',L,L.filter(x=>/^吸氣/.test(x)).length<=4&&L.some(x=>/^吸氣/.test(x)));
C().autoSk.MO_ABSORBSPIRITS.on=false;C().autoSk.SR_ASSIMILATEPOWER.on=true;
/* 15 顆 = 15% */
for(const id of SKBY.SR_RAISINGDRAGON)S.buffs[id]={lv:10,until:S.clock+3e5,by:CUR,eff:{}};EBV++;S.spheres=0;S.cdU={};d=D();S.sp=Math.floor(d.maxSp*.2);const sp0=S.sp;L=loop(2);T('潛龍昇天 15 顆吸氣攻',[L,d.maxSp,S.sp-sp0],S.sp-sp0===Math.floor(d.maxSp*.15)-30&&S.spheres===0);
S.sp=Math.floor(d.maxSp*.2);L=loop(5,900);T('冷卻 5 秒內不再放',L,!L.some(x=>/^吸氣攻/.test(x)));
S.cdU={};S.sp=Math.floor(d.maxSp*.6);S.spheres=15;L=loop(3);T('SP 60%（設定 50%）不放',L,!L.length&&S.spheres===15);
C().autoSk.CH_SOULCOLLECT.on=false;C().autoSk.MO_CALLSPIRITS.on=false;S.spheres=0;L=loop(5);T('狂蓄氣、蓄氣關掉',L,!L.length);
/* 全氣注入 */
while(ROOT.chars.length<4){const c=freshChar('隊友'+ROOT.chars.length);ROOT.chars.push(c)}const p=P();p.on=true;p.members=[0,1,2,3];const me=CUR;
const O=j=>ROOT.chars[j];[1,2,3].forEach((j,i)=>{O(j).job=['knight','inquisitor','sura'][i];O(j).lv=100;O(j).cfg.map=C().map;O(j).hp=100;O(j).spheres=0;O(j).cfg.buffs={}});
C().partySupport=true;const pv=SKBY.SR_POWERVELOCITY.find(i=>SL(i));C().buffs={[pv]:{on:true,lv:1,early:0,spMin:0,party:true}};S.buffs={};EBV++;
const go=()=>{cap.length=0;S.sp=D().maxSp;const r=supportMates(D());return [r,S.spheres,O(1).spheres,O(2).spheres,O(3).spheres,cap.slice()]};let g;
S.spheres=4;g=go();T('只有 4 顆＝不放',g,!g[0]&&S.spheres===4);
S.spheres=5;g=go();T('5 顆給審判官（武僧系優先）',g,g[0]&&g[1]===0&&g[3]===5&&g[2]===0);
g=go();T('自己 0 顆＝不會憑空給',g,!g[0]&&g[4]===0);
O(3).cfg.buffs={[pv]:{on:true}};S.spheres=5;g=go();T('對方也開全氣注入＝不給，改給騎士',g,g[0]&&g[4]===0&&g[2]===5);
O(3).cfg.buffs={};for(const id of SKBY.SR_RAISINGDRAGON)O(3).buffs[id]={lv:10,until:O(3).clock+3e5,by:3,eff:{}};EBV++;S.spheres=15;g=go();T('15 顆給有潛龍昇天的修羅',g,g[4]===15&&g[1]===0);
S.spheres=5;g=go();T('全員都有＝不放',g,!g[0]);
O(2).spheres=0;C().buffs[pv].only={[bKey(O(2).name)]:false};g=go();T('沒勾的隊友不給',g,!g[0]);
/* 復活開關 */
S.sk={};for(const id of SKBY.ALL_RESURRECTION||[])S.sk[id]=4;SKV++;EBV++;S.inv.i717=5;C().autoSk={ALL_RESURRECTION:{on:false}};T('復活術關掉',SLA('ALL_RESURRECTION'),SLA('ALL_RESURRECTION')===0&&SLC('ALL_RESURRECTION')===4);
/* 全部 AUTOS：名稱存在、關得掉 */
{const bad=AUTOS.filter(([c])=>!(SKBY[c]||[]).length||!hsk(c)||!hsk(c).n).map(x=>x[0]);T('AUTOS 代碼都存在',bad,!bad.length)}
T('同步設定',SYNCX['掛機技能'],SYNCX['掛機技能'].includes('autoSk'));p.on=false;log=oldLog;
return out.map(x=>JSON.stringify(x)).join('\n')})()
