/* v635 測試：每行最後要是 OK */
(()=>{const O=[],ok=(n,c,x)=>O.push(n+' '+(x===undefined?'':JSON.stringify(x))+(c?' OK':' ✗'));
const K0=Object.keys(ROOT.chars)[0];ROOT.stor=ROOT.stor||{};
ok('原鑽、紫水晶說明',ITEMS.i1001478&&/附帶 5/.test(ITEMS.i1000405.d),ITEMS.i1000405.d);
/* 掉落：用真的 winReward */
const mid=MAPS.find(m=>m.c==='jor_dun02'&&!m.inst).mons[0];const a0=S.inv.i1000405||0,p0=S.inv.i1000608||0;S.cfg.loot.on=true;
const d=D();for(let i=0;i<3000;i++){const t={...mid,drops:[['i1000608',50]],cur:0,dead:true,exp:1,jexp:1,killer:CUR};try{winReward(d,t,[])}catch(e){ok('winReward '+e.message,false);break}}
const da=(S.inv.i1000405||0)-a0,dp=(S.inv.i1000608||0)-p0;ok('花葉:紫水晶',dp>1000&&da===dp*5,[dp,da]);
/* 焚化爐 */
for(const k of ISG_DGLW){delete S.inv[k];delete ROOT.stor[k]}const A=ISG_DGLW[0],B=ISG_DGLW[1];S.inv[A]=4;ROOT.stor[A]=3000;ROOT.stor[B]=1;const rk=mkKey(A,[],7,[]);ROOT.stor[rk]=2;ROOT.ui.dburnAll=false;
ok('可分解（各留 1）',dbSum()===3003,dbSum());const h=bjdBox();ok('畫面',/全部分解（1,001 次）/.test(h)&&/data-a2="dbkeep"/.test(h));
const sum=()=>DGLW.burn.reduce((a,k)=>a+(ROOT.stor[k]||0),0),b0=sum();dBurn(99999);ok('分解 1001 次',sum()-b0===1001&&qHave(A)===1&&qHave(B)===1&&ROOT.stor[rk]===2,[sum()-b0,qHave(A),qHave(B),ROOT.stor[rk]]);
dBurn(1);ok('不夠不會分解',qHave(A)===1&&qHave(B)===1);ROOT.ui.dburnAll=true;ROOT.stor[A]=(ROOT.stor[A]||0)+1;dBurn(1);ok('不留時全部可用',qHave(A)+qHave(B)===0,[qHave(A),qHave(B)]);ROOT.ui.dburnAll=false;
/* 保管石、遺物 */
const run=(id,dv,n,want)=>{const s0={...ROOT.stor};const I={id,dv,mem:[+K0||K0]};for(let i=0;i<n;i++)relicGive(I);const o={};for(const k of want)o[k]=+(((ROOT.stor[k]||0)-(s0[k]||0))/n).toFixed(3);return o};
const near=(o,e)=>Object.keys(e).every(k=>Math.abs(o[k]-e[k])<=e[k]*.15);
const N=20000,W=['i1001029','i1001030','i1001031','i1001032','i1001248','i1001249'];const lg=S.log&&S.log.length;
for(const [id,dv,e] of [['isg_air',0,{i1001029:.55,i1001030:.4,i1001031:.25,i1001032:.25}],['isg_air',2,{i1001029:.47,i1001030:.32,i1001031:.2,i1001032:.185}],['las',0,{i1001029:.1,i1001030:.1,i1001031:.075,i1001032:.075}],['las',2,{i1001029:.2,i1001030:.2,i1001031:.15,i1001032:.15}]]){const o=run(id,dv,N,W);ok(id+dv,near(o,e),o)}
for(const id of ['advs','advs2']){const o=run(id,0,N,['i1000405','i1001478']);ok(id+' 遺物',DUN[id].relic===1&&near(o,{i1000405:8.73,i1001478:4}),o)}
ok('遺物道具都存在',RELIC.advs.L.every(x=>BASE[x[0]]),RELIC.advs.L.length);
ok('副本畫面',/保管石/.test(dunBox()));
return O.join('\n')})()
