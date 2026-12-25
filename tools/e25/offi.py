# 官網／解檔的多行台版說明 → 效果程式、套裝、整理後的說明
# parse(原文, 部位) → {'js','sets':[(名稱清單,js,說明清單)],'meta':{def,w,al,lv,...},'d':說明,'unk':[看不懂的句子]}
import re,twp
from twp import eff,sk,els,EL,RC,SZ,ST
SLOT={'斗篷':'garment','披肩':'garment','鎧甲':'armor','靴子':'shoes','鞋子':'shoes','戰靴':'shoes','靴':'shoes','頭盔':'head','頭具':'head','頭飾':'head','武器':'weapon','盾牌':'shield','飾品':'acc'}
SN={k:v for k,v in SLOT.items()};SW='|'.join(sorted(SLOT,key=len,reverse=True))
STAT={'str','agi','vit','int','dex','luk','pow','sta','wis','spl','con','crt'}
def norm(t):
  t=t.replace('\u200b','').replace('％','%').replace('＋','+').replace('－','-').replace('−','-').replace('［','[').replace('］',']').replace('（','(').replace('）',')')
  t=re.sub(r'(?i)max\s?hp','MHP',t);t=re.sub(r'(?i)max\s?sp|(?<![A-Za-z])msp(?![A-Za-z])','MSP',t);t=re.sub(r'(?i)(?<![A-Za-z])mhp','MHP',t)
  t=re.sub(r'(?i)all\s?stat(e|us)\s*','ALL STATE',t);t=re.sub(r'(?i)(?<![A-Za-z])mdef','MDEF',t);t=re.sub(r'(?i)(?<![A-Za-z])cri(?![A-Za-z])','CRI',t);t=re.sub(r'(?i)c\.rate','C.RATE',t);t=re.sub(r'(?i)h\.plus','H.PLUS',t)
  t=re.sub(r'\bSP(?=[+]\d+%)','MSP',t);t=re.sub(r'MHP(、|/|，|和)\s*SP','MHP、MSP',t);t=re.sub(r'(?<=[\w%])\s*([+\-])\s+(?=\d)',r'\1',t);t=re.sub(r'(?<=[A-Z%])\s+(?=[+\-]\d)','',t)
  t=re.sub(r'ATK\s*[/，]\s*MATK','ATK、MATK',t);t=re.sub(r'P\.ATK\s*[/，]\s*S\.MATK','P.ATK、S.MATK',t)
  t=t.replace('物理和魔法','物理／魔法').replace('物理/魔法','物理／魔法').replace('物理、魔法','物理／魔法').replace('敵人','對象').replace('魔物的','對象的').replace('誘導攻擊+','誘導攻擊機率+').replace('爆擊','暴擊').replace('BOSS','首領').replace('Boss','首領').replace('傷害傷害','傷害').replace('傷害法傷害','傷害').replace('理攻擊傷害','理傷害').replace('法攻擊傷害','法傷害').replace('LV','Lv').replace('lv','Lv')
  t=re.sub(r'(?<!智)慧星','彗星',t);t=re.sub(r'(?i)(?<![A-Za-z.])atk(?![A-Za-z])','ATK',t);t=re.sub(r'(?i)(?<![A-Za-z.])matk(?![A-Za-z])','MATK',t);t=t.replace('魔法/物理','物理／魔法').replace('魔法攻擊力+','魔法傷害+').replace('物理攻擊力+','物理傷害+');t=re.sub(r'(?<=[\u4e00-\u9fff]) (?=[+\-]\d)','',t)
  t=re.sub(r'(近|遠)距離?(?:的)?/(遠|近)距離','近／遠距離',t);t=re.sub(r'近/遠距離','近／遠距離',t);t=re.sub(r'遠/近距離','近／遠距離',t)
  return t
