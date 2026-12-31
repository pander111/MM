(()=>{const o=[],ck=(n,v,w)=>o.push(`${n}：${JSON.stringify(v)} ${JSON.stringify(v)===JSON.stringify(w)?'OK':'✗ 應該是 '+JSON.stringify(w)}`),ok=(n,b,x)=>o.push(`${n}${x!=null?'（'+x+'）':''} ${b?'OK':'✗'}`);
const L=eggL();ck('武器、頭盔',[L.w.length,L.h.length],[39,18]);o.push(`卡片：MVP ${L.mvp.length}、BOSS ${L.boss.length}、一般 ${L.nor.length}、影子 ${SH_EX.length}`);
ck('價格 39',EGG_N.map(n=>eggCost(n)),[39,390,3900,39000]);ck('價格 20',EGG_N.map(n=>eggCost(n,20)),[20,200,2000,20000]);
const stor=()=>Object.values(ROOT.stor).reduce((a,b)=>a+b,0);
for(const e in EGG){for(let p=0;p<60;p++){const T=eggTable(e,p),s=T.reduce((a,t)=>a+t.p,0);if(Math.abs(s-100)>1e-9||T.some(t=>!(t.p>0)||!t.l.length||t.l.some(k=>!ITEMS[k]||!ITEMS[k].n)))o.push(`✗ ${e} 第 ${p} 期 ${s}`);if(typeof GODITEMS!=='undefined'&&T.some(t=>t.l.some(k=>{const b=baseOf(k);return GODITEMS.has?GODITEMS.has(b):b in GODITEMS})))o.push('✗ 有神器 '+e)}
 const T=eggTable(e),N=1e6,c=new Map();for(let i=0;i<N;i++){const t=eggRoll(T).t;c.set(t,(c.get(t)||0)+1)}let bad=0;for(const t of T){const x=N*t.p/100,g=c.get(t)||0;if(Math.abs(g-x)>5*Math.sqrt(x)+3)bad++}ok(`${EGG[e].n} 100 萬抽和標示機率相符`,!bad,`剩餘道具 ${eggP(T[T.length-1].p)}`);
 ROOT.stor={};ROOT.gaTk={};ROOT.coin=39000+389;ui.gaArm=null;eggPull(e,1100);ck('1,100 抽第一次按不扣',ROOT.coin,39389);const t0=performance.now();eggPull(e,1100);ck('第二次按才扣、票根 1,100',[ROOT.coin,ROOT.gaTk[e]],[389,1100]);ok('獎勵有進倉庫',stor()>=1100&&Object.keys(ROOT.stor).every(k=>ITEMS[k]),`${stor()} 個、${(performance.now()-t0).toFixed(0)}ms`);
 eggPull(e,11);ck('錢不夠不能抽',ROOT.coin,389);eggPull(e,1);ck('單抽',[ROOT.coin,ROOT.gaTk[e]],[350,1101]);
 // 票根
 ROOT.stor={};const LL=eggTkL(e);ui.eggK={};ROOT.gaTk[e]=EGG[e].tk-1;ui.eggK[e]=LL[LL.length-1];eggTk(e);ck('少 1 張不能換',stor(),0);ROOT.gaTk[e]=EGG[e].tk+5;ui.eggK[e]='i1';if(LL.length>1){eggTk(e);ck('亂填的不能換',stor(),0)}ui.eggK[e]=LL[LL.length-1];eggTk(e);ck('換到 '+ITEMS[LL[LL.length-1]].n,[ROOT.stor[LL[LL.length-1]],ROOT.gaTk[e]],[1,5]);
 ui.gaE=e;const h=gachaView();ok(e+' 畫面',!/undefined|NaN|\[object/.test(h),h.length)}
// 輪替涵蓋全部
const cov=(a,n)=>{const s=new Set();for(let p=0;p<100;p++)eggRot(a,n,p).forEach(k=>s.add(k));return s.size};ck('輪替涵蓋',[cov(L.ws,4),cov(L.hs,2),cov(L.ms,3)],[39,18,L.mvp.length]);
// 原本的轉蛋
ui.gaE='o';ROOT.stor={};ROOT.coin=22220;gaPull(1);gaPull(11);gaPull(110);gaPull(110);ck('舊轉蛋 1＋11＋110',ROOT.coin,20000);gaPull(1100);gaPull(1100);ck('舊轉蛋 1,100',[ROOT.coin,Object.values(ROOT.stor).reduce((a,b)=>a+b,0)>=1222],[0,true]);ok('舊轉蛋畫面',!/undefined|NaN/.test(gachaView()));
const A=acqBuild().A;for(const k of ['i400694','i640053','i1001249','entk',L.mvp[0],L.nor[0]])o.push(ITEMS[k].n+'：'+A[k].map(e=>e.w).slice(-2).join('｜'));
o.push('本期：'+['eq','card'].map(e=>eggTable(e).filter(t=>t.top&&t.l.length===1&&!t.n).map(t=>ITEMS[t.l[0]].n).join('、')).join(' ／ '));
o.push('MVP 卡：'+L.mvp.map(k=>ITEMS[k].n).join('、'));
return o.join('\n')})()
