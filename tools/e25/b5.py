# 第 5 批（v584）：鎧甲、鞋子、頭具、飾品。資料來源：官網 205519（web/tune.json）、巴哈解檔原文（web/tw.json）、rAthena
import sys,re,json;sys.path.insert(0,'/home/claude/mm/tools/e25')
from lib import *;import offi
W='/home/claude/web/'
TN={re.sub(r'\[\d\]|\s','',p[0]):p for p in json.load(open(W+'tune.json'))};TW=json.load(open(W+'tw.json'))
E={'items':{},'eq':{},'cj':{},'combo':[],'qr':[],'tk':[],'dr':[],'tune':[],'xadd':{},'roi':{},'dsc':{},'runew':{},'xen':{'en':{},'x':{}}}
H=have();BY={}
for k,(n,t) in H.items():BY.setdefault(n,k)
BY.update({'白素貞':'card_4372','席琳的蝴蝶結':'i18849','吞神魔盾':'i460077'})
U=[];NEW={};SLT={}
TK='四轉裝備兌換員（兌換券 200 張）';TUN=lambda f:f'「附魔」分頁 → 裝備改造（{f}）'
CLS={'服事系列':['acolyte','priest','monk']}
def lines(ds):return [re.sub(r'\s+',' ',x.rstrip('；;')).strip()+('' if x.rstrip().endswith(('。',']')) else '。') for x in ds if x.strip('。 ')]
SERN={'armor':'鎧甲','shoes':'鞋子','garment':'披肩','head':'頭具','acc':'飾品'}
def mkdesc(e,ds,note,src):
  L=lines(ds)+['_',f"系列 : {SERN[e['slot']]} 防禦 : {e['def']}",f"重量 : {e['w']}"]+([f"防具等級 : {e['al']}"] if e.get('al') else [])+[f"要求等級 : {e['lv']}"]+([note] if note else [])+['來源：'+src]
  return '\n'.join(L)
RAW=[]
def item(k,n,slot,txt,src,ser,note='',al=1,slots=1,jobs=None,flavor=0,**o):
  """有台版原文的裝備"""
  RAW.append((k,n,slot,txt));NEW[n]=k;SLT[n]=slot;BY[n]=k
  E['eq'][k]=dict(n=n,w=0,buy=0,sell=0,slot=slot,slots=slots,lv=1,ser=ser,src=src,al=al,_n=note,_o=o,**({'jobs':jobs} if jobs else {}))
def ra(k,i,n,src,ser,note='',**o):
  """沒有台版原文、照台服專用腳本"""
  e=eq(i,n,'',src,ser);e['lv']=max(1,e['lv']);NEW[n]=k;SLT[n]=e['slot'];BY[n]=k;e['_ra']=i;e['_n']=note;e.update(o);E['eq'][k]=e
def lt(k,n,slot,base,ser,al=2,**o):
  p=TN[n];mn=11 if base=='i450433' else 9
  if slot=='acc':mn=0
  item(k,n,slot,p[1],TUN(('+%d 以上的'%mn if mn else '')+[a for a,b in NEW.items() if b==base][0] if base in NEW.values() else H[base][0]),ser,al=al,**o)
  mats(k,n,base,p[2],mn)
def mats(k,n,base,t,mn):
  t=t.replace('\u200b','').replace('（','(').replace('）',')')
  for g in re.split(r'(?=(?:下級|中級|上級)改造)',t):
    m=re.match(r'(下級|中級|上級)改造',g)
    if not m:continue
    M=[]
    for a,b in re.findall(r'([^\s*:：]+(?:\([^)]*\))?)\s*[*xX]\s*(\d+)',g):
      a=a.strip()
      if a.startswith('+') or a==n:continue
      q=MAT.get(a) or BY.get(a)
      if not q:U.append(('材料',n,a));continue
      M.append([q,int(b)])
    dr=re.search(r'精煉度下降(\d)',g);d=-int(dr[1]) if dr else {'下級':-5,'中級':-1,'上級':0}[m[1]]
    if '精煉值增減：0' in g or mn==0:d=0
    E['tune'].append({'f':base,'t':k,'min':mn,'dr':d,'m':M,'g':f'{re.sub("-LT$|^增強型","",n)}（{m[1]}）'})