META=[('def',r'防禦\s*[:：]\s*(\d+)'),('w',r'重量\s*[:：]\s*(\d+)'),('al',r'防具等級\s*[:：]\s*(\d+)'),('wl',r'武器等級\s*[:：]\s*(\d+)'),('lv',r'(?:要求|需求)等級\s*[:：]\s*(\d+)'),('atk',r'攻擊\s*[:：]\s*(\d+)'),('ser',r'系列\s*[:：]\s*(\S+)'),('pos',r'位置\s*[:：]\s*(\S+)'),('job',r'(?:裝備|限定職業|職業)\s*[:：]\s*(\S+)')]
SETH=re.compile(r'^(?:當)?(?:搭配|與)(.+?)(?:同時裝備)?(?:且裝備職業為(.+?))?時(?=[，,:：獲\s]|$)[，,:：]?\s*(?:獲得以下效果[:：]?)?')
# --- 條件
def cond(p,R):
  """→ (條件式清單, 倍數或 None, 剩下的字)"""
  cs=[];mul=None
  while True:
    p=re.sub(r'^依(?!照)','',p.strip(' 且，,當若'))
    m=re.match(r'^「?(.{2}?)系列」?職業裝備時',p)
    if m:cs.append({'商人':'cj.includes("merch")','服事':'cj.includes("acolyte")'}[m[1]]);p=p[m.end():];continue
    m=re.match(rf'^(?:({SW})(?:的)?)?(?:每)?(?:精煉)(?:值|度)?每\s*\+?(\d+)(?:時)?',p) or re.match(rf'^(?:({SW}))每精煉\+?(\d+)(?:時)?',p)
    if m:mul=f'({R(m[1])}/{m[2]})';p=p[m.end():];continue
    m=re.match(rf'^({SW})(?:、|與|和)({SW})(?:(?:、|與|和)({SW}))?(?:的)?精煉(?:度|值)?(?:總合|合計|總和)(每)?(?:為)?\s*\+?(\d+)(?:以上)?時',p)
    if m:
      s='('+'+'.join(R(x) for x in m.groups()[:3] if x)+')'
      if m[4]:mul=f'({s}/{m[5]})'
      else:cs.append(f'{s}>={m[5]}')
      p=p[m.end():];continue
    m=re.match(rf'^(?:({SW})(?:的)?)?精煉(?:值|度)?(?:為)?\s*\+?(\d+)(?:以上)?且?(?:時)?',p) or re.match(rf'^()\+(\d+)(?:以上)?(?:時)?(?=[，,])',p)
    if m:cs.append(f'{R(m[1])}>={m[2]}');p=p[m.end():];continue
    m=re.match(rf'^({SW})(?:的)?階級(?:為)?\s*([ABCD])(?:以上)?時',p) or re.match(rf'^({SW})([ABCD])階級時',p)
    if m:cs.append(f'ggr("{SLOT[m[1]]}")>={"DCBA".index(m[2])+1}');p=p[m.end():];continue
    m=re.match(rf'^({SW})(?:、|與|和)({SW})(?:階級)?皆為\s*([ABCD])(?:階級)?時',p)
    if m:cs+=[f'ggr("{SLOT[m[i]]}")>={"DCBA".index(m[3])+1}' for i in(1,2)];p=p[m.end():];continue
    m=re.match(r'^(?:裝備者的)?(?:(?:基本|特性)(?:屬性|素質))?((?:[A-Za-z]{3}[、/和]?)+)(?:的)?(?:總和|皆為?|總合)?(?:為)?(每)?\s*\+?(\d+)(以上)?(?:時|(?<=以上)|(?=受到|，|P\.|S\.|對))',p)
    if m and all(x.lower() in STAT for x in re.split('[、/和]',m[1]) if x):
      L=[f'st.{x.lower()}' for x in re.split('[、/和]',m[1]) if x];sm=('總和' in m[0] or '總合' in m[0])
      if m[2]:mul=f'(({"+".join(L)})/{m[3]})'
      elif sm:cs.append(f'({"+".join(L)})>={m[3]}')
      else:cs+=[f'{x}>={m[3]}' for x in L]
      p=p[m.end():];continue
    m=re.match(r'^(?:依照)?(?:Base\s?)?Lv\s?每\s?\+?(\d+)(?:級)?時?',p,re.I)
    if m:mul=f'(bl/{m[1]})';p=p[m.end():];continue
    m=re.match(r'^(?:Base\s?)?Lv\s?(\d+)\s?~\s?(?:Base\s?)?Lv\s?(\d+)時?',p,re.I)
    if m:cs+=[f'bl>={m[1]}',f'bl<={m[2]}'];p=p[m.end():];continue
    m=re.match(r'^(?:(?:Base\s?)?Lv\s?(\d+)|(\d+)\s?Lv)\s*(以上|以下)時?',p,re.I)
    if m:cs.append(f'bl{">=" if m[3]=="以上" else "<="}{m[1] or m[2]}');p=p[m.end():];continue
    m=re.match(r'^(?:技能課程的等級每|(?:依)?課程的學習等級每)\s*\+?(\d+)時?',p)
    if m:mul=f'(gsl("BA_MUSICALLESSON")/{m[1]})' if 0 else f'(max(gsl("BA_MUSICALLESSON"),gsl("DC_DANCINGLESSON"))/{m[1]})';p=p[m.end():];continue
    break
  return cs,mul,p.strip(' ，,')
