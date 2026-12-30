# v617：離線推算把換箭時放回背包的箭當成收益，每 4 小時變 4 倍（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# 快照記裝著的箭
rep("return{i,zeny:c.zeny,sz:c.stats.zeny||0,inv:{...c.inv},","return{i,zeny:c.zeny,sz:c.stats.zeny||0,inv:amInv(c),")
rep("  const snapB=()=>{FF.sk0=FF.sk;","""  /* v617：背包＋裝著的箭一起算。只看背包的話，換屬性箭時放回背包的預設箭會被當成賺到的，每段放大成 4 倍 */
  const amInv=c=>{const o={...c.inv};if(c.ammo&&c.ammo.id&&c.ammo.n>0)o[c.ammo.id]=(o[c.ammo.id]||0)+c.ammo.n;return o};
  const snapB=()=>{FF.sk0=FF.sk;""")
rep("for(const b of FF.bs)d+=(ROOT.chars[b.i].inv[it]||0)-(b.inv[it]||0);","for(const b of FF.bs)d+=(NOW[b.i][it]||0)-(b.inv[it]||0);")
rep("const ST=FF.st||{};FF.st=null;","const ST=FF.st||{};FF.st=null;const NOW={};for(const b of FF.bs)NOW[b.i]=amInv(ROOT.chars[b.i]);")
rep("const keys=new Set([...Object.keys(S.inv),...Object.keys(b.inv)]);","const nw=NOW[b.i],keys=new Set([...Object.keys(nw),...Object.keys(b.inv)]);")
rep("const d=(S.inv[it]||0)-(b.inv[it]||0);if(!d)continue;","const d=(nw[it]||0)-(b.inv[it]||0);if(!d||d<0&&AMT.has(ITEMS[it].t))continue;")
# 從倉庫拿箭、開箭矢筒：記成搬動，不是收益
rep("let n;if(fromS){n=ROOT.stor[k];delete ROOT.stor[k]}","let n;if(fromS){n=ROOT.stor[k];delete ROOT.stor[k];if(FF&&FF.st)FF.st[k]=(FF.st[k]||0)-n}")
rep("const n=PACKF[q][0][1];S.inv[k]=(S.inv[k]||0)+n;log('sys',`${from}打開","const n=PACKF[q][0][1];S.inv[k]=(S.inv[k]||0)+n;if(FF&&FF.st){FF.st[k]=(FF.st[k]||0)-n;FF.st[q]=(FF.st[q]||0)-(from?1:0)}log('sys',`${from}打開")
# 已經暴增的存檔
rep("function migStor(){","""/* v617：修正以前離線推算暴增的箭矢、子彈：身上一種超過 10 萬改成 1 萬，倉庫一種超過 100 萬改成 10 萬 */
const AMT=new Set(['arrow','bullet','shuri','kunai','cannon']);
const amFix=(o,mx,to)=>{for(const k in o||{})if(ITEMS[k]&&AMT.has(ITEMS[k].t)&&!(o[k]<=mx))o[k]=to};
function migStor(){""")
rep("for(const k in ROOT.stor)if(!ITEMS[k]||!(ROOT.stor[k]>0))delete ROOT.stor[k]}","for(const k in ROOT.stor)if(!ITEMS[k]||!(ROOT.stor[k]>0))delete ROOT.stor[k];amFix(ROOT.stor,1e6,1e5)}")
rep("if(c[k]==null)c[k]=d[k];\n","if(c[k]==null)c[k]=d[k];\n  amFix(c.inv,1e5,1e4);amFix(c.cart,1e5,1e4);if(c.ammo&&c.ammo.n>1e5)c.ammo.n=1e4;\n")
open(p,'w',encoding='utf8').write(s)
