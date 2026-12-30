/* ================= v624：撲克牌共用。牌 0～51＝點數×4＋花色；點數 0＝3 … 11＝A、12＝2；花色 0 梅花、1 方塊、2 紅心、3 黑桃（數字越大，大老二的單張越大） ================= */
const PK={R:['3','4','5','6','7','8','9','10','J','Q','K','A','2'],S:['♣','♦','♥','♠'],SN:['梅花','方塊','紅心','黑桃']};
const pkR=c=>c>>2,pkS=c=>c&3,pkN=c=>PK.SN[pkS(c)]+PK.R[pkR(c)];
const pkT=(c,cls='')=>c==null?`<span class="pc back ${cls}"></span>`:`<span class="pc ${pkS(c)===1||pkS(c)===2?'r':''} ${cls}" role="img" aria-label="${pkN(c)}"><b>${PK.R[pkR(c)]}</b><i>${PK.S[pkS(c)]}\uFE0E</i></span>`;
const pkDeck=()=>{const d=Array.from({length:52},(_,i)=>i);for(let i=51;i>0;i--){const j=Math.floor(R()*(i+1));[d[i],d[j]]=[d[j],d[i]]}return d};

/* ================= 21 點：1 副牌，每局重洗；莊家 17 點以上停牌。賠率讓長期拿回約 80～86%（最佳打法 86%），和其他押注遊戲接近 ================= */
const BJW=1.65,BJN=2.2,BJ5=2,BJS={timer:null,show:99};
const bjV=c=>{const r=pkR(c);return r===11?1:r===12?2:Math.min(10,r+3)};
const bjSum=cs=>{let t=0,a=0;for(const c of cs){const v=bjV(c);t+=v;if(v===1)a=1}return a&&t+10<=21?{t:t+10,soft:true}:{t,soft:false}};
const bjNat=cs=>cs.length===2&&bjSum(cs).t===21;
const bjCh=st=>ROOT.chars[st.ci]||S;
function bjPay(st,z){const ch=bjCh(st);if(ch.zeny<z){toast(`${ch.name} 的 Zeny 不夠，需要 ${fmt(z)}z`);return false}ch.zeny-=z;if(ch===S)zOut('娛樂',z);const F=fun();F.st.bet+=z;return true}
function bjStart(){const F=fun();if(F.bj&&F.bj.phase!=='end')return;if(BJS.timer||funLocked())return;const bet=F.bet;if(S.zeny<bet){toast(`Zeny 不夠，需要 ${fmt(bet)}z`);return}
  const dk=pkDeck(),st={v:1,ci:CUR,bet,h:[{c:[dk[0],dk[2]],b:bet}],d:[dk[1],dk[3]],dk:dk.slice(4),cur:0,phase:'play'};if(!bjPay(st,bet))return;F.bj=st;BJS.show=1;mjSnd.unlock();mjSnd.clack(3);
  if(bjNat(st.d)||bjNat(st.h[0].c))bjEnd(st);bjSave()}
