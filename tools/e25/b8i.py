# 第 8 批：index.html 與舊說明的程式改動（只跑一次）
import re,glob
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def r(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r(" for(const k in USEFIX.BUFF){const it=GD.items[k],b=USEFIX.BUFF[k];if(!it)continue;"," /* v587 */Object.assign(PACKF,__RD.E25.pack);Object.assign(USEFIX.BUFF,__RD.E25.bufi);\n for(const k in USEFIX.BUFF){const it=GD.items[k],b=USEFIX.BUFF[k];if(!it)continue;")
r("const v=S.lv<100?15000:1500;gainExp(","const v=it.xv?it.xv[S.lv<200?0:1]:S.lv<100?15000:1500;gainExp(")
r("S.buffs['it_'+k]={lv:1,until:S.clock+b.dur,eff:b.eff,n:b.n};EBV++;log('skill',`使用 ${it.n}","if(__RD.E25.bufi[k])for(const x in __RD.E25.bufi)delete S.buffs['it_'+x];S.buffs['it_'+k]={lv:1,until:S.clock+b.dur,eff:b.eff,n:b.n};EBV++;log('skill',`使用 ${it.n}")
r("{toast(`${D0.n} 只在週六、週日開放（台灣時間）`);return}","{toast(`${D0.n} 只在${dunDays(D0)}開放（台灣時間）`);return}")
r("L.push('只在週六、週日開放')","L.push(`只在${dunDays(D0)}開放`)")
r("function dunStart(id,dv){","/* v587：開放日、幻想叢書獎勵（書籤、小卡、隨機一種紀念品，成長藥水看等級） */const dunDays=D0=>D0.days.slice().sort((a,b)=>(a||7)-(b||7)).map(d=>'週'+'日一二三四五六'[d]).join('、');\nfunction vrGive(I){const V=(DUN[I.id]||{}).vr;if(!V)return;ROOT.stor=ROOT.stor||{};const got={},g=(k,n)=>{ROOT.stor[k]=(ROOT.stor[k]||0)+n;got[k]=(got[k]||0)+n};for(const j of I.mem){const o=ROOT.chars[j];if(!o)continue;g('i1000924',1);g('i1000925',1);g(pick(V),1);g('i101404',o.lv>=170?5:o.lv>=150?2:1)}log('lvl',`🎁 讀完一本幻想叢書：${Object.keys(got).map(k=>`${ITEMS[k].n} ×${got[k]}`).join('、')}（已放進倉庫）。`)}\nfunction dunStart(id,dv){")
r("relicGive(I);dunXp(I);","relicGive(I);dunXp(I);vrGive(I);")
r("  I.lv0=ROOT.chars[CUR].lv;if(D0.pool)","  if(D0.rnds)I.wb=D0.rnds.map(L=>wpick(L.filter(([x])=>MON[x])));\n  I.lv0=ROOT.chars[CUR].lv;if(D0.pool)")
r("${D0.cd?`・<b>${dunCdTx(id)}</b>`:''}・${D0.st.length} 段","${D0.cd?`・<b>${dunCdTx(id)}</b>`:''}${D0.days?`・<b>${dunDays(D0)}開放</b>`:''}・${D0.st.length} 段")
r("${D0.gift||D0.relic||D0.xp?`<div class=\"note\">🎁 ","${D0.vr?`<div class=\"note\">🎁 書籤、閱讀紀念小卡、成長藥水、紀念品隨機一種（${D0.vr.map(k=>MN(k)).join('、')}）（每人）</div>`:''}${D0.gift||D0.relic||D0.xp?`<div class=\"note\">🎁 ")
r("  T(()=>{for(const id in DUN)for(const k in DUN[id].gift||{})","  T(()=>{for(const id in DUN)for(const k of DUN[id].vr||[])add(k,`副本「${DUN[id].n}」通關隨機一種`)});T(()=>{for(const k of ['i1000924','i1000925','i101404'])add(k,'副本「幻想叢書」各本通關')});\n  T(()=>{for(const id in DUN)for(const k in DUN[id].gift||{})")
# 附魔：選系列後隨機
r("function xeRoll(k,st,alt){const c=xeOf(k),f=enInfo(k);if(!c||!f||f.full||!(S.inv[k]>0))return;const s=c.s[f.p];","/* v587：s.g＝可以選的能力系列，按鈕傳 g:0、g:1… */function xeRoll(k,st,alt){const c=xeOf(k),f=enInfo(k);if(!c||!f||f.full||!(S.inv[k]>0))return;const s=c.s[f.p];let gw=null;if(s.g){const m=/^g:(\\d+)$/.exec(st||'');if(!m||!s.g[m[1]])return;gw=s.g[m[1]].w;st=''}")
r("save();return}st=wpick(s.w)}","save();return}st=wpick(gw||s.w)}")
r("if(s.w.length)h+=`<div class=\"btns\">${B('xeroll','',","if(s.g)h+=`<div class=\"note\">選一個能力系列，效果隨機（${xeCT(s.m,s.z)}）：</div><div class=\"btns\">${s.g.map((g,i)=>B('xeroll','g:'+i,`第 ${f.p} 洞 ${g.n}`,lo||!!xeLack(s.m,s.z),1)).join('')}</div><div class=\"note\">${s.m.map(([m])=>`${MN(m)} 有 ${fmt(qHave(m))}`).join('、')}</div>${s.g.map(g=>`<details><summary class=\"note\">${g.n}的效果與機率（${g.w.length} 種）</summary><div class=\"note\">${g.w.map(([x,w])=>`・<b>${esc(enName(x))}</b>（${w}%）：${esc(enEff(x))}`).join('<br>')}</div></details>`).join('')}`;else if(s.w.length)h+=`<div class=\"btns\">${B('xeroll','',")
r("    if(s.w.length)h+=`<details><summary class=\"note\">這一洞","    if(s.w.length&&!s.g)h+=`<details><summary class=\"note\">這一洞")
# 甲蟲系魔物（女王甲蟲卡片、封印女王甲蟲卡片）
r("const RC2N={","for(const i of [2083,2084,2085,2086,2087,2088,2089,2090,2091,2144,2145,2161,2162,2163,2164,2165,2166,2167,2168,2169,2170,2171,2172,2173])MRACE2[i]=['Scaraba'];const RC2N={RC2_SCARABA:'Scaraba',")
r("RC2T={","RC2T={Scaraba:'甲蟲',")
r("'頭飾製作','戰死頭','灰狼','任務','打洞',","'頭飾製作','戰死頭','灰狼','任務','打洞','幻想叢書','研究錄製作','封印卡片',")
open(P,'w',encoding='utf8').write(s)
R=[('（遊戲裡沒有封印卡片，這條不會生效）',''),('（邪靈手套：遊戲裡還沒有，搭配效果先不生效）\\n',''),('（邪靈手套：遊戲裡還沒有，搭配效果先不生效）',''),('（封印齊爾-D-01卡片：遊戲裡還沒有，搭配效果先不生效）\\n',''),('（封印齊爾-D-01卡片：遊戲裡還沒有，搭配效果先不生效）',''),
 ('（搭配「巨神蟒的氣息」的效果：這件裝備遊戲裡還沒有）','搭配「巨神蟒的氣息」時，MHP+5%，遠距離物理傷害+8%，天龍氣息傷害+20%；武器精煉每+2，天龍氣息傷害再+8%；武器精煉+9時，天龍氣息傷害再+20%；武器A階級時，MHP+3%，MSP+5%，天龍氣息冷卻時間-0.15秒。'),
 ('（自動念咒機率官方沒公開，這裡暫定 3%；「魔法省悟」、邪靈手套和新鮮玫瑰遊戲裡還沒有）','（自動念咒是搭配邪靈手套才有的效果，機率照公開資料庫）')]
c={}
for f in [P]+glob.glob('/home/claude/mm/data/*.js'):
  t=o=open(f,encoding='utf8').read()
  for a,b in R:c[a[:14]]=c.get(a[:14],0)+t.count(a);t=t.replace(a,b)
  if t!=o:open(f,'w',encoding='utf8').write(t)
print(c)
