# 台版說明文字 → 效果程式
import re,json,subprocess,os
from lib import have
SKN=None
def skn():
  global SKN
  if SKN is None:
    open('/tmp/_s.js','w').write("(()=>{const o={};for(const c in GD.skn)(o[GD.skn[c]]=o[GD.skn[c]]||[]).push(c);for(const i in SK){const n=SK[i].n,c=SK[i].c||Object.keys(SKBY).find(q=>SKBY[q].includes(i));if(n&&c)(o[n]=o[n]||[]).push(c)}for(const k in o)o[k]=[...new Set(o[k])];return JSON.stringify(o)})()")
    SKN=json.loads(subprocess.run(['python3','/home/claude/mm/tools/e25/gt.py','/tmp/_s.js'],capture_output=True,text=True).stdout.split('\nERR')[0])
  return SKN
AL={'冰刃斬':'冰刃斬擊','地層震動':None}
def sk(n):
  n=n.strip(' 「」[]').replace('炮','砲');S=skn();n=AL.get(n) or n
  if n not in S and '：' in n:n=n.replace('：',':')
  if n not in S:return None
  c=[x for x in S[n] if not x.startswith(('NPC_','MA_','MS_','ML_','MER_'))] or S[n]
  two=[x for x in c if '_' in x and not x.endswith(('_ATK','_MELEE','_MAGIC','_S'))]
  return c
EL={'火':'Fire','水':'Water','風':'Wind','地':'Earth','聖':'Holy','暗':'Dark','念':'Ghost','無':'Neutral','毒':'Poison','不死':'Undead','全':'All','所有':'All'}
RC={'無形':'Formless','不死':'Undead','動物':'Brute','植物':'Plant','昆蟲':'Insect','魚貝':'Fish','惡魔':'Demon','人類':'DemiHuman','人形':'DemiHuman','玩家人類':None,'天使':'Angel','龍族':'Dragon','龍':'Dragon','全種族':'All','所有種族':'All'}
SZ={'小':'Small','中':'Medium','大':'Large','全體':'All','全體型':'All'}
SEP=r'[、／/和與]'
ST={'STR':'bStr','AGI':'bAgi','VIT':'bVit','INT':'bInt','DEX':'bDex','LUK':'bLuk','POW':'bPow','CON':'bCon','CRT':'bCrt','SPL':'bSpl','WIS':'bWis','STA':'bSta','P.ATK':'bPAtk','S.MATK':'bSMatk','C.RATE':'bCRate','C.Rate':'bCRate','RES':'bRes','MRES':'bMRes','HIT':'bHit','FLEE':'bFlee','CRI':'bCritical','MDEF':'bMdef','DEF':'bDef','ASPD':'bAspd','Aspd':'bAspd','ALL STATE':'bAllStats','ALL STATUS':'bAllStats','全能力':'bAllStats','完全迴避':'bFlee2','H.PLUS':'bHPlus','H.Plus':'bHPlus','治癒加成':'bHPlus'}
PC={'MATK':'bMatkRate','ATK':'bAtkRate','MHP':'bMaxHPrate','MaxHP':'bMaxHPrate','MSP':'bMaxSPrate','MaxSP':'bMaxSPrate','暴擊傷害':'bCritAtkRate','C.RATE':'bCRate','命中物理傷害':'bNonCritAtkRate','治癒量':'bHealPower','技能治癒量':'bHealPower','技能後延遲':'bDelayrate','變動詠唱':'bVariableCastrate','變動詠唱時間':'bVariableCastrate','固定詠唱':'bFixedCastrate','誘導攻擊機率':'bPerfectHitAddRate','技能SP消耗':'bUseSPrate','技能SP消耗量':'bUseSPrate','使用技能時SP消耗量':'bUseSPrate','SP消耗':'bUseSPrate','DEF':'bDefRate','MDEF':'bMdefRate','ASPD':'bAspdRate','攻擊速度':'bAspdRate','命中時物理傷害':'bNonCritAtkRate','HP自然恢復量':'bHPrecovRate','SP自然恢復量':'bSPrecovRate','受到遠距離物理攻擊傷害':'bLongAtkDef'}
FL={'MATK':'bMatk','ATK':'bBaseAtk','MHP':'bMaxHP','MaxHP':'bMaxHP','MSP':'bMaxSP','MaxSP':'bMaxSP'}
def els(s,D):
  o=[]
  for x in re.split(SEP,s):
    x=re.sub(r'(屬性|型|對象|的)$','',x.strip());x=re.sub(r'(屬性|型)$','',x)
    if x=='玩家人類':continue
    if x not in D:return None
    if D[x]:o.append(D[x])
  return o
