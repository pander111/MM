import sys,re,json;sys.path.insert(0,'/home/claude/mm/tools/e25')
from lib import *;import twp;from b4a import L as A4
E={'items':{},'eq':{},'cj':{},'combo':[],'qr':[],'tk':[],'tune':[],'xadd':{},'roi':{},'xen':{'en':{},'x':{}}}
U=[];ex=lambda sk,ms,c:f'B(\'abon\',["sk:{sk}",1000,{ms},\'{c}\']);'
G='裝備改造'
KEY={'魔鬼惡火斗篷':'dfire','特利斯坦王國斗篷':'trist','鬥氣纏身':'aura','烏爾蒂奧聖魔法斗篷':'ulti','念動風神斗篷':'telek','曼妙自然之力斗篷':'natur','變幻莫測魔術斗篷':'mutab','漆黑腐蝕斗篷':'blkcloak','夢羅克盜墓者披巾':'moctomb','繽紛藥水植披肩飾':'potcape','夜勝魔復仇斗篷':'i480269','夜勝魔意念斗篷':'i480270','豔陽沙礫斗篷':'i480153','思念者斗篷':'thinker','戰死者斗篷':'i20749','戰死者斗篷(無洞)':'i20748','時光超越者斗篷':'timecape','機械瞄準推進翼':'mechwing','英雄英勇斗篷':'i480292','英雄恩惠斗篷':'i480291','吞神魔盾-闇嗜':'i460077','聖之羽翼神盾':'holywing','大天使庇佑之盾':'archshld','血腥騎士盾牌':'i28945','神聖騎士盾牌':'i28946'}
LTK={'夜勝魔復仇斗篷':'i480269l','夜勝魔意念斗篷':'i480270l','吞神魔盾-闇嗜':'i460078','時光超越者斗篷':'i480312','大天使庇佑之盾':'i460119','特利斯坦王國斗篷':'i480453','念動風神斗篷':'i480482'}
ENK={'特利斯坦王國斗篷':'i481025','曼妙自然之力斗篷':'i481039','漆黑腐蝕斗篷':'blkcloak2'}
def kof(n):
  b=re.sub('^增強型|-LT$','',n)
  if n.startswith('增強型'):return ENK.get(b) or KEY[b]+'_e'
  if n.endswith('-LT'):return LTK.get(b) or KEY[b]+'_l'
  return KEY[b]
RP=[('兩技能冷卻時間',None),('強酸禁地（地／風／火／水）','強酸禁地(地)、強酸禁地(風)、強酸禁地(火)、強酸禁地(水)'),('，卸除裝備時解除魔法省悟狀態',''),('，卸除裝備時魔法省悟狀態消失',''),('精煉+9時物理攻擊5%機率施放','精煉+9時，5%機率施放'),('精煉+11時物理攻擊5%機率施放','精煉+11時，5%機率施放'),('對全屬性對象魔法攻擊傷害','對全屬性對象魔法傷害')]
def js(t,ctx=None,extra=''):
  for a,b in RP:
    if b is not None:t=t.replace(a,b)
  pre=''
  if '習得自動魅影念咒Lv10時，' in t:
    seg=[g for g in t.split('；') if '習得自動魅影念咒' in g][0];t=t.replace(seg,'').replace('；；','；')
    pre=' if(gsl("SC_AUTOSHADOWSPELL")>=10){'+twp.parse(seg.replace('習得自動魅影念咒Lv10時，',''),U)+'}'
  return (twp.parse(t,U,ctx=ctx)+pre+extra).strip()
def desc(ab,gr,e,src,note=''):
  t=[x.strip(' 。') for x in re.split('；|\n',ab) if x.strip(' 。')]
  t=[re.sub(r'^\+(\d+)[，：]?',r'精煉+\1時，',x)+'。' for x in t]
  if gr:t+=['[各階級追加能力]']+[re.sub(r'^([DCBA])[ ：:]*',r'[\1階級] ',x.strip(' 。'))+'。' for x in gr.split('；')]
  return '\n'.join(t+['_',f"系列 : {'盾牌' if e['slot']=='shield' else '披肩'} 防禦 : {e['def']}",f"重量 : {e['w']}",f"防具等級 : {e['al']}",f"要求等級 : {e['lv']}"]+([note] if note else [])+['來源：'+src])
def add(n,ab,gr,df,w,lv,al,slot,src,ser,note='',jobs=None,extra='',ub='Garment',slots=1):
  k=kof(n) if n!='戰死者斗篷(無洞)' else KEY[n];e={'n':n.replace('(無洞)',''),'w':w,'buy':0,'sell':0,'slot':slot,'slots':slots,'lv':lv,'ser':ser,'src':src,'def':df,'al':al}
  if jobs:e['jobs']=jobs
  e['d']=desc(ab,gr,e,src,note);E['eq'][k]=e;E['cj'][k]='.@r = r; '+js(ab+('；'+gr if gr else ''),{'ub':ub},extra);return k
