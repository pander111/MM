/* gt.py healt.js：回復技能測試（v601）。每行 [項目, 結果]，結果不對就看 hiHeal／healUI */
(()=>{const out=[],T=(n,v)=>out.push([n,v]);
const learn=(job,m)=>{S.job=job;S.lv=170;S.jlv=60;S.sk={};for(const [c,l] of Object.entries(m)){const id=(SKBY[c]||[]).find(i=>SK[i]&&jobHas(i))||(SKBY[c]||[])[0];S.sk[id]=l}SKV++;EBV++;S.st={str:1,agi:1,vit:80,int:120,dex:100,luk:1};S.buffs={};S.sts={};S.cdU={};const d=D();S.hp=Math.floor(d.maxHp*.3);S.sp=d.maxSp;return D()};
const jobHas=i=>true;
const logs=()=>(S.log||[]).slice(-3);let L0=[];
const oldLog=log;const cap=[];log=(k,t)=>{cap.push(t)};
const run=(n,f)=>{cap.length=0;const sp=S.sp,hp=S.hp;const r=f();T(n,{r:!!r,hp:S.hp-hp,sp:S.sp-sp,log:cap.slice()})};
let d=learn('arch_bishop',{AL_HEAL:10,AB_HIGHNESSHEAL:5,AB_CHEAL:3});
C().healSk={on:true,pct:60};
T('SL',[SL('heal'),SLC('AB_HIGHNESSHEAL'),d.maxHp,d.maxSp]);
T('ui',healUI().replace(/<[^>]+>/g,'|').replace(/\|+/g,'|'));
run('大主教單人第1次=高階',()=>hiHeal(D(),0,1));
S.hp=10;run('冷卻中=不放',()=>hiHeal(D(),0,1));
S.cdU={};S.hp=10;C().healSk.m.AB_HIGHNESSHEAL.on=false;run('取消勾選=不放',()=>hiHeal(D(),0,1));
C().healSk.m.AB_HIGHNESSHEAL={on:true,pct:20};S.hp=Math.floor(D().maxHp*.3);run('30%血、設20%=不放',()=>hiHeal(D(),0,1));
C().healSk.on=false;S.hp=Math.floor(D().maxHp*.1);run('只關治癒術、高階照放',()=>hiHeal(D(),0,1));
S.cdU={};S.hp=10;S.sp=100;run('SP不夠=不放',()=>hiHeal(D(),0,1));
/* 組隊 */
S.sp=D().maxSp;C().healSk={on:true,pct:60};const me=CUR;while(ROOT.chars.length<3){const c=freshChar('隊友'+ROOT.chars.length);c.lv=100;c.st.vit=50;ROOT.chars.push(c)}
const p=typeof P==='function'?P():null;T('party',p&&JSON.stringify(p).slice(0,200));
if(p){p.on=true;p.members=[0,1,2];for(const j of [1,2]){const o=ROOT.chars[j];o.cfg.map=C().map;o.hp=1}
 T('partyOn',[partyOn(),inParty(CUR)]);S.hp=D().maxHp;S.cdU={};
 run('組隊兩人低=燦爛聖光',()=>healMates(D()));T('mates',[1,2].map(j=>ROOT.chars[j].hp));
 for(const j of [1,2])ROOT.chars[j].hp=j===1?1:withChar(j,()=>D().maxHp);S.cdU={};
 run('組隊一人低=高階',()=>healMates(D()));ROOT.chars[1].hp=1;run('高階冷卻=治癒術',()=>healMates(D()));
 ROOT.chars[1].hp=1;run('supportMates',()=>supportMates(D()));p.on=false}
/* 裝備 SP／治癒量 */
C().healSk={on:true,pct:60};S.hp=10;
const J=c=>cardEff(c,cardCtx(S,0,0)).e;T('en181',J('en181')||null);
for(const [job,m] of [['cardinal',{AL_HEAL:10,AB_HIGHNESSHEAL:5,AB_CHEAL:3,CD_REPARATIO:5,CD_DILECTIO_HEAL:5}],['summoner',{SU_TUNABELLY:5}],['spirit_handler',{SU_TUNABELLY:5,SH_KI_SUL_WATER_SPRAYING:7}],['sura',{SR_GENTLETOUCH_CURE:5}],['alchemist',{AM_POTIONPITCHER:5}],['novice',{NV_FIRSTAID:1}],['knight',{}]]){learn(job,m);C().healSk={on:true,pct:60};T(job+' ui',healUI().replace(/<[^>]+>/g,'|').replace(/\|+/g,'|'));for(let i=0;i<4;i++){S.hp=Math.max(1,Math.floor(D().maxHp*.3));run(job+i,()=>hiHeal(D(),0,1))}}
log=oldLog;return out.map(x=>JSON.stringify(x)).join('\n')})()
