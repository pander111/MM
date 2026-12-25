# 第 6 批（v585）：英雄武器-LT、時間裂縫武器、戰魂頭盔、塔諾斯頭盔、霸肋門德戒指、外袍、第 5 批留下的一般版和附魔
# 來源：官網 215581、218260、216382、145324、216458、216522、216854、217224、218411～218417、205519；官網活動 ACT_20240129；巴哈解檔（web/tw.json）；仙境全書（web/ntome）；幻想廳
import sys,re,json;sys.path.insert(0,'/home/claude/mm/tools/e25')
from lib import *;import offi,twp
from twp import sk
W='/home/claude/web/';TW=json.load(open(W+'tw.json'));H=have();BY={}
for k,(n,t) in H.items():BY.setdefault(n,k)
EN=json.load(open('/tmp/en.json'));EB={re.sub(r'[\s\u200b]','',n):k for k,n in EN.items()}
twp.AL.update({'飛刀-旋轉':'飛刀 - 旋轉','飛刀-曲折':'飛刀 - 曲折','斧頭使用熟練度':'斧頭和單手劍使用熟練度'})
E={'items':{},'eq':{},'cj':{},'combo':[],'qr':[],'tk':[],'dr':[],'sh':[],'tune':[],'xadd':{},'roi':{},'dsc':{},'nm':{},'gift':{},'loc':{},'npc':{},'enfix':{},'xen':{'en':{},'x':{}}}
U=[];B3={'knight','crusader','wizard','sage','hunter','priest','monk','smith','alchemist','assassin','rogue','bard','dancer'}
SN={'armor':'鎧甲','shoes':'鞋子','garment':'披肩','head':'頭具','acc':'飾品'}
WN={'dagger':'短劍','sword':'單手劍','two':'雙手劍','spear':'矛','axe':'斧','mace':'鈍器','staff':'杖','bow':'弓','knuckle':'拳套','instrument':'樂器','whip':'鞭子','book':'書','katar':'拳刃','gun':'槍','huuma':'風魔飛鏢'}
def lines(t):
  """官網一行式說明 → 多行"""
  import unicodedata;t=re.sub(r'\s+',' ',unicodedata.normalize('NFC',t).replace('\u200b','')).strip();t=re.sub('羅.破凰擊','羅剎破凰擊',t);t=re.sub('雷光.傷害','雷光彈傷害',t);t=re.sub('爆氣散.、','爆氣散彈、',t)
  for a,b in (('ATK，MATK','ATK、MATK'),('POW，SPL','POW、SPL'),('P.ATK，S.MATK','P.ATK、S.MATK'),('SPL+2, ','SPL+2、'),('魔法傷害法傷害','魔法傷害'),('物理攻擊力','物理傷害'),('。]','。'),('慧星','彗星'),('加農砲攻擊/放逐攻擊的','加農砲攻擊、放逐攻擊'),('MHP/MSP','MHP、MSP'),('羅刹','羅剎'),('地牛翻身和重力原野傷害各','地牛翻身、重力原野傷害'),('的物理傷害+15%、P.ATK','的物理傷害+15%，P.ATK')):t=t.replace(a,b)
  t=re.sub(r'(?<=[\d%])\s+(?=精煉[每+])','。\n',t);t=re.sub(r'(?<=ATK\+5%)\s+(?=210LV)','。\n',t);t=re.sub(r'(?<=[。\]])\s*','\n',t);t=re.sub(r'\[([DCBA])等級\]',r'[\1階級]',t);t=re.sub(r'(?<=不可破壞)\s','。\n',t)
  t=re.sub(r'(?<=階級\])\s*\n','',t);t=re.sub(r'(?m)^(當)?(搭配)?(銳風劍、)?英雄戰靴-LT時',lambda m:'搭配'+(m[3] or '')+'英雄戰靴-LT時',t);t=re.sub(r'\s*(系列 ?:)',r'\n\1',t)
  return re.sub(r'\n+','\n',t).strip()
def body(ds):return '\n'.join(x.strip() for x in ds if x.strip())
def unk(n,r):
  u=[x[0] for x in r['unk'] if re.search(r'\d',x[0])]
  if u:U.append((n,u))