H=have();BY={}
for k,(n,t) in H.items():BY.setdefault(n,k)
PN={'紅魔鬼法杖-OS':'i26151','紅魔鬼法杖-OS-AD':'i550075','弒神者卡片':'card_4207','行刑者卡片':'card_4250'}
def pk(n):return PN.get(n) or BY.get(n)
def combo(ks,t,extra=''):
  if None in ks:U.append((str(ks),'partner'));return
  E['combo'].append({'i':ks,'js':js(t.strip(' 。'))+extra,'d':[x.strip(' 。') for x in t.strip(' 。').split('；')]})
TK='四轉裝備兌換員（兌換券 200 張）';TN='（官方取得方式查不到，暫定用兌換券）';TS=lambda f:f'「附魔」分頁 → 裝備改造（+9 以上的{f}）'
STAFF=set()
# ---- 4a
for x in A4:
  n=x['n'];b=re.sub('^增強型|-LT$','',n);m=re.search(r'防禦(\S+?)，重量(\d+)，要求(?:Lv\.(\d+)|等級-)',x['base']);df=int(m[1]) if m[1].isdigit() else 0
  al=2 if '防具等級二' in x['base'] else 1;base=n==b
  k=add(n,x['ab'],re.sub(r'。.*$','',x['grade']) if x['grade'] else '',df,int(m[2]),int(m[3] or 100),al,'garment',TK if base else TS(b),b,TN if base else '')
  if base:E['tk'].append(k)
  sets=x['sets']
  if any('同LT' in s for s in sets) or '同LT' in x['b'] and n.startswith('增強型'):sets=[y for y in A4 if y['n']==b+'-LT'][0]['sets']
  for s in sets:
    names=re.findall(r'「(.+?)」',s.split('：')[0]);t=re.sub('來源：.*','',s.split('：',1)[1])
    if '同一般型' in t:t=[q for q in [y for y in A4 if y['n']==b][0]['sets'] if names[0] in q][0].split('：',1)[1]
    t=re.sub(r'。（.*|（仙境全書.*|（含精煉.*','',t)
    e=''
    if '使用爆氣時持續10秒ATK' in t:
      v=re.search(r'10秒ATK\+(\d+)',t)[1];t=t.replace(f'使用爆氣時持續10秒ATK+{v}','');e=' '+ex('MO_EXPLOSIONSPIRITS',10000,f'B("bBaseAtk",[{v}]);')
    if '以自身為中心施放風元素領域' in t:t=t.replace('；披肩+12，魔法攻擊時低機率以自身為中心施放風元素領域Lv3','')
    if '兩技能' in t:
      t=t.replace('兩技能冷卻','地雷震、爆氣散彈冷卻' if '地雷震' in t else '地獄火焰、碧血隕石冷卻')
    for nm in names:combo([k,pk(nm)],t,e)
# ---- 4b
P7='近／遠距離物理傷害';ser='夜勝魔'
def two(n,ab,df,w,lv,s,slot='garment',**o):
  k=add(n,ab,'',df,w,lv,o.pop('al',1),slot,TK,s,TN,**o);E['tk'].append(k);return k
