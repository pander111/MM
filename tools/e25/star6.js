/* gt.py tools/e25/star6.js（v621）：六種星際徽章都能換、數值和套裝有效。每行最後要是 OK */
(()=>{halt();const o=[],T=(n,v,ok)=>o.push(n+'｜'+JSON.stringify(v)+'｜'+(ok?'OK':'✗✗✗')),K=[2,3,4,5,6,7].map(i=>'i49013'+i),L=T4L.filter(k=>GD.items[k].ser==='星際徽章');
T('清單',L.map(k=>ITEMS[k].n+T4P(k)),K.every(k=>L.includes(k)&&T4P(k)===150)&&L.length===6);
delete S.inv.i490134;S.inv.t4tk=0;ROOT.stor.t4tk=150;t4Buy('i490134');const g=Object.keys(S.inv).filter(k=>k.startsWith('i490134'));T('150 張換得到',[g,qHave('t4tk')],g.length===1&&qHave('t4tk')===0);
S.lv=250;S.eq={...S.eq,armor:null,acc1:null,acc2:null,accR:null,accL:null};const E=()=>{EBV++;const d=D();return{as:d.E.aspdR||d.E.aspdP||0,cri:d.crit??d.cri,aspd:d.aspd}};const slot=Object.keys(S.eq).find(k=>/^acc/.test(k));const a=E();S.eq[slot]='i490134';const b=E();S.eq.armor='i450171';const c=E();S.eq[slot]=null;const d=E();
T('單件 CRI +3',[a,b],Math.round(b.cri-a.cri)===3);T('套裝 CRI 再 +7',[d,c],Math.round(c.cri-d.cri)===10);
T('介紹',ITEMS.i490134.d,/兌換券/.test(ITEMS.i490134.d)&&/工匠/.test(ITEMS.i490134.d));return o.join('\n')})()
