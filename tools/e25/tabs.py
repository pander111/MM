# tabs.py setup.js -> click all tabs, screenshot craft/ench/inst
import sys;exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_context(service_workers='block',viewport={'width':420,'height':1000}).new_page();er=[]
  def h(r):
    s=open(ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
  pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=60000);pg.wait_for_timeout(1000)
  if len(sys.argv)>1:print(pg.evaluate('c=>window.__T(c)',open(sys.argv[1]).read()))
  for t in 'main char pet job bag shop craft ench rune gacha stor query auto stats rank party guild trade cart fun inst help'.split():
    pg.evaluate("t=>document.querySelector(`[data-t=\"${t}\"]`).click()",t);pg.wait_for_timeout(350)
    x=pg.evaluate("()=>document.body.innerText.match(/[^\\n]*(undefined|NaN|\\[object)[^\\n]*/g)")
    if x:print(t,x[:3])
    if t in sys.argv[2:]:pg.screenshot(path=f'/tmp/tab_{t}.png')
  print('ERR',er);b.close()