# --- 補充效果
def tgt(s):
  s=re.sub(r'(對象|怪物|怪|魔物|屬性|的|型)+$','',s.strip());return s
def ex(t,mul,slot):
  V=lambda v:(f'{v}*{mul}' if mul else f'{v}')
  b=lambda n,*a:f'B("{n}",[{",".join(a)}]);'
  q=lambda s:f'"{s}"'
  t=re.sub(r'(?<=[^\d])(再|各)(?=\s*[+\-])','',t.strip());t=re.sub(r'^再|^(有)?(?=\d+%機率)','',t)
  if not t:return []
  m=re.match(r'^受到(.+?)(?:的)?(物理／魔法|物理|魔法)?(?:的)?傷害(?:的)?([+\-]\d+)%$',t)
  if m:
    w,k,v=m[1],m[2] or '物理',-int(m[3]);o=[]
    if re.match(r'^近／遠距離',w):return [b('bSubSize',q('Size_All'),V(v)),b('bLongAtkDef',V(v))]
    if w.startswith('近距離'):return [b('bSubSize',q('Size_All'),V(v)),b('bLongAtkDef',V(-v))]
    if w.startswith('遠距離'):return [b('bLongAtkDef',V(v))]
    for x in re.split('[、，/與和]',w):
      x=tgt(x)
      if x in('玩家人類','喵族'):continue
      if re.match('^(全|所有)?(全體|小|中|大)(體)?$|^全體$',x) or x in('中大','中、大'):
        for c in (['All'] if x.startswith('全') else [{'小':'Small','中':'Medium','大':'Large'}[y] for y in x if y in'小中大']):
          if '物理' in k:o.append(b('bSubSize',q('Size_'+c),V(v)))
          if '魔法' in k:o.append(b('bMagicSubSize',q('Size_'+c),V(v)))
      elif x in EL and '屬性' in w:o.append(b('bSubEle',q('Ele_'+EL[x]),V(v)))
      elif x in('全階級','所有階級'):o.append(b('bSubClass','"Class_All"',V(v)))
      elif x in('首領','首領階級'):o.append(b('bSubClass','"Class_Boss"',V(v)))
      elif x in RC:
        if RC[x]:o.append(b('bSubRace',q('RC_'+RC[x]),V(v)))
      else:return None
    return o
  m=re.match(r'^對(.+?)(?:攻擊)?的抗性([+\-]\d+)%$',t)
  if m:
    o=[]
    if '遠距離' in m[1]:return [b('bLongAtkDef',V(m[2]))]
    el='屬性' in m[1]
    for x in re.split('[、/和與]',m[1]):
      x=tgt(x)
      if x=='玩家人類':continue
      if el and x in EL:o.append(b('bSubEle',q('Ele_'+EL[x]),V(m[2])))
      elif not el and x in RC and RC[x]:o.append(b('bSubRace',q('RC_'+RC[x]),V(m[2])))
      elif x in('無',) :o.append(b('bSubEle','"Ele_Neutral"',V(m[2])))
      else:return None
    return o
  m=re.match(r'^對(.+?)(?:的)?(物理／魔法|物理|魔法)(?:的)?傷害([+\-]\d+)%$',t)
  if m:
    o=[];w=m[1];ks=[x for x in('物理','魔法') if x in m[2]];n={'E':('bAddEle','bMagicAddEle'),'S':('bAddSize','bMagicAddSize'),'R':('bAddRace','bMagicAddRace'),'C':('bAddClass','bMagicAddClass')}
    ele='屬性' in w
    for x in re.split('[、/，和與]',w):
      x=re.sub('^對','',x);y=tgt(x)
      if y in('玩家人類',):continue
      if ele and y in EL:T='E','Ele_'+EL[y]
      elif re.match('^(全體|小|中|大)(體)?$',y):T='S','Size_'+('All' if y[0]=='全' else SZ[y[0]])
      elif '階級' in x:T='C','Class_'+('All' if '全' in x or '所有' in x else 'Normal' if '一般' in x else 'Boss')
      elif y=='首領':T='C','Class_Boss'
      elif y in RC and RC[y]:T='R','RC_'+RC[y]
      else:return None
      o+=[b(n[T[0]][0 if k=='物理' else 1],q(T[1]),V(m[3])) for k in ks]
    return o
  m=re.match(r'^無視(.+?)(?:對象)?(?:的)?(物理／魔法|物理|魔法)(防禦|抵抗)力?\+?(\d+)%$',t)
  if m:
    o=[]
    for k in('物理','魔法'):
      if k not in m[2]:continue
      mg=k=='魔法'
      if m[3]=='抵抗':o.append(b('bIgnoreMResRaceRate' if mg else 'bIgnoreResRaceRate','"RC_All"',V(m[4])));continue
      for x in re.split('[、/和與]',m[1]):
        y=tgt(x)
        if '階級' in x:o.append(b('bIgnoreMdefClassRate' if mg else 'bIgnoreDefClassRate',q('Class_'+('All' if '全' in x else 'Boss')),V(m[4])))
        elif y in RC and RC[y]:o.append(b('bIgnoreMdefRaceRate' if mg else 'bIgnoreDefRaceRate',q('RC_'+RC[y]),V(m[4])))
        else:return None
    return o
  m=re.match(r'^(近／遠距離物理傷害|近距離物理傷害|遠距離物理傷害)、全屬性魔法傷害([+\-]\d+)%$',t)
  if m:return ex(m[1]+m[2]+'%',mul,slot)+[b('bMagicAtkEle','"Ele_All"',V(m[2]))]
  m=re.match(r'^(近／遠距離|近距離|遠距離)(?:物理)?(?:傷害|攻擊力)([+\-]\d+)%$',t)
  if m:return ([b('bShortAtkRate',V(m[2]))] if '近' in m[1] else [])+([b('bLongAtkRate',V(m[2]))] if '遠' in m[1] else [])
  m=re.match(r'^(.+?)屬性魔法傷害([+\-]\d+)%$',t)
  if m:
    L=[re.sub('屬性$','',x) for x in re.split('[、/和，]',m[1])]
    if all(x in EL for x in L):return [b('bMagicAtkEle',q('Ele_'+EL[x]),V(m[2])) for x in L]
  m=re.match(r'^(?:對象)?(?:擊殺魔物(?:後)?(?:取得|獲得)?(?:的)?|打怪|從怪物獲得的)經驗值([+\-]\d+)%$',t)
  if m:return [b('bExpAddRace','"RC_All"',V(m[1]))]
  m=re.match(r'^完全迴避\+(\d+)$',t)
  if m:return [b('bFlee2',V(m[1]))]
  m=re.match(r'^使(?:攻擊)?對象陷入(?:冰凍|冷凍)狀態的機率再?\+(\d+)%$',t)
  if m:return [b('bAddEffWhenHit','"Eff_Freeze"',str(int(m[1])*100))]
  if re.match(r'^(卸下|卸除|解除).*|^受到「?朔月腳',t):return []
  m=re.match(r'^針對「戰死者之墓」地圖的對象的物理／魔法攻擊(?:增加|\+)(\d+)%$',t)
  if m:return [b('bMapAtk','"bios"',m[1]),b('bMapMatk','"bios"',m[1])]
  if '朔月腳' in t:return []
  m=re.match(r'^受到近距離物理攻擊的傷害反射(\d+)%$',t)
  if m:return [b('bShortWeaponDamageReturn',m[1])]
  m=re.match(r'^治癒系技能治癒量\+(\d+)%$',t)
  if m:return [b('bHealPower',V(m[1]))]
  m=re.match(r'^追加(\d+)%機率使對象陷入冰凍狀態$',t)
  if m:return [b('bAddEffWhenHit','"Eff_Freeze"',str(int(m[1])*100))]
  m=re.match(r'^取消武器大小懲罰$',t)
  if m:return [b('bNoSizeFix')]
  if t=='移動速度增加':return [b('bSpeedRate','25')]
  m=re.match(r'^全特性(?:素質|屬性)\+(\d+)$',t)
  if m:return [b('bAllTraitStats',V(m[1]))]
  m=re.match(r'^受到(?:的)?治癒量([+\-]\d+)%$',t)
  if m:return [b('bHealPower2',V(m[1]))]
  m=re.match(r'^治癒與恢復系列道具效果\+(\d+)%$',t)
  if m:return [b('bAddItemHealRate',V(m[1]))]
  m=re.match(r'^(?:技能)?SP消耗量?([+\-]\d+)%$|^使用技能時SP消耗量([+\-]\d+)%$',t)
  if m:return [b('bUseSPrate',V(m[1] or m[2]))]
  m=re.match(r'^技能後延遲[+]?(-?\d+)%$',t)
  if m:return [b('bDelayrate',V(m[1] if m[1][0]=='-' or '+' in t else '-'+m[1]))]
  m=re.match(r'^攻擊速度增加\s*\(攻擊後延遲-(\d+)%\)?',t) or re.match(r'^攻擊後延遲-(\d+)%\)?$',t)
  if m:return [b('bAspdRate',V(m[1]))]
  m=re.match(r'^(.+?)的?(?:技能)?(?:冷卻|CD)(?:時間)?\s*([+\-])(\d+(?:\.\d+)?)秒$',t)
  if m:
    o=[]
    for s in re.split('[、，與/]',m[1]):
      c=sk(re.sub('技能$','',s))
      if not c:return None
      o+=[b('bSkillCooldown',q(e),V(m[2]+str(int(round(float(m[3])*1000))))) for e in c]
    return o
  m=re.match(r'^(.+?)的?詠唱時間([+\-]\d+)%$',t)
  if m and sk(m[1]):return [b('bVariableCastrate',q(sk(m[1])[0]),V(m[2]))]
  m=re.match(r'^(.+?)固定詠唱([+\-])(\d+(?:\.\d+)?)秒$',t)
  if m and sk(m[1]):return [b('bSkillFixedCast',q(sk(m[1])[0]),V(m[2]+str(int(float(m[3])*1000))))]
  m=re.match(r'^(.+?)SP-(\d+)%$',t)
  if m and sk(m[1]):return [b('bSkillUseSPrate',q(sk(m[1])[0]),V(m[2]))]
  m=re.match(r'^(?:不會|自身不會)陷入(.+?)(?:狀態)?$',t)
  if m:
    M={'冰凍':'Freeze','石化':'Stone','暈眩':'Stun','睡眠':'Sleep','詛咒':'Curse'};L=[x for x in re.split('、',m[1])]
    if all(x in M for x in L):return [b('bResEff',q('Eff_'+M[x]),'10000') for x in L]
  if re.match('^(鎧甲|裝備|武器)?(不會|不可|不)(受到損壞|受損|損壞|破壞|會損壞|會受損|被破壞)$',t) or t in('不可破壞','不會破壞','不會損壞'):return [f'B("bUnbreakable{dict(armor="Armor",garment="Garment",shoes="Shoes",head="Helm",shield="Shield",weapon="Weapon").get(slot,"Armor")}",[]);']
  m=re.match(r'^(?:可使用|可以使用)(?:技能)?(.+)$',t)
  if m:
    o=[]
    for s in re.split('[、]',m[1].replace('「','').replace('」','')):
      x=re.match(r'^(.+?)\s*(?:Lv\.?\s?(\d+)|(\d+)\s?Lv)?$',s.strip())
      if not x or not sk(x[1]):return None
      o.append(f'B(\'skill\',["{sk(x[1])[0]}",{x[2] or x[3] or 1}]);')
    return o
  m=re.match(r'^對(.+?)的?(物理|魔法)?傷害([+\-]\d+)%$',t)
  if m and m[2] is None and re.search('階級|種族|屬性|體型',m[1]):return ex(f'對{m[1]}物理／魔法傷害{m[3]}%',mul,slot)
  return None
