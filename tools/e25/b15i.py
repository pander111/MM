# v595：角色健檢可以選危險度（全部／低／中／高），練功和打寶都有。只改 index.html，不能重跑兩次
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
R("const advReb=()=>ui.advReb??mapTier(C().map);","""const advReb=()=>ui.advReb??mapTier(C().map);
/* v595：危險度 1 低、2 中、3 高；排行存全部地圖，顯示時才依選的危險度取前幾名，切換不用重算 */
const advRkLv=r=>r<.25?1:r<.6?2:3,advRkPick=(L,n)=>L.filter(m=>!ui.advRk||advRkLv(m.risk)===ui.advRk).slice(0,n);
function advRkBar(L){return`<div class="row" style="margin:8px 0;gap:4px;align-items:center;flex-wrap:nowrap"><span class="note" style="white-space:nowrap">危險難度</span>${['全部','低','中','高'].map((n,i)=>`<button type="button" class="sm ${(ui.advRk||0)===i?'on':''}" style="flex:1;padding-left:2px;padding-right:2px;white-space:nowrap" data-a="advrk" data-k="${i}">${n}${L?` ${i?L.filter(m=>advRkLv(m.risk)===i).length:L.length}`:''}</button>`).join('')}</div>`}
const advRkNone=()=>`<div class="note bad" style="margin:6px 0">沒有危險難度「${['','低','中','高'][ui.advRk||0]}」的地圖，換一個難度或地圖版本看看。</div>`;""")
R("top:maps.slice(0,15),risky","top:maps,risky")
R("top:res.slice(0,10),cant","top:res,cant")
R("  case'advmvp':","  case'advrk':ui.advRk=+k;break;\n  case'advmvp':")
# 打寶
R("    if(A.top.length)h+=`<div class=\"tw\">","    const T=advRkPick(A.top,10);if(A.top.length)h+=advRkBar(A.top);\n    if(A.top.length&&!T.length)h+=advRkNone();\n    else if(A.top.length)h+=`<div class=\"tw\">")
R("<tbody>${A.top.map(m=>`<tr>","<tbody>${T.map(m=>`<tr>")
R("算的。</div>${advSwNote(A)}`}","算的。</div>${advSwNote({...A,top:T})}`}")
# 練功
R("  if(A){const f=n=>fmt(Math.round(n)),row=","  if(A){const T=advRkPick(A.top,15),f=n=>fmt(Math.round(n)),row=")
R("    mapH=`<div class=\"tw\"><table><thead><tr><th>地圖</th><th class=\"r\">Base/時</th><th class=\"r\">Job/時</th><th class=\"r\">命中</th><th class=\"r\">危險</th><th></th></tr></thead><tbody>${A.top.map(row).join('')}</tbody></table></div>",
  "    mapH=`${advRkBar(A.top)}${!T.length&&A.top.length?advRkNone():`<div class=\"tw\"><table><thead><tr><th>地圖</th><th class=\"r\">Base/時</th><th class=\"r\">Job/時</th><th class=\"r\">命中</th><th class=\"r\">危險</th><th></th></tr></thead><tbody>${T.map(row).join('')}</tbody></table></div>`}")
R("${A.top[0]&&A.top[0].eh>A.cur.eh*1.2?`，換到「${esc(A.top[0].n)}」大約快 <b>${(A.top[0].eh/Math.max(1,A.cur.eh)).toFixed(1)} 倍</b>`:'，已經是前段班'}",
  "${T[0]&&T[0].eh>A.cur.eh*1.2?`，換到「${esc(T[0].n)}」大約快 <b>${(T[0].eh/Math.max(1,A.cur.eh)).toFixed(1)} 倍</b>`:ui.advRk?'，這個危險難度裡沒有明顯更快的地圖':'，已經是前段班'}")
R("    ${advSwNote(A)}\n","    ${advSwNote({...A,top:T})}\n")
R("照經驗高低排序，危險度「高」的地圖也列出來（紅字，容易被打死，要自己評估補給和逃生設定）。","照經驗高低排序，每個危險難度各列前 15 名。危險難度看打倒一隻怪的時間裡會被打掉多少 HP：低＝不到 25%，中＝25%～60%，高＝60% 以上（容易被打死，要自己評估補給和逃生設定）。")
R("const t0=A.top[0];if(t0)","const t0=T[0];if(t0)")
open(P,'w',encoding='utf8').write(s)
