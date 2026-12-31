# v637 手機畫面：附魔分頁真的按隨機、指定、升階、清除；副本分頁做萃取液；真的打古城的變異卡利斯格。截圖 /tmp/st_*.png
exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
import time
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
  cx=b.new_context(service_workers='block',viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2);pg=cx.new_page()
  def h(r):
    s=open(ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
  pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=90000);pg.wait_for_timeout(1000)
  T=lambda c:pg.evaluate('c=>window.__T(c)',c);W=pg.wait_for_timeout
  TAB='ench'
  T("(()=>{halt();S.lv=275;S.job='knight';S.zeny=1e9;ROOT.stor={i1000373:500,i1000372:500,i1001599:500};for(let i=1000398;i<=1000403;i++)ROOT.stor['i'+i]=500;for(let i=1000442;i<=1000447;i++)ROOT.stor['i'+i]=500;for(let i=1002143;i<=1002146;i++)ROOT.stor['i'+i]=50;S.inv={i490132:1};EBV++;tab='inst';ui.dvx=0;renderTab();return 0})()");W(300)
  cur=lambda:T("(()=>{const k=Object.keys(S.inv).find(k=>XE.star.it.includes(baseOf(k)));return k?enchOf(k).map(enName).join('、')||'(空)':'不見了'})()");q=lambda k:T(f"qHave('{k}')")
  # 兌換萃取液
  for k in('i1002137','i1002140'):
    i=T(f"QREC.findIndex(r=>r.k==='{k}')");c=pg.locator(f'[data-a=qmake][data-g=met][data-k="{i}"]');c.first.scroll_into_view_if_needed();pg.fill(f'#xq_qmakemet_{i}','5');c.nth(1).tap();W(300);print('做 5 瓶',k,q(k),'未知碎片剩',q('i1001599'))
  pg.screenshot(path='/tmp/st_met.png')
  T(f"(()=>{{EN_UI.item='i490132';tab='{TAB}';renderTab();return 0}})()");W(400);bt=lambda a,st='':pg.locator(f'[data-a={a}]'+(f'[data-st="{st}"]' if st!='' else ''))
  print('隨機按鈕',bt('xeroll').count());bt('xeroll').first.scroll_into_view_if_needed();pg.screenshot(path='/tmp/st_e1.png')
  pg.locator('summary:has-text("指定附魔")').first.tap();W(200);pg.screenshot(path='/tmp/st_e2.png');bt('xeroll','i310692').tap();W(400);print('第 4 洞指定',cur(),'威力瓶',q('i1002137'),'耐力瓶',q('i1002140'))
  bt('xeroll').first.tap();W(400);print('第 3 洞隨機',cur())
  T("(()=>{ROOT.stor.i1002137=99;ROOT.stor.i1002140=99;renderTab();return 0})()");W(300);bt('xeup','0').scroll_into_view_if_needed();pg.screenshot(path='/tmp/st_e3.png');bt('xeup','0').tap();W(400);print('升階',cur())
  bt('xeroll','i313024').scroll_into_view_if_needed();pg.screenshot(path='/tmp/st_e4.png');bt('xeroll','i313024').tap();W(400);print('第 2 洞',cur());bt('xeup','2').scroll_into_view_if_needed();bt('xeup','2').tap();W(400);print('第 2 洞升階一次',cur());pg.screenshot(path='/tmp/st_e5.png')
  bt('xers').scroll_into_view_if_needed();bt('xers').tap();W(300);print('清除第一次按',cur());bt('xers').tap();W(300);print('清除第二次按',cur());print('溢出',pg.evaluate("document.documentElement.scrollWidth-innerWidth"))
  # 存檔重讀
  T("(()=>{S.inv={};S.inv[mkKey('i490135',[],0,['i310704','i310714','i313033'])]=1;save();return 0})()");W(1500);pg.reload();pg.wait_for_function('!!window.__T',timeout=90000);W(1500);print('重新整理後',cur())
  # 真的打
  T("""(()=>{halt();ROOT.inst=null;S.dunDay={};S.job='knight';S.lv=250;S.jlv=50;for(const k in S.st)S.st[k]=120;S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].t==='eq'&&ITEMS[k].slot==='weapon'&&ITEMS[k].wc==='sword'&&(ITEMS[k].atk||0)>60&&canWield(ITEMS[k]));EBV++;ROOT.inst={k:'dun',id:'ogch',dv:0,mem:[0],lv0:250,fl:5,sg:0,st:'run',t0:Date.now(),back:{}};dunFloor(ROOT.inst);return 0})()""")
  print('最後一段',T("JSON.stringify(MAPS[INSTMAP].mons.map(m=>[m.n,m.atk,m.flee,m.hit]))"))
  print('ERR',er[:5]);b.close()
