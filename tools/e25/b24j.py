# v604（二）：AP／SP、輔助技能補實作、全部技能的台版說明、副本「上次未成功」。改 index.html、data/db3.js，不能重跑兩次
import re,json,sys
D='/home/claude/mm/data/db3.js';d=open(D,encoding='utf8').read()
def setd(c,**kw):
  global d
  M=[m.end() for m in re.finditer('"'+c+r'":(?=\{"(?:type|tt|sp|hit|ele)")',d)];assert len(M)==1,(c,len(M));a=M[0];o,b=json.JSONDecoder().raw_decode(d[a:a+3000]);o.update(kw)
  d=d[:a]+json.dumps(o,ensure_ascii=False,separators=(',',':'))+d[a+b:]
for c,v in dict(DK_DRAGONIC_AURA=150,AG_ASTRAL_STRIKE=25,CD_PNEUMATICUS_PROCELLA=20,SHC_FATAL_SHADOW_CROW=150,MT_RUSH_QUAKE=150,MT_SUMMON_ABR_INFINITY=200,NW_HIDDEN_CARD=150,SOA_SOUL_OF_HEAVEN_AND_EARTH=180,SH_TEMPORARY_COMMUNION=150,HN_BREAKINGLIMIT=150,HN_RULEBREAK=150,SKE_ENCHANTING_SKY=150,WH_CALAMITYGALE=125).items():setd(c,ap=[v])
setd('SHC_SHADOW_EXCEED',ap=[152-3*i for i in range(10)]);setd('CD_COMPETENTIA',ap=[200,190,180,170,160])
for c,v in dict(CD_ARBITRIUM=2,CD_RELIGIO=1,CD_BENEDICTUM=1,CD_FRAMEN=2,NW_WILD_SHOT=2,NW_MIDNIGHT_FALLEN=2,SOA_TALISMAN_OF_PROTECTION=2,SH_KI_SUL_WATER_SPRAYING=1,WH_CRESCIVE_BOLT=1).items():setd(c,gap=[v])
setd('IQ_SECOND_JUDGEMENT',hit=1,sp=[56,62,68,74,80]);setd('AG_STORM_CANNON',sp=[76,79,82,85,88])
for c in('WL_SUMMONFB','WL_SUMMONBL','WL_SUMMONWB','WL_SUMMONSTONE'):setd(c,sp=[10,50])
# 台版說明：附件 698 招裡 686 招原本是空的
A=json.load(open(sys.argv[1],encoding='utf8'));n=0
FIX={'IQ_THIRD_PUNISH':'主動近距離物理，目標1個，恢復AP。信仰之力、審判者、驅魔火焰狀態時可使用，對目標與附近7x7格有審判烙印目標給予近距離物理傷害3次，並抹去審判烙印。依BaseLv和POW增加傷害，依暴擊率套用暴擊傷害。每1次ATK：Lv1 2250%、Lv2 4050%、Lv3 5850%、Lv4 7650%、Lv5 9450%。'}
def cl(s):
  s=re.sub(r'（[^（）]*(?:來源|泡泡|rodb|RO567|原頁)[^（）]*）|SP消耗未列(?=[。；]|$)','',s)
  s=re.sub(r'（說明標示[^）]*）|（原文[^）]*）|（來源原文[^）]*）|（泡泡圖鑑[^）]*）|（rodb[^）]*）|（台版rodb[^）]*）|（該站[^）]*）|（原頁[^）]*）|（RO567[^）]*）|（）|（非台版來源，數值待台版複核）','',s)
  s=re.sub(r'[，。；、（]?[^，。；、（）]*(?:來源未載|來源未列|來源片段未載|來源表未列|泡泡圖鑑|來源未列SP表)[^。；）]*[）]?(?=[。；]|$)','',s)
  s=re.sub(r'(?:詠唱/延遲|詠唱)[：:]?(?:被動，無)?(?=[。；]|$)','',s);s=re.sub(r'[。；，]{2,}','。',s).strip('。；， \n');return s+'。' if s else ''
for c,v in A.items():
  t=FIX.get(c) or cl(v[0]['d'])
  if not t:continue
  j=json.dumps(t,ensure_ascii=False)
  d,k=re.subn(r'(\{"c":"'+c+r'"[^{}]*?"n":"[^"]*","d":)""',lambda m:m[1]+j,d);n+=k
  if c in('MC_INCCARRY','MC_IDENTIFY','AC_OWL','NV_BASIC','NV_FIRSTAID','KN_RIDING'):d=re.sub(r'(\{"c":"'+c+r'"[^{}]*?"n":"[^"]*","d":)"[^"]{0,24}"',lambda m:m[1]+j,d)
