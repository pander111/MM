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
{const b=[];for(const c in SKBY){const sk=SK[SKBY[c].find(i=>SK[i])];if(!sk||!sk.p4||isAoe(sk)||c==='TR_ROSEBLOSSOM')continue;const t=pile(3);aoeSplash(D(),t,sk,1,sk.k,1);if(t.pack.some(o=>lost(o)>0))b.push(c)}T('單體技不波及',b,!b.length)}
/* 3. 烙印：只有有烙印的會被第二擊打到，第一擊會給全部烙印 */
{st0();const s1=SK[SKBY.IQ_FIRST_BRAND[0]],s2=SK[SKBY.IQ_SECOND_FLAME[0]],t=pile(4),d=D();aoeSplash(d,t,s2,5,'atk',1);const a=t.pack.map(lost);aoeSplash(d,t,s1,5,'atk',1);const br=t.pack.map(o=>tscV(o,'SC_FIRST_BRAND')),b=t.pack.map(lost);aoeSplash(d,t,s2,5,'atk',1);T('烙印',[a,br,t.pack.map(o=>tscV(o,'SC_SECOND_BRAND'))],a.every(x=>!x)&&br.every(x=>x)&&t.pack.every((o,i)=>lost(o)>b[i]&&tscV(o,'SC_SECOND_BRAND')))}
/* 4. 攻擊次數 */
{const s=SK[SKBY.IG_OVERSLASH[0]];T('瞬間斬擊 1/2/3/4 隻',[1,2,3,4].map(k=>s.hits(10,pile(k))),[1,2,3,4].map(k=>s.hits(10,pile(k))).join()==='3,5,5,7');const ax=Object.keys(ITEMS).find(k=>ITEMS[k].wc==='axe'&&ITEMS[k].two),a1=Object.keys(ITEMS).find(k=>ITEMS[k].wc==='axe'&&!ITEMS[k].two),st=SK[SKBY.MT_AXE_STOMP[0]],ms=SK[SKBY.MT_MIGHTY_SMASH[0]];S.eq.weapon=ax;EBV++;const h2=st.hits(5),m0=ms.hits(10);st4Set('SC_AXE_STOMP',5,30000);const m1=ms.hits(10);S.eq.weapon=a1||null;EBV++;T('戰斧踏滅雙手斧 3／單手 1；強力粉碎 5→7',[h2,st.hits(5),m0,m1],h2===3&&st.hits(5)===1&&m0===5&&m1===7)}
/* 5. 真的跑戰鬥：五招斧頭 */
{const ax=Object.keys(ITEMS).find(k=>ITEMS[k].wc==='axe'&&ITEMS[k].two);S.job='meister';halt();C().healSk.on=false;for(const k in C().buffs)C().buffs[k].on=false;for(const c of ['MT_AXE_STOMP','MT_RUSH_QUAKE','MT_RUSH_STRIKE','MT_POWERFUL_SWING','MT_MIGHTY_SMASH']){st0();know({[c]:10});const id=SKBY[c].find(i=>SK[i]);S.eq.weapon=ax;S.eq.shield=null;EBV++;S.hp=D().maxHp;S.sp=1e5;S.ap=200;C().atk.rules=[{sk:id,lv:SK[id].max}];const t=pile(5);target=t;RT[CUR]=Object.assign(RT[CUR]||{},{target:t,mode:'fight'});let e='';for(let i=0;i<3&&!lost(t.pack[0]);i++){S.sp=1e5;S.ap=200;S.cdU={};try{fight(D());halt()}catch(x){e=String(x);break}}
  T('實戰 '+SK[id].n,[lost(t),t.pack.map(lost),e,(S.why||{})[id]],!e&&lost(t)>0&&t.pack.every(o=>lost(o)>0))}}
/* 6. 波及打死的有給獎勵 */
{st0();const s=SK[SKBY.MT_RUSH_STRIKE[0]],t=pile(4);t.pack.forEach(o=>o.cur=1);const x0=JSON.stringify([S.exp,S.kills,S.stats&&S.stats.kills]);let e='';try{aoeSplash(D(),t,s,5,'atk',1)}catch(x){e=String(x.stack)}T('波及擊倒',[t.pack.length,e,x0,JSON.stringify([S.exp,S.kills,S.stats&&S.stats.kills])],!e&&!t.pack.some(o=>!o.dead))}
return out.join('\n')})()
