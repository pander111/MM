# 第 9 批：index.html、小百科的程式改動（只跑一次）
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def r(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("function winReward(d,t,bd){","""/* v588：戰死者之墓的召喚（官方規則）：打倒 110 隻一般魔物出現 1 隻三轉分身，打倒 4 隻分身後隨機出現 13 種 MVP 其中一隻。帳號共用、每種難度分開算，離線也會算 */
const TOMB=__RD.E25.tomb,TOMB_N=110,TOMB_M=4,isTomb=m=>!!m&&m.c==='lhz_dun_n',tombOf=m=>{const T=ROOT.tomb=ROOT.tomb||{},k=m.reb||0;return T[k]=T[k]||{k:0,m:0}};
const tombMon=(id,reb)=>{const m=MON[id];return m&&(reb===2?ADVMON(m):reb?rebMon(m):m)};
function tombKill(t){const map=MAPS[C().map];if(t.inst||t.slave||!isTomb(map))return;const T=tombOf(map),id=+t.id;
  if(TOMB.mvp.includes(id))return;
  if(TOMB.mid.includes(id)){T.m++;if(T.m<TOMB_M){log('lvl',`💀 死神的聲音：又倒下了一個影子（${T.m}/${TOMB_M}）。`);return}T.m=0;(S.tombQ=S.tombQ||[]).push(pick(TOMB.mvp));log('lvl','💀 死神的聲音：真正的勇士要出現了！');return}
  if(!map.mons.some(x=>+x.id===id))return;if(++T.k>=TOMB_N){T.k=0;(S.tombQ=S.tombQ||[]).push(pick(TOMB.mid))}}
function tombPick(){const Q=S.tombQ;if(!Q||!Q.length)return null;const map=MAPS[C().map];if(!isTomb(map))return null;const id=Q.shift(),m=tombMon(id,map.reb),e=C().esc;if(!m)return null;
  if(m.mvp&&e.mvpDanger&&e.dangerAct!=='none'){log('warn',`${m.n} 出現了，照設定避開 MVP，沒有去打。`);return null}return {...m,count:1}}
const tombView=m=>{if(!isTomb(m))return '';const T=tombOf(m);return `<div class="note">💀 <b>MVP 召喚</b>（帳號共用，離線也算）：每打倒 ${TOMB_N} 隻魔物出現 1 隻三轉分身（目前 ${T.k}/${TOMB_N}），打倒 ${TOMB_M} 隻分身後隨機出現 13 種闇●三轉 MVP 其中一隻（目前 ${T.m}/${TOMB_M}）。</div>`};
function winReward(d,t,bd){""")
r("  if(t.inst)instKill(t);\n","  if(t.inst)instKill(t);tombKill(t);\n")
r("  if(S.cultQ){const m=MON[S.cultQ];S.cultQ=0;","  {const tm=tombPick();if(tm){if(!tm.mvp)log('warn',`💀 ${tm.n} 從墓地裡站了起來！`);return engage(tm,true)}}\n  if(S.cultQ){const m=MON[S.cultQ];S.cultQ=0;")
r("<b>${map.n}</b>${monT}`","<b>${map.n}</b>${monT}${tombView(map)}`")
r("if(!ms.length)return'<span class=\"note\">沒有固定出沒地圖（MVP 召喚、枯樹枝等）</span>'","if(!ms.length)return TOMB.mvp.includes(+id)||TOMB.mid.includes(+id)?'戰死者之墓<span class=\"note\">（打倒魔物累積數量後出現）</span>':'<span class=\"note\">沒有固定出沒地圖（MVP 召喚、枯樹枝等）</span>'")
r("'研究錄製作','封印卡片',","'研究錄製作','封印卡片','王卡卡冊',")
open(P,'w',encoding='utf8').write(s)
P='/home/claude/mm/tools/wiki.py';s=open(P,encoding='utf8').read()
r("sk:(m.sk||[]).map(s=>[GD.skn[s[0]]||s[0],s[1],s[2]])}}","sk:(m.sk||[]).map(s=>[GD.skn[s[0]]||s[0],s[1],s[2]])};if(TOMB.mid.includes(+id))mobs[id].w=`戰死者之墓：每打倒 ${TOMB_N} 隻魔物出現 1 隻（13 種隨機）。`;if(TOMB.mvp.includes(+id))mobs[id].w=`戰死者之墓：打倒 ${TOMB_M} 隻三轉分身後出現（13 種 MVP 隨機一隻）。`}")
open(P,'w',encoding='utf8').write(s)
P='/home/claude/mm/wiki/index.html';s=open(P,encoding='utf8').read()
r("'<p class=\"mut\">沒有一般出沒地圖（副本、召喚或活動怪物）。</p>'","DB.mobs[id].w?`<p>${esc(DB.mobs[id].w)}</p>`:'<p class=\"mut\">沒有一般出沒地圖（副本、召喚或活動怪物）。</p>'")
open(P,'w',encoding='utf8').write(s)
