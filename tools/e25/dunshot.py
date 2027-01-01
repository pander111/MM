# v642 副本測試：手機畫面真的按「進入 → 下一段」，用不同的掛機設定看副本裡打不打得到怪；用法 dunshot.py [index.html 路徑]；截圖 /tmp/dn_*.png
import sys;IDX=sys.argv[1] if len(sys.argv)>1 else None
exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
import time
CASES=[('預設','orcm',250,''),('一般打 T 級距高','flake',250,''),('神殿 Lv75','*seal',75,''),('只打清單','orcm',250,"c.white=['波利']"),('怪物等級上限','orcm',250,'c.lvMax=10'),('略過主動怪','flake',250,'c.skipAggro=true;c.esc.dangerLv=0'),('怪物控制全略過','orcm',250,"for(const m of Object.values(MON))c.mc[m.n]='skip'"),('怪物控制全逃走','orcm',250,"for(const m of Object.values(MON))c.mc[m.n]='flee'"),('見 MVP 就逃','tower',250,'c.esc.mvpDanger=true'),('單人純輔助','flake',250,'c.supOnly=true;c.assistOnly=true')]
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[];bad=0
  for nm,d,lv,cfg in CASES:
    cx=b.new_context(service_workers='block',viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2);pg=cx.new_page()
    def h(r):
      s=open(IDX or ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
    pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
    pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=90000);pg.wait_for_timeout(800)
    T=lambda c:pg.evaluate('c=>window.__T(c)',c);W=pg.wait_for_timeout
    if d=='*seal':d=T("Object.keys(DUN).find(k=>DUN[k].n==='被封印的神殿')")
    if d=='orcm':d=T("Object.keys(DUN).find(k=>DUN[k].n==='獸人的記憶')")
    T("""(()=>{halt();ROOT.inst=null;S.dunDay={};S.job='knight';S.trans=0;S.lv=%d;S.jlv=50;for(const k in S.st)S.st[k]=120;S.inv={};ROOT.stor={};S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].t==='eq'&&ITEMS[k].slot==='weapon'&&ITEMS[k].wc==='sword'&&(ITEMS[k].atk||0)>60&&canWield(ITEMS[k]));const o=instMon;instMon=(m,dv)=>{const x=o(m,dv);x.hp=1;x.flee=0;x.atk=x.batk=x.matk=0;x.sk=[];return x};const c=C();%s;EBV++;S.hp=D().maxHp;ui.dvx=0;tab='inst';renderTab();return 0})()"""%(lv,cfg));W(300)
    if d=='tower':T("(()=>{instStart('tower',0);ROOT.inst.fl=5;instSetFloor();return 0})()")
    else:
      x=pg.locator(f'[data-a=dungo][data-k={d}]');x.scroll_into_view_if_needed();x.tap();W(700)
      pop=pg.locator('#dunPop [data-dp=go]').count();pg.locator('#dunPop [data-dp=go]').tap() if pop else print('  沒跳視窗')
    t=time.time();k=0;L=''
    while time.time()-t<18:
      T("(()=>{S.hp=D().maxHp;return 0})()");W(1000)
      k=T("ROOT.inst?(ROOT.inst.fl-1)*1000+ROOT.inst.kill:-1")
      if d=='tower':k-=4000
      if k>=2:break
    L=T("(S.log||ROOT.log||[]).slice?JSON.stringify((S.log||ROOT.log||[]).slice(-3)):''") or ''
    ok=k>=1;bad+=not ok;print('✔' if ok else '✗',nm,T(f"(DUN['{d}']||{{n:'無限塔'}}).n"),'擊殺',k,'秒',round(time.time()-t),T('stateTxt'),L[:300]);pg.screenshot(path=f'/tmp/dn_{CASES.index((nm,d,lv,cfg)) if (nm,d,lv,cfg) in CASES else nm}.png');cx.close()
  print('失敗',bad,'ERR',er[:5]);b.close()
