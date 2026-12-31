(()=>{const o=[],ck=(n,v,w)=>o.push(`${n}：${JSON.stringify(v)} ${JSON.stringify(v)===JSON.stringify(w)?'OK':'✗ 應該是 '+JSON.stringify(w)}`),qi=k=>QREC.findIndex(r=>r.k===k&&r.g===METG);
ROOT.stor=ROOT.stor||{};const z=()=>{for(const k of ['i1000372','i1000373','i1001599',...METD,...METS]){delete S.inv[k];delete ROOT.stor[k]}};z();
ck('兌換筆數',QREC.filter(r=>r.g===METG).length,14);ck('通用只有一筆',QREC.filter(r=>r.k==='i1000373').length,1);
S.inv.i1000372=30;ROOT.stor.i1000372=70;qMake(qi('i1000373'),99);ck('100 浮塵（身上 30＋倉庫 70）換碎片',[qHave('i1000372'),qHave('i1000373')],[0,2]);
METD.forEach((k,i)=>{ROOT.stor[k]=49;qMake(qi(METS[i]),1);ck('49 個不能換 '+ITEMS[METS[i]].n,qHave(METS[i]),0);ROOT.stor[k]=100;qMake(qi(METS[i]),2);ck('100 個換 '+ITEMS[METS[i]].n,[qHave(k),qHave(METS[i])],[0,2])});
z();S.inv.i1000373=100000;qMake(qi('i1000372'),100000);const b=METD.reduce((a,k)=>a+qHave(k),0);ck('分解 10 萬個得到浮塵',qHave('i1000372'),4000000);ck('加碼約 500 個（實際 '+b+'）',b>400&&b<600,true);
for(let dv=0;dv<3;dv++){z();ROOT.inst={k:'dun',id:'stb',dv,mem:[0],lv0:275,sg:0,fl:1,t0:Date.now(),back:{}};instEnd(true);ck('參宿四難度 '+dv,qHave('i1001599'),[0,0,5][dv])}
const c=ROOT.chars[0],D=n=>new Date(Date.parse(todayTW())-n*864e5).toISOString().slice(0,10),T=todayTW();c.dunDay=c.dunDay||{};
for(const id of ['stw','stb']){c.dunDay[id]=T;ck(id+' 今天打過',dunWait(id,0),1);if(D(0)===T){c.dunDay[id]=D(1);ck(id+' 昨天打過',dunWait(id,0),0)}else o.push('日期格式不同，跳過 '+T+' ✗')}
c.dunDay.sunk=T;ck('其他副本冷卻沒動',Object.keys(DUN).filter(k=>DUN[k].cd===3).length,11);
z();return o.join('\n')})()