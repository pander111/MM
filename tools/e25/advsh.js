/* gt.py advsh.js：角色健檢的影子裝備（v610） */
(()=>{const out=[],T=(n,v,ok)=>out.push(JSON.stringify([n,v,ok?'OK':'✗✗✗'])),SL6=['sw','ss','sa','sf','se','sn'];S.auto=false;
const txt=()=>{const e=document.createElement('div');e.innerHTML=advHtml();const b=[...e.querySelectorAll('b')].find(x=>x.textContent==='影子裝備');return b?b.parentElement.innerText.replace(/\n/g,' / '):'沒有這區'},mk=(s,r)=>{const k=Object.keys(ITEMS).find(k=>ITEMS[k].slot===s&&ITEMS[k].sh&&!k.includes('|')&&!/^\+/.test(k));return r?k+"||r"+r:k};
for(const s of SL6)delete S.eq[s];EBV++;let v=txt();T('全空',v,/6 格：空著/.test(v));
try{SL6.forEach((s,i)=>S.eq[s]=mk(s,i<3?0:7));EBV++;v=txt();T('3 件 +0、3 件 +7',v,(v.match(/精煉只有 \+0/g)||[]).length===3&&!/空著/.test(v));
SL6.forEach(s=>S.eq[s]=mk(s,7));EBV++;v=txt();T('全 +7',v,/6 格都有穿/.test(v));delete S.eq.se;delete S.eq.sn;S.eq.sw=mk('sw',4);EBV++;v=txt();T('混合',v,/\+4/.test(v)&&/影子耳環、影子墜飾：空著/.test(v))}catch(e){T('例外',String(e),false)}
const k='i410216';T('深淵之耳可以精煉嗎',[!!refRow(k),ITEMS[k].nr||0],true);
S.eq.headm=k;const n=Object.keys(ITEMS).find(k=>ITEMS[k].nr&&ITEMS[k].slot==='armor'&&!k.includes('|'));if(n){S.eq.armor=n;EBV++;T('不能精煉的不提示',ITEMS[n].n,!advHtml().includes(`${esc(ITEMS[n].n)}）：精煉`)&&!new RegExp('鎧甲（[^）]*）：[^<]*精煉只有').test(advHtml()))}
return out.join('\n')})()