function bjSave(){dirty=true;try{save()}catch(e){}renderTab()}
/* 這一手打完就換下一手；全部打完輪到莊家 */
function bjNext(st){while(st.cur<st.h.length){const h=st.h[st.cur],t=bjSum(h.c).t;if(h.done||t>=21||h.c.length>=5){h.done=1;st.cur++;continue}return}bjEnd(st)}
function bjEnd(st){if(st.phase==='end')return;st.phase='end';const F=fun(),nat=!st.sp&&bjNat(st.h[0].c),dn=bjNat(st.d);
  if(!nat&&!dn&&st.h.some(h=>bjSum(h.c).t<=21&&h.c.length<5))while(bjSum(st.d).t<17)st.d.push(st.dk.shift());
  const dt=bjSum(st.d).t;let coins=0,back=0;
  for(const h of st.h){const t=bjSum(h.c).t;let r,m=0;
    if(t>21)r='爆牌，輸了';else if(nat&&dn){r='都是 21 點，平手';m=-1}else if(dn)r='莊家前兩張就 21 點，輸了';else if(nat){r='前兩張就 21 點！';m=BJN}else if(h.c.length>=5){r='過五關！';m=BJ5}
    else if(dt>21){r='莊家爆牌，贏了';m=BJW}else if(t>dt){r='贏了';m=BJW}else if(t===dt){r='平手';m=-1}else r='輸了';
    h.r=r;h.w=m<0?0:m>0?1:-1;if(m<0){h.z=h.b;back+=h.b}else if(m>0){h.k=coinPay(h.b*m);coins+=h.k}}
  if(back){const ch=bjCh(st);ch.zeny+=back;if(ch===S)zIn('娛樂退回押注',back);F.st.bet-=back}
  F.coin+=coins;F.st.coin+=coins;st.coins=coins;st.back=back;
  /* 結果已經入帳，下面只是慢慢翻莊家的牌 */
  if(F.diceSkip){BJS.show=99;return}BJS.show=1;const tick=()=>{BJS.show++;mjSnd.clack();if(BJS.show>=st.d.length){BJS.timer=null;BJS.show=99;if(coins)mjSnd.win();if(tab==='fun')renderTab();return}bjDraw();BJS.timer=setTimeout(tick,550)};BJS.timer=setTimeout(tick,550)}
function bjOpts(st){const h=st.h[st.cur];if(!h||st.phase!=='play')return{};return{hit:1,stand:1,dbl:h.c.length===2,split:!st.sp&&h.c.length===2&&bjV(h.c[0])===bjV(h.c[1])}}
function bjClick(a){const F=fun(),st=F.bj;if(a==='deal'){bjStart();return}if(!st||st.phase!=='play')return;const o=bjOpts(st),h=st.h[st.cur];if(!o[a])return;
  if(a==='hit'){h.c.push(st.dk.shift());mjSnd.clack()}else if(a==='stand')h.done=1;
  else if(a==='dbl'){if(!bjPay(st,h.b))return;h.b*=2;h.x=1;h.c.push(st.dk.shift());h.done=1;mjSnd.clack()}
  else if(a==='split'){if(!bjPay(st,h.b))return;st.sp=1;st.h=[{c:[h.c[0],st.dk.shift()],b:h.b},{c:[h.c[1],st.dk.shift()],b:h.b}];mjSnd.clack(2)}
  bjNext(st);bjSave()}
function bjHTML(){const F=fun(),st=F.bj,bet=F.bet;let s='';const rolling=!!BJS.timer;
  if(st){const end=st.phase==='end',n=end?Math.min(st.d.length,BJS.show):1,done=end&&!rolling,vis=st.d.slice(0,n),ds=bjSum(vis);
    s+=`<div class="bjh"><b>莊家</b> <span class="note">${done?(ds.t>21?`${ds.t} 點，爆牌`:`${ds.t} 點`):`看得到 ${ds.t} 點`}</span><div>${st.d.map((c,i)=>pkT(i<n?c:null)).slice(0,Math.max(2,n)).join('')}</div></div>`+
     st.h.map((h,i)=>{const t=bjSum(h.c);return `<div class="bjh ${!end&&i===st.cur?'on':''}"><b>${st.sp?`第 ${i+1} 手`:'你'}</b> <span class="note">${t.t} 點${t.soft&&t.t<21?'（A 算 11）':''}・押 ${zShort(h.b)}${h.x?'（加倍）':''}</span> ${done&&h.r?`<b class="${h.w>0?'good':h.w<0?'bad':''}">${h.r}${h.k?`　+${fmt(h.k)} 遊樂幣`:''}${h.z?`　退回 ${zShort(h.z)}`:''}</b>`:''}<div>${h.c.map(c=>pkT(c)).join('')}</div></div>`}).join('');
    if(!end){const o=bjOpts(st),h=st.h[st.cur],z=bjCh(st).zeny;s+=`<div class="row" style="justify-content:center"><button type="button" class="pri" data-bj="hit">要牌</button><button type="button" class="pri" data-bj="stand">停牌</button>${o.dbl?`<button type="button" data-bj="dbl" ${z<h.b?'disabled':''}>加倍（再押 ${zShort(h.b)}）</button>`:''}${o.split?`<button type="button" data-bj="split" ${z<h.b?'disabled':''}>分牌（再押 ${zShort(h.b)}）</button>`:''}</div>`}
    else if(rolling)s+='<div class="note" style="text-align:center">莊家翻牌中…</div>'}
  if(!st||st.phase==='end')s+=`<div class="row" style="justify-content:center"><button type="button" class="pri" data-bj="deal" ${rolling?'disabled':''}>${st?'再來一局':'發牌'}（${zShort(bet)}）</button></div>`;return s}
