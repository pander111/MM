/* v616：固定詠唱、四轉坐騎、博愛治癒、天龍氣息、爆氣散彈。gt.py tools/e25/fctt.js，每行最後要是 OK */
(()=>{const out=[],T=(n,v,ok)=>out.push([n,v,ok?'OK':'✗✗✗']);S.auto=false;
const set=(job,m,lv)=>{S.job=job;S.lv=lv||230;S.jlv=60;S.trans=1;S.sk={};for(const c in m)for(const id of SKBY[c]||[])S.sk[id]=m[c];S.buffs={};S.sts={};S.cdU={};for(const k in S.st)S.st[k]=60;SKV++;EBV++;S.hp=1e9;S.sp=D().maxSp;S.hp=D().maxHp;return D()};
const id=c=>(SKBY[c]||[]).find(i=>SL(i))||(SKBY[c]||[])[0];
const buf=(c,lv)=>{S.buffs[id(c)]={lv,until:S.clock+9e5,by:CUR};EBV++};
const P2=(c,L)=>{const sk=SK[id(c)],d=D(),a=castT(sk,L,d),f=castFix(sk,L,d);return [a,f,castNote(sk,L,d)]};
/* 十六夜：全部忍者詠唱技能固定＝0，變動減半 */
for(const job of ['kagerou','oboro','shinkiro','shiranui']){set(job,{KO_IZAYOI:5,NJ_KAENSIN:10,NJ_KOUENKA:10,NJ_BAKUENRYU:5,NJ_HYOUSYOURAKU:5,NJ_KAMAITACHI:5});
 const L=Object.values(SK).filter(s=>/^(NJ|KO|SS|OB|KG)_/.test(s.c||'')&&(s.cast||s.fct)),d0=D(),b=L.map(s=>[castT(s,s.max||1,d0),castFix(s,s.max||1,d0)]);buf('KO_IZAYOI',5);const d=D();
 const bad=L.filter((s,i)=>castFix(s,s.max||1,d)!==0||Math.abs(castT(s,s.max||1,d)-(b[i][0]-b[i][1])/2)>2).map(s=>s.n);T(job+' 十六夜 '+L.length+' 招',[bad,b.filter(x=>x[1]>0).length+' 招原本有固定',P2('NJ_KOUENKA',10)],!bad.length);
 T(job+' MATK',SK[id('KO_IZAYOI')].eff(5).matk,SK[id('KO_IZAYOI')].eff(5).matk===150);T('說明',SK[id('KO_IZAYOI')].d(5),true)}
/* 其他固定詠唱技能：取最高，不疊加 */
set('arch_mage',{WL_COMET:5,WL_SOULEXPANSION:5,MG_FIREBOLT:10});const c0=P2('WL_COMET',5),f0=P2('MG_FIREBOLT',10);
S.sk[id('WL_RADIUS')]=3;SKV++;EBV++;const c1=P2('WL_COMET',5),f1=P2('MG_FIREBOLT',10);T('半徑擴大 -20%，只對咒術士魔法',[c0,c1,f0[1],f1[1]],Math.abs(c1[1]-c0[1]*.8)<2&&f1[1]===f0[1]);
buf('AB_SECRAMENT',5);const c2=P2('WL_COMET',5);T('＋聖典 5（-50%，取最高）',c2,Math.abs(c2[1]-c0[1]*.5)<2&&Math.abs((c2[0]-c2[1])-(c0[0]-c0[1]))<3);
buf('WM_DANCE_WITH_WUG',5);const c3=P2('WL_COMET',5);T('＋與狼共舞 5（-70%，取最高）',c3,Math.abs(c3[1]-c0[1]*.3)<2);
buf('WA_SWING_DANCE',5);T('＋搖擺舞不變',P2('WL_COMET',5),P2('WL_COMET',5)[1]===c3[1]);
S.buffs={};S.sk[id('WL_RADIUS')]=0;SKV++;EBV++;const sp0=spc(SK[id('WL_SOULEXPANSION')],5);buf('WL_TELEKINESIS_INTENSE',5);const c4=P2('WL_COMET',5);T('終極念力 變動 -50%',c4,Math.abs((c4[0]-c4[1])-(c0[0]-c0[1])/2)<3&&c4[1]===c0[1]);T('終極念力 靈魂爆炸 SP',[sp0,spc(SK[id('WL_SOULEXPANSION')],5)],Math.abs(spc(SK[id('WL_SOULEXPANSION')],5)-sp0/2)<=1);
T('精靈靈魂 Lv5',SK[id('SP_SOULFAIRY')].eff(5),SK[id('SP_SOULFAIRY')].eff(5).castP===10);
/* 加速子彈：真的用 onCast */
set('rebellion',{RL_HEAT_BARREL:5,GS_TRACKING:10});const g0=P2('GS_TRACKING',10),as0=D().aspd;S.coins=10;buf('RL_HEAT_BARREL',5);SK[id('RL_HEAT_BARREL')].onCast(5);EBV++;const g1=P2('GS_TRACKING',10);T('加速子彈 10 枚 固定 -50%、ASPD +5',[g0,g1,as0,D().aspd],Math.abs(g1[1]-g0[1]/2)<2&&D().aspd>as0);
/* 坐騎 */
for(const [j,m,w] of [['rune_knight',{RK_DRAGONTRAINING:5},'dragon'],['dragon_knight',{RK_DRAGONTRAINING:5},'dragon'],['ranger',{RA_WUGRIDER:3},'warg'],['windhawk',{RA_WUGRIDER:3},'warg'],['mechanic',{NC_MADOLICENCE:5},'mado'],['meister',{NC_MADOLICENCE:5},'mado'],['royal_guard',{KN_RIDING:1},'bird'],['imperial_guard',{KN_RIDING:1},'bird'],['dragon_knight',{KN_RIDING:1},'bird'],['cardinal',{},null]]){if(!JOBS[j]){T('沒有職業 '+j,Object.keys(JOBS).filter(x=>JOBS[x].four),false);continue}set(j,m);S.madoOff=false;T('坐騎 '+JOBS[j].n,heroMount(),heroMount()===w)}
/* 天龍氣息、爆氣散彈 */
set('dragon_knight',{DK_DRAGONIC_BREATH:10});{const d=D(),t=FXT(),m=R4.DK_DRAGONIC_BREATH(10,t,d),e=Math.floor((3550+7*traitTot(d.E).pow+10*(d.maxHp*.25+d.maxSp*.5)*.05)*S.lv/100);T('天龍氣息（沒光環）',[m,e],Math.abs(m-e)<6)}
for(const f of [0,1,5]){set('sura',{SR_RAMPAGEBLASTER:5,MO_EXPLOSIONSPIRITS:f},150);const sk=SK[id('SR_RAMPAGEBLASTER')];T('爆氣散彈 爆氣'+f,[sk.mul(5),sk.mulT({eshk:S.clock+9},5)*sk.mul(5),sk.fd(5)],Math.abs(sk.mul(5)-(17.5+2*f))<.02&&Math.abs(sk.mulT({eshk:S.clock+9},5)*sk.mul(5)-(27.5+3*f)*150/120)<.05)}
/* 博愛治癒 */
{const cap=[],o=log;log=(k,t)=>cap.push(t);const A=[];for(const L of [1,2,3,4,5]){set('cardinal',{AL_HEAL:10,CD_DILECTIO_HEAL:L});C().healSk={on:false,pct:60,m:{CD_DILECTIO_HEAL:{on:true,pct:60}}};S.ap=200;S.hp=Math.floor(D().maxHp*.1);const h=S.hp,b=healAmt(D(),10,{j:CUR});hiHeal(D(),0,1);A.push([S.hp-h,b])}log=o;T('博愛治癒 1～5 級',[A,cap],A.every((x,i)=>x[0]>=x[1]*(1+[.1,.25,.3,.35,.4][i])*.9&&x[0]<=x[1]*(1+[.1,.25,.3,.35,.4][i])*1.6))}
/* 所有說明都能產生 */
{const er=[];for(const i in SK){const s=SK[i];for(let L=1;L<=(s.max||1);L++)try{const t=s.d?s.d(L):'';if(/undefined|NaN/.test(t))er.push(i+L+t.slice(0,60))}catch(e){er.push(i+e)}}T('技能說明',er.slice(0,8),!er.length)}
return out.map(x=>JSON.stringify(x)).join('\n')})()
