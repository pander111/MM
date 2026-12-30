# 角色健檢試打的畫面測試：真的掛機中按「開始分析」，截圖 /tmp/ad_*.png
exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
import time
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
  cx=b.new_context(service_workers='block',viewport={'width':360,'height':800},has_touch=True,is_mobile=True,device_scale_factor=2);pg=cx.new_page();cx.new_cdp_session(pg).send('Emulation.setCPUThrottlingRate',{'rate':4})
  def h(r):
    s=open(ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
  pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=90000);pg.wait_for_timeout(1000)
  T=lambda c:pg.evaluate('c=>window.__T(c)',c);W=pg.wait_for_timeout
  def sh(sel,path):
    for _ in range(8):
      try:pg.locator(sel).screenshot(path=path,timeout=6000);return
      except Exception:W(300)
    print('截圖失敗',path)
  def mk(n):
    T("""(()=>{halt();const J=[['knight','sword'],['assassin','katar'],['hunter','bow'],['priest','mace']];ROOT.parties=[];ROOT.chars=Array.from({length:%d},(_,k)=>{const c=freshChar('測'+k);c.job=J[k%%4][0];c.lv=85+k%%4;c.jlv=50;Object.assign(c.st,{str:80,agi:60,vit:40,dex:60,int:30});return c});ROOT.cur=0;loadRT(0);for(const k in RT)delete RT[k];
     ROOT.chars.forEach((_,j)=>withChar(j,()=>{normalize(S);S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].t==='eq'&&ITEMS[k].slot==='weapon'&&ITEMS[k].wc===J[j%%4][1]&&(ITEMS[k].atk||0)>60&&canWield(ITEMS[k]))||null;S.ammo={id:'arrow',n:1e6};S.zeny=1e8;S.auto=true;S.inv.white=300;if(j%%4===3){S.sk.heal=10;C().partySupport=true;C().healSk.on=true}EBV++;S.hp=D().maxHp;S.sp=D().maxSp;target=null;mode='search';timer=null;schedule(step,300)}));
     if(ROOT.chars.length>1)ROOT.parties=[{name:'T',members:ROOT.chars.map((_,i)=>i),expMode:'even',lootMode:'even'}];ui.advParty=ROOT.chars.length>1?1:0;ui.adv=null;tab='char';renderTab();return 0})()"""%n)
  def go(n,name):
    mk(n);W(500);t=time.time();x0=T("S.clock");pg.locator('[data-a=advrun]').first.tap();W(1500);sh('#advRes',f'/tmp/ad_{name}0.png')
    pg.wait_for_function("window.__T('ui.adv&&ui.adv.simD')",timeout=240000);print(name,f'{time.time()-t:.1f} 秒（CPU 降速 4 倍）','試打',T("ui.adv.simI"),'真的掛機有繼續走',T("S.clock")>x0,'試打時間(分)',T("ui.adv.top.filter(m=>m.sim).map(m=>Math.round(m.sim.min)).join()"));W(400)
    sh('#advRes',f'/tmp/ad_{name}1.png');print(pg.locator('#advRes').inner_text()[:700].replace('\n',' '))
  go(1,'solo');T("ui.advRk=3;renderTab();0");W(200);sh('#advRes','/tmp/ad_solo2.png');T("ui.advRk=0;0")
  T("ui.advMode='drop';ui.advDQ='波利卡片';ui.advDList=advDropSearch('波利卡片');ui.advDrop=advSimGo(advDropCalc(ui.advDList[0]));renderTab();0");pg.wait_for_function("window.__T('ui.advDrop.simD')",timeout=240000);W(500);sh('#advDropRes','/tmp/ad_drop.png');print('打寶',pg.locator('#advDropRes').inner_text()[:260].replace('\n',' '));T("ui.advMode='lv';ui.advDrop=null;0")
  go(12,'party');mk(1);W(300);pg.locator('[data-a=advrun]').first.tap();W(1500);pg.locator('[data-a=advsimstop]').tap();W(800);print('停止',T("ui.adv.simD"),T("ui.adv.simI"))
  print('橫向溢出',pg.evaluate("document.documentElement.scrollWidth-innerWidth"));print('ERR',er[:5]);b.close()
