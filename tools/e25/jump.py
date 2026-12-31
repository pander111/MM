# 捲動測試：jump.py [none] → 每個分頁：捲到各位置、跳轉按鈕、自動重畫、上方內容變高，看畫面上的東西有沒有移動。none＝關掉瀏覽器內建的捲動錨定（模擬 iPhone）
import sys;exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
NONE='none' in sys.argv
with sync_playwright() as p:
  WK='webkit' in sys.argv;b=p.webkit.launch() if WK else p.chromium.launch(executable_path='/usr/bin/google-chrome');cx=b.new_context(service_workers='block',viewport={'width':390,'height':700},has_touch=True,is_mobile=True);pg=cx.new_page();er=[]
  if NONE:pg.add_init_script("const _s=CSS.supports.bind(CSS);CSS.supports=(...a)=>/overflow-anchor/.test(a.join())?false:_s(...a);addEventListener('DOMContentLoaded',()=>document.head.insertAdjacentHTML('beforeend','<style>*{overflow-anchor:none!important}</style>'))")
  def h(r):
    s=open(ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append(str(e)))
  pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=60000);pg.wait_for_timeout(1000)
  T=lambda c:pg.evaluate('c=>window.__T(c)',c)
  T("""(()=>{S.job='mechanic';S.lv=180;S.zeny=1e9;S.pts=50;const E=Object.keys(ITEMS).filter(k=>!k.includes('|')&&ITEMS[k].t==='eq').slice(0,150);ROOT.stor=ROOT.stor||{};for(const k of E){S.inv[k]=2;ROOT.stor[k]=3}ROOT.coin=1e5;S.auto=false;dirty=true;EBV++;return 1})()""")
  MK="""(()=>{const n=panel.querySelector('.cfgNav'),y=window.__y&&YY?window.__y:Math.max(0,n?n.getBoundingClientRect().bottom:0)+60;window.__y=y;let e=document.elementFromPoint(120,y);if(!e||!panel.contains(e))return null;window.__e=[(e.closest('li,tr,h3,.row,p,button,summary,div')||e).textContent.replace(/[\\d,.%]+/g,'#').trim().slice(0,40),e.getBoundingClientRect().top,scrollY];return window.__e})()"""
  M1=MK.replace("YY","0");M2=MK.replace("YY","1")
  bad=0;n=0
  def cmp(name,a,c):
    global bad,n
    if not a or not c:return
    n+=1
    if a[0]!=c[0] and a[0]!='x':bad+=1;print('✗',name,'捲動',a[2],'→',c[2],'|',a[0][:16],'→',c[0][:16])
  for t in 'char pet job bag shop craft ench rune gacha stor query auto stats rank party guild trade cart fun inst help'.split():
    pg.evaluate("t=>document.querySelector(`[data-t=\"${t}\"]`).click()",t);pg.wait_for_timeout(500)
    mx=pg.evaluate("document.scrollingElement.scrollHeight-innerHeight")
    for f in (.25,.6,.9):
      y=int(mx*f)
      if y<150:continue
      pg.evaluate("y=>scrollTo(0,y)",y);pg.wait_for_timeout(350);a=T(M1);T('dirty=true;renderTab();0');pg.wait_for_timeout(260);cmp(f'{t} 重畫 {f}',a,T(M2))
      # 上面多出一段（重畫時內容變長）
      a=T(M1);T("(()=>{const v=VIEWS[tab];VIEWS[tab]=function(){return '<div class=\"note\" style=\"height:210px\">x</div>'+v.apply(this,arguments)};renderTab();VIEWS[tab]=v;return 1})()");pg.wait_for_timeout(260);cmp(f'{t} 上面變高 {f}',a,T(M2))
      a=T(M1);T('renderTab();0');pg.wait_for_timeout(260);cmp(f'{t} 上面變矮 {f}',a,T(M2))
    # 點跳轉按鈕，再等自動重畫
    k=pg.evaluate("(()=>{const b=[...document.querySelectorAll('.cfgNav [data-a=secjump]')].filter(x=>x.dataset.k!=='top');return b.length?b[Math.min(1,b.length-1)].dataset.k:null})()")
    if k is not None:
      pg.evaluate("document.querySelector('#tabs [data-t].on').click()");pg.wait_for_timeout(500);pg.tap(f'.cfgNav [data-a=secjump][data-k="{k}"]');pg.wait_for_timeout(1300);[pg.wait_for_timeout(300) for _ in range(20) if T('Date.now()-lastScroll')<700];a=T(M1);T('dirty=true;renderTab();0');pg.wait_for_timeout(100);cmp(f'{t} 跳轉後重畫',a,T(M2))
    # 上方卡片不重畫、直接變高（圖片載入、試打進度）
    pg.evaluate("scrollTo(0,document.scrollingElement.scrollHeight*.6)");pg.wait_for_timeout(300);a=T(M1)
    if a and a[2]>300:
      ok=T("(()=>{const c=[...panel.querySelectorAll('section.card,details.card')].find(c=>c.getBoundingClientRect().bottom<0);if(!c)return 0;c.insertAdjacentHTML('beforeend','<div id=zz style=\"height:180px\"></div>');return 1})()")
      if ok:pg.wait_for_timeout(200);cmp(f'{t} 卡片自己變高',a,T(M2));
  # 按會重畫的按鈕：按鈕留在原位；跳轉後放著讓它自動重畫；回到最上面
  go=lambda t:(pg.evaluate("t=>document.querySelector(`[data-t=\"${t}\"]`).click()",t),pg.wait_for_timeout(600))
  for t,sel in (('gacha','[data-a=gaf][data-k=all]'),('char','[data-a=advmode][data-k=drop]'),('craft','[data-a=rfall][data-k="1"]')):
    go(t);pg.evaluate("s=>{const e=document.querySelector(s);if(e)scrollTo(0,scrollY+e.getBoundingClientRect().top-350)}",sel);pg.wait_for_timeout(400)
    if not pg.query_selector(sel):print('沒有按鈕',sel);continue
    f="s=>document.querySelector(s).getBoundingClientRect().top";a=pg.evaluate(f,sel);pg.tap(sel);pg.wait_for_timeout(400);c=pg.evaluate(f,sel);n+=1
    if abs(a-c)>2:bad+=1;print('✗ 按鈕移動',t,a,c)
  for t in ('char','stor','bag'):
    go(t);bt=pg.query_selector_all('.cfgNav [data-a=secjump]');bt[min(2,len(bt)-1)].tap();pg.wait_for_timeout(1500);y=pg.evaluate('scrollY');T('S.auto=true;0');w=[]
    for _ in range(12):
      T('dirty=true;ui.rAt=0;0');pg.wait_for_timeout(500);w.append(round(pg.evaluate('scrollY')))
    n+=1;print(t,'自動重畫 6 秒的捲動位置',y,sorted(set(w)))
    if max(abs(x-y) for x in w)>2:bad+=1
  pg.tap('.cfgNav [data-k=top]');pg.wait_for_timeout(900);n+=1;y=pg.evaluate('scrollY')
  if y>5:bad+=1;print('✗ 回到最上面',y)
  print(f'檢查 {n} 次，跳動 {bad} 次',er[:3]);b.close()
