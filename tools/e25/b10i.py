# v589：清除附魔後變回素裝的裝備留 1 件在背包，不會被回城整理賣掉／存倉；附魔畫面寫清楚會不會消失。不能重跑兩次
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def r(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
r("const ih=k=>{const it=ITEMS[k];","""/* v589：cfg.enKeep＝清除附魔後變回素裝的裝備，回城整理時固定留 1 件；ihR＝玩家自己的設定 */
const ih=k=>{const o=ihR(k);if((C().enKeep||{})[k]){if(o.act==='sell')o.keep=Math.max(1,o.keep);else if(o.act==='store'&&(S.inv[k]||0)<=1)o.act='none'}return o};
const ihR=k=>{const it=ITEMS[k];""")
r("toStore.forEach(k=>{ROOT.stor[k]=(ROOT.stor[k]||0)+S.inv[k];n+=S.inv[k];S.inv[k]=0})","toStore.forEach(k=>{const l=(c.enKeep||{})[k]?1:0,q=S.inv[k]-l;ROOT.stor[k]=(ROOT.stor[k]||0)+q;n+=q;S.inv[k]=l})")
r("C().ih[k]=Object.assign(ih(k),{","if(f==='act'&&C().enKeep)delete C().enKeep[k];C().ih[k]=Object.assign(ihR(k),{")
r("const ihRows=known.map(k=>{const h=ih(k);","const ihRows=known.map(k=>{const h=ihR(k);")
r("function enSwap(k,nk){useI(k,1);if(!S.inv[k])delete S.inv[k];if(nk)S.inv[nk]=(S.inv[nk]||0)+1}",
"function enSwap(k,nk){const K=C().enKeep=C().enKeep||{};useI(k,1);if(!S.inv[k]){delete S.inv[k];delete K[k]}if(nk){S.inv[nk]=(S.inv[nk]||0)+1;if(!nk.includes('|')&&enchOf(k).length)K[nk]=1}}")
# 附魔畫面：選的裝備不見時說清楚，不要默默跳到別件
r("function enchantBox(){const list=enTargets();if(!list.includes(EN_UI.item))EN_UI.item=list[0]||'';const k=EN_UI.item;",
"function enchantBox(){const list=enTargets();if(EN_UI.item&&EN_UI.ch===CUR&&!list.includes(EN_UI.item)&&ITEMS[EN_UI.item])EN_UI.gone=EN_UI.item;if(EN_UI.ch!==CUR){EN_UI.ch=CUR;EN_UI.gone=''}if(!list.includes(EN_UI.item))EN_UI.item=list[0]||'';const k=EN_UI.item;if(EN_UI.gone&&list.includes(EN_UI.gone))EN_UI.gone='';\n  const gone=EN_UI.gone?`<div class=\"note bad\">剛才選的「${esc(ITEMS[EN_UI.gone].n)}」不在背包裡了${(ROOT.stor||{})[EN_UI.gone]>0?'，它在倉庫，領出來就能繼續附魔':Object.values(S.eq).includes(EN_UI.gone)?'，它穿在身上，脫下來就能繼續附魔':''}。${k?`現在選的是「${esc(ITEMS[k].n)}」，按之前請先確認。`:''}</div>`:'';")
r("return box('裝備附魔',`<div class=\"note\">背包裡沒有可以附魔的裝備。","return box('裝備附魔',`${gone}<div class=\"note\">背包裡沒有可以附魔的裝備。")
r("return box('裝備附魔',`<div class=\"row\"><select id=\"enItem\"","return box('裝備附魔',`${gone}<div class=\"row\"><select id=\"enItem\"")
r("if(id==='enItem'){EN_UI.item=e.target.value;","if(id==='enItem'){EN_UI.item=e.target.value;EN_UI.gone='';")
r("${c.brk?'，失敗裝備會消失':''}`:''}）`,!!xeLack(c.rs[0],c.rs[1]))}","${c.brk?'，失敗裝備會消失':c.rs[3]<1?'，失敗裝備不會消失':''}`:''}）`,!!xeLack(c.rs[0],c.rs[1]))}")
r("else{const s=c.s[f.p],lo=refineOf(k)<c.min;","else{const s=c.s[f.p],lo=refineOf(k)<c.min;if(!s.f&&!s.sf&&!(s.pk&&s.pk.f))h+=`<div class=\"note good\">第 ${f.p} 洞一定附得上，裝備不會消失。</div>`;")
open(p,'w',encoding='utf8').write(s)
