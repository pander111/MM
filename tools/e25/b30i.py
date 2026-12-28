# v610：角色健檢也檢查影子裝備（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
rep("if(it.t==='eq'&&!/acc/.test(s)&&r<7)p.push(`精煉只有 +${r}`);if(p.length)eq.push(`${SLOTS[s]}（${esc(ITEMS[k]?ITEMS[k].n:it.n||'')}）：${p.join('、')}`)}\n","""if(it.t==='eq'&&!/acc/.test(s)&&r<7&&refRow(k))p.push(`精煉只有 +${r}`);if(p.length)eq.push(`${SLOTS[s]}（${esc(ITEMS[k]?ITEMS[k].n:it.n||'')}）：${p.join('、')}`)}
  /* v610：影子裝備（沒有洞，只看有沒有穿、精煉） */
  const shq=[],shE=[];for(const s of ['sw','ss','sa','sf','se','sn']){const k=S.eq[s];if(!k){shE.push(SLOTS[s]);continue}const r=refineOf(k)||0;if(r<7&&refRow(k))shq.push(`${SLOTS[s]}（${esc((ITEMS[k]||{}).n||'')}）：精煉只有 +${r}`)}
  if(shE.length)shq.push(`${shE.length===6?'6 格':shE.join('、')}：<span class="bad">空著</span>（轉蛋、四轉裝備兌換員可以拿到影子裝備）`);
""")
rep("""'<div class="note">每格都有裝、洞都插滿、精煉都 +7 以上。</div>'}</div></section>`}""","""'<div class="note">每格都有裝、洞都插滿、精煉都 +7 以上。</div>'}</div>
    <div style="margin-top:8px"><b>影子裝備</b>${shq.length?`<ul class="note" style="margin:4px 0;padding-left:20px">${shq.map(t=>`<li>${t}</li>`).join('')}</ul>`:'<div class="note">6 格都有穿、精煉都 +7 以上。</div>'}</div></section>`}""")
open(p,'w',encoding='utf8').write(s)
