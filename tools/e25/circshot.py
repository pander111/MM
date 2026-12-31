# v638 手機畫面：循環徽章真的按附魔、升階、清除；工匠兌換；烈焰湖通關獎勵；實戰看技能次數。截圖 /tmp/ci_*.png
exec(open('/home/claude/mm/tools/e25/gt.py').read().split('with sync_playwright')[0])
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
  cx=b.new_context(service_workers='block',viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2);pg=cx.new_page()
  def h(r):
    s=open(ROOT+'/index.html',encoding='utf8').read();i=s.rindex('})();\n</script>');r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
  pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append('PE '+str(e)));pg.on('console',lambda m:er.append('CE '+m.text) if m.type=='error' else None)
  pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=90000);pg.wait_for_timeout(1000)
  T=lambda c:pg.evaluate('c=>window.__T(c)',c);W=pg.wait_for_timeout
  T("""(()=>{halt();S.lv=275;S.job='knight';S.zeny=1e9;ROOT.stor={};for(const k of ['i1001440','i1001441','i1001442','i1001443','i1001456','i1001457','i1001458','i1001459','i1001460','i1001600','i1001601','i1001473'])ROOT.stor[k]=900;for(let i=1000442;i<=1000447;i++)ROOT.stor['i'+i]=900;S.inv={i490483:1};EBV++;EN_UI.item='i490483';tab='ench';renderTab();return 0})()""");W(400)
  cur=lambda:T("(()=>{const k=Object.keys(S.inv).find(k=>XE.circ.it.includes(baseOf(k)));return k?enchOf(k).map(enName).join('、')||'(空)':'不見了'})()");bt=lambda a,st='':pg.locator(f'[data-a={a}]'+(f'[data-st="{st}"]' if st!='' else ''))
  bt('xeroll','i312981').scroll_into_view_if_needed();pg.screenshot(path='/tmp/ci_1.png');bt('xeroll','i312981').tap();W(400);print('第 4 洞',cur())
  bt('xeroll').first.scroll_into_view_if_needed();pg.screenshot(path='/tmp/ci_2.png');bt('xeroll').first.tap();W(400);print('第 3 洞隨機',cur())
  T("(()=>{const k=Object.keys(S.inv).find(k=>XE.circ.it.includes(baseOf(k)));hgSet(k,['i312981','i312982']);renderTab();return 0})()");W(300)
  for _ in range(5):
    if bt('xeup','1').count():bt('xeup','1').scroll_into_view_if_needed();bt('xeup','1').tap();W(250)
  print('升階 5 次',cur());pg.screenshot(path='/tmp/ci_3.png');bt('xers').scroll_into_view_if_needed();bt('xers').tap();W(300);print('清除按 1 次',cur());bt('xers').tap();W(300);print('清除按 2 次',cur());print('溢出',pg.evaluate("document.documentElement.scrollWidth-innerWidth"))
  T("(()=>{S.inv={};S.inv[mkKey('i490485',[],0,['i312981','i312996'])]=1;save();return 0})()");W(1500);pg.reload();pg.wait_for_function('!!window.__T',timeout=90000);W(1500);print('重新整理後',cur())
  # 烈焰湖通關（走真的結束流程）
  print(T("""(()=>{halt();ROOT.stor={};ROOT.inst={k:'dun',id:'flake',dv:2,mem:[CUR],lead:CUR,lv0:275,fl:2,sg:0,st:'run',t0:Date.now(),back:{[CUR]:0},wb:[22179],kill:0,need:0};instEnd(true);return Object.entries(ROOT.stor).map(([k,n])=>ITEMS[k].n+'×'+n).join('、')})()"""))
  T("(()=>{halt();tab='inst';ui.dvx=2;renderTab();return 0})()");W(400);r=pg.locator('td:has-text("烈焰湖")').first;r.scroll_into_view_if_needed();print(r.inner_text().replace('\n',' ')[:260]);pg.screenshot(path='/tmp/ci_4.png')
  # 工匠
  T("(()=>{S.zeny=1e8;S.inv={};ROOT.stor={i1001441:9,i1001442:9,i1001443:9,i6607:500};tab='craft';ui.qG='時間庭園';renderTab();return 0})()");W(500);i=T("QREC.findIndex(r=>r.k==='i1001440')");c=pg.locator(f'[data-a=qmake][data-k="{i}"]');print('工匠按鈕',c.count())
  if c.count():
    pg.evaluate("e=>{for(let x=e;x;x=x.parentElement)if(x.tagName==='DETAILS')x.open=true}",c.first.element_handle());W(200);c.first.scroll_into_view_if_needed();pg.screenshot(path='/tmp/ci_5.png');c.first.tap();W(400);print('換到',T("qHave('i1001440')"),'時光結晶剩',T("qHave('i6607')"))
  # 實戰
  print(T("""(()=>{const out=[];const run=(job,wc,sks,pre,n=60)=>{halt();ROOT.inst=null;S.job=job;S.lv=275;S.jlv=50;S.trans=1;S.sk={};S.buffs={};S.st4={};S.cdU={};S.acdT=0;for(const c in sks)for(const id of SKBY[c]||[])S.sk[id]=sks[c];S.tr={pow:50,sta:0,wis:0,spl:50,con:50,crt:0};for(const k in S.st)S.st[k]=110;for(const k in S.eq)S.eq[k]=null;
    const w=Object.keys(ITEMS).find(k=>ITEMS[k].t==='eq'&&ITEMS[k].slot==='weapon'&&ITEMS[k].wc===wc&&(ITEMS[k].atk||0)>100&&!CARDJS[k]&&canWield(ITEMS[k]));S.eq.weapon=w;SKV++;EBV++;S.inv.x8=9999;S.hp=D().maxHp;S.sp=1e5;const c=C();c.atk.rules=Object.keys(pre).map(c=>({sk:SKBY[c].find(i=>S.sk[i]),lv:pre[c],mon:'',once:false,spPct:0,cond:''}));
    S.auto=true;c.esc.hpAct='none';const b=Object.values(MON).find(m=>m.hp>1000&&!m.boss&&!m.mvp&&eleOf(m.ele)==='無');const t=Object.assign(mkMob({...b,hp:1e13,def:0,vdef:0,mdef:0,flee:0,atk:0,lv:1,ele:'無1',res:0,mres:0},true,null),{dist:1,arrived:1,pack:[]});target=t;if(S.sk[(SKBY.DK_SERVANTWEAPON||[])[0]]){S.svb=5;S.svbT=0;for(const id of SKBY.DK_SERVANTWEAPON)if(SK[id])S.buffs[id]={lv:5,until:S.clock+1e7,by:CUR};EBV++}const lg=[],L0=log;const seen=S.log?S.log.length:0;let last=t.cur;
    for(let i=0;i<n;i++){S.sp=1e5;S.hp=D().maxHp;const sv=S.svb,x=t.cur;try{mode='fight';fight(D())}catch(e){lg.push('ERR '+e.message);break}if(t.cur<x)lg.push((sv!=null?'['+sv+'把]':'')+fmt(x-t.cur));S.clock+=700;for(const id in S.buffs){const k=SK[id];if(k&&k.tick)k.tick(S.buffs[id].lv,700)}}
    halt();out.push(job+'／'+Object.keys(pre).map(c=>SK[SKBY[c][0]].n)+'：'+lg.slice(0,14).join(' '))};
    const J=c=>Object.keys(JOBS).find(j=>(SKT[j]||[]).some(x=>x.c===c));
    run(J('WH_FLAMETRAP'),'bow',{WH_FLAMETRAP:5,WH_ADVANCED_TRAP:5},{WH_FLAMETRAP:5},20);
    run(J('SHC_ETERNAL_SLASH'),'katar',{SHC_ETERNAL_SLASH:5,SHC_CROSS_SLASH:5},{SHC_ETERNAL_SLASH:5,SHC_CROSS_SLASH:5},20);
    run(J('DK_SERVANT_W_DEMOL'),'2hsword',{DK_SERVANTWEAPON:5,DK_SERVANT_W_SIGN:5,DK_SERVANT_W_PHANTOM:5,DK_SERVANT_W_DEMOL:5},{DK_SERVANT_W_SIGN:5,DK_SERVANT_W_DEMOL:5},40);
    run(J('CD_ARBITRIUM'),'mace',{CD_ARBITRIUM:10,CD_FIDUS_ANIMUS:5},{CD_ARBITRIUM:10},12);return out.join('\\n')})()"""))
  print('ERR',er[:5]);b.close()