k=two('夜勝魔復仇斗篷','精煉每+2，ATK+10；精煉每+3，對龍族型對象的抗性+4%；精煉每+4，對龍族型、人類型的物理傷害+8%；+7，ATK+10%；+9，技能後延遲-8%；+11，近距離／遠距離物理傷害+10%；+12，對無屬性對象的物理傷害+12%；+13，近距離／遠距離物理傷害再+15%',0,20,130,ser)
combo([k,'card_4457'],'P.ATK+10；對首領階級對象的物理傷害+20%',' B(\'abon\',["atk",20,10000,\'B("bAddClass",["Class_Boss",20]);\']);');E['combo'][-1]['d'].append('物理攻擊時 2% 機率，10 秒內對首領階級的物理傷害再 +20%（官方是變身成夜勝魔）')
k=add('夜勝魔復仇斗篷-LT','精煉每+2，ATK+10、POW+1、CON+1；精煉每+3，對龍族型對象的抗性+4%；精煉每+4，對龍族型、人類型的物理傷害+8%；+7，ATK+15%；+9，技能後延遲-8%；+11，對全屬性對象物理傷害+12%；+13，近／遠距離物理傷害+25%','D ATK+80；C 近／遠距離物理傷害+20%；B 對全體型對象物理傷害+10%；A 精煉+13時，對參宿四的物理傷害+30%',0,20,190,2,'garment',TS('夜勝魔復仇斗篷'),ser)
combo([k,'card_4457'],'P.ATK+10；對無屬性對象物理傷害+30%；對首領階級物理傷害+40%',' B(\'abon\',["atk",20,10000,\'B("bIgnoreResRaceRate",["RC_All",20]);\']);');E['combo'][-1]['d'].append('物理攻擊時 2% 機率，10 秒內無視全種族物理抵抗力 20%')
k=two('夜勝魔意念斗篷','精煉每+2，MATK+10；精煉每+3，對龍族型對象的抗性+4%；精煉每+4，對龍族型、人類型的魔法傷害+8%；+7，MATK+10%；+9，技能後延遲-8%；+11，水／火／念屬性魔法傷害+10%；+12，對無屬性對象的魔法傷害+12%；+13，水／火／念屬性魔法傷害再+15%',0,20,130,ser)
combo([k,'card_4457'],'S.MATK+10；對首領階級對象的魔法傷害+20%',' B(\'abon\',["mag",20,10000,\'B("bMagicAddClass",["Class_Boss",20]);B("bMagicAtkEle",["Ele_Water",30]);B("bMagicAtkEle",["Ele_Fire",30]);B("bMagicAtkEle",["Ele_Ghost",30]);\']);');E['combo'][-1]['d'].append('魔法攻擊時 2% 機率，10 秒內對首領階級的魔法傷害再 +20%，水、火、念屬性魔法傷害 +30%')
k=add('夜勝魔意念斗篷-LT','精煉每+2，MATK+10、SPL+1、CON+1；精煉每+3，對龍族型對象的抗性+4%；精煉每+4，對龍族型、人類型的魔法傷害+8%；+7，MATK+15%；+9，技能後延遲-8%；+11，對全屬性對象魔法傷害+12%；+13，全屬性魔法傷害+25%','D MATK+80；C 全屬性魔法傷害+20%；B 對全體型對象魔法傷害+10%；A 精煉+13時，對參宿四的魔法傷害+30%',0,20,190,2,'garment',TS('夜勝魔意念斗篷'),ser)
combo([k,'card_4457'],'S.MATK+10；對無屬性對象魔法傷害+30%；對首領階級魔法傷害+40%',' B(\'abon\',["mag",20,10000,\'B("bIgnoreMResRaceRate",["RC_All",20]);\']);');E['combo'][-1]['d'].append('魔法攻擊時 2% 機率，10 秒內無視全種族魔法抵抗力 20%')
two('豔陽沙礫斗篷','誘導攻擊機率+3%；精煉每+3，CRI+2、FLEE+3、HIT+3；精煉每+4，近／遠距離物理傷害+2%、全屬性魔法傷害+2%；皇家禁衛隊裝備時，誘導攻擊機率+25%；皇家禁衛隊裝備時，精煉每+4，誘導攻擊機率+4%、創世之光冷卻時間-0.5秒、重壓盾擊冷卻時間-0.3秒；皇家禁衛隊裝備時，+12，ALL STATE+10、近距離物理傷害+15%、聖屬性魔法傷害+15%；基因學者裝備時，誘導攻擊機率+25%；基因學者裝備時，精煉每+4，誘導攻擊機率+4%、手推車龍捲風冷卻時間-0.5秒；基因學者裝備時，+12，ALL STATE+10、近距離物理傷害+15%',30,10,100,'豔陽')
k=two('思念者斗篷','精煉每+2，MHP+1%、MSP+1%、MDEF+1、技能後延遲-1%',10,10,100,'思念者')
g='披肩精煉每+2，'
for nm,t,e in[('神秘符文頭箍',g+'風壓飛刃傷害+20%',''),('神秘守護之冠',g+'強化衝擊傷害+15%；披肩+12，王的恩典冷卻時間-15秒',''),('神秘主教冠',g+'受到遠距離物理攻擊傷害-2%；披肩+12，對所有種族抗性+15%',''),('神秘燃燒之魂',g+'受到遠距離物理攻擊傷害-2%；披肩+12，ATK+30',''),('神秘魔力石帽子',g+'對全體型魔法傷害+1%；披肩+12，終極念力冷卻時間-30秒',''),('神秘徐風之耳語',g+'對全體型魔法傷害+1%；披肩+12，MATK+30',''),('神秘骸骨頭箍',g+'暴擊傷害+3%；披肩+12，無視所有種族物理防禦25%',''),('神秘影子冠冕',g+'FLEE+5；披肩+12，對所有種族抗性+15%',''),('神秘螺絲起子髮夾(紅)',g+'迴旋斧傷害+5%；披肩+12，ATK+30',''),('神秘螺絲起子髮夾(黃)',g+'火神砲、衝擊椎傷害+15%；披肩+12，自我摧毀冷卻時間-30秒',''),('神秘麥得斯之耳語',g+'遠距離物理傷害+2%、地獄植物傷害+15%；披肩+12，ATK+30',''),('神秘斑紋兔連帽披肩',g+'遠距離物理傷害+2%、箭雨風暴傷害+5%；披肩+12，箭雨風暴冷卻時間-0.5秒',''),('神秘宮廷樂師天籟帽子',g+'重金屬音樂傷害+15%；披肩+12，重金屬音樂冷卻時間-1秒',''),('神秘垂死天鵝',g+'重金屬音樂傷害+15%；披肩+12，重金屬音樂冷卻時間-1秒','')]:combo([k,pk(nm)],t,e)
DEAD='STR 90以上時，ATK+10，精煉每+1時ATK+2；INT 90以上時，MATK+20，精煉每+1時MATK+3；VIT 90以上時，抗無屬性攻擊3%，精煉+8以上再+3%，精煉+10以上再+4%；AGI 90以上時，攻擊後延遲-3%，精煉每+2再-1%，精煉+10以上ASPD+1；DEX 90以上時，遠距離物理傷害+3%，精煉每+2再+1%；LUK 90以上時，暴擊傷害+5%，精煉每+1再+1%'
DJ='.@r = r; if(st.str>=90)B("bBaseAtk",[10+2*.@r]); if(st.int>=90)B("bMatk",[20+3*.@r]); if(st.vit>=90)B("bSubEle",["Ele_Neutral",3+(.@r>=8?3:0)+(.@r>=10?4:0)]); if(st.agi>=90){B("bAspdRate",[3+(.@r/2)]);if(.@r>=10)B("bAspd",[1]);} if(st.dex>=90)B("bLongAtkRate",[3+(.@r/2)]); if(st.luk>=90)B("bCritAtkRate",[5+.@r]);'
u0=len(U)
two('戰死者斗篷(無洞)',DEAD,20,60,120,'戰死者',slots=0);two('戰死者斗篷','精煉每+2，MHP+1%、MSP+1%；'+DEAD,30,60,170,'戰死者');del U[u0:]
E['cj']['i20748']=DJ;E['cj']['i20749']=DJ+' B("bMaxHPrate",[.@r/2]);B("bMaxSPrate",[.@r/2]);'
k=two('時光超越者斗篷','MDEF+10；精煉每+2，ATK+1%、MATK+1%、遠距離物理傷害+1%、CRI+3、暴擊傷害+1%；精煉每+4，對全體型物理傷害+3%、對全屬性魔法傷害+3%、MHP+3%、攻擊後延遲-3%、技能後延遲-3%、暴擊傷害+3%；+9，ATK+7%、MATK+7%',40,10,100,'時光超越者')
k=two('機械瞄準推進翼','不會被擊退；精煉每+2，ATK+10；精煉每+3，命中物理傷害+4%；+7，誘導攻擊機率+8%；+9，對全屬性對象物理傷害+10%；+11，誘導攻擊機率+15%；機械工匠系列裝備時，近／遠距離物理傷害+15%、命中物理傷害+15%',10,10,100,'機械',al=2)
combo([k,'card_27305'],'誘導攻擊機率+30%；對首領階級物理傷害+15%；命中物理傷害+15%')
k=add('機械瞄準推進翼-LT','不會被擊退；精煉每+2，ATK+10、POW+1、CON+1；精煉每+3，命中物理傷害+8%；+7，ATK+15%、攻擊後延遲-10%；+9，對全屬性對象物理傷害+12%；+11，誘導攻擊機率+25%；機械工匠系列裝備時，近／遠距離物理傷害+15%、命中物理傷害+15%','D ATK+80；C 誘導攻擊機率+10%；B 對全體型對象物理傷害+12%；A 技能後延遲-7%，精煉+13時，對全種族物理傷害+12%',10,100,190,2,'garment',TS('機械瞄準推進翼'),'機械')
combo([k,'i470283'],'命中物理傷害+12%；能量轟炸、閃光衝擊波、強力粉碎、爆發橫掃傷害+20%');combo([k,'card_27305'],'誘導攻擊機率+30%；對首領階級物理傷害+15%；命中物理傷害+15%')
for nm,A,B1 in(('英雄英勇斗篷-LT','ATK','近／遠距離物理'),('英雄恩惠斗篷-LT','MATK','全屬性魔法')):
  p=A=='ATK';T='物理' if p else '魔法'
  ab=f"MHP+8000、MSP+300；{'P' if p else 'S'}.{A if not p else 'ATK'}+3、RES+7、MRES+7（BaseLv 200 以上），200 之後每 10 級再{'P.ATK' if p else 'S.MATK'}+1、RES+5、MRES+5；精煉每+2，{A}+10；精煉每+3，{A}+2%；+7，{'攻擊後延遲-10%' if p else '變動詠唱-10%'}；+9，對全體型對象{T}傷害+12%；+11，技能後延遲-15%、{B1}傷害+20%；+13，對全種族對象{T}傷害+15%"
  if not p:ab=ab.replace('S.MATK+3','S.MATK+3')
  gr=f"D 固定詠唱-{0.2 if p else 0.3}秒；C {B1}傷害+15%；B 對全屬性對象{T}傷害+12%；A 精煉+13時，{T}攻擊時 2% 機率 10 秒內無視全種族{T}抵抗力10%"
  u0=len(U);sm='bPAtk' if p else 'bSMatk'
  k=add(nm,ab,gr,0,20,150,2,'garment',TS(nm[:-3]),'英雄',extra=f' if(bl>=200){{B("{sm}",[3+(bl-200)/10]);B("bRes",[7+5*((bl-200)/10)]);B("bMRes",[7+5*((bl-200)/10)]);}} if(.@r>=13&&grd>=4)B(\'abon\',["{"atk" if p else "mag"}",20,10000,\'B("{"bIgnoreResRaceRate" if p else "bIgnoreMResRaceRate"}",["RC_All",10]);\']);');del U[u0:]
