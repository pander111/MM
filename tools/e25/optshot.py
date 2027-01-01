# v640 手機畫面：附加能力真的按、重抽、重新整理；副本分頁說明。截圖 /tmp/op_*.png
exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
  cx=b.new_context(service_workers='block',viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2);pg=cx.new_page()
  def h(r):
    s=open(ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
  pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=90000);pg.wait_for_timeout(1000)
  T=lambda c:pg.evaluate('c=>window.__T(c)',c);W=pg.wait_for_timeout
  T("(()=>{halt();$('ovl').hidden=true;S.lv=275;ROOT.stor={i107396:30,i107397:5,i107398:5};S.inv={};S.inv[mkKey('i480349',['card_27384'],9,['i312513','i312538','i312578'],2)]=1;S.eq.shoes=mkKey('i470364',[],11,[],1);S.eq.acc1=mkKey('i490483',[],0,['i312981'],0);EBV++;tab='ench';renderTab();return 0})()");W(500)
  B=pg.locator('[data-a=gtox]');print('按鈕',[x.replace('\n',' ') for x in B.all_inner_texts()])
  for r in('i107396','i107397','i107398'):
    x=pg.locator(f'[data-a=gtox][data-r={r}]').first;x.scroll_into_view_if_needed();x.tap();W(300)
    for _ in range(2 if r=='i107396' else 0):pg.locator(f'[data-a=gtox][data-r={r}]').first.tap();W(300)
  B.first.scroll_into_view_if_needed();pg.screenshot(path='/tmp/op_1.png')
  show="[...Object.keys(S.inv),S.eq.shoes,S.eq.acc1].filter(k=>k&&roOf(k).length).map(k=>ITEMS[k].n+' +'+refineOf(k)+' 附魔'+enchOf(k).length+'：'+roOf(k).map(roTxt).join('；')).join('\\n')"
  a=T(show);print(a);print('剩',T("JSON.stringify(ROOT.stor)"));T('save()');W(800);pg.reload();pg.wait_for_function('!!window.__T',timeout=90000);W(1000);print('重新整理後一樣',T(show)==a)
  T("(()=>{halt();$('ovl').hidden=true;tab='inst';ui.dvx=2;renderTab();return 0})()");W(400);r=pg.locator('td:has-text("烈焰湖")').first;r.scroll_into_view_if_needed();print(r.inner_text().replace('\n',' ')[:300]);pg.screenshot(path='/tmp/op_2.png')
  # 真的打完烈焰湖：每場神獸死掉會走到掉落
  print(T("""(()=>{const c={};let n=0;for(let i=0;i<400;i++){ROOT.stor={};ROOT.inst={k:'dun',id:'flake',dv:2,mem:[CUR],lead:CUR,lv0:275,fl:2,sg:0,st:'run',t0:Date.now(),back:{[CUR]:0},wb:[22179],kill:0,need:1};dunFloor(ROOT.inst);ROOT.inst.need=9;const t=mkMob({...MAPS[INSTMAP].mons[0]},true,null);instKill(t);n++;for(const k of ['i107396','i107397','i107398'])c[k]=(c[k]||0)+(ROOT.stor[k]||0)}ROOT.inst=null;return '實際擊殺 '+n+' 隻：'+JSON.stringify(c)})()"""))
  print('溢出',pg.evaluate("document.documentElement.scrollWidth-innerWidth"),'ERR',er[:5]);b.close()
