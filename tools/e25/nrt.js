/* gt.py nrt.js：頭中／頭下不能精煉（v611） */
(()=>{const out=[],T=(n,v,ok)=>out.push(JSON.stringify([n,v,ok?'OK':'✗✗✗']));S.auto=false;const heads=Object.keys(ITEMS).filter(k=>!k.includes('|')&&ITEMS[k].slot==='head'&&ITEMS[k].t==='eq'),low=heads.filter(k=>HLOC[k]&&!HLOC[k].includes('u')),up=heads.filter(k=>!low.includes(k));
T('頭中下全部不能精煉',low.length,low.length>100&&low.every(k=>!refRow(k)));T('佔頭上的還能精煉',up.filter(k=>refRow(k)).length,up.filter(k=>refRow(k)).length===503);
const k='i410216||r7',b='i410216';T('+7 還在、不能再精煉',[ITEMS[k].n,refineOf(k),!!refRow(k)],/\+7/.test(ITEMS[k].n)&&refineOf(k)===7&&!refRow(k));
S.eq.headm=b;EBV++;const h0=D().hard;S.eq.headm=k;EBV++;const h7=D().hard;T('+7 的 DEF 加成保留',[h0,h7,refTab(k)[6][1]/100],h7>h0);
S.zeny=1e9;S.inv[k]=1;S.inv['i5403||r3']=1;let e='';try{doRefine('eq:headm')}catch(x){e=String(x)}T('精煉 NPC 擋下',[S.eq.headm,S.zeny,e],!e&&S.eq.headm===k&&S.zeny===1e9);
T('精煉清單沒有它',refineList().map(x=>x[1]),!refineList().some(x=>/i410216|i5403/.test(x[1])));T('健檢不提示',0,!/頭中（[^）]*）：[^<]*精煉只有/.test(advHtml()));
try{for(const t in VIEWS){try{VIEWS[t]()}catch(x){if(/refRow|null|undefined/.test(String(x)))e+=t+':'+x+' '}}}catch(x){e+=x}T('各分頁不出錯',e,!e);return out.join('\n')})()