function bjDraw(){const el=document.getElementById('bjBox');if(el)el.innerHTML=bjHTML()}
const bjCard=bets=>card('21 點',`<div class="note">你和電腦莊家比誰接近 21 點，超過 21 點就爆牌。J、Q、K 算 10 點，A 算 1 或 11 點。每局用一副牌重洗，莊家 16 點以下一定要牌、17 點以上停牌。</div>
    <div class="row"><b>押注</b>${bets}<label class="chk" style="margin-left:auto"><input type="checkbox" data-fun="dskip" ${fun().diceSkip?'checked':''}> 跳過動畫</label></div><div id="bjBox">${bjHTML()}</div>
    <details><summary class="note">賠率與規則</summary><div class="note">・贏莊家：拿回押注 ${BJW} 倍的遊樂幣<br>・前兩張就 21 點（A＋10、J、Q、K）：${BJN} 倍<br>・過五關（拿到 5 張沒爆牌，直接贏）：${BJ5} 倍<br>・平手：Zeny 全額退回<br>・加倍：前兩張時可以再押一份，只能再拿 1 張<br>・分牌：前兩張點數一樣時，再押一份拆成兩手分開比，每局 1 次；分牌後的 21 點算一般的贏<br>・長期平均大約拿回 80%～86%，看你怎麼打。打到一半離開也會存檔，下次接著打。</div></details>`);

/* ================= 大老二：引擎。座位 0＝玩家，1 下家、2 對家、3 上家；電腦只看自己的牌和桌面 =================
   順子大小照台灣打法：23456 最大、A2345 最小，沒有 JQKA2／QKA23／KA234 */
const B2={STAKES:[{n:'小場',r:10000},{n:'中場',r:100000},{n:'大場',r:1000000}],KN:{one:'單張',pair:'對子',str:'順子',full:'葫蘆',four:'鐵支',sf:'同花順'},
  STR:[[11,12,0,1,2],...Array.from({length:8},(_,i)=>[i,i+1,i+2,i+3,i+4]),[0,1,2,3,12].sort((a,b)=>a-b),].map(x=>x.slice())};
/* 每種順子最後比的那張：A2345 比 5，23456 比 2，其他比最大的 */
B2.STR.forEach((x,i)=>{x.top=i===0?2:Math.max(...x);x.key=x.slice().sort((a,b)=>a-b).join()});
B2.kind=function(cs){const n=cs.length,r=cs.map(pkR);if(n===1)return{t:'one',v:cs[0]};if(n===2)return r[0]===r[1]?{t:'pair',v:Math.max(...cs)}:null;if(n!==5)return null;
  const m={};r.forEach(x=>m[x]=(m[x]||0)+1);const g=Object.entries(m).sort((a,b)=>b[1]-a[1]);if(g[0][1]===4)return{t:'four',v:+g[0][0]};if(g[0][1]===3&&g.length===2)return{t:'full',v:+g[0][0]};if(g.length!==5)return null;
  const key=r.slice().sort((a,b)=>a-b).join(),i=B2.STR.findIndex(x=>x.key===key);if(i<0)return null;const top=cs.find(c=>pkR(c)===B2.STR[i].top);return{t:cs.every(c=>pkS(c)===pkS(cs[0]))?'sf':'str',v:i*4+pkS(top)}};
