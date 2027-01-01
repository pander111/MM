# v641 手機畫面：真的抽轉蛋、插卡、穿上、套裝、存檔重新整理；截圖 /tmp/ey_*.png
exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
  cx=b.new_context(service_workers='block',viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2);pg=cx.new_page()
  def h(r):
    s=open(ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
  pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=90000);pg.wait_for_timeout(1000)
  T=lambda c:pg.evaluate('c=>window.__T(c)',c);W=pg.wait_for_timeout
  T("(()=>{halt();$('ovl').hidden=true;S.lv=275;ROOT.coin=1e6;ROOT.stor={};tab='gacha';renderTab();return 0})()");W(500)
  x=pg.locator('[data-a=gapull][data-k="1100"]');x.scroll_into_view_if_needed();x.tap();W(400);pg.locator('[data-a=gapull][data-k="1100"]').tap();W(800)
  print('抽到',T("JSON.stringify(['i2202','i2204'].map(k=>[ITEMS[k].n,ROOT.stor[k],ROOT.coll[k]]))"),'花',T('1e6-ROOT.coin'))
  d=pg.locator('summary:has-text("一般裝備")').first;d.scroll_into_view_if_needed();d.tap();W(400)
  c=pg.locator('details[open] .iname[data-ii=i2202]').first;c.scroll_into_view_if_needed();pg.screenshot(path='/tmp/ey_1.png');c.tap();W(400);pg.screenshot(path='/tmp/ey_2.png');print('道具視窗',pg.locator('[data-iiclose]').count());pg.keyboard.press('Escape');T("document.querySelector('[data-iiclose]')&&document.querySelector('[data-iiclose]').click()")
  T("(()=>{S.inv={i2202:1,card_4127:1};const c=Object.keys(BASE).find(k=>!k.includes('|')&&BASE[k].t==='card'&&BASE[k].ctype==='head');S.inv[mkKey('i2204',[c],0)]=1;S.eq.headl='i420425';EBV++;tab='bag';renderTab();return 0})()");W(500);pg.screenshot(path='/tmp/ey_3.png')
  q=pg.locator('[data-k^="i2202"]');print('背包按鈕',[(e.get_attribute('data-a'),e.inner_text()) for e in q.all()][:8])
  e=pg.locator('[data-a=equip][data-k="i2202"]')
  if e.count():e.first.scroll_into_view_if_needed();e.first.tap();W(500)
  print('穿上',T("JSON.stringify([S.eq.headm,S.eq.headl,EB().combos.length])"))
  T("(()=>{tab='char';renderTab();return 0})()");W(900);pg.screenshot(path='/tmp/ey_4.png')
  T('save()');W(800);pg.reload();pg.wait_for_function('!!window.__T',timeout=90000);W(1000);print('重新整理後',T("JSON.stringify([S.eq.headm,Object.keys(S.inv).filter(k=>/^i220/.test(k)).map(k=>ITEMS[k].n),ROOT.stor.i2202])"))
  print('溢出',pg.evaluate("document.documentElement.scrollWidth-innerWidth"),'ERR',er[:5]);b.close()