def etc(k,n,d,src):E['items'][k]={'n':n,'w':0,'sell':0,'buy':0,'t':'etc','d':d+'\n來源：'+src};BY[n]=k
MAT={'防具強化石(高級)':'dstone3','鍺金石':'i25731'}
def tkq(k,c,note='（官方來源查不到，暫定）'):E['qr'].append([k,'裝備改造',0,[['t4tk',c]]])
# ---- 材料
etc('acstone3','飾品強化石(高級)','飾品改造的材料。','工匠 → 防具強化石(高級) 1 個（官方來源查不到，暫定）');E['qr'].append(['acstone3','裝備改造',0,[['dstone3',1]]])
etc('i1001437','時光超越結晶','每次闖蕩時光汙染通道的經歷凝聚成的結晶，改造時光超越者之戒用。','工匠 → 時光超越能量 5 個（比例暫定）');E['qr'].append(['i1001437','裝備改造',0,[['timeen',5]]])
etc('i1001558','魔神殿之息','從魔神殿傳來的可怕氣息，和絕望的連通之環會產生共鳴。','魔神殿的絕望之神夢羅克（掉落率暫定）');E['dr'].append(['i1001558','3097',10])
etc('snowflw','天雪花','席琳的胸針改造的材料。','恐怖玩具工廠的席琳基米（官方來源查不到，暫定）');E['dr'].append(['snowflw','2996',100]);E['dr'].append(['snowflw','2988',100])
etc('i1002827','能量結晶(恢復之戒)','改造恢復之戒時剝落的微小結晶，可以把恢復之戒改造成增強型恢復之戒。','工匠 → 兌換券 30 張（官方是貓咪手銷售員阿旺販售，價格查不到，暫定）');tkq('i1002827',30)
etc('moonpw','圓月之力','鎧甲附魔的材料，封著圓月的力量。','吉芬夜間鬥技場通關獎勵、工匠 → 吉芬鬥技場硬幣 20 個（官方來源查不到，暫定）');E['qr'].append(['moonpw','裝備改造',0,[['i1000316',20]]])
etc('gefcert','吉芬鬥技場證書','吉芬夜間鬥技場發的證書，鎧甲附魔的材料。','吉芬夜間鬥技場通關獎勵');
etc('i1001599','未知的隕石碎片','巨大隕石落下時的碎片，蘊含未知的強大魔力。','星座之塔');E['dr']+=[['i1001599',m,100] for m in('20997','20996','20995','20994')]
# ---- 一般版
TNB='（官方取得方式查不到，暫定用兌換券）'
NR='（這件沒有台版說明原文，能力照台服的公開資料庫）'
def tw(k,i,n,slot,ser,src=TK,note='',**o):item(k,n,slot,TW[str(i)][2],src,ser,note,**o)
for i,n in((15367,'阿斯特莉亞鎧甲'),(400075,'阿斯特莉亞戰盔'),(20905,'阿斯特莉亞斗篷'),(22167,'阿斯特莉亞戰靴')):ra(f'i{i}',i,n,TK,'阿斯特莉亞',NR)
tw('i15374',15374,'月全蝕魔力外袍','armor','月蝕',note=TNB)
tw('i490086',490086,'月蝕守護之心','acc','月蝕',note=TNB)
ra('i450175',450175,'時光超越湧現鎧甲',TK,'時光超越者',NR)
ra('i15383',15383,'時光超越者鎧甲',TK,'時光超越者',NR+'（名稱暫定）')
ra('i22202',22202,'時光超越者之靴',TK,'時光超越者',NR)
ra('i490097',490097,'時光超越者之戒',TK,'時光超越者',NR)
tw('i450356',450356,'深淵湖水咆嘯鎧甲','armor','深淵湖水',note=TNB)
tw('i450355',450355,'粗暴者龍影鎧甲','armor','深淵湖水',note=TNB)
ra('i450135',450135,'席琳的沾血黑禮服',TK,'席琳',NR)
tw('i450537',450537,'礦山洞穴礦石鎧甲','armor','礦山洞穴',note=TNB)
tw('i470440',470440,'神龍戰靴','shoes','深淵湖水',note=TNB)
ra('i470098',470098,'翡翠玉結晶戰靴',TK,'翡翠',NR)
ra('i28536',28536,'翡翠耳環',TK,'翡翠',NR)
ra('i19401',19401,'墮落羽翼髮夾',TK,'墮落羽翼',NR)
ra('i22222',22222,'審判決議長靴',TK,'審判決議',NR)
tw('i450433',450433,'墨蛇君護身符','armor','墨蛇君',note=TNB)
tw('i480341',480341,'啟海伊洛的毀滅科技','garment','啟海伊洛',note=TNB)
ra('i28439',28439,'海獺微型電扇',TK,'微型電扇',NR)
tw('i28440',28440,'海豹寶寶微型電扇','acc','微型電扇',note=TNB)
D1='達納托斯塔的達納托斯的記憶、達納托斯（掉落率暫定）'
F9=open('/home/claude/web/bh/430809.txt').read()
def f9(n):
  i=F9.index('\n'+n+('' if n=='達納托斯吊墜' else ' [1]')+'\n');return F9[i:F9.index('auto-parsed',i)].strip().split('\n',1)[1]
