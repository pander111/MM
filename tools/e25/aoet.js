/* gt.py aoet.js：範圍技能（v607）。每行最後要是 OK */
(()=>{const out=[],T=(n,v,ok)=>out.push(JSON.stringify([n,v,ok?'OK':'✗✗✗']));S.auto=false;S.lv=250;S.jlv=60;S.hp=1e6;S.sp=1e5;P().on=false;
const st0=()=>{S.sk={};S.buffs={};S.sts={};S.cdU={};S.st4={};S.p4=null;SKV++;EBV++},know=m=>{for(const [c,l] of Object.entries(m))for(const id of SKBY[c]||[])S.sk[id]=l;SKV++;EBV++};
const base=Object.values(MON).find(m=>m.hp>1000&&!m.boss&&!m.mvp&&!m.imm&&eleOf(m.ele)==='無')||Object.values(MON)[0];
const mk=(x={})=>Object.assign(mkMob({...base,hp:1e13,def:0,vdef:0,mdef:0,flee:0,lv:1,ele:'無1',boss:false,mvp:false,res:0,mres:0},true,null),{dist:1,arrived:1},x);
const pile=n=>{const t=mk();t.pack=[];for(let i=1;i<n;i++)t.pack.push(mk());return t};
const lost=o=>1e13-o.cur;st0();
/* 1. 所有四轉範圍技：旁邊的怪吃到的傷害和主目標差不多 */
const bad=[],slow=[];let n=0;const MARK=['SC_FIRST_BRAND','SC_SECOND_BRAND','SC_HOGOGONG','SC_SERVANT_SIGN'];
for(const c in SKBY){const sk=SK[SKBY[c].find(i=>SK[i])];if(!sk||!sk.p4||!isAoe(sk))continue;n++;st0();const L=sk.max,t=pile(4),d=D();target=t;for(const o of [t,...t.pack])for(const m of MARK)tSet4(o,m,1e6,1);
  try{const mu=o=>sk.mul(L)*sk.mulT(o,L);let main=0;const h=sk.hits(L,t);if(sk.k==='magic')main=magHits(d,t,sk,L,mu(t),h);else for(let i=0;i<h*20;i++){const r=physDmg(d,t,mu(t),sk.ele,0,{nodef:sk.nodef,cc:sk.c,nc:sk.c,L,lng:skLong(sk,L)});if(!r.miss)main+=r.dmg/20}
    const f=follow4(sk,L,t,d);const t0=performance.now();aoeSplash(d,t,sk,L,sk.k,mu(t));const ms=performance.now()-t0;if(ms>20)slow.push([c,Math.round(ms)]);const v=t.pack.map(lost),av=v.reduce((a,b)=>a+b,0)/3;if(v.some(x=>!(x>0))||!(av/(main+f)>.6&&av/(main+f)<1.6))bad.push([c,sk.n,Math.round(main+f),v])}catch(e){bad.push([c,String(e)])}}
T(`四轉範圍技 ${n} 招都打得到旁邊 3 隻`,{bad,slow},!bad.length&&n>100);
/* 2. 單體技不會波及 */
{const b=[];for(const c in SKBY){const sk=SK[SKBY[c].find(i=>SK[i])];if(!sk||!sk.p4||isAoe(sk)||c==='TR_ROSEBLOSSOM'||c==='CD_ARBITRIUM')continue;const t=pile(3);aoeSplash(D(),t,sk,1,sk.k,1);if(t.pack.some(o=>lost(o)>0))b.push(c)}T('單體技不波及',b,!b.length)}
/* 3. 烙印：只有有烙印的會被第二擊打到，第一擊會給全部烙印 */
{st0();const s1=SK[SKBY.IQ_FIRST_BRAND[0]],s2=SK[SKBY.IQ_SECOND_FLAME[0]],t=pile(4),d=D();aoeSplash(d,t,s2,5,'atk',1);const a=t.pack.map(lost);aoeSplash(d,t,s1,5,'atk',1);const br=t.pack.map(o=>tscV(o,'SC_FIRST_BRAND')),b=t.pack.map(lost);aoeSplash(d,t,s2,5,'atk',1);T('烙印',[a,br,t.pack.map(o=>tscV(o,'SC_SECOND_BRAND'))],a.every(x=>!x)&&br.every(x=>x)&&t.pack.every((o,i)=>lost(o)>b[i]&&tscV(o,'SC_SECOND_BRAND')))}
/* 4. 攻擊次數 */
{const s=SK[SKBY.IG_OVERSLASH[0]];T('瞬間斬擊 1/2/3/4 隻',[1,2,3,4].map(k=>s.hits(10,pile(k))),[1,2,3,4].map(k=>s.hits(10,pile(k))).join()==='3,5,5,7');const ax=Object.keys(ITEMS).find(k=>ITEMS[k].wc==='axe'&&ITEMS[k].two),a1=Object.keys(ITEMS).find(k=>ITEMS[k].wc==='axe'&&!ITEMS[k].two),st=SK[SKBY.MT_AXE_STOMP[0]],ms=SK[SKBY.MT_MIGHTY_SMASH[0]];S.eq.weapon=ax;EBV++;const h2=st.hits(5),m0=ms.hits(10);st4Set('SC_AXE_STOMP',5,30000);const m1=ms.hits(10);S.eq.weapon=a1||null;EBV++;T('戰斧踏滅雙手斧 3／單手 1；強力粉碎 5→7',[h2,st.hits(5),m0,m1],h2===3&&st.hits(5)===1&&m0===5&&m1===7)}
/* 5. 真的跑戰鬥：五招斧頭 */
{const ax=Object.keys(ITEMS).find(k=>ITEMS[k].wc==='axe'&&ITEMS[k].two);S.job='meister';halt();C().healSk.on=false;for(const k in C().buffs)C().buffs[k].on=false;for(const c of ['MT_AXE_STOMP','MT_RUSH_QUAKE','MT_RUSH_STRIKE','MT_POWERFUL_SWING','MT_MIGHTY_SMASH']){st0();know({[c]:10});const id=SKBY[c].find(i=>SK[i]);S.eq.weapon=ax;S.eq.shield=null;EBV++;S.hp=D().maxHp;S.sp=1e5;S.ap=200;C().atk.rules=[{sk:id,lv:SK[id].max}];const t=pile(5);target=t;RT[CUR]=Object.assign(RT[CUR]||{},{target:t,mode:'fight'});let e='';for(let i=0;i<3&&!lost(t.pack[0]);i++){S.sp=1e5;S.ap=200;S.cdU={};try{fight(D());halt()}catch(x){e=String(x);break}}
  T('實戰 '+SK[id].n,[lost(t),t.pack.map(lost),e,(S.why||{})[id]],!e&&lost(t)>0&&t.pack.every(o=>lost(o)>0))}}
/* 6. 波及打死的有給獎勵 */
{st0();const s=SK[SKBY.MT_RUSH_STRIKE[0]],t=pile(4);t.pack.forEach(o=>o.cur=1);const x0=JSON.stringify([S.exp,S.kills,S.stats&&S.stats.kills]);let e='';try{aoeSplash(D(),t,s,5,'atk',1)}catch(x){e=String(x.stack)}T('波及擊倒',[t.pack.length,e,x0,JSON.stringify([S.exp,S.kills,S.stats&&S.stats.kills])],!e&&!t.pack.some(o=>!o.dead))}
/* 7. v608 次數 */
{const H=(c,t)=>SK[SKBY[c].find(i=>SK[i])].hits(SK[SKBY[c].find(i=>SK[i])].max,t),gun=g=>{S.eq.weapon=g?Object.keys(ITEMS).find(k=>ITEMS[k].wc==='gun'&&gunKind(k)===g):null;EBV++};const r=[];const E=(n,v,w)=>r.push([n,v,w]);
 for(const [c,sc,a,b] of [['BO_EXPLOSIVE_POWDER','BO_RESEARCHREPORT',3,5],['BO_MAYHEMIC_THORNS','BO_RESEARCHREPORT',3,4]]){st0();E(c,H(c,mk()),a);know({[sc]:5});const id=SKBY[sc][0];S.buffs[id]={lv:5,until:S.clock+1e6,by:CUR};EBV++;E(c+'+',H(c,mk()),b)}
 for(const [c,a,b] of [['ABC_CHASING_BREAK',5,7],['ABC_CHASING_SHOT',2,3]]){st0();E(c,H(c,mk()),a);st4Set('SC_CHASING',1,1e6);E(c+'+',H(c,mk()),b)}
 st0();gun('gatling');E('夜警格林',H('NW_THE_VIGILANTE_AT_NIGHT',mk()),7);E('夜警無視防禦',SK[SKBY.NW_THE_VIGILANTE_AT_NIGHT[0]].nodef,1);E('梅格格林',H('NW_MAGAZINE_FOR_ONE',mk()),10);gun('shotgun');E('夜警霰彈',H('NW_THE_VIGILANTE_AT_NIGHT',mk()),4);gun('grenade');E('螺旋榴彈',H('NW_SPIRAL_SHOOTING',mk()),2);gun('rifle');E('螺旋來福',H('NW_SPIRAL_SHOOTING',mk()),1);
 for(const [n,w] of [['',1],['SC_T_FIRST_GOD',2],['SC_T_SECOND_GOD',3],['SC_T_THIRD_GOD',4],['SC_T_FOURTH_GOD',5],['SC_T_FIFTH_GOD',7]]){st0();if(n)st4Set(n,1,1e6);E('四方'+n,H('SOA_TALISMAN_OF_FOUR_BEARING_GOD',mk()),w)}
 st0();for(const [n,w] of [[0,1],[5,1],[6,2],[11,3],[15,3]]){S.spheres=n;E('火焰彈'+n,H('IQ_THIRD_FLAME_BOMB',mk()),w)}S.spheres=0;
 E('墳場近',H('ABC_ABYSS_SQUARE',mk()),20);E('墳場遠',H('ABC_ABYSS_SQUARE',mk({dist:8})),10);E('野蠻',H('SHC_SAVAGE_IMPACT',mk()),3);know({GC_CLOAKINGEXCEED:5});const q=mk();E('野蠻隱身',H('SHC_SAVAGE_IMPACT',q),5);hitT(q,1);E('野蠻第二下',H('SHC_SAVAGE_IMPACT',q),3);E('天羅人形',H('SKE_ALL_IN_THE_SKY',mk({race:'人形'})),3);E('天羅',H('SKE_ALL_IN_THE_SKY',mk({race:'動物'})),1);
 T('條件次數 '+r.length+' 項',r.filter(x=>x[1]!==x[2]),r.every(x=>x[1]===x[2]))}
/* 8. 自動念咒、普攻追擊的範圍 */
{for(const c of ['WZ_METEOR','WZ_STORMGUST','MG_FIREBALL','SM_MAGNUM','CD_PETITIO','NW_BASIC_GRENADE']){st0();const t=pile(4);t.pack.forEach(o=>o.flee=0);let e='';try{for(let i=0;i<5;i++)autoCast(D(),t,c,5,'')}catch(x){e=String(x)}T('自動念咒 '+c,[lost(t),t.pack.map(lost),e],!e&&lost(t)>0&&t.pack.every(o=>lost(o)>0))}
 {st0();const t=pile(4);autoCast(D(),t,'MG_FIREBOLT',5,'');T('單體念咒不波及',t.pack.map(lost),lost(t)>0&&!t.pack.some(o=>lost(o)))}
 for(const [b,f] of [['DK_SERVANTWEAPON','svb'],['ABC_FROM_THE_ABYSS','abb'],['NW_AUTO_FIRING_LAUNCHER','']]){st0();know({[b]:5,NW_BASIC_GRENADE:5,NW_HASTY_FIRE_IN_THE_HOLE:5,NW_GRENADES_DROPPING:5});S.buffs[SKBY[b][0]]={lv:5,until:S.clock+1e6,by:CUR};EBV++;const t=pile(4);let e='';try{for(let i=0;i<200;i++){if(f)S[f]=5;proc4(D(),t)}}catch(x){e=String(x)}T('追擊 '+b,[lost(t),t.pack.map(lost),e],!e&&lost(t)>0&&t.pack.every(o=>lost(o)>lost(t)*.6))}
 {st0();const t=pile(4);t.pack.forEach(o=>o.cur=1);autoCast(D(),t,'WZ_STORMGUST',10,'');T('念咒擊倒有清掉',t.pack.map(o=>o.dead),t.pack.every(o=>o.dead))}}
/* 9. v609 普攻自詠：機率、條件、範圍 */
{const real=autoCast,W=w=>{S.eq.weapon=w?Object.keys(ITEMS).find(k=>ITEMS[k].wc===w):null;EBV++};const run=(bf,sk,L,w,n=20000)=>{st0();if(sk)know({[sk]:L});if(bf)S.buffs[SKBY[bf][0]]={lv:5,until:S.clock+1e9,by:CUR};W(w);S.abb=0;let k=0;const t=pile(1),d=D();autoCast=(a,b,c)=>{if(c==='CD_PETITIO'||c==='ABC_ABYSS_SQUARE')k++};for(let i=0;i<n;i++)proc4(d,t);autoCast=real;return Math.round(k/n*1000)/10};
 const v=[run('AB_DUPLELIGHT','CD_PETITIO',10,'mace'),run('AB_DUPLELIGHT','CD_PETITIO',5,'book'),run('AB_DUPLELIGHT','CD_PETITIO',10,'dagger'),run(null,'CD_PETITIO',10,'mace'),run('AB_DUPLELIGHT',null,0,'mace'),run('ABC_FROM_THE_ABYSS','ABC_ABYSS_SQUARE',5,'dagger'),run(null,'ABC_ABYSS_SQUARE',5,'dagger'),run('ABC_FROM_THE_ABYSS',null,0,'dagger')];
 T('自詠機率 %',v,Math.abs(v[0]-10)<1&&Math.abs(v[1]-5)<1&&Math.abs(v[5]-10)<1&&[2,3,4,6,7].every(i=>v[i]===0));
 st0();W('dagger');const t=pile(4),ap=S.ap=3;autoCast(D(),t,'ABC_ABYSS_SQUARE',5,'萬丈深淵：');T('自詠墳場波及、不恢復 AP',[lost(t),t.pack.map(lost),S.ap],S.ap===ap&&t.pack.every(o=>lost(o)>lost(t)*.6))}
return out.join('\n')})()