print('補說明',n,'剩下空的',d.count('"d":""'))
open(D,'w',encoding='utf8').write(d)
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def L(c,new):  # 整行換掉（第一個以這個代碼開頭的技能定義）
  global s
  m=re.search(r'\n '+c+r':\{[^\n]*',s);assert m,c;s=s[:m.start()]+'\n '+new+s[m.end():]
def J(c,*ab):
  global s
  m=re.search(r'\n '+c+r':\{[^\n]*',s);x=m[0]
  for a,b in ab:
    assert a in x,(c,a,x);x=x.replace(a,b)
  s=s[:m.start()]+x+s[m.end():]
# ---- 輔助技能
J('SR_RAISINGDRAGON',("eff:L=>({aspdP:L})","eff:L=>({aspdP:L,hpP:L,spP:L}),onCast:()=>{/* 台版：持續時間內維持爆氣狀態 */const e=(SKBY.MO_EXPLOSIONSPIRITS||[]).find(i=>SL(i)),me=(SKBY.SR_RAISINGDRAGON||[]).find(i=>S.buffs[i]);if(e&&me){S.buffs[e]={lv:SL(e),until:S.buffs[me].until,by:CUR};EBV++}}"),("攻擊速度提升（官方每秒扣 HP）","Max HP、Max SP +${L}%，持續時間內維持爆氣狀態（要學過爆氣），攻擊速度提升"))
L('LG_BANDING',"LG_BANDING:{k:'buff',sp:xsp('LG_BANDING'),cast:xct('LG_BANDING'),dur:L=>30+30*L,when:()=>bandN()>0&&!buffOnC('LG_PRESTIGE'),onCast:L=>{const id=(SKBY.LG_BANDING||[]).find(i=>S.buffs[i]);if(id){S.buffs[id].eff={def:(15+3*L)*bandN()};EBV++}},fd:L=>`聚集：每有 1 位同地圖的隊員，自己的 DEF +${15+3*L}，持續 ${30+30*L} 秒；不能和威信同時使用`},")
L('GN_CARTBOOST',"GN_CARTBOOST:{k:'buff',need:['cart'],sp:xsp('GN_CARTBOOST'),cast:xct('GN_CARTBOOST'),dur:()=>90,eff:L=>({atk:10*L}),fd:L=>`手推車加速：ATK +${10*L}、移動變快，持續 90 秒；要裝備手推車`},")
L('WM_DEADHILLHERE',"WM_DEADHILLHERE:{k:'passive',fd:L=>`死亡峽谷：隊友倒下時自動復活他，HP＝他剩下的 SP（最少 1），並扣掉他 ${60-10*L}% 的 SP；消耗傷心淚水 1（在「掛機技能 → 自動施放的技能」可以關掉）`},")
J('RK_DRAGONHOWLING',('50+10*L','50+6*L'))
J('RA_ELECTRICSHOCKER',('dur:()=>15000','dur:L=>(18+2*L)*1000'),("fd:()=>'電擊陷阱：怪物被電住 15 秒不能動，並持續流失 SP；消耗特殊合金陷阱 1'","fd:L=>`電擊陷阱：怪物被電住 ${18+2*L} 秒不能動，並持續流失 SP；消耗特殊合金陷阱 1`"))
s=s.replace("4+4*buffLvC('GC_POISONINGWEAPON')","2+2*buffLvC('GC_POISONINGWEAPON')");J('GC_POISONINGWEAPON',('${4+4*L}%','${2+2*L}%'))
J('NC_MAINFRAME',('def:2*L','def:20+20*L'),('+${2*L}','+${20+20*L}'))
J('SJ_FALLINGSTAR',('${100*L}%','${100+100*L}%'));R("const m=LVM(100*L)*(1+5*buffLvC('SJ_LIGHTOFSTAR')","const m=LVM(100+100*L)*(1+5*buffLvC('SJ_LIGHTOFSTAR')")
R("(S.ap||0)+(cm?6:2))","(S.ap||0)+(cm?4:2))");R("有靈物交流:神龜時 6 AP","有靈物交流:神龜時 4 AP")
J('WA_SWING_DANCE',('aspdP:3*L','aspdP:5*L,fctP:6*L'),('攻擊速度 +${3*L}%','攻擊速度 +${5*L}%、固定詠唱 −${6*L}%'))
R("if(S.wlb.length<5)S.wlb.push(sk.wlb);log('skill',`${sk.n}：元素球","if(lv>=2)S.wlb=Array(5).fill(sk.wlb);else if(S.wlb.length<5)S.wlb.push(sk.wlb);log('skill',`${sk.n}：元素球")
J('WL_SUMMONFB',("fd:()=>'召喚火焰球：召喚 1 顆火焰球（最多 5 顆，用「釋放」打出去）'","fd:L=>`召喚火焰球：召喚 ${L>=2?5:1} 顆火焰球（最多 5 顆，用「釋放」打出去）`"))
for c,x in(('WL_SUMMONBL','雷電球'),('WL_SUMMONWB','水球'),('WL_SUMMONSTONE','石塊')):J(c,(f"fd:()=>'召喚{x}：召喚 1 顆{x}'",f"fd:L=>`召喚{x}：召喚 ${{L>=2?5:1}} 顆{x}（最多 5 顆，用「釋放」打出去）`"))
R("if(sk.gap)S.ap=Math.min(D().maxAp||0,(S.ap||0)+sk.gap(L))};","if(sk.gap)S.ap=Math.min(D().maxAp||0,(S.ap||0)+(sk.c==='WH_CRESCIVE_BOLT'&&scV('SC_CRESCIVEBOLT')>=3?3:sk.gap(L)))};\nconst bandN=()=>partyOn()&&inParty(CUR)?P().members.filter(j=>j!==CUR&&ROOT.chars[j]&&ROOT.chars[j].hp>0&&ROOT.chars[j].cfg.map===C().map).length:0;")
# 死亡峽谷
R("  /* 天地樹葉子（官方：使用後對倒地的隊友施放 Lv1 復活術，HP 10%） */","""  {const dL=SLA('WM_DEADHILLHERE');if(dL&&['instrument','whip'].includes(wcls())&&S.inv.i6144>0){const sk=hsk('WM_DEADHILLHERE'),cost=spc({c:'WM_DEADHILLHERE',sp:xsp('WM_DEADHILLHERE')},dL);if(S.sp>=cost)for(const j of P().members){if(j===CUR)continue;const o=ROOT.chars[j];if(!o||o.hp>0||o.cfg.map!==c.map||rtOf(j).mode!=='dead'||o.revived)continue;
      useI('i6144',1);if(!S.inv.i6144)delete S.inv.i6144;S.sp-=cost;const mx=withChar(j,()=>D().maxHp);o.hp=Math.max(1,Math.min(mx,Math.floor(o.sp||0)));o.sp=Math.floor((o.sp||0)*(40+10*dL)/100);o.revived=true;log('skill',`對 ${o.name} 施放 ${sk.n}，他站起來了（HP ${fmt(o.hp)}）！`);return true}}}
  /* 天地樹葉子（官方：使用後對倒地的隊友施放 Lv1 復活術，HP 10%） */""")