CH=lambda s:{'高':10,'很高':15,'中':5,'低':3,'一定':5,'很低':1}.get(s,5)
def proc(p,mode,slot,extra=''):
  """機率觸發。mode: atk/mag/hit"""
  o=[];p=p.strip(' ，,')
  B1={'atk':'bAutoSpell','mag':'bAutoSpell','hit':'bAutoSpellWhenHit'}[mode]
  m=re.match(r'^(?:以|有)?(?:(\d+)%(?:的)?(?:有)?(?:機率)?|(很高|高|很低|低|一定)?機率(?:\((\d+)[%％]\))?)(?:對對象|對自己|對自身|在|，|觸發|發動|施放|使(?:攻擊)?對象|自動)*(.+)$',p)
  if not m:return None
  r=int(m[1] or m[3] or CH(m[2]));x=m[4].strip(' 「」')
  s=re.match(r'^陷入(冰凍|冷凍|石化|暈眩|睡眠|詛咒|天使之怒)狀態',x)
  if s:
    E={'冰凍':'Freeze','冷凍':'Freeze','石化':'Stone','暈眩':'Stun','睡眠':'Sleep','詛咒':'Curse'}.get(s[1])
    if not E:return []
    return [f'B("{"bAddEffWhenHit" if mode=="hit" else "bAddEff"}",["Eff_{E}",{r*100}]);']
  m=re.match(r'^吸收傷害的(\d+)%作為(HP|SP)$',x) or re.match(r'^將?傷害的(\d+)%吸收為\s?(HP|SP)$',x)
  if m:return [f'B("b{m[2]}DrainRate",[{r*10},{m[1]}]);']
  o=[]
  for s in re.split('、',x.replace('「','').replace('」','')):
    y=re.match(r'^(.+?)\s*(?:Lv\.?\s?(\d+)|(\d+)\s?Lv)?$',s.strip())
    if not y or not sk(y[1]):return None
    o.append(f'B("{B1}",["{sk(y[1])[0]}",{y[2] or y[3] or 1},{r*10}]);')
  return o
