# build item text db from 解檔 posts; newest wins
import re,glob,json,html
T={};N={}
D={}
for f in glob.glob('/home/claude/web/bh/4*.txt'):
  t=open(f).read();m=re.search(r'(20[12]\d)\D(\d{1,2})\D(\d{1,2})',t[:300]);d='%s%02d%02d'%(m[1],int(m[2]),int(m[3])) if m else '0'
  D[f]=(d,t)
P=re.compile(r'^\s*(?:■|◆|▲|●)?\s*(?:[\[<]?\s*(?:Item ID|ID|道具ID|物品ID)?\s*[:：#]?\s*(\d{3,7})\s*[\]>]?)\s*[:：|\-—]?\s*([^\n]{1,50})$',re.M)
for f,(d,t) in sorted(D.items(),key=lambda x:x[1][0]):
  M=[m for m in P.finditer(t)]
  for a,b in zip(M,M[1:]+[None]):
    x=t[a.end():b.start() if b else a.end()+3000];x=re.split(r'-----|\n留言|\nB\d+\n',x)[0].strip()[:3000]
    if len(x)<10 or not re.search('[\u4e00-\u9fff]',a[2]):continue
    n=re.sub(r'\((新增|修改|更新)[^)]*\)|（(新增|修改)[^）]*）','',a[2]).strip()
    T[a[1]]=[n,d,x,f[-10:-4]]
json.dump(T,open('/home/claude/web/tw.json','w'),ensure_ascii=False)
print(len(T))
