(()=>{const o=[],ck=(n,v,w)=>o.push(`${n}：${JSON.stringify(v)} ${JSON.stringify(v)===JSON.stringify(w)?'OK':'✗ 應該是 '+JSON.stringify(w)}`),sum=a=>a.reduce((x,y)=>x+y,0);
ROOT.stor=ROOT.stor||{};
ck('轉蛋總和',Math.round((sum(GA_CONS.map(x=>x[2]))+GA_P_TOP*gaPool().tops.length+GA_P_NOR*gaPool().nor.length+GA_P4T+GA_PSH*(gaPool().sh||[]).length)*100)/100,100);
{const P=gaPool(),N=2e5;let c=0,h={};for(let i=0;i<N;i++){const x=gaRoll(P).k;h[x]=(h[x]||0)+1}c=h.i106202/N*100;ck('抽到發光隕石碎片約 5%（'+c.toFixed(2)+'%）',Math.abs(c-5)<.25,true);ck('最後一項也抽得到',h.i6225>0,true)}
ck('PACK',PACKF.i106202.map(x=>x[1]),[1,1,1,1,1,1]);ck('可以打開',!!ITEMS.i106202.pack,true);
/* 塔內小怪 */
for(const id of ['stw','stb'])for(const fl of [1,2]){ROOT.inst={k:'dun',id,dv:0,mem:[0],lv0:250,fl,st:'run',tp:dunPool(DUN[id],250)};dunFloor(ROOT.inst);const M=MAPS[INSTMAP].mons;ck(`${id} ${fl} 段浮塵`,M.length>0&&M.every(m=>m.drops.filter(d=>d[0]==='i1000372').length===1&&m.drops.find(d=>d[0]==='i1000372')[1]===10),true)}
ck('原本的魔物沒被改',dunPool(DUN.stw,250).every(id=>!MON[id].drops.some(d=>d[0]==='i1000372')),true);
ROOT.inst={k:'dun',id:'ogch',dv:0,mem:[0],lv0:250,fl:2,st:'run'};dunFloor(ROOT.inst);ck('宿舍',MAPS[INSTMAP].mons.map(m=>[m.n,m.count]),[['汙染的幽靈劍士',6],['汙染的四處徘徊的弓箭手',6],['變異白色騎士',2]]);
ck('古城其他段沒有浮塵',MAPS[INSTMAP].mons.some(m=>m.drops.some(d=>d[0]==='i1000372')),false);
for(let dv=0;dv<3;dv++){delete S.inv.i1001599;delete ROOT.stor.i1001599;ROOT.inst={k:'dun',id:'stb',dv,mem:[0],lv0:275,sg:0,fl:1,t0:Date.now(),back:{}};instEnd(true);ck('參宿四難度 '+dv,qHave('i1001599'),[0,0,5][dv])}
ui.dvx=0;ck('初級不列未知碎片',/未知的隕石碎片<\/[^>]*>? 0|未知的隕石碎片 0/.test(dunBox()),false);ui.dvx=0;
const m=MON[20574];ck('魔物',[m.n,m.lv,m.hp,m.size,m.race,m.ele,m.drops.find(d=>d[0]==='card_27384')],['變異白色騎士',185,2450483,'大','不死','暗3',['card_27384',.01]]);
/* 兌換 */
const qi=QREC.findIndex(r=>r.k==='card_27384');for(const k of ['card_27384','card_27385'])delete S.inv[k];S.inv.i25866=49;delete ROOT.stor.i25866;qMake(qi,1);ck('49 個不能換',qHave('card_27384'),0);S.inv.i25866=20;ROOT.stor.i25866=30;qMake(qi,1);ck('50 個（身上＋倉庫）換 1 張',[qHave('card_27384'),qHave('i25866')],[1,0]);
/* 效果：武器、盾牌各插一張 */
S.job='wizard';S.lv=99;S.trans=0;for(const k in S.eq)S.eq[k]=null;const W=Object.keys(ITEMS).find(k=>!k.includes('|')&&ITEMS[k].t==='eq'&&ITEMS[k].slot==='weapon'&&ITEMS[k].slots>0&&!CARDJS[k]&&/rod|staff/.test(ITEMS[k].wc||'')),H=Object.keys(ITEMS).find(k=>!k.includes('|')&&ITEMS[k].slot==='shield'&&ITEMS[k].slots>0&&!CARDJS[k]);
const E=(a,b)=>{S.eq.weapon=mkKey(W,a?['card_27384']:[],0,[]);S.eq.shield=mkKey(H,b?['card_27385']:[],0,[]);EBV++;const e=D().E,s=JSON.stringify;return{matk:D().matk||e.matk,e}};
const pickS=e=>Object.fromEntries(Object.entries(e).filter(([k,v])=>v&&typeof v==='object'&&('中' in v||'大' in v)));
const e0=E(0,0),e1=E(1,0),e2=E(0,1),e3=E(1,1);o.push('武器 '+W+' 盾 '+H,'白騎 '+JSON.stringify(pickS(e1.e)),'卡利斯格 '+JSON.stringify(pickS(e2.e)),'兩張 '+JSON.stringify(pickS(e3.e)),'MATK 差 '+JSON.stringify([e0.matk,e1.matk]));
const A=acqBuild().A;for(const k of ['i106202','i1000372','i1001599','card_27384','i1000442'])o.push(k+' '+ITEMS[k].n+' → '+(A[k]||[]).map(e=>e.w).join('｜'));
for(const k of ['card_27384','card_27385','i25866','i25867','i1001599','i1000372','i1000442','i106202'])o.push('【'+ITEMS[k].n+'】'+BASE[k].d.replace(/\n/g,' / '));
ROOT.inst=null;return o.join('\n')})()
