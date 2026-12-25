# v590：聖誕節活動（聖誕襪、聖誕禮盒）。圖：img/xsock.webp、img/xbox.webp。不能重跑兩次
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def r(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
r("BASE.en_prot={n:'附魔保護卷',","""/* v590：聖誕節活動。時間都是台灣時間：掉落到 2027/1/1 00:00，兌換到 2027/1/10 24:00；禮盒隨時可以打開 */
const XM={st:Date.UTC(2026,11,24,16),end:Date.UTC(2026,11,31,16),ex:Date.UTC(2027,0,10,16),need:100,
 L:[['i1000322',10,15],['i1000334',1,10],['i1000336',1,5],['rfp1',1,10],['rfp2',1,6],['rfp3',1,2],['coin',1,10],['coin',10,6],['coin',100,3.5],['coin',1000,1.5],['coin',10000,1],['i12208',1,8],['iexp2',1,4],['i12210',1,8],['idrop2',1,4],['iwtup',1,6]]};
BASE.xsock={n:'聖誕襪',w:0,sell:0,t:'etc',keep:1,d:'聖誕節活動道具，撿到會直接放進倉庫（帳號共用）。\\n掉落：一般怪 20% 掉 1 隻、精英怪（BOSS 級）50% 掉 3 隻、MVP 100% 掉 10 隻，到 2026/12/31 24:00 為止。\\n100 隻可以在「🎄 聖誕活動」分頁換 1 個聖誕禮盒，兌換到 2027/1/10 24:00 為止。\\n來源：聖誕節活動期間所有怪物'};
BASE.xmasbox={n:'聖誕禮盒',w:0,sell:0,t:'box',keep:1,d:'打開隨機得到一種獎勵，獎勵直接放進倉庫，商城幣直接入帳。活動結束後也可以打開。\\n來源：「🎄 聖誕活動」分頁，聖誕襪 100 隻換 1 個（到 2027/1/10 24:00 為止）'};
BASE.en_prot={n:'附魔保護卷',""")
r("function winReward(d,t,bd){","""/* v590：聖誕活動。離線快轉時用「那一刻」的時間判斷，跨過結束時間也算得對 */
const xmNow=()=>FF?FF.t0+FF.now:Date.now(),xmOn=()=>{const n=xmNow();return n>=XM.st&&n<XM.end},xmEx=()=>Date.now()<XM.ex;
const xmNm=(k,n)=>`${k==='coin'?'商城幣':ITEMS[k].n}×${fmt(n)}`;
function xmKill(t){if(!xmOn())return;const [p,n]=t.mvp?[100,10]:t.boss?[50,3]:[20,1];if(Math.random()*100>=p)return;ROOT.stor=ROOT.stor||{};ROOT.stor.xsock=(ROOT.stor.xsock||0)+n;if(FF)FF.sk=(FF.sk||0)+n;log('drop',`🎄 ${t.n} 掉了聖誕襪 ×${n}（已放進倉庫，現在 ${fmt(qHave('xsock'))} 隻）。`);dirty=true}
/* 長時間離線的推算：只算落在活動期間內的時間 */
function xmSkip(blk,sm,skip){const ov=(a,b)=>Math.max(0,Math.min(FF.t0+b,XM.end)-Math.max(FF.t0+a,XM.st)),g=(FF.sk||0)-(FF.sk0||0),w=ov(blk,blk+sm);if(!(g>0)||!w)return;const x=g*ov(blk+sm,blk+sm+skip)/w,n=Math.floor(x)+(Math.random()<x%1?1:0);if(n){ROOT.stor.xsock=(ROOT.stor.xsock||0)+n;FF.sk+=n}}
function xmSwap(all){if(!xmEx()){toast('聖誕襪兌換已經結束了');return}ROOT.stor=ROOT.stor||{};const n=all?Math.floor(qHave('xsock')/XM.need):1;if(n<1||qHave('xsock')<n*XM.need){toast(`聖誕襪不夠（要 ${XM.need} 隻，有 ${fmt(qHave('xsock'))} 隻）`);return}qTake('xsock',n*XM.need);ROOT.stor.xmasbox=(ROOT.stor.xmasbox||0)+n;log('lvl',`🎁 用 ${fmt(n*XM.need)} 隻聖誕襪換了聖誕禮盒 ×${fmt(n)}（已放進倉庫）。`);toast(`換到聖誕禮盒 ×${fmt(n)}`);dirty=true;save()}
function xmOpen(q){ROOT.stor=ROOT.stor||{};q=Math.min(Math.floor(q),qHave('xmasbox'));if(!(q>0)){toast('沒有聖誕禮盒');return}qTake('xmasbox',q);const got={};for(let i=0;i<q;i++){const j=wpick(XM.L.map((x,i)=>[i,x[2]])),[k,n]=XM.L[j];got[k]=(got[k]||0)+n}
  for(const k in got)if(k==='coin')ROOT.coin=(ROOT.coin||0)+got[k];else ROOT.stor[k]=(ROOT.stor[k]||0)+got[k];const txt=Object.entries(got).map(([k,n])=>xmNm(k,n)).join('、');ui.xmGot={q,got};
  log('lvl',`🎁 打開聖誕禮盒${q>1?' ×'+fmt(q):''}，得到 ${txt}（道具在倉庫，商城幣已入帳）。`);toast(q>1?`打開 ${fmt(q)} 個聖誕禮盒`:`得到 ${txt}`);dirty=true;save()}
function xmView(){const n=Date.now(),on=xmOn(),ex=xmEx(),sk=qHave('xsock'),bx=qHave('xmasbox'),left=ms=>{const h=Math.floor(ms/36e5);return h>=24?`${Math.floor(h/24)} 天 ${h%24} 小時`:h?`${h} 小時`:`${Math.max(1,Math.ceil(ms/6e4))} 分鐘`},G=ui.xmGot;
  const im=(f,a,c)=>`<div style="flex:1;text-align:center;min-width:0"><img src="img/${f}.webp" alt="${a}" style="width:min(120px,32vw);height:auto"><div><b>${a}</b></div><div style="font-size:20px;font-weight:700">${fmt(c)}</div></div>`;
  return box('🎄 聖誕節活動',`<div style="display:flex;gap:8px;align-items:flex-end;justify-content:center">${im('xsock','聖誕襪',sk)}${im('xbox','聖誕禮盒',bx)}</div>
   <div class="note ${on?'good':'bad'}">聖誕襪掉落：到 2026/12/31 24:00（1/1 00:00 停止）${on?`，還有 ${left(XM.end-n)}`:'，已經結束'}</div>
   <div class="note ${ex?'good':'bad'}"><b>兌換期限：到 2027/1/10 24:00</b>${ex?`，還有 ${left(XM.ex-n)}。過期後聖誕襪就不能換了，請記得換完`:'，已經結束'}。</div>
   <div class="note">已經換到的聖誕禮盒沒有期限，活動結束後也能打開。</div>
   <div class="btns" style="margin-top:8px"><button type="button" class="pri" data-a="xmswap" data-k="1" ${ex&&sk>=XM.need?'':'disabled'}>${XM.need} 隻換 1 個</button><button type="button" data-a="xmswap" data-k="all" ${ex&&sk>=XM.need?'':'disabled'}>全部換（${fmt(Math.floor(sk/XM.need))} 個）</button></div>
   <div class="btns" style="margin-top:6px"><button type="button" class="pri" data-a="xmopen" data-k="1" ${bx?'':'disabled'}>打開 1 個</button><button type="button" data-a="xmopen" data-k="10" ${bx>=10?'':'disabled'}>打開 10 個</button><button type="button" data-a="xmopen" data-k="all" ${bx?'':'disabled'}>全部打開</button></div>
   ${G?`<div style="border:2px solid var(--win-edge);border-radius:8px;padding:8px 10px;margin-top:8px"><b>這次打開 ${fmt(G.q)} 個，得到：</b>${Object.entries(G.got).map(([k,c])=>`<div>${k==='coin'?'🪙 商城幣':IN(k)} ×${fmt(c)}</div>`).join('')}<div class="note">道具在倉庫，商城幣已入帳（現在 ${fmt(ROOT.coin||0)} 枚）。</div></div>`:''}`)
   +`<div style="height:10px"></div>`+box('聖誕襪掉落率',`<div class="tw"><table><tbody><tr><td>一般怪</td><td class="r">20%</td><td class="r">1 隻</td></tr><tr><td>精英怪（BOSS 級，不是 MVP）</td><td class="r">50%</td><td class="r">3 隻</td></tr><tr><td>MVP</td><td class="r">100%</td><td class="r">10 隻</td></tr></tbody></table></div><div class="note">所有地圖和副本的怪都會掉，離線掛機也算。機率固定，不受 LUK、泡泡糖和轉生地圖倍率影響。聖誕襪直接放進倉庫，不占負重，所有角色共用。</div>`)
   +`<div style="height:10px"></div>`+box('聖誕禮盒機率',`<div class="tw"><table><tbody>${XM.L.map(([k,c,p])=>`<tr><td>${k==='coin'?'🪙 商城幣':IN(k)} ×${fmt(c)}</td><td class="r">${p}%</td></tr>`).join('')}</tbody></table></div>`)}
function winReward(d,t,bd){""")
r("  if(t.inst)instKill(t);tombKill(t);","  if(t.inst)instKill(t);tombKill(t);xmKill(t);")
r("  FF={now:0,q:[],hl:[]};","  FF={now:0,q:[],hl:[],t0:Date.now()-gap,sk:0,sk0:0};")
r("const snapB=()=>{FF.acc={};","const snapB=()=>{FF.sk0=FF.sk;FF.acc={};")
r("{extra(Math.min(BL,g-blk)-SM);","{xmSkip(blk,SM,Math.min(BL,g-blk)-SM);extra(Math.min(BL,g-blk)-SM);")
r("const finish=()=>{const hl=FF.hl,smp=FF.sampled||0;","const finish=()=>{const hl=FF.hl,smp=FF.sampled||0,xk=FF.sk;")
r("<div>總 Zeny<b>${tz>=0?'+':''}${fmt(tz)}</b></div></div>","<div>總 Zeny<b>${tz>=0?'+':''}${fmt(tz)}</b></div>${xk?`<div>🎄 聖誕襪<b>+${fmt(xk)}</b></div>`:''}</div>")
# 打開：背包、倉庫都走同一支
r("  if(PACKF[k]){for(const [x,c] of PACKF[k])got[x]=(got[x]||0)+c*q}","  if(k==='xmasbox'){xmOpen(q);return}\n  if(PACKF[k]){for(const [x,c] of PACKF[k])got[x]=(got[x]||0)+c*q}")
r("    if(PACKF[k]&&S.inv[k]>0){const q=oq;","    if(k==='xmasbox'){xmOpen(oq);break}\n    if(PACKF[k]&&S.inv[k]>0){const q=oq;")
r("  case'rfspbuy':{","  case'xmswap':xmSwap(k==='all');break;case'xmopen':xmOpen(k==='all'?qHave('xmasbox'):+k);break;\n  case'rfspbuy':{")
# 分頁：兌換期限過了就收掉（還有禮盒的話留著，倉庫也能開）
r("$('tabs').innerHTML=TABS.map(","if(Date.now()<XM.ex||(ROOT.stor||{}).xmasbox>0)TABS.splice(1,0,['xmas','🎄 聖誕活動']);\n$('tabs').innerHTML=TABS.map(")
r("inst(){return instView()},","inst(){return instView()},xmas(){return xmView()},")
# 圖示
r("const icoSrc=k=>{k=baseOf(k);","const icoSrc=k=>{k=baseOf(k);if(k==='xsock')return'img/xsock.webp';if(k==='xmasbox')return'img/xbox.webp';")
# 取得方式（小百科同步用）
r("  T(()=>FUNX.forEach(","  T(()=>{const g={};for(const [k,n,p] of XM.L)if(k!=='coin')add(k,`打開 聖誕禮盒（${p}%，每次 ${n} 個；聖誕節活動，兌換到 2027/1/10）`);add('xsock','聖誕節活動：所有怪物（到 2026/12/31 24:00）');add('xmasbox','🎄 聖誕活動分頁（兌換到 2027/1/10 24:00）',[['xsock',XM.need]])});\n  T(()=>FUNX.forEach(")
r("  const gap=ROOT.ui.lastSeen?Date.now()-ROOT.ui.lastSeen:0;if(gap>60000)offlineRun(gap);\n})();","  if(xmOn())log('lvl','🎄 聖誕節活動進行中：打怪會掉聖誕襪（到 12/31 24:00），100 隻換 1 個聖誕禮盒（兌換到 1/10 24:00），在「🎄 聖誕活動」分頁。');else if(xmEx()&&qHave('xsock')>=XM.need)log('warn',`🎄 聖誕襪只能換到 1/10 24:00，你還有 ${fmt(qHave('xsock'))} 隻，記得去換聖誕禮盒。`);\n  const gap=ROOT.ui.lastSeen?Date.now()-ROOT.ui.lastSeen:0;if(gap>60000)offlineRun(gap);\n})();")
s=s.replace("const g={};for(const [k,n,p] of XM.L)if","for(const [k,n,p] of XM.L)if")
open(p,'w',encoding='utf8').write(s)
# 小百科
p='/home/claude/mm/wiki/index.html';s=open(p,encoding='utf8').read()
r('<a href="#/items">道具</a><a href="#/equip">','<a href="#/event">🎄 聖誕活動</a><a href="#/items">道具</a><a href="#/equip">')
r("/* ===== 首頁 ===== */","""/* ===== 活動 ===== */
const EV={end:Date.UTC(2026,11,31,16),ex:Date.UTC(2027,0,10,16)};
const evSt=()=>Date.now()<EV.end?'進行中':Date.now()<EV.ex?'掉落已結束，還可以兌換':'已結束';
const EVL=[['i1000322',10,15],['i1000334',1,10],['i1000336',1,5],['rfp1',1,10],['rfp2',1,6],['rfp3',1,2],['',1,10],['',10,6],['',100,3.5],['',1000,1.5],['',10000,1],['i12208',1,8],['iexp2',1,4],['i12210',1,8],['idrop2',1,4],['iwtup',1,6]];
function vEvent(){document.title='聖誕節活動｜小百科｜放置小黑窗';app.innerHTML=`<h1>🎄 聖誕節活動</h1><p><b class="gold">${evSt()}</b></p>
 <div class="grid"><div class="card" style="text-align:center"><img src="../img/xsock.webp" width="140" height="140" alt="聖誕襪"><h3>${iLink('xsock')}</h3><p class="mut">活動期間打怪掉落，直接放進倉庫</p></div><div class="card" style="text-align:center"><img src="../img/xbox.webp" width="140" height="140" alt="聖誕禮盒"><h3>${iLink('xmasbox')}</h3><p class="mut">聖誕襪 100 隻換 1 個，打開隨機得到一種獎勵</p></div></div>
 <h2>時間（台灣時間）</h2><table><tbody><tr><th>聖誕襪掉落</th><td>到 2026/12/31 24:00（1/1 00:00 停止）</td></tr><tr><th>兌換聖誕禮盒</th><td><b class="warn">到 2027/1/10 24:00</b>，過期後聖誕襪不能再換</td></tr><tr><th>打開聖誕禮盒</th><td>沒有期限，活動結束後也能打開</td></tr></tbody></table>
 <h2>聖誕襪掉落率</h2><table><thead><tr><th>怪物</th><th>機率</th><th>數量</th></tr></thead><tbody><tr><td>一般怪</td><td>20%</td><td>1 隻</td></tr><tr><td>精英怪（BOSS 級，不是 MVP）</td><td>50%</td><td>3 隻</td></tr><tr><td>MVP</td><td>100%</td><td>10 隻</td></tr></tbody></table>
 <p class="mut">所有地圖和副本的怪都會掉，離線掛機也算。機率固定，不受 LUK、泡泡糖和轉生地圖倍率影響。不占負重，帳號內所有角色共用。</p>
 <h2>聖誕禮盒機率</h2><table><thead><tr><th>獎勵</th><th>數量</th><th>機率</th></tr></thead><tbody>${EVL.map(([k,n,p])=>`<tr><td>${k?iLink(k):'商城幣'}</td><td>${n.toLocaleString()}</td><td>${p}%</td></tr>`).join('')}</tbody></table>
 <p class="mut">在遊戲的「🎄 聖誕活動」分頁兌換和打開。獎勵放進倉庫，商城幣直接入帳。</p>`}

/* ===== 首頁 ===== */""")
r(""" <div id="gres" class="res"></div>
""",""" <div id="gres" class="res"></div>
 ${Date.now()<EV.ex?`<a class="tile" href="#/event" style="display:flex;gap:12px;align-items:center;margin:14px 0"><img src="../img/xbox.webp" width="56" height="56" alt=""><span><b>🎄 聖誕節活動（${evSt()}）</b>聖誕襪掉到 12/31 24:00，兌換到 1/10 24:00。看掉落率和禮盒機率 →</span></a>`:''}
""")
r(" if(v==='log'){"," if(v==='event'){curView='';vEvent();scrollTo(0,0);return}\n if(v==='log'){")
open(p,'w',encoding='utf8').write(s)