B2.beats=(a,b)=>{if(!b)return true;if(a.t===b.t)return a.v>b.v;if(a.t==='sf')return true;return a.t==='four'&&b.t!=='sf'};
B2.moves=function(h,last,first){const by=Array.from({length:13},()=>[]);h.slice().sort((a,b)=>a-b).forEach(c=>by[pkR(c)].push(c));const out=[];
  const add=cs=>{if(first&&!cs.includes(0))return;const k=B2.kind(cs);if(k&&B2.beats(k,last))out.push({c:cs,k})};
  h.forEach(c=>add([c]));for(const g of by)for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++)add([g[i],g[j]]);
  for(const p of B2.STR){if(p.some(r=>!by[r].length))continue;for(const t of by[p.top])add(p.map(r=>r===p.top?t:by[r][0]));for(let s=0;s<4;s++){const x=p.map(r=>by[r].find(c=>pkS(c)===s));if(x.every(c=>c!=null))add(x)}}
  for(let r=0;r<13;r++){if(by[r].length>=3)for(let q=0;q<13;q++)if(q!==r&&by[q].length>=2)add([...by[r].slice(0,3),...by[q].slice(0,2)]);if(by[r].length===4)h.forEach(c=>{if(pkR(c)!==r)add([...by[r],c])})}
  const seen=new Set();return out.filter(m=>{const k=m.c.slice().sort((a,b)=>a-b).join();if(seen.has(k))return false;seen.add(k);return true})};
/* 手牌還要多少「輪」才打得完（小牌算 1 輪，2、A 這種大牌自己拿得到出牌權，算比較少） */
B2._m=new Map();
B2.cost=function(h){const n=new Array(13).fill(0);h.forEach(c=>n[pkR(c)]++);return B2.cost0(n)};
B2.cost0=function(n){const key=n.join('');const c0=B2._m.get(key);if(c0!=null)return c0;let lo=n.findIndex(x=>x>0),best=99;if(lo<0)return 0;
  const w=(r,k)=>r===12?.2:r===11?(k===2?.45:.55):r===10?.8:1-r*.005,go=(p,c)=>{for(const [r,k] of p)n[r]-=k;best=Math.min(best,c+B2.cost0(n));for(const [r,k] of p)n[r]+=k};
  /* 一定先處理最小的那個點數，才不會重複算 */
  go([[lo,1]],w(lo,1));if(n[lo]>=2)go([[lo,2]],w(lo,2));
  for(const p of B2.STR)if(p.includes(lo)&&p.every(r=>n[r]))go(p.map(r=>[r,1]),.72-p.top*.015);
  for(let r=0;r<13;r++)if(r!==lo){if(n[lo]>=3&&n[r]>=2)go([[lo,3],[r,2]],.7);if(n[r]>=3&&n[lo]>=2)go([[r,3],[lo,2]],.7-r*.03);if(n[r]===4)go([[r,4],[lo,1]],.1);if(n[lo]===4&&n[r])go([[lo,4],[r,1]],.1)}
  if(B2._m.size>150000)B2._m.clear();B2._m.set(key,best);return best};
B2.ai=function(st,s,must){const h=st.hands[s],last=st.last?st.last.k:null,mv=B2.moves(h,last,st.first);if(!mv.length)return null;const nx=st.hands[(s+1)%4].length,mn=Math.min(...[1,2,3].map(i=>st.hands[(s+i)%4].length)),base=B2.cost(h),top=Math.max(...h);
  let best=null;for(const m of mv){if(m.c.length===h.length)return m;const rest=h.filter(c=>!m.c.includes(c));let v=B2.cost(rest)+(m.k.t==='one'||m.k.t==='pair'?m.k.v*.0015:m.k.v*.001);
    if(!last)v-=m.c.length*B2.LB;if(last&&m.k.t!==last.t)v+=mn<=3?0:.25;
    /* 下家剩 1 張：單張只打最大的；有人快打完就不要放小牌 */
    if(m.k.t==='one'&&nx===1&&m.c[0]!==top)v+=1.5;else if(m.k.t==='pair'&&nx===2&&!last)v+=.4;
    if(m.k.t==='one'&&pkR(m.c[0])===12&&rest.length>5&&mn>5)v+=.25;
    if(!best||v<best.v)best={...m,v}}
  if(!last||must)return best;const thr=mn<=2?.9:mn<=5?.3:0;return best.v<base+thr-B2.PT?best:null};
