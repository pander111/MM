/* v640 測試：附加能力、掉落、說明。有 ✗ 就是錯 */
(()=>{halt();const o=[],ok=(n,c,x='')=>o.push((c?'OK ':'✗ ')+n+' '+x);
ok('難度名稱',IDIFF.map(x=>x.n).join()==='初級,中級,高級',IDIFF.map(x=>x.n).join());
const K=['i107396','i107397','i107398'];for(const m of K){ok(m+' 道具',!!ITEMS[m]&&/來源：烈焰湖/.test(ITEMS[m].d));const bad=ROI[m].k.filter(k=>!BASE[k]);ok(m+' 裝備 '+ROI[m].k.length,!bad.length,bad.join());ok(m+' 裝備說明',ROI[m].k.every(k=>/附加能力：生命循環的/.test(ITEMS[k].d)))}
const all=Object.keys(BASE).filter(k=>/^生命循環[:：]|^生命循環戰靴|^循環徽章[:：]/.test(BASE[k].n));ok('沒有漏掉的裝備',all.every(k=>K.some(m=>ROI[m].k.includes(k))),all.filter(k=>!K.some(m=>ROI[m].k.includes(k))).join());
const N=60000,want={i107396:[1,.5],i107397:[1,.5],i107398:[1,1,.1]};
for(const m of K){const gp=ROI[m].g,c=[0,0,0],cnt={};let bad=0;for(let i=0;i<N;i++){const L=roRoll(gp);L.forEach((x)=>{const [a,v]=x.split('-').map(Number);const si=RO_G[gp].findIndex((sl,j)=>sl.some(y=>y[0]===a&&v>=y[1]&&v<=y[2]));if(si<0)bad++;cnt[a]=1});if(m==='i107398'){c[0]++;c[1]++;if(L.length>2)c[2]++}else{c[0]++;if(L.length>1)c[1]++}}
 ok(m+' 條數機率',want[m].every((p,i)=>Math.abs(c[i]/N-p)<.01),c.map(x=>(x/N*100).toFixed(1)+'%').join());ok(m+' 範圍',!bad);ok(m+' 每項都抽得到',new Set(RO_G[gp].flat().map(x=>x[0])).size===Object.keys(cnt).length);
 ok(m+' 文字都看得懂',RO_G[gp].flat().every(x=>{const t=roTxt(x[0]+'-'+x[2]);return t&&!/undefined|NaN|（b/.test(t)}))}
/* 實際效果：一項一項看角色面板有沒有變 */
S.lv=275;S.job='knight';S.trans=1;
for(const m of K){const gp=ROI[m].g,b=ROI[m].k[0],sl=ITEMS[b].slot,eq=sl==='acc'?'acc1':sl;let miss=[];const base=()=>JSON.stringify(EB())+JSON.stringify(D());S.eq[eq]=mkKey(b,[],0,[],0);EBV++;const z=base();for(const x of RO_G[gp].flat()){S.eq[eq]=mkKey(b,[],0,[],0,[x[0]+'-'+x[2]]);EBV++;if(base()===z)miss.push(roTxt(x[0]+'-'+x[2]))}S.eq[eq]=null;EBV++;ok(m+' 穿上都有效果（'+eq+'）',!miss.length,miss.join())}
/* 一般怪、首領分開 */
{const b='i480351',e=k=>{S.eq.garment=mkKey(b,[],0,[],0,[k]);EBV++;return EB()};ok('一般魔物魔傷只對一般',e('157-10').mNorm===10&&!e('157-10').mBoss);S.eq.garment=null;EBV++}
/* 使用：附魔、卡片、精煉、階級保留；背包和身上 */
ROOT.stor={i107396:3,i107397:3,i107398:3};S.inv={};
for(const [m,b,en,cd] of [['i107396','i480349',['i312513','i312538','i312578'],'card_27384'],['i107397','i470364',[],''],['i107398','i490483',['i312981'],'']]){const k=mkKey(b,cd?[cd]:[],9,en,2);S.inv={[k]:1};gtoxDo('inv:'+k,m);const n=Object.keys(S.inv).find(x=>S.inv[x]>0&&baseOf(x)===b);ok(m+' 背包使用',n&&roOf(n).length>=1&&refineOf(n)===9&&gradeOf(n)===2&&enchOf(n).join()===enchOf(k).join()&&cardsOf(n).join()===cardsOf(k).join()&&ROOT.stor[m]===2,roOf(n).map(roTxt).join('；'));
 const sl=ITEMS[b].slot,eq='eq:'+(sl==='acc'?'acc1':sl);S.inv={};S.eq[eq.slice(3)]=n;EBV++;gtoxDo(eq,m);const w=S.eq[eq.slice(3)];ok(m+' 穿著使用',roOf(w).length>=1&&refineOf(w)===9&&ROOT.stor[m]===1);S.eq[eq.slice(3)]=null;
 gtoxDo('inv:x',m);ok(m+' 錯的裝備不扣',ROOT.stor[m]===1)}
/* 掉落 */
for(const dv of [0,1,2]){ROOT.stor={};ROOT.inst={k:'dun',id:'flake',dv,mem:[CUR],lead:CUR,fl:2,st:'run',wb:[22178]};dunFloor(ROOT.inst);const n=8000;for(let i=0;i<n;i++)cyDrop({id:22178,n:'x'});const p=CYD.flake.p[dv];ok('掉落 '+IDIFF[dv].n,K.every(k=>Math.abs((ROOT.stor[k]||0)/n*100-p)<2),K.map(k=>((ROOT.stor[k]||0)/n*100).toFixed(1)).join());ROOT.stor={};for(let i=0;i<500;i++)cyDrop({id:990181,n:'x'});ok('守護靈不掉',!Object.keys(ROOT.stor).length)}
ROOT.inst=null;ok('取得方式',/烈焰湖/.test(JSON.stringify(acqBuild().A.i107396)));
return o.join('\n')})()
