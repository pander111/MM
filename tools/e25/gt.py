# usage: gt.py file.js [png]  -> evaluates JS in game scope
import sys,os,threading,http.server,functools,json
sys.path.insert(0,'/home/claude/mm/tools')
from playwright.sync_api import sync_playwright
ROOT='/home/claude/mm'
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=ROOT));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_context(service_workers='block',viewport={'width':420,'height':900}).new_page();er=[]
  def h(r):
    s=open(ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>')
    r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
  pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=60000);pg.wait_for_timeout(1200)
  r=pg.evaluate('c=>window.__T(c)',open(sys.argv[1],encoding='utf8').read())
  print(r if isinstance(r,str) else json.dumps(r,ensure_ascii=False,indent=0))
  if len(sys.argv)>2:pg.wait_for_timeout(500);pg.screenshot(path=sys.argv[2])
  print('ERR',er[:8]);b.close()