item('i490099','達納托斯吊墜','acc',f9('達納托斯吊墜'),D1,'達納托斯',slots=0)
item('i490100','紅色陽剛吊墜','acc',f9('紅色陽剛吊墜'),D1,'達納托斯')
item('i490101','藍色心靈吊墜','acc',f9('藍色心靈吊墜'),D1,'達納托斯')
ra('i400023',400023,'懶洋洋達納托斯苦惱',D1,'達納托斯',NR)
for k,r in(('i490099',2),('i400023',1.5),('i490100',.5),('i490101',.5)):E['dr']+=[[k,'20785',r],[k,'20784',r]]
item('i400002','勝利之耳','head','ATK+5、MATK+5。\n技能後延遲-4%。\n系列: 頭具 防禦: 0\n重量: 10\n要求等級: 1',TK,'頭具',TNB)
item('i410017','戰鬥核心處理器','head','ATK+10、MATK+10。\n系列: 頭具 防禦: 0\n重量: 0\n要求等級: 1',TK,'頭具','（官方是邪心獵人軍事基地外圍掉落，那個副本做好後會改成掉落）')
tw('i410080',410080,'深藍太陽眼鏡','head','頭具',note=TNB)
ra('i19118',19118,'波利墨鏡',TK,'頭具','')
P=['i490099','i490100','i490101','i400023']
E['tk']+=[k for k in E['eq'] if k not in P]
# 絕望的連通之環（魔神殿掉落）
RD=[x for x in RA['item_db_equip'] if x['Name']=='Ring of Despair' or x['AegisName'].startswith('Ring_Of_Despair')]
ra('i490088',490088,'絕望的連通之環','魔神殿的絕望之神夢羅克（掉落率暫定）','絕望的連通之環',NR);E['dr'].append(['i490088','3097',5])
if 0:print('despair',[(x['Id'],x['AegisName'],x['Name']) for x in RD],[ (x['Id'],x['AegisName'],x.get('Script','')[:150]) for x in RA['item_db_equip'] if x['Id'] in(410233,410232,410004)])
# 思念體研究錄
BK={'法師篇':(32285,490170),'劍士篇':(490094,490173),'商人篇':(32286,490175),'盜賊篇':(32287,490191),'服事篇':(32288,490192),'弓箭手篇':(490095,490198)}
def f9b():i=F9.index('思念體忿恨因子研究錄(法師篇) [1]');return F9[i:i+900].split('auto-parsed')[0].split('\n',1)[1]
BOOK=[]
for c,(a,b) in BK.items():
  s0='保羅協夫的研究室通關、四轉裝備兌換員（兌換券 200 張）'
  for i,nn in((a,'破壞'),(b,'忿恨')):
    n=f'思念體{nn}因子研究錄({c})';k=f'i{i}';t=TW[str(i)][2] if str(i) in TW else f9b()
    item(k,n,'acc',t,'保羅協夫的研究室（通關寶箱，每本 2%，機率暫定）','思念體');BOOK.append([k,2,0])