R("['PR_REDEMPTIO','2 位以上隊友倒下時；自己會剩 1 HP、SP 0']]","['WM_DEADHILLHERE','隊友倒下時；要拿樂器或鞭子，消耗傷心淚水 1'],['PR_REDEMPTIO','2 位以上隊友倒下時；自己會剩 1 HP、SP 0']]")
# 技能頁顯示台版說明（SKT 的 d）
R("    const s=SK[id];s.max=x.max;s.req=x.req;","    const s=SK[id];if(x.d)s.tw=x.d;s.max=x.max;s.req=x.req;")
R("const fxBox=id=>{const s=SK[id];",'''const twBox=id=>{const s=SK[id];return s&&s.tw?`<details data-tw="${id}" ${(ui.twO||{})[id]?'open':''}><summary class="note">📖 台版說明</summary><div class="note">${esc(s.tw)}</div></details>`:''};\nconst fxBox=id=>{const s=SK[id];''')
R("panel.addEventListener('toggle',e=>{const id=e.target.dataset&&e.target.dataset.fx;","panel.addEventListener('toggle',e=>{const tw=e.target.dataset&&e.target.dataset.tw;if(tw){const o=ui.twO||(ui.twO={});if(e.target.open)o[tw]=1;else delete o[tw];return}const id=e.target.dataset&&e.target.dataset.fx;")
R("不花技能點`:''}${fxBox(id)}</div>","不花技能點`:''}${twBox(id)}${fxBox(id)}</div>")
# ---- 副本：上次未成功
R("function instEnd(ok,nbox,why){const I=ROOT.inst;if(!I)return;const tier=I.dv,bk='ibox'+tier;","""/* v604 上次未成功：ROOT.instF[副本代碼]={難度:原因}；同難度（或更高）打過就清掉低難度的紀錄 */
const instKey=I=>I.k==='dun'?'dun:'+I.id:I.k;
function instFail(){if(!ROOT.instF){ROOT.instF={};/* 第一次：從上一次批量攻略的結果補 */const by={};for(const k of [...ibKeys()])by[ibName(k)]=k;for(const r of ROOT.ibRes||[])if(!r.ok&&!r.skip&&by[r.n])(ROOT.instF[by[r.n]]=ROOT.instF[by[r.n]]||{})[r.dv]=r.why||'失敗'}return ROOT.instF}
function instRec(I,ok,why){const F=instFail(),k=instKey(I);if(ok){const f=F[k];if(f){for(const d in f)if(+d<=I.dv)delete f[d];if(!Object.keys(f).length)delete F[k]}}else (F[k]=F[k]||{})[I.dv]=String(why||'失敗').replace(/^失敗：/,'')+(I.k==='tower'?`（${I.fl}F）`:'')}
const failTag=k=>{const f=instFail()[k];return f?` <b class="bad" style="font-size:12px">⚠ 上次未成功：${Object.keys(f).sort().map(d=>`${IDIFF[d].n}（${esc(f[d])}）`).join('、')}</b>`:''};
const failAt=(k,dv)=>{const f=instFail()[k];return !!f&&Object.keys(f).some(d=>+d<=dv)};/* 低難度都沒過，高難度也算 */
function instEnd(ok,nbox,why){const I=ROOT.inst;if(!I)return;const tier=I.dv,bk='ibox'+tier;instRec(I,ok,why);""")
R("<td><b>${esc(ibName(k))}</b><div class=\"note\">${k==='tower'","<td><b>${esc(ibName(k))}</b>${failTag(k)}<div class=\"note\">${k==='tower'")
R("return `<tr><td><b>${D0.n}</b><div class=\"note\">","return `<tr><td><b>${D0.n}</b>${failTag('dun:'+id)}<div class=\"note\">")
R("""data-k="*all">全選可以進的</button>""","""data-k="*all">全選可以進的</button><button type="button" class="sm" data-a="ibsel" data-k="*ok">全選，跳過上次未成功的</button>""")
R("if(k==='*all'||k==='*none')","if(k==='*all'||k==='*none'||k==='*ok')")
R("ui.ibSel[x]=k==='*all'&&!ibWhy(x,mem,day).length}","ui.ibSel[x]=k!=='*none'&&!ibWhy(x,mem,day).length&&!(k==='*ok'&&failAt(x,ui.ibdv||0))}")
R("const tower=box('無限塔',`<div class=\"note\">","const tower=box('無限塔',`${failTag('tower')?`<div>${failTag('tower')}</div>`:''}<div class=\"note\">")
R("const dojo=box('道館',`<div class=\"note\">","const dojo=box('道館',`${failTag('dojo')?`<div>${failTag('dojo')}</div>`:''}<div class=\"note\">")
R("每個副本開始前會回城補滿 HP／SP；","紅字「上次未成功」＝上次沒打過的難度和原因，那個難度（或更高）打過就會消失；按「全選，跳過上次未成功的」只會跳過目前難度或更低難度沒過的。<br>每個副本開始前會回城補滿 HP／SP；")
open(P,'w',encoding='utf8').write(s)
# 召喚四種元素球的 SP 另外寫在 db4.js（後面會蓋掉 db3）
Q='/home/claude/mm/data/db4.js';q=open(Q,encoding='utf8').read()
for c in('WL_SUMMONFB','WL_SUMMONBL','WL_SUMMONWB','WL_SUMMONSTONE'):
  x='"'+c+'":{"ct":2000,"sp":[10,12]}';assert q.count(x)==1;q=q.replace(x,x.replace('[10,12]','[10,50]'))
open(Q,'w',encoding='utf8').write(q)