# 盾
CB=lambda k,vs:[combo([k,c],t) for c,t in vs]
SRC='盾牌'
def shd(n,ab,gr,df,w,lv,al,src,ser,note='',**o):return add(n,ab,gr,df,w,lv,al,'shield',src,ser,note,ub='Shield',**o)
OG='card_4204' if 'card_4204' in H else None
print('ogre',[ (k,v[0]) for k,v in H.items() if '獸牙' in v[0]])
OG=[k for k,v in H.items() if '獸牙' in v[0] and k.startswith('card')];OG=OG[0] if OG else None
bs='MDEF+10；不會被擊退；ASPD+2；ATK、MATK+10%；'
k=shd('吞神魔盾-闇嗜',bs+'技能SP消耗-10%；精煉每+2，受到全體型對象的物理傷害-1%；+7，攻擊後延遲-15%；+9，技能後延遲-5%；+11，近／遠距離物理傷害+7%、全屬性魔法傷害+7%','',100,80,100,1,TK,'吞神',TN);E['tk'].append(k)
for c,z in(('card_4207','中型、大型'),(OG,'小型、大型'),('card_4250','小型、中型')):combo([k,c],f'對{z}對象物理/魔法傷害+20%'.replace('物理/魔法','物理／魔法'))
for n,sp,a7,a11,c,g3 in(('吞神魔盾-闇嗜-LT',15,20,10,25,'D DEF+100、MDEF+20；C POW、SPL、CON+3；B 對全種族物理／魔法傷害+15%；A 無視全種族物理防禦70%、無視全種族魔法防禦70%'),('增強型吞神魔盾-闇嗜',10,15,8,20,'D DEF+50、MDEF+10；C POW、SPL、CON+2；B 對全種族物理／魔法傷害+8%；A 無視全種族物理防禦40%、無視全種族魔法防禦40%')):
  k=shd(n,bs+f'技能SP消耗-{sp}%；精煉每+3，受到全體型對象的物理傷害-2%；+7，攻擊後延遲-{a7}%；+9，技能後延遲-5%；+11，近／遠距離物理傷害+{a11}%、全屬性魔法傷害+{a11}%',g3,100,80,100,2,TS('吞神魔盾-闇嗜'),'吞神')
  for q in('card_4207',OG,'card_4250'):combo([k,q],f'對全體型對象物理／魔法傷害+{c}%')