def eff(t,mul=None,ctx=None):
  """one effect text → list of B(...) or None"""
  t=t.strip().replace('％','%').replace('＋','+').replace('−','-').replace('－','-');t=re.sub(r'^(再|時|以及|並|且)','',t).strip();t=re.sub(r'(?<=[^\d])再(?=[+\-各])','',t);t=re.sub(r'各(?=[+\-])','',t)
  if not t:return []
  V=lambda v,sg=1:(lambda n:f'{n}*({mul})' if mul else f'{n}')(int(round(float(v)*sg)) if True else v)
  def b(n,*a):return f'B("{n}",[{",".join(a)}]);'
  q=lambda s:f'"{s}"'
  m=re.match(r'^對參宿四的(物理|魔法)傷害\+(\d+)%$',t)
  if m:return [b('bAddDamageClass','20994',m[2]),b('bAddDamageClass','20995',m[2])]
  m=re.match(r'^([A-Za-z.／、 ]+)([+\-])(\d+)$',t)
  if m:
    o=[]
    for x in re.split('[／、]',m[1]):
      x=x.strip();k=FL.get(x) or ST.get(x)
      if not k:return None
      o.append(b(k,V(m[2]+m[3])))
    return o
  m=re.match(r'^(.+?)([+\-])(\d+(?:\.\d+)?)%$',t)
  if m:
    n,v=re.sub(r'\s','',m[1]),m[2]+m[3];n=re.sub(r'的$','',n)
    if n in PC:return [b(PC[n],V(v,-1 if PC[n]=='bLongAtkDef' else 1))]
    if n in('攻擊後延遲','攻擊速度增加(攻擊後延遲'):return [b('bAspdRate',V(v,-1))]
    if all(x in PC for x in re.split('[、／與和]',n)):return [b(PC[x],V(v)) for x in re.split('[、／與和]',n)]
    if re.match(r'^(近距離／遠距離|近／遠距離|近距離、遠距離|近距離與遠距離|近、遠距離|近距離/遠距離)(物理)?(攻擊)?傷害$',n):return [b('bShortAtkRate',V(v)),b('bLongAtkRate',V(v))]
    if re.match(r'^近距離(物理)?(攻擊)?傷害$',n):return [b('bShortAtkRate',V(v))]
    if re.match(r'^遠距離(物理)?(攻擊)?傷害$',n):return [b('bLongAtkRate',V(v))]
    if re.match(r'^受到近／遠距離物理(攻擊)?傷害$',n):return [b('bLongAtkDef',V(v,-1)),b('bSubSize',q('Size_All'),V(v,-1))]
    if re.match(r'^受到全體型(對象)?(的)?(物理|魔法)?傷害$',n):return [b('bMagicSubSize' if '魔法' in n else 'bSubSize',q('Size_All'),V(v,-1))]
    if re.match(r'^受到全屬性(對象)?(的)?(攻擊)?(物理|魔法)?傷害$',n):return [b('bSubEle',q('Ele_All'),V(v,-1))]
    x=re.match(r'^(.+?)屬性魔法(攻擊)?傷害$',n)
    if x and not n.startswith('對') and els(x[1],EL):return [b('bMagicAtkEle',q('Ele_'+e),V(v)) for e in els(x[1],EL)]
    x=re.match(r'^對?(.+?)屬性(攻擊)?(的)?抗性$',n) or re.match(r'^抗(.+?)屬性(攻擊)?$',n)
    if x and els(x[1],EL):return [b('bSubEle',q('Ele_'+e),V(v)) for e in els(x[1],EL)]
    x=re.match(r'^對(.+?)(型)?(對象)?的?抗性$',n)
    if x and els(x[1],RC):return [b('bSubRace',q('RC_'+e),V(v)) for e in els(x[1],RC)]
    x=re.match(r'^對(.+?)(對象|魔物)?的?(物理|魔法)(?:[／、與]?(魔法))?(攻擊)?(傷害)?$',n)
    if x:
      w=re.sub('(對象|的)$','',x[1]);o=[]
      for mg in ([False,True] if x[4] else [x[3]=='魔法']):
        if re.match(r'^首領(階級)?$',w):o.append(b('bMagicAddClass' if mg else 'bAddClass',q('Class_Boss'),V(v)))
        elif re.search('屬性$',w) and els(w,EL):o+=[b('bMagicAddEle' if mg else 'bAddEle',q('Ele_'+e),V(v)) for e in els(w,EL)]
        elif re.search('體型$|^[小中大]型',w) and els(w.replace('體型','體') if '全' in w else w,SZ):o+=[b('bMagicAddSize' if mg else 'bAddSize',q('Size_'+e),V(v)) for e in els(w.replace('體型','體') if '全' in w else w,SZ)]
        elif els(re.sub('型$','',w),RC):o+=[b('bMagicAddRace' if mg else 'bAddRace',q('RC_'+e),V(v)) for e in els(re.sub('型$','',w),RC)]
        else:return None
      return o
    x=re.match(r'^(.+?)(的)?傷害$',n)
    if x:
      o=[]
      for s in re.split('[、／與]',x[1]):
        c=sk(s)
        if not c:return None
        o+=[b('bSkillAtk',q(e),V(v)) for e in c]
      return o
    x=re.match(r'^(.+?)SP消耗量?$',n)
    if x and sk(x[1]):return [b('bSkillUseSPrate',q(sk(x[1])[0]),V(v,-1))]
    return None
  m=re.match(r'^攻擊速度增加[（(]攻擊後延遲(?:-|減少)?(\d+)%[）)]$',t)
  if m:return [b('bAspdRate',V(m[1]))]
  m=re.match(r'^固定詠唱(時間)?([+\-])(\d+(?:\.\d+)?)秒$',t)
  if m:return [b('bFixedCast',V(m[2]+str(int(float(m[3])*1000))))]
  m=re.match(r'^(.+?)(的)?冷卻(時間)?(?:([+\-])|(減少))(\d+(?:\.\d+)?)秒$',t)
  if m:
    o=[];sg='+' if m[4]=='+' else '-'
    for s in re.split('[、／與]',m[1]):
      c=sk(s)
      if not c:return None
      o+=[b('bSkillCooldown',q(e),V(sg+str(int(float(m[6])*1000)))) for e in c]
    return o
  m=re.match(r'^無視(.+?)(對象|魔物)?的?(魔法|物理)防禦(力)?(\d+)%$',t)
  if m:
    w=m[1];mg=m[3]=='魔法'
    if '階級' in w:
      c=[x for x,y in(('Class_All','全階級'),('Class_Boss','首領'),('Class_Normal','一般')) if y in w];return [b('bIgnoreMdefClassRate' if mg else 'bIgnoreDefClassRate',q(x),V(m[5])) for x in c]
    e=els(re.sub('型$','',w),RC)
    if e:return [b('bIgnoreMdefRaceRate' if mg else 'bIgnoreDefRaceRate',q('RC_'+x),V(m[5])) for x in e]
    return None
  m=re.match(r'^(?:可使用|習得|可以使用)(.+)$',t)
  if m:
    o=[]
    for s in re.split('[、／]',m[1]):
      x=re.match(r'^(.+?)\s*[Ll][Vv]\.?(\d+)$',s.strip())
      if not x or not sk(x[1]):return None
      o.append(f'B(\'skill\',["{sk(x[1])[0]}",{x[2]}]);')
    return o
  m=re.match(r'^(\d+(?:\.\d+)?)%機率(?:對敵人)?(?:自動念咒|施放|自動施放)(.+)$',t)
  if m:
    o=[]
    for s in m[2].split('、'):
      x=re.match(r'^(.+?)\s*[Ll][Vv]\.?(\d+)$',s.strip())
      if not x or not sk(x[1]):return None
      o.append(b('bAutoSpell',q(sk(x[1])[0]),x[2],str(int(float(m[1])*10))))
    return o
  m=re.match(r'^(\d+)%機率發動誘導攻擊$',t) or re.match(r'^再(\d+)%機率發動誘導攻擊$',t)
  if m:return [b('bPerfectHitAddRate',V(m[1]))]
  m=re.match(r'^無視全種族(物理|魔法)抵抗力(\d+)%$',t)
  if m:return [b('bIgnoreMResRaceRate' if m[1]=='魔法' else 'bIgnoreResRaceRate',q('RC_All'),m[2])]
  if t in('不會被擊退',):return [b('bNoKnockback')]
  if t in('詠唱不會中斷','詠唱不會被中斷'):return [b('bNoCastCancel')]
  if re.match('^(武器)?不可破壞$|^不會(損壞|被破壞)$',t):return [f'B("bUnbreakable{(ctx or {}).get("ub","Armor")}",[]);']
  if '刪除武器對大小的懲罰' in t:return [b('bNoSizeFix')]
  if '重生時HP與SP全部恢復' in t:return [b('bRestartFullRecover')]
  return None
