# 巴哈「解檔」系列文 → /home/claude/web/bh/（要先 mkdir）。跑完再跑 txt.py、src_mk.py
import re,html,subprocess,os,time,sys
B='/home/claude/web/bh/'
S={}
for p in range(1,14):
  f=f'{B}list{p}.html'
  if not os.path.exists(f):
    subprocess.run(['curl','-sL','-m','60','-G','--data-urlencode','q=解檔',f'https://forum.gamer.com.tw/B.php?bsn=4212&qt=1&page={p}','-o',f]);time.sleep(.5)
  t=open(f,encoding='utf8',errors='replace').read();n=0
  for m in re.finditer(r'C\.php\?bsn=4212&(?:amp;)?snA=(\d+)[^>]*>([^<]{4,})',t):S.setdefault(m[1],html.unescape(m[2]).strip());n+=1
  if not n:break
S={k:v for k,v in S.items() if re.search(r'(?i)20[12]\d[/-]\d|twro',v) and not re.search(r'(?i)他服|kro',v)}
print(len(S),list(S.items())[-2:])
t0=time.time()
for k in S:
  f=f'{B}{k}.html'
  if os.path.exists(f) and os.path.getsize(f)>50000:continue
  if time.time()-t0>520:print('more');break
  subprocess.run(['curl','-sL','-m','60','-o',f,f'https://forum.gamer.com.tw/C.php?bsn=4212&snA={k}']);time.sleep(.4)
print(len([x for x in os.listdir(B) if x[0]=='4']))
