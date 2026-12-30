# python3 tools/e25/nttart.py：網路時間在兩個版本的真瀏覽器測試。手機時鐘固定往回調 3 天，看取到的是不是真的時間
# Claude 版用假的 claude.use（db.acquire 照官方型別：到期時間＝伺服器時間＋ttl）；GitHub 版開著 sw.js，再測斷網
import os,threading,http.server,functools,time
from playwright.sync_api import sync_playwright
R='/home/claude/mm'
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
U=f'http://127.0.0.1:{srv.server_port}/'
src=open(R+'/index.html',encoding='utf8').read();i=src.rindex('})();\n</script>');T=src[:i]+'window.__T=c=>eval(c);'+src[i:]
body='<!DOCTYPE html><html><body>'+T[T.index('<title>'):T.rindex('</body>')]+'</body></html>'
CLK='{const r=Date.now.bind(Date);window.__real=r;Date.now=()=>r()-3*864e5}'
def mock(mode):return CLK+'''{const M={};const doc=p=>({get:async()=>({exists:!!M[p],data:()=>M[p]}),set:async o=>{M[p]=o},update:async o=>{},delete:async()=>{delete M[p]},onSnapshot:()=>()=>{},
 acquire:async o=>{window.__acq=(window.__acq||0)+1;window.__acqP=p;if("'''+mode+'''"==="deny")throw {code:"invalid_argument"};await new Promise(r=>setTimeout(r,200));return{acquired:true,version:1,holder:o.holder,expiresAt:new Date(window.__real()+o.ttlMs).toISOString()}}});
 const q=()=>({where:q,orderBy:q,limit:q,get:async()=>({docs:[],size:0,empty:true,docChanges:()=>[]}),onSnapshot:()=>()=>{},doc,add:async()=>{}});
 window.claude={use:async n=>n==="db"?("'''+mode+'''"==="null"?null:{doc,collection:q}):n==="user"?{id:async()=>"u1",can:async()=>true,isOwner:async()=>true,canEdit:async()=>true}:null}}'''
J='()=>JSON.stringify({ok:__T("NT.t!=null"),diff:Math.round(__T("ntNow()")-__real()),acq:window.__acq||0,p:window.__acqP,view:(__T("xmView()").match(/時間判斷：[^<]*/)||[])[0]})'
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
  for m in ('ok','deny','null'):
    c=b.new_context(service_workers='block',viewport={'width':390,'height':844});g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.add_init_script(mock(m))
    g.route('**/art.html',lambda r:r.fulfill(body=body,content_type='text/html; charset=utf-8'));g.goto(U+'art.html');g.wait_for_function('!!window.__T');g.wait_for_timeout(3000)
    print('Claude 版',m,g.evaluate(J),er[:3])
    if m=='ok':
      g.evaluate('__T("$(\'ovl\').hidden=true;tab=\'xmas\';renderTab()")');g.wait_for_timeout(400);g.evaluate("[...document.querySelectorAll('.note')].find(x=>x.textContent.startsWith('時間判斷'))?.scrollIntoView({block:'center'})");g.wait_for_timeout(300);g.screenshot(path='/tmp/nt.png')
    c.close()
  c=b.new_context();g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.add_init_script(CLK)
  g.goto(U+'index.html');g.wait_for_timeout(3000);g.reload();g.wait_for_timeout(3000)
  E='''async()=>{const r=await fetch("version.json?t="+Math.random(),{method:"HEAD",cache:"no-store"}).catch(e=>null);return JSON.stringify({sw:!!navigator.serviceWorker.controller,date:r&&r.headers.get("date"),diff:r&&Math.round(Date.parse(r.headers.get("date"))-__real()),lastNet:(()=>{try{return Math.round(window.__ro.ROOT.ui.lastNet-__real())}catch(e){return null}})()})}'''
  g.wait_for_timeout(9000);print('GitHub 版＋sw',g.evaluate(E),er[:3]);c.set_offline(True);print('GitHub 版斷網（要抓不到，不能拿到快取的舊時間）',g.evaluate(E));b.close()
