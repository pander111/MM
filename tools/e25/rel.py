# rel.py vNNN "commit msg" notes.json   -> wiki sync, changelog, stamp, commit, push, artifact body
import json,sys,subprocess,os,re,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from note import norm
os.chdir('/home/claude/mm');v,msg,nf=sys.argv[1:4]
run=lambda c:print(subprocess.run(c,shell=True,capture_output=True,text=True,check=False).stdout[-900:])
print(subprocess.run('python3 tools/wiki.py',shell=True,capture_output=True,text=True))
p='wiki/changelog.json';s=open(p,encoding='utf8').read();raw=s.lstrip();assert raw[0]=='['
if f'"{v}"' not in raw[:200]:
  L=json.loads(raw);L.insert(0,{'v':v,'d':time.strftime('%Y/%m/%d',time.gmtime(time.time()+8*3600)),'t':[norm(x) for x in json.load(open(nf,encoding='utf8'))]})
  lines=raw.split('\n');one=json.dumps(L[0],ensure_ascii=False)
  body=raw[1:].lstrip('\n');open(p,'w',encoding='utf8').write('['+('\n' if raw[1]=='\n' else '')+one+','+('\n' if raw[1]=='\n' else ' ')+body)
  json.load(open(p,encoding='utf8'))
run('python3 tools/stamp.py')
s=open('index.html',encoding='utf8').read();a=s.index('<title>');b=s.rindex('</body>');os.makedirs('/home/claude/art',exist_ok=True);open('/home/claude/art/index.html','w',encoding='utf8').write(s[a:b])
run(f'git add -A && git commit -qm "{msg}" && git push -q origin HEAD 2>&1; git status -sb | head -3; git log -1 --stat --oneline | tail -12')