# Ace、紋身
for i,n in((410233,'賭俠紋身'),(420210,'紅心Ace'),(420213,'黑桃Ace'),(420220,'方塊Ace'),(420269,'梅花Ace')):tw(f'i{i}',i,n,'head','賭俠',note='（官方是活動道具，暫定用兌換券換）');E['tk'].append(f'i{i}')
# ---- LT
LTL=[('i450385','阿斯特莉亞鎧甲','armor','i15367','阿斯特莉亞'),('i400699','阿斯特莉亞戰盔','head','i400075','阿斯特莉亞'),('i480338','阿斯特莉亞斗篷','garment','i20905','阿斯特莉亞'),('i470205','阿斯特莉亞戰靴','shoes','i22167','阿斯特莉亞'),('i450263','月全蝕魔力外袍','armor','i15374','月蝕'),('i490440','月蝕守護之心','acc','i490086','月蝕'),('i450299','時光超越湧現鎧甲','armor','i450175','時光超越者'),('i490404','時光超越者之戒','acc','i490097','時光超越者'),('i450357','粗暴者龍影鎧甲','armor','i450355','深淵湖水'),('i450272','席琳的沾血黑禮服','armor','i450135','席琳'),('i450538','礦山洞穴礦石鎧甲','armor','i450537','礦山洞穴'),('i470441','神龍戰靴','shoes','i470440','深淵湖水'),('i470269','翡翠玉結晶戰靴','shoes','i470098','翡翠'),('i490452','絕望的連通之環','acc','i490088','絕望的連通之環'),('i490527','翡翠耳環','acc','i28536','翡翠'),('i400433','墮落羽翼髮夾','head','i19401','墮落羽翼'),('i450434','墨蛇君護身符','armor','i450433','墨蛇君'),('i480939','啟海伊洛的毀滅科技','garment','i480341','啟海伊洛'),('i490374','海獺微型電扇','acc','i28439','微型電扇'),('i490375','海豹寶寶微型電扇','acc','i28440','微型電扇'),('i490818','恢復之戒','acc','i2936','恢復之戒'),('i490866','席琳的胸針','acc','i28513','席琳'),('i490867','席琳基米造型吊飾','acc','i490482','席琳'),('i470182','審判決議長靴','shoes','i22222','審判決議')]
for k,n,s,b,ser in LTL:
  o={'jobs':CLS['服事系列']} if '審判' in n else {}
  if n=='恢復之戒':o['note']='（精煉後的能力照台版寫，但這個遊戲的飾品不能精煉）'
  if '胸針' in n or '吊飾' in n:
    p=TN[n+'-LT']
    if '防禦' not in p[1]:p[1]+='\n系列 : 飾品 防禦 : 0\n重量 : 50\n要求等級 : 150'
  if '時光超越湧現' in n:TN[n+'-LT'][1]=re.sub(r'(?<=對全體型敵人的物理/魔法傷害)\+10%','+12%',TN[n+'-LT'][1])
  lt(k,n+'-LT',s,b,ser,**o)
lt('i470353','審判決議長靴●改-LT','shoes','i470182','審判決議',jobs=CLS['服事系列'])
lt('i490957','增強型恢復之戒','acc','i2936','恢復之戒',note='（精煉後的能力照台版寫，但這個遊戲的飾品不能精煉）')
# 既有的深淵湖水咆嘯鎧甲-LT、時光超越者之靴-LT 也開放改造
for k,n,b in(('i450358','深淵湖水咆嘯鎧甲-LT','i450356'),('i470183','時光超越者之靴-LT','i22202')):mats(k,n,b,TN[n][2],9)
# 一般版查不到能力的：兌換券＋官方改造材料直接換
NB='（官方是拿一般版改造；一般版的台版能力查不到，這裡改成用兌換券加官方中級／上級改造材料換）'
def direct(k,n,slot,ser,**o):
  p=TN[n];item(k,n,slot,p[1],'工匠 → 裝備改造（兌換券 200 張＋官方改造材料）',ser,note=NB,al=2,**o);j=len(E['tune']);mats(k,n,'x',p[2],9);u=E['tune'][-1];del E['tune'][j:];E['qr'].append([k,'裝備改造',0,[['t4tk',200]]+u['m']])
direct('i400445','將領軍帽-LT','head','將領軍帽');direct('i420260','瘋兔家族氣球-LT','head','瘋兔',slots=0);direct('i470341','守護精靈祈禱之鞋-LT','shoes','守護精靈');direct('i470354','尼羅河貴族高跟鞋-LT','shoes','尼羅河')
# 懶洋洋、紅、藍 LT（rAthena）
D2='達納托斯塔的達納托斯（掉落率暫定）'
ra('i400465',400465,'懶洋洋達納托斯苦惱-LT',D2,'達納托斯',NR);ra('i490382',490382,'紅色陽剛吊墜-LT',D2,'達納托斯',NR);ra('i490383',490383,'藍色心靈吊墜-LT',D2,'達納托斯',NR)
E['dr']+=[['i400465','20784',.3],['i490382','20784',.2],['i490383','20784',.2]]
E['relic']={'lab4':{'n':'保羅協夫的研究室寶箱','L':BOOK}}
if __name__=='__main__':
  exec(open('/home/claude/mm/tools/e25/b5b.py').read())
