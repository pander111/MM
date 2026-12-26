# 動畫測試：真的按按鈕，截圖存 /tmp/fx_*.png
exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
  cx=b.new_context(service_workers='block',viewport={'width':360,'height':740},has_touch=True,is_mobile=True);pg=cx.new_page()
  def h(r):
    s=open(ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
  pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=60000);pg.wait_for_timeout(1000)
  T=lambda c:pg.evaluate('c=>window.__T(c)',c)
  sh=lambda n:pg.screenshot(path=f'/tmp/fx_{n}.png');W=pg.wait_for_timeout
  txt=lambda:pg.evaluate("()=>{const e=document.getElementById('fxPop');return e?[...e.querySelectorAll('.ttl,.sub,.fxb button')].map(x=>x.textContent.trim()).join('|'):'(關閉)'}")
  T("S.auto=false;ROOT.stor.xmasbox=60;S.zeny=9e8;S.inv.i1010=500;S.inv.i984=500;S.inv.i985=500;ROOT.stor.rfp1=9;ROOT.coin=0;tab='main';0")
  pg.evaluate("""()=>{window.__o=()=>document.querySelector('[data-a="xmopen"][data-k="1"]')}""")
  T("xmOpen(1);0");W(350);sh('b1');W(420);sh('b2');W(500);sh('b3');W(1200);sh('b4');print(txt())
  pg.get_by_role('button',name='全開（59）').tap();W(300);print(txt());pg.get_by_role('button',name='跳過動畫').tap();W(100);sh('b5');print(txt(),T("JSON.stringify([ROOT.stor.xmasbox||0,ui.xmGot.q])"));pg.locator('#fxPop [data-f=skip]').tap();print(txt())
  # 精煉：固定結果
  T("var __R=Math.random;window.__force=v=>{Math.random=()=>v};0")
  def rf(n,setup,shots=(500,1150,1700)):
    T(setup);t=0
    for i,x in enumerate(shots):W(x-t);t=x;sh(f'{n}{i}')
    print(n,txt());W(1500);print('  auto',txt());pg.evaluate("()=>document.querySelector('#fxPop [data-f=skip]')?.click()")
  print(T("JSON.stringify([Object.keys(ITEMS).filter(k=>/^i1101$|^i2301$/.test(k)&&refRow(k)),refRow('i1101')[8]])"))
  seq="(()=>{const R0=Math.random;const F=%s;for(let i=0;i<400;i++){S.eq.%s=mkKey('%s',[],8,[],0);ui.rfSP=%s;doRefine('eq:%s');const t=document.querySelector('#fxPop')&&(S.eq.%s?refineOf(S.eq.%s):-1);if(t===F)return t;fxClose()}return 'x'})()"
  print(T(seq%('9','weapon','i1101','false','weapon','weapon','weapon')));rf('ok',"0")
  print(T(seq%('-1','weapon','i1101','false','weapon','weapon','weapon')));rf('bk',"0")
  print(T(seq%('-1','armor','i2301','false','armor','armor','armor')));rf('ba',"0")
  T("ROOT.stor.rfp1=400;0");print(T(seq%('8','weapon','i1101','true','weapon','weapon','weapon')));rf('sv',"0")
  T("fxRef({r:'dn',k:'i1101',nm:'測試',ttl:'精煉失敗，降為 +5'});0");rf('dn',"0")
  T("ui.rfSP=false;S.inv.i1101=5;batchRefine('inv:i1101',5,7);0");rf('ba5',"0")
  T("ROOT.ui.noFx={rf:1};S.inv.i1101=5;batchRefine('inv:i1101',5,7);0");print('關掉動畫:',txt(),pg.locator('#toast').inner_text()[:40])
  T("ROOT.ui.noFx={};xmOpen(1);ROOT.stor.xmasbox=3;xmOpen(1);0");W(300);pg.get_by_role('button',name='以後不播動畫').tap();print(txt(),T("JSON.stringify(ROOT.ui.noFx)"))
  print('ERR',er);b.close()