k=shd('聖之羽翼神盾','技能後延遲-2%；攻擊後延遲-3%；+7，技能後延遲-2%、攻擊後延遲-3%；+9，ATK、MATK+6%；+12，技能後延遲-3%、ASPD+1','',150,40,90,1,TK,'聖之羽翼',TN);E['tk'].append(k)
u0=len(U);k=shd('聖之羽翼神盾-LT','技能後延遲-3%；攻擊後延遲-3%；精煉每+2，ATK、MATK+10；+7，技能後延遲-3%、攻擊後延遲-3%；+9，ATK、MATK+10%；+12，技能後延遲-4%、ASPD+2','D POW、SPL+2；C P.ATK、S.MATK+5；B 精煉每+3，對全體型對象物理／魔法傷害+4%；A 精煉+13時，對冰凍、石化、暈眩、睡眠的耐性+100%',150,40,100,2,TS('聖之羽翼神盾'),'聖之羽翼',extra=' if(r>=13&&grd>=4){B("bResEff",["Eff_Freeze",10000]);B("bResEff",["Eff_Stone",10000]);B("bResEff",["Eff_Stun",10000]);B("bResEff",["Eff_Sleep",10000]);}');del U[u0:]
SNJ=['novice','super_novice'];AS='雙重怪物互擊、連續盾擊衝撞、巨型音速投擲、螺旋擊刺Max'
for n,hp,a9,cd,pc,gr,al,lt in(('大天使庇佑之盾',15000,30,1,15,'',1,0),('增強型大天使庇佑之盾',12000,40,1.5,20,'D 無視全種族物理防禦30%；C 對全體型對象物理傷害+8%；B 連續盾擊衝撞冷卻時間-0.1秒、雙重怪物互擊冷卻時間-0.2秒；A 無視全種族物理防禦20%',2,1)):
  u0=len(U)
  k=shd(n,f'BaseLv 200 以下時，MHP+{hp}；武器研究等級每+1，ATK+1%、MHP+500；精煉每+2，ATK+10；+7，攻擊後延遲-10%；+9，ATK+{a9}、ATK+5%；+11，近／遠距離物理傷害+8%；+12，可使用虎砲Lv10、虎砲冷卻時間-{cd}秒；+13，{AS}傷害+{pc}%',gr,30,200,150,al,TS('大天使庇佑之盾') if lt else TK,'大天使','' if lt else TN,jobs=SNJ)
  bad=U[u0:];del U[u0:]
  E['cj'][k]=E['cj'][k].replace(f'B("bMaxHP",[{hp}]);',f'if(bl<=200)B("bMaxHP",[{hp}]);',1).replace('B("bAtkRate",[1]); B("bMaxHP",[500]);','.@w = gsl("BS_WEAPONRESEARCH"); B("bAtkRate",[.@w]); B("bMaxHP",[500*.@w]);',1)
  if not lt:E['tk'].append(k)