def tail(e,note,src):
  if e['slot']=='weapon':L=['_',f"系列 : {('單手' if e['wc'] in('spear','axe','staff') and not e.get('two') else '雙手' if e['wc'] in('spear','axe','staff') else '')+WN[e['wc']]} 攻擊 : {e['atk']}"+(f"（MATK {e['matk']}）" if e.get('matk') else ''),f"重量 : {e['w']}",f"武器等級 : {e['wl']}",f"要求等級 : {e['lv']}"]
  else:L=['_',f"系列 : {SN[e['slot']]} 防禦 : {e['def']}"]+([f"位置 : {e.pop('_pos')}"] if e.get('_pos') else [])+[f"重量 : {e['w']}"]+([f"防具等級 : {e['al']}"] if e.get('al') else [])+[f"要求等級 : {e['lv']}"]
  return '\n'.join(L+([note] if note else [])+['來源：'+src])
TRIM=re.compile(r'\d|可使用|不會|不可|習得')
def clean(txt):
  L=[re.sub(r'\^[0-9a-fA-F]{6}','',x).strip() for x in txt.split('\n')]
  i=next((i for i,x in enumerate(L) if re.match(r'^系列',x)),len(L));A=L[:i]
  A=[x for x in A if x and x!='_' and '升級。' not in x and '可升級武器' not in x and not x.startswith('去找')]
  while A and not TRIM.search(A[0]):A.pop(0)
  return A
def weapon(i,n,txt,src,ser,note='',**o):
  k=f'i{i}';e=eq(i,n,'',src,ser);e.update(o);D=clean(txt);r=offi.parse('\n'.join(D),'weapon');js=r['js']
  m=re.search(r'(?<!\{)B\("bMatk",\[\+?(\d+)\]\);\s*',js)
  if m and js.find('if(')not in range(0,m.start()) :e['matk']=int(m[1]);js=js[:m.start()]+js[m.end():]
  elif not e.get('matk'):e.pop('matk',None)
  if e['slot']=='weapon' and ser!='時間裂縫' and e.get('lv',0)>=190 and set(e.get('jobs',[]))<=B3:e['j3']=1
  unk(n,r);e['d']=body(D)+'\n'+tail(e,note,src);E['eq'][k]=e;E['cj'][k]=js.strip();BY[n]=k;return r
def tune(f,t,g,kind='w',ms=None,mn=9):
  s=('i1000430','i1000431','i1000432') if kind=='w' else ('i1000434','i1000435')
  for (a,d,m),st in zip(ms,s):E['tune'].append({'f':f,'t':t,'min':mn,'dr':d,'m':m+[[st,100]],'g':f'{g}（{a}）'})