/* 出牌積極度（互打 4000 局調出來的：再高也沒有更強） */B2.LB=.25;B2.PT=-.4;
B2.nm=(st,s)=>st.names[s];
B2.lg=(st,t)=>{st.log.push(t);st.logN=(st.logN||0)+1;if(st.log.length>40)st.log.shift()};
B2.newGame=function(i,names,av){const d=pkDeck(),st={v:1,stake:i,names,av,hands:[0,1,2,3].map(s=>d.slice(s*13,s*13+13).sort((a,b)=>a-b)),last:null,first:true,pn:0,act:[null,null,null,null],cnt:[0,0,0,0],phase:'play',auto:false,log:[]};
  st.turn=st.hands.findIndex(h=>h.includes(0));B2.lg(st,`${B2.nm(st,st.turn)}有梅花 3，先出牌。`);return st};
B2.ok=(st,s,cs)=>{const k=B2.kind(cs);if(!k)return '這幾張湊不成牌型';if(st.first&&!cs.includes(0))return '第一手一定要有梅花 3';if(st.last&&!B2.beats(k,st.last.k))return `壓不過桌上的${B2.KN[st.last.k.t]}`;return k};
B2.play=function(st,s,cs){const k=B2.ok(st,s,cs);if(typeof k==='string')return k;const c=cs.slice().sort((a,b)=>a-b);if(!st.last)st.act=[null,null,null,null];st.hands[s]=st.hands[s].filter(x=>!cs.includes(x));st.last={p:s,c,k};st.act[s]={c};st.cnt[s]++;st.first=false;st.pn=0;
  B2.lg(st,`${B2.nm(st,s)}出 ${B2.KN[k.t]} ${c.map(x=>PK.S[pkS(x)]+PK.R[pkR(x)]).join(' ')}${st.hands[s].length===1?'，剩 1 張！':''}`);
  if(!st.hands[s].length){st.phase='end';st.win=s;st.pay=[0,1,2,3].map(p=>{if(p===s)return null;const n=st.hands[p].length,m=n===13?3:n>=10?2:1;return{p,n,m,amt:n*m*B2.STAKES[st.stake].r}}).filter(Boolean)}else st.turn=(s+1)%4;return null};
B2.pass=function(st,s){if(!st.last)return;st.act[s]={pass:1};B2.lg(st,`${B2.nm(st,s)}過牌。`);st.pn++;if(st.pn>=3){st.turn=st.last.p;st.last=null;st.pn=0}else st.turn=(s+1)%4};
B2.step=function(st){const s=st.turn;if(st.phase==='end')return 'end';if(s===0&&!st.auto)return 'wait';const m=B2.ai(st,s);if(m)B2.play(st,s,m.c);else B2.pass(st,s);return st.phase==='end'?'end':'go'};

