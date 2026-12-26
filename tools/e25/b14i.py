# v594：離線超過 6 小時的推算，把抽樣期間自動存進倉庫的道具也算進去。只改 index.html，不能重跑兩次
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
# 帳本：抽樣期間自動存倉（+）、從倉庫補給（−）的數量
R("ROOT.stor[k]=(ROOT.stor[k]||0)+q;n+=q;S.inv[k]=l});","ROOT.stor[k]=(ROOT.stor[k]||0)+q;n+=q;S.inv[k]=l;if(FF&&FF.st)FF.st[k]=(FF.st[k]||0)+q});")
R("ROOT.stor[k]-=n;S.inv[k]=(S.inv[k]||0)+n;need-=n;log('sys',`從倉庫補給","ROOT.stor[k]-=n;S.inv[k]=(S.inv[k]||0)+n;need-=n;if(FF&&FF.st)FF.st[k]=(FF.st[k]||0)-n;log('sys',`從倉庫補給")
R("const snapB=()=>{FF.sk0=FF.sk;FF.acc={};","const snapB=()=>{FF.sk0=FF.sk;FF.acc={};FF.st={};")
R("const AC=FF.acc||{};FF.acc=null;","""const AC=FF.acc||{};FF.acc=null;const ST=FF.st||{};FF.st=null;
    /* v594：自動存倉過的道具用「所有角色背包＋倉庫」的淨增加推算，推算出來的直接進倉庫（以前只看背包，存倉的東西少算約 3/4）；背包搬到倉庫、倉庫補給到背包都不算收益 */
    for(const it in ST){if(!ITEMS[it]||ITEMS[it].t==='card'||rndDrop(it))continue;let d=ST[it];for(const b of FF.bs)d+=(ROOT.chars[b.i].inv[it]||0)-(b.inv[it]||0);const n=d>0?sr(d*k):0;if(n>0){ROOT.stor=ROOT.stor||{};ROOT.stor[it]=(ROOT.stor[it]||0)+n}}
""")
R("ITEMS[it].t==='card'||rndDrop(it))continue;const d=(S.inv[it]||0)-(b.inv[it]||0);","ITEMS[it].t==='card'||rndDrop(it)||it in ST)continue;const d=(S.inv[it]||0)-(b.inv[it]||0);")
open(P,'w',encoding='utf8').write(s)
