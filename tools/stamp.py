# 更新版本號：index.html 的 RO_BUILD、version.json 用時間；data/dbN.js 的 ?v= 用檔案內容的雜湊，
# 沒改到的資料檔網址不變，瀏覽器會用快取，不用重新下載（省流量）。
import hashlib,re,time,os,json
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
# 每次更新都要在 wiki/changelog.json 最前面加一筆給玩家看的更新內容
import subprocess
if subprocess.run(['git','diff','--quiet','HEAD','--','wiki/changelog.json']).returncode==0:raise SystemExit('還沒寫更新紀錄：請先在 wiki/changelog.json 最前面加上這版的內容')
ts=time.strftime('%Y%m%d%H%M',time.gmtime(time.time()+8*3600))
s=open('index.html',encoding='utf8').read()
s=re.sub(r'RO_BUILD="\d+"',f'RO_BUILD="{ts}"',s)
def h(m):
  f=f'data/db{m[1]}.js';return f'data/db{m[1]}.js?v='+hashlib.md5(open(f,'rb').read()).hexdigest()[:10]
s=re.sub(r'data/db(\d+)\.js\?v=[0-9a-z]+',h,s)
open('index.html','w',encoding='utf8').write(s)
open('version.json','w').write(json.dumps({'v':ts},separators=(',',':')))
print(ts,re.findall(r'data/db\d+\.js\?v=[0-9a-z]+',s))
