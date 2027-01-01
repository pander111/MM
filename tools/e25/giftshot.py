# v640 禮品碼：python3 tools/e25/giftshot.py "碼"（要是 gift.json 裡的碼）。兩個版本的手機瀏覽器真的輸入、按按鈕；截圖 /tmp/gi_*.png
import os,sys,json,threading,http.server,functools
from playwright.sync_api import sync_playwright
R='/home/claude/mm';CODE=sys.argv[1]
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
U=f'http://127.0.0.1:{srv.server_port}/';J=json.load(open(R+'/gift.json',encoding='utf8'))
src=open(R+'/index.html',encoding='utf8').read();i=src.rindex('})();\n</script>');T=src[:i]+'window.__T=c=>eval(c);'+src[i:]
body='<!DOCTYPE html><html><head><meta name=viewport content="width=device-width,initial-scale=1"></head><body>'+T[T.index('<title>'):T.rindex('</body>')]+'</body></html>'
def mock(deny):return '''{const M={"meta/gift":'''+json.dumps(J)+'''};const doc=p=>({get:async()=>({exists:!!M[p],data:()=>M[p]}),set:async o=>{M[p]=o},update:async o=>{},delete:async()=>{delete M[p]},onSnapshot:()=>()=>{},
 acquire:async o=>{if('''+('true' if deny else 'false')+''')throw {code:"invalid_argument"};return{acquired:true,version:1,holder:o.holder,expiresAt:new Date(Date.now()+o.ttlMs).toISOString()}}});
 const q=()=>({where:q,orderBy:q,limit:q,get:async()=>({docs:[],size:0,empty:true,docChanges:()=>[]}),onSnapshot:()=>()=>{},doc,add:async()=>{}});
 window.claude={use:async n=>n==="db"?{doc,collection:q}:n==="user"?{id:async()=>"u1",can:async()=>true,isOwner:async()=>true,canEdit:async()=>true}:null}}'''
ST="JSON.stringify([...J0.map(k=>(ROOT.stor||{})[k]||0),Object.keys(ROOT.gift||{}).length])".replace('J0',json.dumps([k for k,_ in J['gifts'][-1]['r']]))
def run(b,nm,init,url):
  c=b.new_context(service_workers='block',viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
  if init:g.add_init_script(init)
  g.route('**/art.html',lambda r:r.fulfill(body=body,content_type='text/html; charset=utf-8'));g.route('**/index.html',lambda r:r.fulfill(body=T,content_type='text/html; charset=utf-8'))
  def go():
    g.goto(U+url);g.wait_for_function('!!window.__T',timeout=90000);g.wait_for_timeout(1500);g.evaluate("window.__T(\"halt();const o=$('ovl');if(o)o.hidden=true;0\")");g.locator('#tabs [data-t=gift]').tap();g.wait_for_timeout(1200)
  def t(x,enter=False):
    g.locator('#giCode').fill(x)
    if enter:g.keyboard.press('Enter')
    else:g.locator('[data-a=giuse]').tap()
    g.wait_for_timeout(1200);return g.locator('[aria-live=polite]').first.inner_text(),g.evaluate('c=>window.__T(c)',ST)
  go();print('==',nm);print('空白',t(''));print('打錯',t('ABC123'))
  if url=='index.html':
    def old(**k):
      X=json.loads(json.dumps(J));X['gifts'][-1].update(k);g.route('**/gift.json*',lambda r:r.fulfill(body=json.dumps(X),content_type='application/json'))
    old(end=J['gifts'][-1]['st']+1);print('過期',t(CODE));g.unroute('**/gift.json*');old(st=4e12,end=5e12);print('還沒開始',t(CODE));g.unroute('**/gift.json*')
    old(r=[['i9999999999',1]]);print('舊版遊戲',t(CODE));g.unroute('**/gift.json*')
    c.set_offline(True);print('斷網',t(CODE));c.set_offline(False)
  g.screenshot(path=f'/tmp/gi_{url[:3]}1.png')
  print('小寫加空白＋Enter',t(' '+'-'.join(CODE.lower())+' ',True));g.wait_for_timeout(300);g.screenshot(path=f'/tmp/gi_{url[:3]}2.png');print('第二次',t(CODE))
  g.evaluate("window.__T('save()')");g.wait_for_timeout(500);go();print('重新整理後再領',t(CODE))
  print('連點兩下不會多給',g.evaluate("async c=>{window.__T('ROOT.gift={}');await Promise.all([window.__T('giUse')(c),window.__T('giUse')(c)]);return window.__T("+json.dumps(ST)+")}",CODE))
  print('存檔搬家帶著紀錄',g.evaluate("async()=>Object.keys((await window.__T('unpackSave')(await window.__T('(async()=>{const t=await (typeof packSave===\"function\"?packSave():\"\");return t})()'))).gift||{}).length"))
  print('溢出',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'ERR',er[:4]);c.close()
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');run(b,'GitHub 版',None,'index.html');run(b,'Claude 版',mock(False),'art.html');run(b,'Claude 版（只能看）',mock(True),'art.html');b.close()