# ---- 英雄武器-LT
HM=[('下級',-5,[['i25786',50],['i25787',100]]),('中級',-1,[['i25786',150],['i25787',300]]),('上級',1,[['i25786',150],['i25787',300],['strorb',1]])]
T=open(W+'en/215581.txt').read();T=T[T.index('裝備說明'):T.index('注意事項')]
ROW={a:b for a,b in re.findall(r'\n\|\s+(\S+-LT)\s*\|\s*([^\n]+)',T)};print('英雄',len(ROW))
IDS={'水晶之淚魔杖':640028,'棘刺劍':510041,'水精靈保庇長矛':530019,'聖殿審判錘':590030,'紅蓮劍':500039,'英雄魔杖':550045,'復仇者戰斧':620015,'火龍穿心神弓':700046,'龍紋巨劍':600024,'雷虎拳套':560027,'戰慄拳刃':610033,'貝殼壺笛':570027,'倒鉤尖銳鞭':580027,'流星前鋒錘':590034,'納西斯弓':700049,'石板靈劍':500040,'鋼鐵魔杖':640027,'寒氣晶鑽之杖':550046,'聖光劍':500038,'驅魔錄':540035,'斬魔劍':600023,'刀鋒卡塔拳刃':610034,'魔導劍':510040,'英雄拳套':560026,'量子靈魂石':550068,'喵喵狐尾草':550067,'日月神錄':540048,'地獄黑光格林機槍':830012,'紅玫瑰左輪手槍':800013,'風魔飛鏢之清明':650024,'槍王靈魂來福槍':810009,'魔鬼交易霰彈槍':820007,'黃金榴彈發射器':840008,'霧露劍':510060,'超幸運祝福短劍':510072,'嚮往自由手杖':550082}
XT={'神話納西斯弓':' if(r>=11){B("bWeaponDamageRate",["W_BOW",15]);}'}
SHOP=dict(sell=35000,buy=140000)
for i,n,p in((700013,'神話納西斯弓',290000),(510070,'超幸運祝福短劍',140000),(550080,'嚮往自由手杖',140000)):
  r=weapon(i,n,TW[str(i)][2].split('還在為')[0],'三轉裝備商人','',buy=p,sell=p//4);k=f'i{i}';E['eq'][k].pop('ser');E['sh'].append(k)
  E['cj'][k]+=XT.get(n,'')
  for ns,js,ds in r['sets']:
    b={'神話英雄戰靴':'i22238','古代英雄戰靴':'i22171','古代英雄戰靴下魔法攻擊':'i22171'}.get(ns[0]);print(n,ns,js)
    if n=='神話納西斯弓':E['combo'].append({'i':[k,'i22238'],'js':js,'d':ds})
E['combo']+=[{'i':['i510070','i22171'],'js':'B(\'abon\',["mag",50,7000,\'B("bStr",[20]);B("bAtkRate",[15]);\']);','d':['魔法攻擊時，有機率 7 秒內 STR+20、ATK+15%（機率暫定 5%）']},{'i':['i550080','i22171'],'js':'B(\'abon\',["mag",50,7000,\'B("bInt",[20]);B("bMatkRate",[15]);\']);','d':['魔法攻擊時，有機率 7 秒內 INT+20、MATK+15%（機率暫定 5%）']}]
JF={'斬魔劍':' if(r>=9){B("bAutoSpell",["RK_SONICWAVE",max(2,gsl("RK_SONICWAVE")),150]);}','驅魔錄':' if(r>=11){B("bAutoSpell",["AB_JUDEX",max(5,gsl("AB_JUDEX")),100]);}','量子靈魂石':' if(r>=11){B(\'abon\',["mag",100,9500,\'B("bSPRegenRate",[230,500]);\']);}'}
for n,t in ROW.items():
  n=n[:-3];base=BY.get('神話'+n) or BY.get(n)
  if n in('英雄戰靴',):continue
  if n=='王室名弓':tune('i700018','i700045',n,'w',HM);continue
  assert base,n
  bn=re.sub(r'\[\d\]$','',H[base][0] if base in H else E['eq'][base]['n']);txt=lines(t)
  if n=='霧露劍':txt=re.sub(r'(?s)搭配銳風劍時.*?(?=\[各階級追加能力\])','',txt)
  k=f'i{IDS[n]}';r=weapon(IDS[n],n+'-LT',txt,f'「附魔」分頁 → 裝備改造（+9 以上的{bn}）','改良型 LT');tune(base,k,n,'w',HM);E['cj'][k]+=JF.get(n,'')
  if n=='槍王靈魂來福槍':E['cj'][k]=E['cj'][k].replace('["HW_NAPALMVULCAN",1,','["HW_NAPALMVULCAN",5,')
  for ns,js,ds in r['sets']:
    if ns==['英雄戰靴-LT']:E['combo'].append({'i':[k,'i470094'],'js':js,'d':ds})
    else:U.append((n,ns))
# 英雄戰靴-LT：防具只有下級、中級
tune('i22238','i470094','英雄戰靴','a',HM[:2])
# 霧露劍-LT＋銳風劍（左手）
s='.@r = grf("weapon") + grf("shield"); ';kk=['i510060','i28763']
E['combo']+=[{'i':kk,'js':s+'if (bl>=210) { B("bPow",[2]); B("bPAtk",[1]); } B("bAtkRate",[4*(.@r/5)]); if (.@r>=14) { B("bSkillAtk",["KO_JYUMONJIKIRI",35]); B("bSkillCooldown",["KO_JYUMONJIKIRI",-2000]); } if (.@r>=16) { B(\'skill\',["OB_ZANGETSU",gsl("KG_KAGEHUMI")]); B(\'skill\',["KG_KAGEHUMI",gsl("OB_ZANGETSU")]); B("bAddEle",["Ele_All",15]); } if (.@r>=18) B("bSkillAtk",["KO_JYUMONJIKIRI",25]); if (.@r>=20) B("bAddSize",["Size_All",15]);','d':['Lv210 以上時，POW+2、P.ATK+1','精煉值總和每 +5，ATK+4%','精煉值總和 14 以上時，幽冥十字斬傷害+35%、冷卻時間-2秒','精煉值總和 16 以上時，踏影和變形的上弦月互相習得相同等級，對全屬性對象的物理傷害+15%','精煉值總和 18 以上時，幽冥十字斬傷害再+25%','精煉值總和 20 以上時，對全體型對象的物理傷害+15%']},{'i':kk+['i470094'],'js':'B("bAtkRate",[10]); B("bPAtk",[2]);','d':['ATK+10%、P.ATK+2']}]
E['eq']['i510060']['d']='主要能力要和銳風劍（左手）一起裝備才有，看下面的套裝。\n[各階級追加能力]\n'+E['eq']['i510060']['d']
# ---- 時間裂縫武器
SRC='四轉裝備兌換員（兌換券 300 張）'
TJ={550152:['super_novice'],550155:['soul_linker','soul_reaper'],700108:['hunter'],28785:['rogue'],500107:['alchemist'],510165:['assassin'],510166:['assassin'],510172:['kagerou','oboro'],28789:['kagerou','oboro'],540094:['star_emperor','star_gladiator'],550159:['summoner'],620043:['smith'],800042:['rebellion']}
CR={'終極初學者':'i400545','契靈士':'i400544','風鷹狩獵者':'i400539','深淵追跡者':'i400534','生命締造者':'i400532','十字影武':'i400533','流浪忍者&疾風忍者':'i400541','天帝':'i400543','魂靈師':'i400546','機甲神匠':'i400531','夜行使':'i400542'}
NAMEFIX={28789:('時間裂縫暗黑匕首(A)','影武匕首','暗黑匕首'),510172:('時間裂縫暗黑匕首(B)','影武匕首','暗黑匕首')}
TS={}
for i,j in TJ.items():
  v=TW[str(i)];n=re.sub(r'\s*\[\d\].*$','',v[0]).strip();t0=v[2].replace('風暴再+15%','風暴傷害再+15%').replace('傷害+25，','傷害+25%，').replace('自全屬性敵人','受到全屬性敵人');t='\n'.join(re.sub(r'^\+\s','',x) for x in t0.split('\n') if not re.match(r'^-\s',x))
  if i in NAMEFIX:n=NAMEFIX[i][0];t=t.replace(NAMEFIX[i][1],NAMEFIX[i][2])
  D=clean(t);main=[];S_=[];gr=0
  for x in D:
    if re.search('才[能可]發揮|不適用時間裂縫',x):continue
    if x.startswith('[各階級'):gr=1
    if not gr and (S_ or re.match(r'^(當)?搭配|^裝備的|^左手裝備|^需搭配',x)):S_.append(x)
    else:main.append(x)
  TS[i]=(n,S_);fx={}
  if i in(550152,550155,550159,500107,28785,540094,620043,800042,700108):pass
  weapon(i,n,'\n'.join(main),SRC,'時間裂縫',slots=EQ[i].get('Slots',2) if i in EQ else 2,jobs=j,j4=1);E['tk'].append(f'i{i}')
new=[f'i{i}' for i in TJ]
for i in (28789,510172,510165,510166):pass
CB=[c for c in combos(new,extra=new+list(CR.values()))]
print('時間裂縫 套裝',[c['i'] for c in CB])
for c in CB:
  w=next(int(x[1:]) for x in c['i'] if x[1:].isdigit() and int(x[1:]) in TS and TS[int(x[1:])][1]);S_=TS[w][1]
  pair=[x for x in c['i'] if x in new];cr=len(c['i'])>len(pair)
  if len(pair)==2:
    a=[x for x in S_ if not re.match(r'^搭配|^裝備的|^需搭配',x)];b=[x for x in S_ if re.match(r'^搭配|^裝備的',x)];S2=b if cr else a
  else:S2=S_
  c['d']=[x.strip('。，, ') for x in S2]
  c['js']=c['js'].replace('B("bAtkRate",[.@sum]); B("bBaseAtk",[25*.@sum]);','B("bAtkRate",[.@sum/3]); B("bBaseAtk",[25*(.@sum/3)]);').replace('if (grd>=ENCHANTGRADE_A)','if (getenchantgrade(EQI_HAND_R)>=ENCHANTGRADE_A && getenchantgrade(EQI_HEAD_TOP)>=ENCHANTGRADE_A)')
  c['d']=[re.sub(r'依據精煉值總和，(.+?)傷害再?\+%',r'\1傷害再+（兩件精煉值總和）%',x).replace('依據精煉值總和增加至新霜凍術、念力連擊攻擊傷害%','新霜凍術、念力連擊傷害再+（兩件精煉值總和）%').replace('根據精煉度總和再增加天氣神陽、天氣神月傷害%數','天氣神陽、天氣神月傷害再+（兩件精煉值總和）%').replace('根據精煉度總和增加梅格競直擊傷害%數','梅格競直擊傷害再+（兩件精煉值總和）%').replace('依精煉度總和增加永恆斬擊傷害%數','永恆斬擊傷害再+（三件精煉值總和）%').replace('煉值總和為+21','精煉值總和為+21').replace('精精','精').replace('攻擊傷害','傷害') for x in c['d']]
E['combo']+=CB
exec(open('/home/claude/mm/tools/e25/b6b.py').read())
