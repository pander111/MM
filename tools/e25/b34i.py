# v614：副本門票（鑰匙）算倉庫＋全隊每個人身上，並顯示要幾把、有幾把（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
rep("function dunStart(id,dv){","""/* v614：副本鑰匙＝倉庫＋全隊身上；先扣倉庫，不夠才扣隊員身上的 */
const keyOf=(k,mem)=>{const l=[S.inv];for(const j of mem)if(j!==CUR&&ROOT.chars[j])l.push(ROOT.chars[j].inv||{});return l};
const keyHave=(k,mem)=>((ROOT.stor||{})[k]||0)+keyOf(k,mem).reduce((a,v)=>a+(v[k]||0),0);
function keyTake(k,n,mem){ROOT.stor=ROOT.stor||{};for(const v of [ROOT.stor,...keyOf(k,mem)]){const a=Math.min(v[k]||0,n);if(a>0){v[k]-=a;if(!v[k])delete v[k];n-=a}}}
const keyTx=(D0,mem)=>`${ITEMS[D0.key].n}要 ${mem.length} 把（每人 1 把），倉庫和全隊身上共有 ${keyHave(D0.key,mem)} 把`;
function dunStart(id,dv){""")
rep("if(D0.key){if(qHave(D0.key)<mem.length){toast(`每人需要 1 把 ${ITEMS[D0.key].n}（要 ${mem.length} 把，有 ${qHave(D0.key)} 把）`);return}ROOT.stor=ROOT.stor||{};qTake(D0.key,mem.length)}","if(D0.key){if(keyHave(D0.key,mem)<mem.length){toast(keyTx(D0,mem));return}keyTake(D0.key,mem.length,mem)}")
rep("if(D0.key&&qHave(D0.key)<mem.length)L.push(`每人需要 1 把${ITEMS[D0.key].n}`);","if(D0.key&&keyHave(D0.key,mem)<mem.length)L.push(keyTx(D0,mem));")
rep("${dunDays(D0)}開放</b>`:''}・${D0.st.length} 段・最後","${dunDays(D0)}開放</b>`:''}${D0.key?`・<span class=\"${keyHave(D0.key,mem)<mem.length?'bad':''}\">${keyTx(D0,mem)}</span>`:''}・${D0.st.length} 段・最後")
open(p,'w',encoding='utf8').write(s)
