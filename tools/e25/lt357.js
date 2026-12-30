/* gt.py tools/e25/lt357.js（v622）：粗暴者龍影鎧甲-LT 能換也能改造。每行最後要是 OK */
(()=>{halt();const o=[],T=(n,v,ok)=>o.push(n+'｜'+JSON.stringify(v)+'｜'+(ok?'OK':'✗✗✗')),k='i450357',a=T4L.filter(x=>x===k).length;
T('清單',[ITEMS[k].n,GD.items[k].ser,GD.items.i450358.ser,T4P(k)],a===1&&GD.items[k].ser===GD.items.i450358.ser&&T4P(k)===200);
S.inv.t4tk=0;ROOT.stor.t4tk=199;t4Buy(k);T('199 張不能換',S.inv[k]||0,!S.inv[k]);ROOT.stor.t4tk=200;t4Buy(k);T('200 張換得到',[S.inv[k],qHave('t4tk')],S.inv[k]===1&&qHave('t4tk')===0);
T('改造還在',E24.tune.filter(u=>u.t===k).length,E24.tune.filter(u=>u.t===k).length===2);T('介紹',ITEMS[k].src,/200 張/.test(ITEMS[k].d)&&/裝備改造/.test(ITEMS[k].d));return o.join('\n')})()
