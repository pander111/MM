# v642：組隊進副本（全隊輔助／只協助）、暫停後續打、批量攻略＋離線快轉把全部副本打到通關；用法 dunall.py [index.html 路徑]
import sys;IDX=sys.argv[1] if len(sys.argv)>1 else None
exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
import time
PATCH="const o=instMon;instMon=(m,dv)=>{const x=o(m,dv);x.hp=1;x.flee=0;x.atk=x.batk=x.matk=0;x.sk=[];return x};"
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
  cx=b.new_context(service_workers='block',viewport={'width':390,'height':844});pg=cx.new_page()
  def h(r):
    s=open(IDX or ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
  def op():pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=90000);pg.wait_for_timeout(1000)
  T=lambda c:pg.evaluate('c=>window.__T(c)',c);W=pg.wait_for_timeout
  op()
  T("""(()=>{halt();S.job='knight';S.lv=275;S.jlv=50;for(const k in S.st)S.st[k]=120;S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].t==='eq'&&ITEMS[k].slot==='weapon'&&ITEMS[k].wc==='sword'&&(ITEMS[k].atk||0)>60&&canWield(ITEMS[k]));S.hp=9999;save(1);
   const a=ROOT.chars[0];for(let i=1;i<4;i++){const c=JSON.parse(JSON.stringify(a));c.name='隊員'+i;ROOT.chars.push(c)}return 0})()""")
  T("(()=>{ROOT.parties=[{name:'測試隊',members:[0,1,2,3],expMode:'even'}];save(1);return 0})()");W(500);op();print('隊伍',T("JSON.stringify([partyOn(),P().members,ROOT.chars.length])"));T("(()=>{"+PATCH+"return 0})()")
  def run(nm,cfg,pause=False):
    T("""(()=>{document.getElementById('dunPop')?.remove();if(ROOT.inst)instEnd(false,0,'測試');for(const c of ROOT.chars){c.dunDay={};c.lv=250;c.cfg.supOnly=c.cfg.assistOnly=false}%s;EBV++;dunStart('flake',0);return 0})()"""%cfg);W(400);pg.locator('#dunPop [data-dp=go]').click();
    if pause:W(1500);T("(()=>{pauseAll();return 0})()");W(300);T("(()=>{hiddenAt-=61000;resumeAll();return 0})()");W(2500);n=pg.locator('#dunPop [data-dp=go]').count();print('  離開後狀態',T("ROOT.inst&&ROOT.inst.st"),'有續打視窗',n);(pg.locator('#dunPop [data-dp=go]').click() if n else None)
    t=time.time();k=0
    while time.time()-t<20 and k<4:W(700);T("(()=>{for(const c of ROOT.chars)c.hp=Math.max(c.hp,9999);return 0})()");k=T("ROOT.inst?(ROOT.inst.fl-1)*1000+ROOT.inst.kill:9999")
    print('✔' if k>=4 else '✗',nm,'擊殺',k,round(time.time()-t),'秒')
  run('四人隊預設','');run('全隊純輔助','for(const c of ROOT.chars)c.cfg.supOnly=true');run('全隊只協助','for(const c of ROOT.chars)c.cfg.assistOnly=true');run('一半輔助一半協助','ROOT.chars.forEach((c,i)=>c.cfg[i%2?"supOnly":"assistOnly"]=true)');run('離開一分鐘再回來','',True)
  # 批量＋離線：全部副本
  n=T("""(()=>{if(ROOT.inst)instEnd(false,0,'測試');document.getElementById('dunPop')?.remove();ROOT.stor=ROOT.stor||{};for(const c of ROOT.chars){c.dunDay={};c.lv=275;c.etDay='';c.cfg.supOnly=c.cfg.assistOnly=false;c.auto=true}delete DUN.wkd.days;for(const id in DUN){delete DUN[id].max;if(DUN[id].key)ROOT.stor[DUN[id].key]=999}window.__why=ibKeys().map(k=>[ibName(k),ibWhy(k,instMembers(),todayTW()).join()]).filter(x=>x[1]);ui.ibSel={};for(const k of ibKeys())ui.ibSel[k]=1;ui.ibdv=0;batchStart();const n=ROOT.ibatch?ROOT.ibatch.n:0;
   hiddenAt=0;pauseAll();hiddenAt-=5.9*3600e3;resumeAll();return n})()""")
  t=time.time()
  while time.time()-t<420 and T("!!FF"):W(2000)
  print('不能排入',T('JSON.stringify(window.__why)'));R=json.loads(T("JSON.stringify(ROOT.ibRes||[])"));ok=[x for x in R if x['ok']];print('排入',n,'跑完',len(R),'通關',len(ok),'還在跑',T("!!ROOT.ibatch"),round(time.time()-t),'秒')
  for x in R:
    if not x['ok']:print('  ✗',x['n'],x['why'])
  print('ERR',er[:5]);b.close()