RG='各有機率 5 秒內每秒恢復'
for n,a,res,a7,as9,d12,sp,hp,rt in(('血腥騎士盾牌',3,7,10,1,3,30,200,3),('神聖騎士盾牌',5,10,20,2,5,50,300,5)):
  u0=len(U);k=shd(n,f'攻擊後延遲-10%；ATK、MATK+{a}%；受到全屬性對象的傷害-{res}%；被攻擊時有機率 5 秒內每秒恢復 SP {sp}，攻擊時有機率 5 秒內每秒恢復 HP {hp}'+('（恢復量暫定）' if n[0]=='血' else '')+f'；+7，ATK、MATK+{a7}；+9，ASPD+{as9}；+12，技能後延遲-{d12}%','',0,80,1,1,'對詛咒騎士盾牌使用白銀天使像','騎士盾牌',extra=f' B("bRgn",["hit",30,5000,"sp",{sp},1000]);B("bRgn",["atk",30,5000,"hp",{hp},1000]);B("bRgn",["mag",30,5000,"hp",{hp},1000]);');del U[u0:]
# ---- 改造材料
IT=E['items'];ie=lambda k,n,d,w=0:IT.__setitem__(k,{'n':n,'w':w,'sell':0,'buy':0,'t':'etc','d':d})
Q=lambda k,z,req,c=1:E['qr'].append([k,G,z,req]+([c] if c>1 else []))
for k,n,c in(('i1000434','防具強化石(下級)',20),('i1000435','防具強化石(中級)',10)):
  ie(k,n,f'裝備改造的材料。\n來源：工匠 → 防具強化石(頂級) 1 個換 {c} 個（官方來源查不到，暫定）');Q(k,0,[['i1000437',1]],c);Q(k,0,[['i1000437',10]],c*10)
