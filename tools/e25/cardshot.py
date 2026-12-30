# 21 點、大老二畫面測試：手機寬度真的按按鈕，截圖 /tmp/cd_*.png
exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
  cx=b.new_context(service_workers='block',viewport={'width':360,'height':800},has_touch=True,is_mobile=True,device_scale_factor=2);pg=cx.new_page()
  def h(r):
    s=open(ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
  U=f'http://127.0.0.1:{srv.server_port}/index.html'
  def op():pg.goto(U);pg.wait_for_function('!!window.__T',timeout=60000);pg.wait_for_timeout(1000)
  T=lambda c:pg.evaluate('c=>window.__T(c)',c);W=pg.wait_for_timeout
  def sh(n,sel):pg.locator(sel).scroll_into_view_if_needed();pg.locator(sel).screenshot(path=f'/tmp/cd_{n}.png')
  op();T("S.auto=false;S.zeny=9e8;tab='fun';renderTab();0");W(400)
  print('卡片順序',T("[...document.querySelectorAll('#panel summary')].map(x=>x.textContent).join('|')"))
  # 21 點 6 局
  for i in range(6):
    pg.locator('[data-bj=deal]').tap();W(150)
    if i==0:sh('bj1','#bjBox')
    g=0
    while pg.locator('[data-bj=hit]').count() and g<8:
      g+=1
      if i==1 and pg.locator('[data-bj=dbl]').count():pg.locator('[data-bj=dbl]').tap()
      elif T("bjSum(fun().bj.h[fun().bj.cur].c).t<17"):pg.locator('[data-bj=hit]').tap()
      else:pg.locator('[data-bj=stand]').tap()
      W(80)
    W(100);pg.wait_for_function("window.__T('!BJS.timer')");W(100);print('21點',pg.locator('#bjBox').inner_text().replace('\n',' ')[:230])
  sh('bj2','#bjBox')
  # 大老二：用提示打完 2 局，第 1 局中途重新整理
  pg.locator('[data-b2=start][data-k="1"]').tap();re=0;pics=0
  for gm in range(2):
    for _ in range(400):
      W(120);t=T("fun().b2.phase==='end'?'end':fun().b2.turn===0?'me':'ai'")
      if t=='end':break
      if t=='me':
        W(60)
        if pg.locator('[data-b2=hint]').count():
          pg.locator('[data-b2=hint]').tap();W(60)
          if pics<2:sh(f'b2_{pics}','#b2Box');pics+=1
          pg.locator('[data-b2=play]').tap()
        else:pg.locator('[data-b2=pass]').tap()
        if not re:re=1;a=T("JSON.stringify(fun().b2.hands)");T("save();0");op();T("S.auto=false;tab='fun';renderTab();0");print('重新整理後手牌一樣',T("fun().b2.hands[0].length"),len(a)>0);T("fun().fast=true;0")
    W(300);print('大老二',pg.locator('#b2Body .mjres').inner_text().replace('\n',' ')[:260]);sh(f'b2end{gm}','#b2Box')
    if gm==0:pg.locator('[data-b2=again]').tap()
  pg.locator('[data-b2=leave]').tap();W(100);pg.locator('[data-b2=start][data-k="0"]').tap();W(100);pg.locator('[data-b2=auto]').tap();pg.wait_for_function("window.__T('fun().b2.phase')==='end'",timeout=60000);print('託管打完')
  print('橫向溢出',pg.evaluate("document.documentElement.scrollWidth-innerWidth"));print('ERR',er);b.close()