/* ---- 大老二：介面、結算（輸的 Zeny 不夠就記欠款，和麻將一樣） ---- */
const B2S={timer:null,sel:new Set(),heard:null};
function b2HTML(){const F=fun(),st=F.b2;if(!st)return b2StakeHTML();const end=st.phase==='end',my=!end&&st.turn===0&&!st.auto,sk=B2.STAKES[st.stake];
  const act=s=>{const a=st.act[s];return !a?'':a.pass?'<span class="note">過牌</span>':a.c.map(c=>pkT(c,'s')).join('')};
  const opp=[3,2,1].map(s=>`<div class="${!end&&st.turn===s?'on':''}"><img class="mjav" src="${MJAV[st.av[s]][1]}" alt=""><br><b>${B2.nm(st,s)}</b><br>${st.hands[s].length===1?'<b class="bad">剩 1 張！</b>':st.hands[s].length?`剩 ${st.hands[s].length} 張`:'<b class="good">打完了</b>'}${st.act[s]&&st.act[s].pass&&!end?'<br><span class="note">過牌</span>':''}</div>`).join('');
  const l=st.last,tb=l?`<div class="note">${l.p===0?'你':B2.nm(st,l.p)}出的${B2.KN[l.k.t]}</div>${l.c.map(c=>pkT(c)).join('')}`:`<div class="note" style="padding-top:18px">${st.first?'第一手要有梅花 3':(st.turn===0?'輪到你自由出牌':`${B2.nm(st,st.turn)}自由出牌`)}</div>`;
  const sel=[...B2S.sel].filter(c=>st.hands[0].includes(c)),k=sel.length?B2.ok(st,0,sel):null,good=k&&typeof k!=='string',can=my&&B2.moves(st.hands[0],l?l.k:null,st.first).length>0;
  const acts=end?'':my?`<button type="button" class="pri" data-b2="play" ${good?'':'disabled'}>出牌${good?`（${B2.KN[k.t]}）`:''}</button>${l?`<button type="button" class="${can?'':'pri'}" data-b2="pass">過牌</button>`:''}${can?'<button type="button" data-b2="hint">提示</button>':''}${sel.length?'<button type="button" data-b2="clr">取消選牌</button>':''}<span class="note">${!can?'沒有牌壓得過，只能過牌。':typeof k==='string'?k:'點牌選起來，再按出牌。'}</span>`:`<span class="note">${st.auto?'託管中…':`${B2.nm(st,st.turn)}思考中…`}</span>`;
  return `<div class="mjtop"><span>${sk.n}・每張 ${zShort(sk.r)}</span><span>你剩 <b>${st.hands[0].length}</b> 張${!end&&st.act[0]&&st.act[0].pass?'・過牌':''}</span></div><div class="b2p">${opp}</div><div class="b2tb">${tb}</div>
   ${end?b2ResHTML(st):`<div class="mjhand b2h">${st.hands[0].map(c=>`<button type="button" class="pcb" data-b2="c" data-k="${c}" aria-pressed="${B2S.sel.has(c)}" ${my?'':'disabled'}>${pkT(c,B2S.sel.has(c)?'sel':'')}</button>`).join('')}</div><div class="mjact">${acts}</div>`}
   <div class="mjlog">${st.log.slice(-4).map(esc).join('<br>')}</div>`}
function b2ResHTML(st){const sum=st.pay.reduce((a,p)=>a+p.amt,0),me=st.pay.find(p=>p.p===0),sk=B2.STAKES[st.stake];
  return `<div class="mjres"><div>${st.win?`<b class="bad">${B2.nm(st,st.win)}先打完，你付 ${fmt(me.amt)}z${st.debtAdd?`（身上不夠，其中 ${fmt(st.debtAdd)} 遊樂幣記為欠款）`:''}。</b>`:`<b class="good">你先打完了！得到 ${fmt(sum/COINZ)} 遊樂幣。</b>`}</div>
   ${st.pay.map(p=>`<div style="margin-top:6px"><b>${B2.nm(st,p.p)}</b> <span class="note">剩 ${p.n} 張 × ${zShort(sk.r)}${p.m>1?` × ${p.m} 倍`:''} = ${zShort(p.amt)}</span><br>${st.hands[p.p].map(c=>pkT(c,'s')).join('')}</div>`).join('')}
   <div class="row" style="margin-top:6px"><button type="button" class="pri" data-b2="again">同場再來一局</button><button type="button" data-b2="leave">換場次／離開</button></div></div>`}
function b2StakeHTML(){const d=funDebt();return `<div class="note">你和三家電腦打，每人 13 張，<b>先打完的人贏</b>。拿到梅花 3 的人先出。電腦不偷看牌。</div>
  <div class="mjstk">${B2.STAKES.map((s,i)=>{const need=s.r*13,ok=S.zeny>=need&&!d;return `<button type="button" class="${ok?'pri':''}" data-b2="start" data-k="${i}" ${ok?'':'disabled'}><b>${s.n}</b><br>每張 ${zShort(s.r)}<br><span style="font-size:12px;opacity:.85">需身上 ${zShort(need)}</span></button>`}).join('')}</div>
  <div class="note">${esc(S.name)} 身上 ${fmt(S.zeny)}z${d?'・<b class="bad">有欠款，先還款</b>':''}</div>`}
