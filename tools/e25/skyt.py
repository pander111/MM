# v643 天帝測試：手機畫面、斐揚洞穴 3樓（進階轉生），遊戲自己掛機，記錄每種清單放出哪些技能（! 開頭＝不應該放）
# 用法 skyt.py [index.html 路徑]；截圖 /tmp/sky_*.png
import sys,json;IDX=sys.argv[1] if len(sys.argv)>1 else None
exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
A="NOON_BLAST SUNSET_BLAST SKY_SUN"
CASES=[('使用者的清單，AP 從 0 開始',A,'RISING_SUN NOON_BLAST SUNSET_BLAST ENCHANTING_SKY',''),('天氣神陽移到最上面','SKY_SUN NOON_BLAST SUNSET_BLAST','RISING_SUN NOON_BLAST SUNSET_BLAST ENCHANTING_SKY SKY_SUN',''),('只有天陽','SUNSET_BLAST','SUNSET_BLAST RISING_SUN',''),
('一陽排第一','RISING_SUN NOON_BLAST SUNSET_BLAST','NOON_BLAST',''),('一陽排最後','NOON_BLAST SUNSET_BLAST RISING_SUN','NOON_BLAST SUNSET_BLAST',''),
('日落中、會天地一月','NOON_BLAST','NOON_BLAST RISING_MOON',"st4Set('SC_SUNSET_SUN',5,9e6)"),('日落中、沒學天地一月','NOON_BLAST','!RISING_MOON !NOON_BLAST',"st4Set('SC_SUNSET_SUN',5,9e6);delete S.sk.ske_rising_moon;SKV++;EBV++"),
('月亮','MIDNIGHT_KICK DAWN_BREAK','MIDNIGHT_KICK RISING_MOON',''),('天月在前','DAWN_BREAK MIDNIGHT_KICK','DAWN_BREAK RISING_MOON',''),('日月混用','NOON_BLAST MIDNIGHT_KICK SUNSET_BLAST DAWN_BREAK','NOON_BLAST MIDNIGHT_KICK',''),('星星','STAR_BURST STAR_CANNON','STAR_BURST TWINKLING_GALAXY',''),
('只用技能、每隻一次',A,'NOON_BLAST SUNSET_BLAST',"c.atk.onlySkill=true;c.atk.rules.forEach(r=>r.once=true)"),('沒學天氣地神','SKY_SUN','!SKY_SUN',"delete S.sk.ske_enchanting_sky;SKV++;EBV++"),('關掉自動',A,'!RISING_SUN !NOON_BLAST','c.atk.noPre=true')]
SET="""(()=>{halt();window.__N={};S.job='sky_emperor';S.trans=1;S.lv=260;S.jlv=50;for(const k in S.st)S.st[k]=120;S.inv={};S.sk={};
for(const k in SK)if(/^SKE_/.test(SK[k].c||''))S.sk[k]=/SKY_MASTERY|BOOK|ENCH|ALL_IN/.test(SK[k].c)?10:5;
S.eq.weapon=Object.keys(ITEMS).find(k=>ITEMS[k].t==='eq'&&ITEMS[k].slot==='weapon'&&ITEMS[k].wc==='book'&&canWield(ITEMS[k]));S.eq.shield=null;SKV++;EBV++;
const a0=apUse;apUse=(sk,L)=>{const c=(sk.c||'').replace('SKE_','');window.__N[c]=(window.__N[c]||0)+1;return a0(sk,L)};
const k0=mkMob;mkMob=(m,a,u)=>{const x=k0(m,a,u);if(x.plant){x.cur=x.hp=1;return x}x.hp=x.cur=3e8;x.atk=x.batk=x.matk=0;x.sk=[];x.flee=0;x.hit=-999;return x};
const c=C();c.map=908;c.lvMax=999;c.esc.hpAct='none';c.esc.dangerLv=0;c.atk.rules='%s'.split(' ').map(x=>({sk:SKBY['SKE_'+x][0],lv:5,mon:''}));S.hp=D().maxHp;S.sp=D().maxSp;S.ap=0;
%s;speed=.03;S.auto=true;target=null;mode='search';schedule(step,100);window.__iv=setInterval(()=>{S.sp=D().maxSp;S.hp=D().maxHp},100);return [D().maxAp,D().maxSp,wcls()]})()"""
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[];bad=0
  for n,(nm,rl,exp,cfg) in enumerate(CASES):
    cx=b.new_context(service_workers='block',viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2);pg=cx.new_page()
    def h(r):
      s=open(IDX or ROOT+'/index.html',encoding='utf8').read().replace('const apUse=','let apUse=');i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
    pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
    pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=90000);pg.wait_for_timeout(800)
    T=lambda c:pg.evaluate('c=>window.__T(c)',c)
    i=T(SET%(rl,cfg));pg.wait_for_timeout(22000 if n<2 else 7000);N=T('window.__N')
    ok=all((x[1:] not in N) if x[0]=='!' else x in N for x in exp.split());bad+=not ok
    print('✔' if ok else '✗',nm,json.dumps(N),'AP',T('S.ap'),i,json.dumps(T("Object.fromEntries(Object.entries(S.why||{}).map(([k,v])=>[SK[k].n,v[0]]))"),ensure_ascii=False),T('stateTxt+" "+(target?target.n:"")+" "+Object.keys(S.st4||{})'),T('Object.keys(S.buffs).join()'),flush=True)
    if n in(0,1,11,13):
      T("(()=>{halt();clearInterval(window.__iv);tab='auto';renderTab();return 0})()");pg.wait_for_timeout(300)
      T("(()=>{for(const d of document.querySelectorAll('details'))if(/^掛機技能/.test(d.querySelector('summary')?.textContent.trim().replace(/^▾|▸/,'')||'')){d.open=true;d.scrollIntoView()}return 0})()");pg.wait_for_timeout(400);pg.screenshot(path=f'/tmp/sky_{n}.png')
    cx.close()
  print('失敗',bad,'ERR',er[:5]);b.close()
