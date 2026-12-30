# v620：戰鬥教範、泡泡糖自動續用可以從倉庫拿（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("const b=BOOSTI[k];if(!b||!(S.inv[k]>0))return false;S.inv[k]--;if(!S.inv[k])delete S.inv[k];S.boost=S.boost||{};","const b=BOOSTI[k],st=!(S.inv[k]>0)&&fromStor&&ROOT.stor[k]>0;if(!b||!(S.inv[k]>0||st))return false;if(st){ROOT.stor[k]--;if(!(ROOT.stor[k]>0))delete ROOT.stor[k];if(FF&&FF.bst)FF.bst[k]=(FF.bst[k]||0)+1}else{S.inv[k]--;if(!S.inv[k])delete S.inv[k]}useC(k,1);S.boost=S.boost||{};")
rep("function useBoost(k){","function useBoost(k,fromStor){")
rep("log('skill',`使用 ${ITEMS[k].n}：${ITEMS[k].d}`);return true}","log('skill',`${st?'從倉庫拿 1 個，':''}使用 ${ITEMS[k].n}：${ITEMS[k].d}`);return true}")
rep("function autoBoost(){const c=C();if(c.boostAuto)for(const k in c.boostAuto)if(c.boostAuto[k]&&BOOSTI[k]&&(S.inv[k]||0)>0&&!boostOn(BOOSTI[k].k))useBoost(k);}",
"""/* v620：背包沒有就從共用倉庫拿（cfg.boostStor）。強化版先用；強化版還有效時不用普通版（效果不疊加，用了浪費） */
const BOOSTP=[['iexp2'],['i12208','iexp2'],['idrop2'],['i12210','idrop2']];
function autoBoost(){const c=C(),a=c.boostAuto;if(!a)return;for(const [k,hi] of BOOSTP)if(a[k]&&!boostOn(BOOSTI[k].k)&&!(hi&&boostOn(BOOSTI[hi].k))&&((S.inv[k]||0)>0||c.boostStor&&ROOT.stor[k]>0))useBoost(k,!!c.boostStor)}
const boostSet=c=>`<b>加成道具（掛機中效果結束就自動用下一個）</b>${Object.keys(BOOSTI).map(k=>`<div class="row" style="border-bottom:1px dotted var(--btn-edge);padding-bottom:6px">${cC('boostAuto.'+k,`<b>${ITEMS[k].n}</b>`)}<span class="note">身上 ${fmt(S.inv[k]||0)}／倉庫 ${fmt(ROOT.stor[k]||0)}</span></div>`).join('')}<div class="row">${cC('boostStor','背包沒有時，自動從倉庫拿來用')}</div><div class="note">每個效果 30 分鐘，每隻角色各用各的（一隻一天最多 48 個），倉庫是全部角色共用，隊伍人多會用得很快。普通版和強化版都勾時先用強化版。</div>`;""")
rep("    <b>異常狀態解除（中了狀態就自動使用）</b>","    ${boostSet(c)}\n    <b>異常狀態解除（中了狀態就自動使用）</b>")
rep("'food','boostAuto','wingBuy']","'food','boostAuto','boostStor','wingBuy']")
# 娛樂頁
rep('<span class="note">背包 ${S.inv[k]||0}</span><button type="button" class="sm" data-a="use" data-k="${k}" ${(S.inv[k]||0)>0?','<span class="note">背包 ${S.inv[k]||0}／倉庫 ${fmt(ROOT.stor[k]||0)}</span><button type="button" class="sm" data-a="use" data-k="${k}" ${(S.inv[k]||0)>0?')
rep(""" 效果結束自動續用</label></div>`).join('')}""",""" 效果結束自動續用</label></div>`).join('')}
    <div class="row">${cC('boostStor','自動續用時，背包沒有就從倉庫拿')}</div>""")
# 離線推算：從倉庫用掉的也照比例扣
rep("FF.acc={};FF.st={};","FF.acc={};FF.st={};FF.bst={};")
rep("{const dc=(ROOT.coin||0)-(FF.coin0||0);","for(const it in FF.bst||{}){const n=Math.min(ROOT.stor[it]||0,sr(FF.bst[it]*k));if(n>0){ROOT.stor[it]-=n;if(!(ROOT.stor[it]>0))delete ROOT.stor[it]}}\n{const dc=(ROOT.coin||0)-(FF.coin0||0);")
open(p,'w',encoding='utf8').write(s)
