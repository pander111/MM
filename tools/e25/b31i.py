# v611：純頭中／頭下頭飾不能精煉（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
rep("const refRow=k=>{const it=ITEMS[k];if(!it||it.t!=='eq'||it.nr)return null;if(it.sh)return REFINE[it.slot==='sw'?'SW':'SA'];return REFINE[rfG(k)]};","""/* refTab＝算能力用的精煉表（以前精煉過的保留加成）；refRow＝能不能繼續精煉 */
const refTab=k=>{const it=ITEMS[k];if(!it||it.t!=='eq')return null;if(it.sh)return REFINE[it.slot==='sw'?'SW':'SA'];return REFINE[rfG(k)]};
const refRow=k=>{const it=ITEMS[k];return !it||it.nr?null:refTab(k)};""")
rep("const rr=refineOf(S.eq.weapon),tb=refRow(S.eq.weapon);if(rr&&tb){refA=","const rr=refineOf(S.eq.weapon),tb=refTab(S.eq.weapon);if(rr&&tb){refA=")
rep("const rr=refineOf(S.eq[s]),tb=refRow(S.eq[s]);if(rr&&tb)rdef+=","const rr=refineOf(S.eq[s]),tb=refTab(S.eq[s]);if(rr&&tb)rdef+=")
rep("const AREA=__RD.AREA;\n","""/* v611：官方頭中、頭下（沒有佔頭上）的頭飾都不能精煉 */
for(const k in HLOC)if(BASE[k]&&BASE[k].slot==='head'&&!HLOC[k].includes('u'))BASE[k].nr=1;
const AREA=__RD.AREA;
""")
open(p,'w',encoding='utf8').write(s)