ie('i1001256','伊美樂心臟能量碎片','裝備改造（-LT）的材料。\n來源：工匠 → 兌換券 30 張（官方來源查不到，暫定）');Q('i1001256',0,[['t4tk',30]])
ie('i1001174','伊美樂心臟能量石','高階裝備改造（-LT）的材料。\n來源：工匠 → 伊美樂心臟能量碎片 3 個（官方來源查不到，暫定）');Q('i1001174',0,[['i1001256',3]])
ie('strorb','強力精華球','裝備改造的材料。\n來源：工匠 → 兌換券 3 張（官方來源查不到，暫定）');Q('strorb',0,[['t4tk',3]])
ie('evilfr','邪念碎片','裝備改造的材料。\n來源：工匠 → 兌換券 1 張換 100 個（官方來源查不到，暫定）');Q('evilfr',0,[['t4tk',1]],100);Q('evilfr',0,[['t4tk',10]],1000)
ie('herop','英雄武器-LT物理改造裝置','英雄系列 -LT 改造的材料。\n來源：工匠 → 兌換券 1 張（官方來源查不到，暫定）');Q('herop',0,[['t4tk',1]]);Q('herop',0,[['t4tk',10]],10)
ie('herom','英雄武器-LT魔法改造裝置','英雄系列 -LT 改造的材料。\n來源：工匠 → 兌換券 1 張（官方來源查不到，暫定）');Q('herom',0,[['t4tk',1]]);Q('herom',0,[['t4tk',10]],10)
ie('timeen','時光超越能量','時光超越者裝備改造的材料。\n來源：工匠 → 時光結晶 50 個（官方來源查不到，暫定）');Q('timeen',0,[['i6607',50]])
for k,z in(('i7137',3000),('i6210',3000)):Q(k,z*10,[],10);Q(k,z*100,[],100)
CR={'魔鬼惡火斗篷':'魔鬼惡火','特利斯坦王國斗篷':'特利斯坦王國斗篷','鬥氣纏身':'鬥氣纏身','烏爾蒂奧聖魔法斗篷':'烏爾蒂奧斗篷','念動風神斗篷':'念動風神','曼妙自然之力斗篷':'曼妙自然之力','變幻莫測魔術斗篷':'變幻莫測魔術斗篷','吞神魔盾-闇嗜':'吞神魔盾','大天使庇佑之盾':'大天使庇佑之盾'}
CK={}
for b,n in CR.items():
  k={'特利斯坦王國斗篷':'i1003398','曼妙自然之力斗篷':'i1003404'}.get(b) or 'enc_'+KEY[b];CK[n]=k;ie(k,f'能量結晶({n})',f'改造成增強型{b}的材料。\n來源：工匠 → 兌換券 30 張（官方是貓咪手銷售員阿旺販售，價格查不到，暫定）');Q(k,0,[['t4tk',30]])
MN={**{v['n']:k for k,v in IT.items()},'防具強化石(高級)':'dstone3','毒氣魔力':'toxmag'}
MN.update({f'能量結晶({n})':k for n,k in CK.items()})
def mats(t):
  o=[]
  for x in re.split('、',t):
    m=re.match(r'^(.+?)\*?(\d+)$',x.strip());n=re.sub('各$','',m[1].strip())
    for a in(re.split('／',n) if '符文' in n and '／' in n else [n]):
      if '深層' in n and not a.startswith('深層'):a='深層'+a
      if '符文' in n and not a.endswith('符文'):a+='符文'
      k=MN.get(a) or BY.get(a)
      if not k:print('MAT?',a);continue
      o.append([k,int(m[2])])
  return o
TX=BY.get('毒氣魔力')
def tune(b,lt,en):
  f=KEY[b]
  if lt:
    lo=mats(lt[0]);mi=mats(lt[1]) if len(lt)>1 else [['i1000435' if x=='i1000434' else x,n] for x,n in lo]
    E['tune'].append({'f':f,'t':kof(b+'-LT'),'min':9,'dr':-5,'m':lo,'g':b+'（下級）'});E['tune'].append({'f':f,'t':kof(b+'-LT'),'min':9,'dr':-1,'m':mi,'g':b+'（中級）'})
  if en:E['tune'].append({'f':f,'t':kof('增強型'+b),'min':9,'dr':-5,'m':mats(en),'g':b+'（上級）'})
for x in A4:
  if x['n'].endswith('-LT'):
    b=x['n'][:-3];m=x['mod'] or re.search(r'取得／改造：(.*)',x['b'])[1];lo=re.search(r'下級（精煉-5）：(.+?)。',m)[1];mi=re.search(r'中級（精煉-1）：(.+?)(?:，其餘同下級)?。',m)
    r=[lo] if '其餘同下級' in m else [lo,mi[1]]
    en=[y for y in A4 if y['n']=='增強型'+b];q=''
    if en:q=re.search(r'材料(.+?)(?:（|。)',en[0]['mod'] or re.search(r'取得／改造：(.*)',en[0]['b'])[1].replace('（高級）','(高級)'))[1]
    tune(b,r,q)