def sentence(s,R,slot,unk,preC=(),preM=None):
  """一句 → js"""
  out=[];cs=list(preC);mul=preM;s=re.sub(r'\s+','',s) if 0 else s.strip();raw=s
  s=re.sub(r'(?<=\d)以上且(?=近|遠|物|魔)','以上時，',s)
  parts=[];d=0;c=''
  for ch in s:
    if ch=='(':d+=1
    if ch==')':d-=1
    if ch in'，,；;' and d==0:parts.append(c);c=''
    else:c+=ch
  parts.append(c);i=0;own=False
  while i<len(parts):
    p=parts[i].strip();i+=1
    if not p:continue
    c2,m2,p=cond(p,R)
    if c2 or m2:
      if not own:cs=list(preC) if not any(c[:c.index('>') if '>' in c else 3]==x[:x.index('>') if '>' in x else 3] for c in c2 for x in preC) else [];own=True
      for c in c2:cs=[x for x in cs if x.split('>=')[0]!=c.split('>=')[0]]+[c]
      mul=m2
    if not p:continue
    C=lambda L:(f'if({"&&".join(cs)}){{{"".join(L)}}}' if cs else ''.join(L)) if L else ''
    # 觸發
    m=re.match(r'^(?:(?:一般)?(近距離|遠距離|近／遠距離)?(?:一般)?(物理或魔法|物理／魔法|物理|近距物理|魔法)攻擊時|受到物理攻擊時)',p)
    if m or re.match(r'^(以|有)?\d+%(的)?(有)?機率',p) and re.search('持續|秒內|陷入|吸收',p):
      hit=p.startswith('受到');mode='hit' if hit else ('mag' if m and '魔法' in (m[2] or '') and '物理' not in (m[2] or '') else 'atk');both=bool(m and m[2] and '物理' in m[2] and '魔法' in m[2]);nx=next((j for j in range(i,len(parts)) if re.match(r'^\s*(?:一般)?(近距離|遠距離)?(物理|魔法)攻擊時',parts[j])),len(parts));rest='，'.join([p[m.end():] if m else p]+parts[i:nx]).strip('，, ')
      # 持續秒數增益
      y=re.search(r'^(.*?)(?:持續)?(\d+)秒內?[，,]?(?:時間)?(.*)$',rest)
      if y and re.search(r'機率',y[1]) and '每' not in y[1]:
        r=re.search(r'(\d+)%',y[1]);r=int(r[1]) if r else 3;L=[]
        for e in split_eff(y[3]):
          z=ex(e,None,slot) or eff(e)
          if z is None:
            if not re.search('消耗|變身',e):unk.append((e,raw))
            continue
          L+=z
        if L:
          code=''.join(L).replace("'",'"')
          out.append(C([f"B('abon',[\"{k}\",{r*10},{int(y[2])*1000},'{code}']);" for k in (['hit','mag'] if both else [{'atk':'hit','hit':'hurt'}.get(mode,mode)])]))
        i=nx;continue
      y=re.search(r'(?:以)?(\d+)%(?:的)?機率(?:在)?每(?:(\d+(?:\.\d+)?))?秒(?:恢復)?(.*)$',rest)
      if y and re.search('HP|SP',y[3]):
        L=[]
        a=re.search(r'(\d+)\s?HP|HP恢復(\d+)',y[3]);b_=re.search(r'(\d+)\s?SP|SP恢復(\d+)',y[3])
        if a:L.append(f'B("bHPRegenRate",[{a[1] or a[2]},1000]);')
        if b_:L.append(f'B("bSPRegenRate",[{b_[1] or b_[2]},1000]);')
        out.append(C([f"B('abon',[\"{'hit' if mode=='atk' else 'hurt' if mode=='hit' else mode}\",{int(y[1])*10},5000,'{''.join(L)}']);"]));i=nx;continue
      seg=rest.split('，') if rest else [];ok=[]
      if '使受到對象的物理' in rest:pass
      for g in seg:
        z=proc(g,mode,slot)
        if z is None:
          z=ex(g,mul,slot) or eff(g,mul)
        if z is None:
          if g:unk.append((g,raw))
        else:ok+=z
      out.append(C(ok));i=nx;continue
    for e in split_eff(p):
      z=ex(e,mul,slot)
      if z is None:z=eff(e,mul,{'ub':dict(armor='Armor',garment='Garment',shoes='Shoes',head='Helm',shield='Shield',weapon='Weapon').get(slot,'Armor')})
      if z is None:unk.append((e,raw));continue
      out.append(C(z))
  return ' '.join(x for x in out if x)
