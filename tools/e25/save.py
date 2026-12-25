# old save -> new build
import threading,http.server,functools
from playwright.sync_api import sync_playwright
import os
cur={'r':'/home/claude/old'}
class H(http.server.SimpleHTTPRequestHandler):
  def translate_path(self,p):return cur['r']+p.split('?')[0]
  def log_message(self,*a):pass
  def end_headers(self):self.send_header('Cache-Control','no-store');super().end_headers()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);cx=b.new_context(service_workers='block');er=[]
  def h(r):
    s=open(cur['r']+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  def op():
    pg=cx.new_page();pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append(str(e)));pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=60000);pg.wait_for_timeout(1200);return pg
  Q='''(()=>JSON.stringify({z:S.zeny,eq:S.eq,inv:S.inv,rune:S.rune,n:Object.values(S.eq).filter(Boolean).map(k=>ITEMS[k]?ITEMS[k].n:'??'+k),bad:Object.keys(S.inv).filter(k=>!ITEMS[k])}))()'''
  a=op();a.evaluate('c=>window.__T(c)','''(()=>{S.zeny=123456;S.eq.weapon=mkKey('i1102',['card_4001'],7,[],0);S.eq.armor=mkKey('i450125',[],9,[],0);S.inv[mkKey('i28942',['card_4058'],8,[],0)]=1;S.inv[mkKey('i15279',[],11,[],0)]=1;S.inv.i800000=1;S.inv.i9039=2;S.inv[mkKey('i18174',['card_4035'],10,[],0)]=1;S.rune={f:{f170:1,f171:1},a:{r170:1},lv:{r170:3},x:{},on:'r170',g:{}};dirty=true;EBV++;save(1)})()''')
  a.wait_for_timeout(800);x=a.evaluate('c=>window.__T(c)',Q);a.close();cur['r']='/home/claude/mm';c=op();y=c.evaluate('c=>window.__T(c)',Q);print(x);print(y);print('ERR',er);b.close()