const B2RULE=`<details><summary class="note">規則與計分</summary><div class="note">
  <b>大小</b>：2＞A＞K＞…＞4＞3；一樣大比花色，黑桃＞紅心＞方塊＞梅花。<br>
  <b>牌型</b>：單張、對子、順子、葫蘆、鐵支（四張一樣＋任意 1 張）、同花順。沒有三條，也沒有同花。<br>
  <b>順子</b>：23456 最大，再來是 10JQKA，往下到 34567，A2345 最小；JQKA2 不算順子。<br>
  <b>壓牌</b>：要出同牌型而且更大。鐵支可以壓同花順以外的任何牌，同花順可以壓任何牌（單張、對子也可以）。<br>
  <b>過牌</b>：過牌後輪到你還是可以再出；其他三家都過牌，最後出牌的人自由出牌。<br>
  <b>計分</b>：輸的人照剩下的張數付錢，剩 10～12 張 2 倍，13 張（一張都沒出）3 倍。贏了三家付的錢全部換成<b>遊樂幣</b>（1 幣＝1 萬）；輸了從角色身上扣 <b>Zeny</b>，不夠的記成<b>欠款</b>，還清才能再玩娛樂。<br>打到一半離開也會存檔，下次接著打。</div></details>`;
function b2Bar(){const F=fun(),st=F.b2;return `<div class="row" style="justify-content:flex-end;margin:0;gap:6px"><button type="button" class="sm ${F.mjSnd!==false?'on':''}" data-b2="snd">${F.mjSnd!==false?'🔊':'🔇'} 音效</button><button type="button" class="sm ${F.mjVoice!==false?'on':''}" data-b2="voice">${F.mjVoice!==false?'🗣️':'🤐'} 報牌語音</button>${st&&st.phase!=='end'?`<button type="button" class="sm ${st.auto?'on':''}" data-b2="auto">${st.auto?'取消託管':'託管'}</button>`:''}</div>`}
/* 按鈕列和牌桌分開畫，電腦出牌時託管按鈕也按得到 */
function b2Draw(){const bar=document.getElementById('b2Bar'),el=document.getElementById('b2Body');if(!el||!bar)return;const h=b2Bar();if(bar.dataset.h!==h){bar.innerHTML=h;bar.dataset.h=h}el.innerHTML=b2HTML();const st=fun().b2;if(st)b2Say(st)}
const b2Card=()=>card('大老二',`<div id="b2Box"><div id="b2Bar">${b2Bar()}</div><div id="b2Body">${b2HTML()}</div></div>${B2RULE}`);
function b2Say(st){const n=st.logN||0;if(B2S.heard==null||B2S.heard>=n){B2S.heard=n;return}B2S.heard=n;const t=st.log[st.log.length-1];
  if(/過牌/.test(t)){mjSnd.say('過');return}if(!st.last)return;const k=st.last.k,r=PK.R[pkR(st.last.c[st.last.c.length-1])];mjSnd.clack(st.last.c.length>1?2:1);if(st.phase==='end'){if(!st.win)mjSnd.win();mjSnd.say('打完了');return}
  mjSnd.say((k.t==='one'?pkN(st.last.c[0]):k.t==='pair'?'一對'+r:B2.KN[k.t])+(st.hands[st.last.p].length===1?'，剩一張':''))}
function b2Mount(){if(!document.getElementById('b2Body'))return;const st=fun().b2;if(!st)return;if(st.phase==='end'){b2Settle();return}b2Run()}
function b2Run(){if(B2S.timer)return;const st0=fun().b2;if(!st0||st0.phase==='end')return;
  const tick=()=>{B2S.timer=null;const st=fun().b2;if(!st||!document.getElementById('b2Body'))return;const r=B2.step(st);if(r==='wait'){b2Draw();return}dirty=true;if(r==='end'){b2Draw();b2Settle();return}b2Draw();B2S.timer=setTimeout(tick,wt())},wt=()=>{const F=fun();return F.fast?180:F.b2&&F.b2.auto?500:850};
  if(st0.turn===0&&!st0.auto)return;B2S.timer=setTimeout(tick,wt())}