gs='防具強化石(下級)'
tune('吞神魔盾-闇嗜',['鍺金石1000、老舊劍柄50、靈魂符文100、伊美樂心臟能量碎片3、'+gs+'150'],'防具強化石(高級)200、鍺金石1000、老舊劍柄50、靈魂符文100、能量結晶(吞神魔盾)1')
tune('聖之羽翼神盾',[gs+'150、柔軟的羽毛200、黃金66、伊美樂心臟能量碎片3'],'')
tune('大天使庇佑之盾',['鍺金石1000、天使的夢想500、深層淨化精華80、深層大地精華80、伊美樂心臟能量碎片3、'+gs+'150'],'防具強化石(高級)200、鍺金石1000、天使的夢想500、深層淨化精華80、深層大地精華80、能量結晶(大天使庇佑之盾)1')
for b in('夜勝魔復仇斗篷','夜勝魔意念斗篷'):tune(b,['鍺金石1000、夜勝魔靈珠30、隕石碎片100、強力精華球5、伊美樂心臟能量碎片2、'+gs+'300'],'')
tune('機械瞄準推進翼',[gs+'300、鍺金石1000、耐力隕石碎片700、專注隕石碎片700、金屬破片200、伊美樂心臟能量碎片3'],'')
tune('英雄英勇斗篷',['鍺金石1000、英雄武器-LT物理改造裝置50、光輝雪花魔石萃取液200、強力精華球10、伊美樂心臟能量碎片3、'+gs+'300'],'')
tune('英雄恩惠斗篷',['鍺金石1000、英雄武器-LT魔法改造裝置50、光輝雪花魔石萃取液200、強力精華球10、伊美樂心臟能量碎片3、'+gs+'300'],'')
tune('時光超越者斗篷',[gs+'150、時光結晶999、超時空寶石原石200、時光超越能量3、伊美樂心臟能量石1'],'')
# ---- 附加能力道具
def roi(k,n,grp,bs,num=2,z=5000000):
  ks=[]
  for b in bs:
    for q in(b,b+'-LT','增強型'+b):
      try:kk=kof(q)
      except KeyError:continue
      if (kk in E['eq'] or kk in H) and kk not in ks:ks.append(kk)
  ie(k,n,f"幫{'、'.join(bs)}（含 -LT、增強型）附加 {num} 條隨機能力，卡片和精煉不會消失；再用一次會重抽。\n使用：「附魔」分頁 → 附加能力\n來源：工匠 → {z:,}z（官方來源、能力和機率查不到，暫定）");Q(k,z,[]);E['roi'][k]={'g':grp,'k':ks}
roi('ro_fire','煉獄之火','GRAYTOX',['魔鬼惡火斗篷']);roi('i103152','王國之力','GPHYS',['特利斯坦王國斗篷']);roi('ro_aura','鬥魂','GPHYS',['鬥氣纏身']);roi('ro_holy','神聖天恩','GRAYTOX',['烏爾蒂奧聖魔法斗篷']);roi('ro_wind','念動風神珠','GRAYTOX',['念動風神斗篷']);roi('i102644','自然之力','GRAYTOX',['曼妙自然之力斗篷']);roi('ro_muta','變幻魔法石','GRAYTOX',['變幻莫測魔術斗篷']);roi('ro_tomb','古墓遺物','GPHYS',['夢羅克盜墓者披巾']);roi('ro_pot','植披注射器','GPHYS',['繽紛藥水植披肩飾']);roi('ro_sun','豔陽粉沙','GMIX',['豔陽沙礫斗篷']);roi('ro_dead','亡魂的思念記錄','GMIX',['思念者斗篷','戰死者斗篷']);roi('ro_time','時光超越鑰匙','GMIX',['時光超越者斗篷']);roi('ro_mech','機械兵器核心','GPHYS',['機械瞄準推進翼']);roi('ro_wing','聖之羽翼的神秘','GMIX',['聖之羽翼神盾']);roi('ro_blood','血腥之血','GMIX',['血腥騎士盾牌']);roi('ro_gold','黃金天使像','GMIX3',['神聖騎士盾牌'],3,10000000)
E['roi']['ro_dead']['k'].append('i20748')
E['roi']['graytox']={'g':'GRAYTOX','k':['blkcloak','blkcloak2','blkcloak_l']}
ie('ro_silver','白銀天使像','對詛咒騎士盾牌使用：附加 2 條隨機能力，精煉和卡片會歸零；10% 機率變成血腥騎士盾牌，2% 機率變成神聖騎士盾牌（機率暫定）。\n使用：「附魔」分頁 → 附加能力\n來源：工匠 → 5,000,000z（官方來源查不到，暫定）');Q('ro_silver',5000000,[]);E['roi']['ro_silver']={'g':'GMIX','k':['i28942'],'x':[['i28946',.02],['i28945',.10]]}
E['xadd']={'blk':['blkcloak_l','trist','i480453','i481025','natur','natur_l','i481039']}
E['nmx']={}
seen=set()
for u in U:
  if u[0] not in seen:seen.add(u[0]);print('UNK',u)
json.dump(E,open('parts/b4.json','w'),ensure_ascii=False);print(len(E['eq']),len(E['tune']),len(E['combo']),len(E['tk']),len(E['items']))
for t in E['tune'][:3]+E['tune'][18:22]:print(t)
for k in('dfire','i480453','mutab','i481025'):print(k,E['cj'][k])
print(E['eq']['i480453']['d'])