SLOT={'武器':'weapon','頭盔':'head','頭飾':'head','披肩':'garment','斗篷':'garment','鎧甲':'armor','鞋子':'shoes','鞋':'shoes','戰靴':'shoes','盾牌':'shield','本斗篷':'garment'}
JOBC={'魅影追蹤者':'shadow_chaser','機械工匠':'mechanic','基因學者':'genetic','皇家禁衛隊':'royal_guard','禁咒魔導士':'arch_mage','元素支配者':'elemental_master','遊俠':'ranger','咒術士':'warlock','妖術師':'sorcerer','盧恩騎士':'rune_knight','十字斬首者':'guillotine','大主教':'arch_bishop','修羅':'sura'}
def parse(t,unk,self_='r',ctx=None):
  out=[]
  for g in re.split('；|\n',t):
    g=g.strip(' 。')
    if not g:continue
    cond=[];mul=None;gr=None
    m=re.match(r'^([DCBA])[ ：:]\s*',g)
    if m:gr='DCBA'.index(m[1])+1;g=g[m.end():]
    if gr:cond.append(f'grd>={gr}')
    trig=False
    for p in re.split(r'[，。]',g):
      p=p.strip()
      while p:
        m=re.match(r'^(?:([^\d，+]{0,3}?)(?:的)?精煉)?每\+(\d+)(?:時)?[，、 ]?',p)
        if m and (m[1] or '' ) in [''] + list(SLOT):
          s=SLOT.get(m[1]);x=f'grf("{s}")' if s else self_;mul=f'{x}/{m[2]}';p=p[m.end():];continue
        m=re.match(r'^(?:且)?([^\d，+]{0,3}?)(?:的)?(?:精煉)?\+(\d+)(?:以上)?(?:時)?(?:$|[，、 ]|(?=[^\d%秒]))',p)
        if m and (m[1] in [''] + list(SLOT)):
          s=SLOT.get(m[1]);x=f'grf("{s}")' if s else self_;cond=[c for c in cond if not re.match(re.escape(x)+'>=',c)]+[f'{x}>={m[2]}'];mul=None;p=p[m.end():];continue
        m=re.match(r'^(?:且)?(?:裝備者為)?(\S+?)(?:系列|系)?(?:可|裝備時|時|(?=可使用))[，：、]?',p)
        if m and m[1] in JOBC:
          p=('可' if m[0].endswith('可') else '')+p[m.end():];cond=[c for c in cond if 'cj.includes' not in c]+[f'cj.includes("{JOBC[m[1]]}")'];continue
        break
      if re.match(r'^(普通|物理|普通物理)(攻擊)時',p):p=re.sub(r'^(普通|物理|普通物理)攻擊時[，]?','',p)
      if not p:continue
      for e in re.split(r'(?<=[\d%秒）])、(?![^\d、]{2,12}Lv\d+)',p):
        e=re.sub(r'（遠距離觸發[^）]*）|（施展時[^）]*）|（含[^）]*）','',e)
        x=eff(e,mul,ctx)
        if x is None:
          mm=re.match(r'^(.+?)([+\-]\d+(?:\.\d+)?%?)$',e)
          if mm and re.search('[、，]',mm[1]):
            ys=[eff(q+mm[2],mul,ctx) or (eff(q+'傷害'+mm[2],mul,ctx) if '傷害' in mm[1] else None) for q in re.split('、',mm[1])]
            if all(y is not None for y in ys):x=[z for y in ys for z in y]
        if x is None:unk.append((e,g));continue
        if x:out.append((f'if({"&&".join(cond)}){{'+''.join(x)+'}') if cond else ''.join(x))
  return ' '.join(out)