function b2Settle(){const F=fun(),st=F.b2;if(!st||st.phase!=='end'||st.paid)return;st.paid=true;
  if(st.win===0){const c=st.pay.reduce((a,p)=>a+p.amt,0)/COINZ;F.coin+=c;F.st.coin+=c;log('lvl',`🃏 大老二先打完，得到 ${fmt(c)} 遊樂幣！`)}
  else{const p=st.pay.find(x=>x.p===0),ch=ROOT.chars[st.ci]||S,z=Math.min(ch.zeny,p.amt);ch.zeny-=z;if(ch===S)zOut('娛樂（大老二）',z);const rest=p.amt-z;if(rest>0){st.debtAdd=Math.ceil(rest/COINZ);F.debt=(F.debt||0)+st.debtAdd}
    log('sys',`🃏 大老二輸了，剩 ${p.n} 張，付出 ${fmt(p.amt)}z${rest>0?`（不夠的 ${fmt(st.debtAdd)} 遊樂幣記為欠款）`:''}。`)}
  dirty=true;try{save()}catch(e){}setTimeout(()=>{if(tab==='fun')renderTab()},0)}
function b2Start(i){const F=fun(),s=B2.STAKES[i];if(!s||(F.b2&&F.b2.phase!=='end')||funLocked())return;if(S.zeny<s.r*13){toast(`身上要有 ${zShort(s.r*13)} 才能坐這一桌`);return}
  const pool=MJAV.map((_,x)=>x),av=[null];for(let q=0;q<3;q++)av.push(pool.splice(Math.floor(R()*pool.length),1)[0]);
  F.b2=B2.newGame(i,['你',...av.slice(1).map(x=>MJAV[x][0])],av);F.b2.ci=CUR;B2S.sel.clear();B2S.heard=F.b2.logN;mjSnd.unlock();dirty=true;try{save()}catch(e){}b2Draw();b2Run()}
function b2Click(b){const a=b.dataset.b2,F=fun(),st=F.b2;
  if(a==='start'){b2Start(+b.dataset.k);return}
  if(a==='snd'||a==='voice'){const key=a==='snd'?'mjSnd':'mjVoice';F[key]=F[key]===false;dirty=true;mjSnd.unlock();if(a==='voice'&&F.mjVoice!==false)mjSnd.say('語音開啟');b2Draw();mjDraw();return}
  if(!st)return;if(a==='again'){if(st.phase!=='end')return;const i=st.stake;b2Start(i);return}if(a==='leave'){if(st.phase!=='end')return;F.b2=null;dirty=true;b2Draw();return}
  if(st.phase==='end')return;if(a==='auto'){st.auto=!st.auto;B2S.sel.clear();dirty=true;b2Draw();b2Run();return}
  if(st.turn!==0||st.auto)return;mjSnd.unlock();const sel=[...B2S.sel].filter(c=>st.hands[0].includes(c));
  if(a==='c'){const c=+b.dataset.k;if(B2S.sel.has(c))B2S.sel.delete(c);else if(sel.length<5)B2S.sel.add(c);else toast('最多選 5 張');b2Draw();return}
  if(a==='clr'){B2S.sel.clear();b2Draw();return}
  if(a==='hint'){const m=B2.ai(st,0,true);B2S.sel=new Set(m?m.c:[]);b2Draw();return}
  if(a==='play'){const r=B2.play(st,0,sel);if(r){toast(r);return}}else if(a==='pass'){if(!st.last)return;B2.pass(st,0)}else return;
  B2S.sel.clear();dirty=true;b2Draw();if(st.phase==='end'){b2Settle();return}try{save()}catch(e){}b2Run()}