def split_eff(p):
  """『A、B+3%』共用數值；『A+3、B+5』分開"""
  p=re.sub(r'\((?!攻擊後延遲)[^()]*\)','',p.strip(' 。.'))
  L=re.split(r'(?<=[\d%秒)])[、，,；](?!\d*階)',p);o=[]
  for x in L:
    x=x.strip()
    if not x:continue
    if o and re.match('^可(以)?使用',o[-1]) and re.match(r'^[^\d+%\-]+Lv\.?\s?\d+$',x):o[-1]+='、'+x;continue
    m=re.match(r'^(.+?)(再)?([+\-]\d+(?:\.\d+)?(?:%|秒)?)$',x)
    if m and '、' in m[1] and not re.match('^(對|受到|無視)',m[1]):
      n,v=m[1],m[3];X=n.split('、')
      if all(re.match(r'^[A-Za-z.]+( STATE)?$',y) for y in X) and v.endswith('%'):o+=[y+v for y in X];continue
      if any(re.search(r'物理傷害$|魔法傷害$|暴擊傷害$|延遲$|詠唱$',y) for y in X[:-1]):
        o+=[y+v for y in X];continue
    o.append(x)
  return o
NOTE=re.compile(r'^(※|此道具|不可與|可用「|可以使用「|可使用洛奇|利用.*附加|不適用|可至|「※|無法|可以附加|初始道具)|裝備道具將|兌換|改造裝置')
def parse(txt,slot,slotof=None):
  t=norm(txt);unk=[];meta={};sets=[];desc=[]
  for k,p in META:
    m=re.search(p,t)
    if m:meta[k]=int(m[1]) if m[1].isdigit() else m[1]
  L=[]
  for l in t.split('\n'):
    l=l.strip()
    if re.match(r'^-\s*[^\d%]',l):continue
    l=re.sub(r'^\+\s+','',l)
    if not l or re.match(r'^-{3,}|^=+',l):continue
    if re.match(r'^(系列|位置|重量|防具等級|武器等級|要求等級|需求等級|裝備\s*[:：]|限定職業|武器\s*[:：]|攻擊\s*[:：]|防禦\s*[:：])',l):break
    L.append(l)
  body='\n'.join(L);body=re.sub(r'(?<!^)\s*(?=\[[DCBA]\s?(?:階級|等級)\])','\n',body)
  main=[];cur=None;grade=0;lc=[],None;buf='';sj=''
  def RR(self_slot):
    return (lambda s:f'grf("{SLOT[s]}")' if s else f'grf("{self_slot}")')
  Rm=lambda s:(f'grf("{SLOT[s]}")' if s and SLOT[s]!=slot else 'r')
  Rs=lambda s:(f'grf("{SLOT[s]}")' if s else (f'grf("{slot}")' if slot!='acc' else 'r'))
  S=[]  # 句子
  for l in body.split('\n'):
    for k,x in enumerate(re.split(r'(?<=[。])',l)):
      x=x.strip()
      if not x:continue
      head=re.match(r'^\[|^(?:當)?(?:搭配|與.+同時裝備)',x)
      if buf and head:S.append(buf);buf=''
      buf+=('' if not buf or buf.endswith(('，',',')) else '，')+x if buf else x
      if x.endswith(('。','；',';')) or re.match(r'^\[.*\]$',x):S.append(buf);buf=''
  if buf:S.append(buf)
  started=False;pers=([],None)
  # 為了保留「單獨一行條件」：檢查原文哪些行是純條件
  only=set()
  for l in body.split('\n'):
    if re.search(r'時[，,]?$',l) and not re.match(r'^(?:當)?(搭配|與|物理|魔法|受到|一般)',l):only.add(l.rstrip('，,'))
  for s in S:
    s0=s;s=s.strip()
    if re.match(r'^\[?各階級追加能力',s):grade=0;cur=None;pers=([],None);desc.append('[各階級追加能力]');s=re.sub(r'^\[?各階級追加能力\]?','',s)
    m=re.match(r'^\[\s?([DCBA])\s?(?:階級|等級)\]\s*',s)
    if m:grade='DCBA'.index(m[1])+1;cur=None;pers=([],None);s=s[m.end():]
    if not s.strip('。 '):continue
    if NOTE.search(s):desc.append(s0);continue
    m=SETH.match(s)
    if m and not re.match('^與',s) or m and '同時裝備' in s:
      nm=[x for x in re.split(r'」?(?:、|和|與)「?',re.sub(r'\[\d\]','',m[1]).strip('「」 ')) if x];nm=[x.strip('「」 ') for x in nm]
      if m[2]:nm.append('@'+m[2])
      cur=[nm,'',[]];sets.append(cur);pers=([],None);s=s[m.end():]
      s1=s0
    else:s1=s0
    pre=[f'grd>={grade}'] if grade else []
    R=Rs if cur is not None else Rm
    if cur is not None and slotof:
      for x in cur[0]:
        z=slotof(x)
        if z and z!='acc':s=re.sub(re.escape(x)+r'(?=的?(精煉|階級))',{'head':'頭盔','armor':'鎧甲','garment':'披肩','shoes':'鞋子','shield':'盾牌','weapon':'武器'}[z],s)
    c,mu,rest=cond(s.split('，')[0].split(',')[0],R)
    fresh=bool(c or mu);st=all('st.' in x for x in c) and not mu
    if fresh and not (st and pers[0] and 'st.' not in pers[0][0]):pers=([],None)
    js=sentence(s.rstrip('。；;'),R,slot,unk,pre+pers[0],pers[1])
    if fresh and not rest:
      # 純條件開頭：原文是否獨立一行
      h=re.split('[，,]',s)[0]
      if any(o==h or o.endswith(h) for o in only):pers=(pers[0]+c if st else c,mu)
    if cur is not None:cur[1]+=' '+js;cur[2].append(s.strip('。 '))
    else:sj+=' '+js
    desc.append(s1)
  if grade:pass
  return {'js':re.sub(' +',' ',sj).strip(),'sets':[(a,re.sub(' +',' ',b).strip(),d) for a,b,d in sets],'meta':meta,'d':desc,'unk':unk}
if __name__=='__main__':
  import sys,json
  T=json.load(open('/home/claude/web/tune.json'))
  for p in T:
    n=re.sub(r'\[\d\]|\s','',p[0])
    if n in sys.argv[1:]:
      r=parse(p[1],{'頭具':'head','鎧甲':'armor','鞋子':'shoes','披肩':'garment','披肩類':'garment'}.get((re.search(r'系列\s*[:：]\s*(\S+)',p[1]) or [0,''])[1],'acc'))
      print('##',n,r['meta']);print(r['js']);[print('  *',a,'=>',b) for a,b,_ in r['sets']];print('  !!',r['unk'])
