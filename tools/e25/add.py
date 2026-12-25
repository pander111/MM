# 用法：python3 tools/e25/add.py 新資料.json ... → 併進 data/db10.js 的 __RD.E25（同名的鍵用新資料蓋掉，清單接在後面）
import json,re,sys
P='/home/claude/mm/data/db10.js'
def load():return {m[1]:json.loads(m[2]) for m in re.finditer(r'^E\.(\w+)=(.*);$',open(P,encoding='utf8').read(),re.M)}
def mg(a,b):
  for k,v in b.items():
    if isinstance(v,dict) and isinstance(a.get(k),dict):mg(a[k],v)
    elif isinstance(v,list) and isinstance(a.get(k),list) and k in('combo','tk','qr','dr','maps','sh','tune'):a[k]+=[x for x in v if x not in a[k]]
    else:a[k]=v
def save(E):
  o=['/* v580 起的新資料（E25），index.html 會併進 E22 一起掛上 */\n(function(){var E=window.__RD.E25={};\n']
  for k,v in E.items():o.append(f'E.{k}={json.dumps(v,ensure_ascii=False,separators=(",",":"))};\n')
  o.append('})();\n');open(P,'w',encoding='utf8').write(''.join(o))
if __name__=='__main__':
  E=load()
  for f in sys.argv[1:]:mg(E,json.load(open(f,encoding='utf8')))
  save(E);print({k:len(v) for k,v in E.items()})
