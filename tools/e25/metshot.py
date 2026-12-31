# v636 畫面測試：副本分頁跳到隕石兌換、換 N 個、全換兩次確認、倉庫開發光隕石碎片、真的打星座之塔和挑戰古城；截圖 /tmp/mt_*.png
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
  T("(()=>{halt();S.lv=250;S.job='knight';ROOT.stor={i1000372:730,i1000373:1000,i1000398:260,i106202:7,i25866:120};S.inv={};EBV++;tab='inst';ui.dvx=0;renderTab();return 0})()");W(300)
  bt=pg.locator('[data-a=metjump]');print('入口按鈕',bt.count());bt.first.scroll_into_view_if_needed();W(200);pg.screenshot(path='/tmp/mt_dun.png');bt.first.tap();W(1200)
  print('跳到兌換（畫面上緣）',round(T("panel.querySelector('#metTop').getBoundingClientRect().top")));pg.screenshot(path='/tmp/mt_box.png')
  q=lambda k:T(f"qHave('{k}')")
  i=T("QREC.findIndex(r=>r.k==='i1000372')");c=pg.locator(f'[data-a=qmake][data-g=met][data-k="{i}"]');pg.fill(f'#xq_qmakemet_{i}','300');c.nth(1).tap();W(300);print('分解 300：碎片 1000→',q('i1000373'),'浮塵 730→',q('i1000372'))
  c=pg.locator(f'[data-a=qmake][data-g=met][data-k="{i}"]');c.nth(2).tap();W(300);print('全換第一次按不會換',q('i1000373'));pg.locator(f'[data-a=qmake][data-g=met][data-k="{i}"]').nth(2).tap();W(300);print('第二次按',q('i1000373'),q('i1000372'))
  T("(()=>{ui.qG=METG;tab='craft';renderTab();return 0})()");W(300);print('工匠分類有隕石兌換',pg.locator('[data-a=qg][data-k="隕石兌換"]').count());pg.locator('[data-a=qg][data-k="隕石兌換"]').scroll_into_view_if_needed();W(200);pg.screenshot(path='/tmp/mt_craft.png')
  T("(()=>{tab='stor';renderTab();return 0})()");W(300);o=pg.locator('[data-a=sopen][data-k=i106202][data-all]');o.scroll_into_view_if_needed();o.tap();W(300)
  if q('i106202'):pg.locator('[data-a=sopen][data-k=i106202][data-all]').tap();W(300)
  print('開 7 個發光碎片',q('i106202'),[q(f'i{x}') for x in range(1000442,1000448)])
  T("(()=>{tab='gacha';renderTab();return 0})()");W(300);print('轉蛋畫面','發光隕石碎片 5%' in pg.locator('#panel, body').first.inner_text())
  # 真的打：把角色調到打得贏，按副本的進入
  for d,want in(('stw','i1000372'),('ogch',None)):
    T("""(()=>{halt();document.querySelectorAll('#dunPop').forEach(x=>x.remove());ROOT.inst=null;S.dunDay={};S.job='knight';S.trans=0;S.lv=250;S.jlv=50;for(const k in S.st)S.st[k]=120;S.inv={};ROOT.stor={};S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].t==='eq'&&ITEMS[k].slot==='weapon'&&ITEMS[k].wc==='sword'&&(ITEMS[k].atk||0)>60&&canWield(ITEMS[k]));C().loot.on=true;const o=instMon;if(!window.__im){window.__im=1;instMon=(m,dv)=>{const x=o(m,dv);x.hp=1;x.flee=0;x.atk=x.batk=x.matk=0;x.sk=[];return x}}EBV++;S.hp=D().maxHp;ui.dvx=0;tab='inst';renderTab();return 0})()""");W(300)
    b2=pg.locator(f'[data-a=dungo][data-k={d}]');b2.scroll_into_view_if_needed();b2.tap();W(800);t=time.time();seen={}
    while time.time()-t<100 and T("!!ROOT.inst"):
      T("(()=>{S.hp=D().maxHp;if(ROOT.inst&&ROOT.inst.st!=='run'){}return 0})()")
      if pg.locator('#dunPop [data-dp=go]').count():
        try:pg.locator('#dunPop [data-dp=go]').first.tap(timeout=1500)
        except Exception:pass
      W(1200)
      if d=='ogch' and T("(S.stats.kills['變異白色騎士']||0)>0"):break
      if d=='stw' and T("ROOT.inst&&ROOT.inst.fl>=2"):break
    print(d,'段',T("ROOT.inst&&ROOT.inst.fl"),'浮塵',q('i1000372'),'白騎擊殺',T("S.stats.kills['變異白色騎士']||0"),'碎片',q('i25867'));pg.screenshot(path=f'/tmp/mt_{d}.png')
  print('橫向溢出',pg.evaluate("document.documentElement.scrollWidth-innerWidth"));print('ERR',er[:5]);b.close()
