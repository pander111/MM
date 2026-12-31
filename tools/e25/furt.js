(()=>{const o=[],ck=(n,v,w)=>o.push(`${n}：${JSON.stringify(v)} ${JSON.stringify(v)===JSON.stringify(w)?'OK':'✗ 應該是 '+JSON.stringify(w)}`);
const F=Object.keys(ITEMS).filter(k=>!k.includes('|')&&/^狂怒/.test(ITEMS[k].n)&&ITEMS[k].t==='eq');
ck('可附魔件數',F.filter(k=>EN_IT[k]).length,57);ck('不能附魔的',F.filter(k=>!EN_IT[k]).map(k=>ITEMS[k].n),['狂怒戰盾[1]','狂怒暗器刀(左手)[1]']);
ROOT.stor=ROOT.stor||{};const MT=['i1001031','i1001032','i1001249','i1001033'],set=(a)=>MT.forEach((m,i)=>{delete S.inv[m];ROOT.stor[m]=a[i]}),hv=()=>MT.map(m=>qHave(m));
const R0=Math.random;
// 頭盔：兩洞、升階、清除
S.job='arch_mage';S.lv=275;const H='i400694';S.zeny=1e7;set([30,30,29,0]);S.inv[H]=1;xeRoll(H,'fs3');ck('純粹結晶 29 顆不能附',[S.inv[H],hv()],[1,[30,30,29,0]]);
set([90,90,90,4]);xeRoll(H,'fs3');let k=Object.keys(S.inv).find(x=>baseOf(x)===H);ck('第 4 洞 SPL 強化',[enchOf(k),hv(),S.zeny],[['fs3'],[60,60,60,4],9500000]);
xeRoll(k,'fs3');ck('第 3 洞不能選第 4 洞的能力',enchOf(k),['fs3']);xeRoll(k,'en4815');k=EN_UI.item;ck('第 3 洞 魔力1',enchOf(k),['fs3','en4815']);
xeUp(k,1);k=EN_UI.item;ck('升 2 級用 1 個',[enchOf(k)[1],qHave('i1001033')],['en4814',3]);xeUp(k,1);k=EN_UI.item;ck('升 3 級用 3 個',[enchOf(k)[1],qHave('i1001033')],['en4813',0]);xeUp(k,1);ck('3 級不能再升',enchOf(EN_UI.item)[1],'en4813');
{let bad=0,okn=0;const N=4000;for(let i=0;i<N;i++){S.inv={[k]:1};set([30,30,30,0]);S.zeny=5e5;EN_UI.item=k;xeReset(k);xeReset(k);if(S.zeny||hv().some(x=>x))bad++;const v=Object.keys(S.inv);if(v.length!==1)bad++;else if(!enchOf(v[0]).length)okn++}ck('清除 4000 次：裝備消失或沒扣材料',bad,0);ck('成功率約 80%（實際 '+(okn/N*100).toFixed(1)+'%）',okn/N>.77&&okn/N<.83,true)}
// 能力數值
const ctx=(lv,tr,g)=>{S.lv=lv;S.tr=Object.assign({pow:0,sta:0,wis:0,spl:0,con:0,crt:0},tr);return cardCtx(S,0,g||0)},ef=(c,lv,tr,g)=>cardEff(c,ctx(lv,tr,g)).e;
ck('SPL強化 100 點',ef('fs3',240,{spl:100}),{matkP:10,mEle:Object.fromEntries(Object.values(C_EL).map(x=>[x,10]))});ck('239 級沒效果',ef('fs3',239,{spl:100}),{});ck('SPL 110 只算 100',ef('fs3',275,{spl:110}).matkP,10);ck('SPL 99',ef('fs3',275,{spl:99}).matkP,9);
o.push('全部頭盔能力 @100：'+Array.from({length:13},(_,i)=>enName('fs'+i)+' '+effText(ef('fs'+i,275,{pow:100,sta:100,wis:100,spl:100,con:100,crt:100}))).join(' | '));
o.push('寶石/能量 無階、B、A：'+['fe0','fe7','fr1','fr9'].map(c=>enName(c)+[0,3,4].map(g=>effText(ef(c,275,{},g))).join(' / ')).join(' | '));
for(let i=0;i<10;i++)for(const c of['fe'+i,'fr'+i])for(const [g,v] of[[0,5],[2,5],[3,10],[4,15]]){const e=ef(c,275,{},g),L=Object.values(e).flatMap(x=>typeof x==='object'?Object.values(x):[x]);if(L.length!==2||L.some(x=>x!==v))o.push('✗ '+c+' '+g+JSON.stringify(e))}
// 每一件都能附
for(const b of F.filter(k=>EN_IT[k])){const c=XE[EN_IT[b].t];let k=b;S.inv={[b]:1};ROOT.stor={};S.zeny=1e8;for(const m of MT)ROOT.stor[m]=999;for(const p of [4,3]){xeRoll(k,c.s[p].pk.l[p]);k=EN_UI.item}if(enchOf(k).length!==2||!ITEMS[k]||S.inv[k]!==1)o.push('✗ '+ITEMS[b].n+' '+k)}
// 裝上去真的有加：SPL 強化（計算 D）
{const m=mkKey(H,[],0,['fs3','i29071'],0);S.job='arch_mage';S.lv=275;S.tr={pow:0,sta:0,wis:0,spl:100,con:0,crt:0};S.eq={head:mkKey(H,[],0,[],0)};EBV++;const a=D().E.matkP||0;S.eq.head=m;EBV++;const b=D().E.matkP||0;ck('穿上頭盔 MATK% 多 10＋4',b-a,14)}
{const W='i640053',m=mkKey(W,[],0,['fe1','fr2'],4);const g=mkKey(W,[],0,[],4);S.eq={weapon:g};EBV++;const a=D().E;const a1=[(a.mRace||{}).龍族||0,(a.race||{}).龍族||0];S.eq.weapon=m;EBV++;const b=D().E;ck('A 階火焰魔杖 龍族型能量',[(b.mRace||{}).龍族-a1[0],(b.race||{}).龍族-a1[1]],[15,15])}
// 來源
for(const r of ['fas','las','lasH'])o.push(r+' 遺物機率合計 '+RELIC[r].L.reduce((a,x)=>a+x[1],0).toFixed(2)+'，壞道具：'+RELIC[r].L.filter(x=>!ITEMS[x[0]]).length);
o.push('BOSS 掉落 '+['21981','21982'].map(i=>MON[i].n+JSON.stringify(MON[i].drops.filter(d=>/1001248|1001249/.test(d[0])))).join(' '));
{const i=DGLW.cvt.findIndex(x=>x[0]==='i1001249');ROOT.stor={i1001248:11,i1000608:10,i1000405:50};S.inv={};dCvt(i,99);ck('晶石 11 換 2 個結晶',[S.inv.i1001249,qHave('i1001248')],[2,1])}
{ROOT.stor={};const n=20000;for(let i=0;i<n;i++)relicGive({id:'las',dv:2,mem:[0]});o.push('高級拉斯甘德遺物 2 萬次平均結晶 '+(ROOT.stor.i1001249/n).toFixed(3)+'（理論 0.510）')}
{const A=acqBuild().A;o.push('結晶取得：'+(A.i1001249||[]).map(e=>e.w).join('、'))}
return o.join('\n')})()
