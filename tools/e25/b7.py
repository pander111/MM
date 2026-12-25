# 第 7 批（v586）：邪心獵人軍事基地外圍、附加能力道具改成官網機率、守護精靈神盾／魔杖、神木嫩葉、封印墨蛇君卡片、伊芙卡片
# 來源：官網 216719（掉落）、機率公告（prob.py → web/prob.json）、217224、216458、218158（阿忠售價）、54877；仙境全書；幻想廳
import sys,re,json;sys.path.insert(0,'/home/claude/mm/tools/e25')
from lib import *;import add
E=add.load();P=json.load(open('/home/claude/web/prob.json'))
TK='四轉裝備兌換員（兌換券 200 張）';GN='（官方是轉蛋和活動獎品，這裡用兌換券換）'
# ==== 副本
E['mobs']['3627'],E['raw']['3627']=mob(3627,'邪心獵人保鑣',[]);E['mobs']['3626'],E['raw']['3626']=mob(3626,'強化邪心獵人',[]);E['mobs']['3628'],E['raw']['3628']=mob(3628,'闇●邪心獵人',[['i410017',3],['i100481',10]],extra=('card_27151',))
E['mobs']['3627']['sk']=[['SM_BASH',5,20]];E['mobs']['3626']['sk']=[['NPC_CRITICALSLASH',1,20],['NPC_PIERCINGATT',5,20]];E['mobs']['3628']['sk']=[['NPC_BLEEDING',5,20],['NPC_CRITICALSLASH',1,10],['NPC_DARKBREATH',5,10]]
E['dun']['swat']={'n':'邪心獵人軍事基地外圍','lv':100,'st':[
 {'n':'基地外牆','tx':'艾音布羅克原野的盡頭藏著邪心獵人的軍事基地。巡邏的保鑣發現了你們，先把庭院清乾淨！','kill':[[3627,8]],'need':20},
 {'n':'火藥倉庫','tx':'炸開圍牆後警報大作，倉庫裡衝出更多保鑣，還混著改造過的強化邪心獵人。','kill':[[3627,8],[3626,2]],'need':24},
 {'n':'保全機器人通道','tx':'通道裡的保全機器人不停變換路線，守備隊躲在後面等著你們。打倒一半以上的守備隊就能衝過去。','kill':[[3627,6],[3626,4]],'need':24},
 {'n':'闇●邪心獵人','tx':'通道盡頭，邪心獵人的幹部伊芙被黑暗吞沒，變成了闇●邪心獵人！','boss':[3628]}]}
E['dr'].append(['i410017','20933',0.03])
e=E['eq']['i410017'];e['src']='邪心獵人軍事基地外圍（闇●邪心獵人 3%）、實驗體廢棄場魯杜斯四樓（貝內迪 0.03%）'
e['d']='ATK+10、MATK+10。\n_\n系列 : 頭具 防禦 : 0\n位置 : 頭中\n重量 : 0\n防具等級 : 1\n要求等級 : 1\n（掉落地點照官方，掉落率官方沒公布，暫定）\n來源：'+e['src'];E['tk']=[k for k in E['tk'] if k!='i410017']
E['raw']['3628']['drops'][3:3]=[['i603',50],['i617',50],['i607',50]];E['raw']['3627']['drops'][3:3]=[['i603',.03],['i608',.03]]
# ==== 裝備
def gear(i,n,D,tail,jobs=None,**o):
  k=f'i{i}';T=TK.replace('200',{2198:'150',1679:'300'}.get(i,'200'));x=eq(i,n,'\n'.join(D+['_']+tail+[GN,'來源：'+T]),T,'守護精靈',**o)
  if jobs:x['jobs']=jobs
  E['eq'][k]=x;E['tk'].append(k)
gear(2198,'守護精靈神盾',['MDEF+10。','精煉+7時，MATK+20。','搭配「守護精靈魔杖」，神盾精煉+9以上時，魔杖精煉每+1，MATK+15；魔杖精煉+10時，MATK再+50，固定詠唱-10%。','搭配「柯杜威之耳」，神盾精煉+7時，毀滅彗星冷卻時間-20秒；精煉+9時，-40秒（附有「暴走魔法」時沒有這個效果）。','搭配「守護精靈祈禱之鞋」時，技能後延遲-3%，攻擊速度增加（攻擊後延遲-10%），鞋子精煉每+2，固定詠唱-0.1秒。','搭配「守護精靈祈禱之鞋-LT」時，技能後延遲-10%，全屬性魔法傷害+10%，無視全種族的魔法防禦力60%。'],['系列 : 盾牌 防禦 : 25','重量 : 100','防具等級 : 1','要求等級 : 100'])
E['cj']['i2198']='B("bMdef",[10]); if(r>=7){B("bMatk",[20]);}'
gear(1679,'守護精靈魔杖',['MATK+180。','精煉每+1，固定詠唱-1%（和其他裝備的固定詠唱減少不疊加，只取最大值）。','搭配「守護精靈神盾」，神盾精煉+9以上時，魔杖精煉每+1，MATK+15；魔杖精煉+10時，MATK再+50，固定詠唱-10%。'],['系列 : 單手杖 攻擊 : 30（MATK 180）','重量 : 50','武器等級 : 3','要求等級 : 100','裝備 : 巫師、賢者、祭司、武僧系'],['wizard','sage','priest','monk'])
E['cj']['i1679']='B("bFixedCastrate",[-r]);'
gear(19299,'神木嫩葉',['變動詠唱-5%。','搭配「柯杜威之耳」時，MATK+10，變動詠唱-2%，受到玩家人類型、喵族的傷害-2%；基本屬性DEX 108以上時，MATK再+20，變動詠唱再-3%，傷害再-2%；DEX 120以上時，MATK再+30，變動詠唱再-5%，傷害再-4%。','搭配「三角狂獅獸卡片」、裝備書、法杖、雙手杖時，武器精煉每+1，對玩家人類型、喵族的魔法傷害+2%（最多算到+10）。','搭配「守護精靈祈禱之鞋」時，魔法攻擊時，低機率 10 秒內INT+150。','搭配「守護精靈祈禱之鞋-LT」時，SPL+15，對全體型對象的魔法傷害+20%。'],['系列 : 頭具 防禦 : 0','位置 : 頭下','重量 : 30','防具等級 : 1','要求等級 : 80'])
E['cj']['i19299']='B("bVariableCastrate",[-5]);';E['loc']['i19299']='l'
WT='["W_BOOK","W_STAFF","W_2HSTAFF"].includes(wv)';PH='武器精煉每+1，對玩家人類型、喵族的魔法傷害+2%（最多算到+10；要裝備書、法杖或雙手杖）'
C=lambda i,js,d:E['combo'].append({'i':i,'js':js,'d':d})
C(['i2198','i1679'],'if(grf("shield")>=9){B("bMatk",[15*grf("weapon")]);if(grf("weapon")>=10){B("bMatk",[50]);B("bFixedCastrate",[-10]);}}',['神盾精煉+9以上時，魔杖精煉每+1，MATK+15','神盾精煉+9以上、魔杖精煉+10時，MATK+50，固定詠唱-10%'])
C(['i5966','i2198'],'if(grf("shield")>=7){B("bSkillCooldown",["WL_COMET",-20000]);} if(grf("shield")>=9){B("bSkillCooldown",["WL_COMET",-20000]);}',['神盾精煉+7時，毀滅彗星冷卻時間-20秒','神盾精煉+9時，毀滅彗星冷卻時間-40秒'])
C(['i5966','i2198','tsp1'],'if(grf("shield")>=7){B("bSkillCooldown",["WL_COMET",20000]);} if(grf("shield")>=9){B("bSkillCooldown",["WL_COMET",20000]);}',['神盾減少毀滅彗星冷卻時間的能力消失'])
for x in('i5966','i19299'):C([x,'card_4463'],f'if({WT}){{B("bMagicAddRace",["RC_Player_Human",2*min(10,grf("weapon"))]);}}',[PH])
C(['i19299','i5966'],'B("bMatk",[10]);B("bVariableCastrate",[-2]);B("bSubRace",["RC_Player_Human",2]); if(st.dex>=108){B("bMatk",[20]);B("bVariableCastrate",[-3]);B("bSubRace",["RC_Player_Human",2]);} if(st.dex>=120){B("bMatk",[30]);B("bVariableCastrate",[-5]);B("bSubRace",["RC_Player_Human",4]);}',['MATK+10，變動詠唱-2%，受到玩家人類型、喵族的傷害-2%','基本屬性DEX 108以上時，MATK再+20，變動詠唱再-3%，受到玩家人類型、喵族的傷害再-2%','基本屬性DEX 120以上時，MATK再+30，變動詠唱再-5%，受到玩家人類型、喵族的傷害再-4%'])
C(['i470086','i2198'],'B("bDelayrate",[-3]);B("bAspdRate",[10]);B("bFixedCast",[-100*(grf("shoes")/2)]);',['技能後延遲-3%，攻擊速度+10%','鞋子精煉每+2，固定詠唱-0.1秒'])
C(['i470086','i19299'],"B('abon',[\"mag\",10,10000,'B(\"bInt\",[150]);']);",['魔法攻擊時，低機率 10 秒內INT+150（官方每秒損失100SP，這裡先不計）'])
C(['i470341','i2198'],'B("bDelayrate",[-10]);B("bMagicAtkEle",["Ele_All",10]);B("bIgnoreMdefRaceRate",["RC_All",60]);',['技能後延遲-10%，全屬性魔法傷害+10%，無視全種族的魔法防禦力60%'])
C(['i470341','i19299'],'B("bSpl",[15]);B("bMagicAddSize",["Size_All",20]);',['SPL+15，對全體型對象的魔法傷害+20%'])
E['eq']['i470341']['d']=E['eq']['i470341']['d'].replace('（守護精靈神盾、神木嫩葉：遊戲裡還沒有，搭配效果先不生效）\n','')
E['eq']['i470086']['d']=E['eq']['i470086']['d'].replace('技能後延遲-2%。\n_','技能後延遲-2%。\n搭配「守護精靈神盾」時，技能後延遲-3%，攻擊速度增加（攻擊後延遲-10%），鞋子精煉每+2，固定詠唱-0.1秒。\n搭配「柯杜威之耳」時，MATK+30，毀滅彗星冷卻時間-20秒。\n搭配「神木嫩葉」時，魔法攻擊時，低機率 10 秒內INT+150。\n搭配「尼德霍格幻影卡」時，對首領階級的魔法傷害+40%，對全屬性攻擊的抗性-20%。\n_',1)
# ==== 卡片
def card(k,n,ct,d,js):E['items'][k]={'n':n,'w':1,'sell':10,'buy':20,'t':'card','ctype':ct,'eff':{},'d':d};E['cj'][k]=js
card('card_27151','邪心獵人 伊芙卡片','armor','MDEF+5。\n受到物理攻擊時，有高機率（30%）讓攻擊者冰凍；基本屬性INT 110以上時，機率更高（40%）。\n裝備 : 鎧甲\n掉落：闇●邪心獵人（0.01%）','B("bMdef",[5]);B("bAddEffWhenHit",["Eff_Freezing",3000+(st.int>=110?1000:0)]);')
card('card_4544','封印墨蛇君卡片','head','INT+3。\n對黑暗和詛咒的抗性+40%。\n精煉+15以上時，對黑暗和詛咒的抗性再+20%。\n裝備 : 頭具\n（官方取得方式查不到，暫定用兌換券）\n取得：四轉裝備兌換員（兌換券）','B("bInt",[3]);B("bResEff",["Eff_Blind",4000+(r>=15?2000:0)]);B("bResEff",["Eff_Curse",4000+(r>=15?2000:0)]);');E['t4c']['card_4544']=150
CD={'card_27326':('夢羅克的行妖術者卡片','ATK+100，攻擊速度增加（攻擊後延遲-25%）。\nMHP-20%。\n搭配「絕望之神夢羅克卡片」時，MHP+50%。\n裝備 : 鎧甲\n掉落：夢羅克的行妖術者（0.01%）','B("bBaseAtk",[100]); B("bAspdRate",[25]); B("bMaxHPrate",[-20]);'),
'card_27328':('墮落生命卡片','MHP+500、MSP+50。\n受到天使型對象的傷害+50%。\n搭配獸人嬰兒、沙漠幼狼、吸血蝙蝠、獸人戰士、沙漠之狼、劍魚、獸人腐屍、木乃伊犬、邪骸食人魚卡片時，各有套裝效果。\n裝備 : 頭具\n掉落：拜歐斯島的墮落魔物（0.01%）','B("bMaxHP",[500]); B("bMaxSP",[50]); B("bSubRace",["RC_Angel",-50]);')}
for k,(n,d,j) in CD.items():E['nm'][k]=n;E['dsc'][k]=d;E['cj'][k]=j
E['nm']['i5966']='柯杜威之耳'
E['cj']['i5966']='.@dex = st.dex; B("bMatk",[(.@dex >= 10) ? .@dex/10*2 : 0]); if (.@dex > 107) { B("bVariableCastrate",[-10]); B("bMatk",[60]); } if (.@dex > 119) { B("bVariableCastrate",[-5]); B("bMatk",[100]); }'
E['dsc']['i5966']='依守護精靈族王之耳朵為樣本而製作的飾品，蘊含著守護精靈族的魔力。\n當基本屬性Dex每+10，MATK+2。\n基本屬性Dex 108以上時，變動詠唱-10%，MATK+60。\n基本屬性Dex 120以上時，變動詠唱再-5%，MATK再+100。\n搭配守護精靈神盾，神盾精煉+7以上時，毀滅彗星的冷卻時間-20秒；+9以上時，-40秒（附有「暴走魔法」時沒有這個效果）。\n搭配三角狂獅獸卡片、裝備書、法杖、雙手杖時，武器精煉每+1，對玩家人類型、喵族的魔法傷害+2%（精煉上限為10）。\n搭配神木嫩葉、守護精靈祈禱之鞋時，另有套裝效果。\n_\n系列 : 頭具 防禦 : 0\n重量 : 30\n防具等級 : 1\n要求等級 : 70\n裝備 : 全職業\n來源：四轉裝備兌換員（兌換券 200 張）'
# ==== 附魔接上
fr=''.join(f'B("bAddRace",["RC_{x}",10]);B("bMagicAddRace",["RC_{x}",10]);' for x in('Angel','Demon','DemiHuman','Undead'))+''.join(f'B("bAddEle",["Ele_{x}",10]);B("bMagicAddEle",["Ele_{x}",10]);' for x in('Holy','Dark','Neutral','Undead'))
for k,c,j,o in(('dsp0','card_27328',fr,'墮落生命卡片'),('dsp2','card_27326','B("bAtkRate",[30]);B("bMatkRate",[30]);B("bMaxHPrate",[30]);B("bHealPower",[30]);','夢羅克行妖術者卡片')):
  x=E['xen']['en'][k];x['js']=f'if(isEq(["{c}"])){{{j}}}'
  for f,s in(('e','；'),('d','\n')):x[f]=x[f].replace(s+o+'遊戲裡還沒有，這個附魔先沒有效果','').replace('夢羅克行妖術者卡片','夢羅克的行妖術者卡片');assert '還沒有' not in x[f]
for i in range(1,5):
  x=E['xen']['en'][f'msy{i}'];x['js']+=' if(isEq(["card_4544"])){B("bBaseAtk",[15]);B("bMatk",[15]);}'
  for f,s in(('e','；'),('d','\n')):x[f]=x[f].replace('時，ATK、MATK+30','時，ATK、MATK+30'+s+'搭配「封印墨蛇君卡片」時，ATK、MATK+15')
C(['msy5','msy3','msy1','card_4544'],'B("bShortAtkRate",[7]);B("bLongAtkRate",[7]);B("bAddClass",["Class_All",5]);',['近／遠距離物理傷害+7%，對全階級對象的物理傷害+5%'])
C(['msy5','msy4','msy2','card_4544'],'B("bMagicAtkEle",["Ele_All",7]);B("bMagicAddClass",["Class_All",7]);',['全屬性魔法傷害+7%，對全階級對象的魔法傷害+7%'])
# ==== 附加能力：官網機率
OLD={'B("bMaxHP",[r]);':0,'B("bMaxSP",[r]);':1,'B("bAtkRate",[r]);':2,'B("bAtk",[r]);':3,'B("bDef",[r]);':4,'B("bFlee",[r]);':5,'B("bHit",[r]);':6,'B("bLongAtkRate",[r]);':17,'B("bShortAtkRate",[r]);':18,'B("bCritAtkRate",[r]);':19,'B("bDelayrate",[-(r)]);':20,'B("bMatkRate",[r]);':31,'B("bMatk",[r]);':32,'B("bVariableCastrate",[-(r)]);':33,'B("bUseSPrate",[-(r)]);':74,'B("bMaxHPrate",[r]);':75,'B("bMaxSPrate",[r]);':76,'B("bCritical",[r]);':92,'B("bAspdRate",[r]);':93,'B("bHealPower",[r]);':94,'B("bPAtk",[r]);':100,'B("bSMatk",[r]);':101,'B("bNonCritAtkRate",[r]);':103,'B("bMagicAtkEle",["Ele_All",r]);':104}
EC={'無':'Neutral','水':'Water','地':'Earth','火':'Fire','風':'Wind','毒':'Poison','聖':'Holy','暗':'Dark','念':'Ghost','不死':'Undead'}
RK={'無':'Formless','不死':'Undead','動物':'Brute','植物':'Plant','昆蟲':'Insect','魚貝':'Fish','惡魔':'Demon','人類':'DemiHuman','天使':'Angel','龍族':'Dragon'}
for i,x in enumerate(['Fire','Holy','Dark','Poison','Neutral','Ghost','Undead']):OLD[f'B("bAddEle",["Ele_{x}",r]);']=21+i
for i,x in enumerate(['Water','Wind','Earth']):OLD[f'B("bAddEle",["Ele_{x}",r]);']=57+i
for i,x in enumerate(['Small','Medium','Large']):OLD[f'B("bAddSize",["Size_{x}",r]);']=28+i;OLD[f'B("bMagicAddSize",["Size_{x}",r]);']=54+i
for i,x in enumerate(['Water','Wind','Earth','Fire','Holy','Dark','Poison','Neutral','Ghost']):OLD[f'B("bMagicAtkEle",["Ele_{x}",r]);']=44+i
OLD['B("bMagicAddEle",["Ele_Undead",r]);']=53
for i,x in enumerate(['Poison','Neutral','Ghost','Water','Earth','Fire','Wind','Holy','Dark']):OLD[f'B("bMagicAddEle",["Ele_{x}",r]);']=60+i
for i,x in enumerate(['Water','Earth','Fire','Wind']):OLD[f'B("bSubEle",["Ele_{x}",r]);']=69+i
B1=lambda f,neg=0:f'B("{f}",[{"-(r)" if neg else "r"}]);'
B2=lambda f,a:f'B("{f}",["{a}",r]);'
el='(無|水|地|火|風|毒|聖|暗|念|不死)屬性'
def tojs(t):
  R=[(r'ATK\+#',B1('bAtk')),(r'ATK\+#%',B1('bAtkRate')),(r'MATK\+#',B1('bMatk')),(r'MATK\+#%',B1('bMatkRate')),(r'MHP\+#',B1('bMaxHP')),(r'MHP\+#%',B1('bMaxHPrate')),(r'MSP\+#',B1('bMaxSP')),(r'MSP\+#%',B1('bMaxSPrate')),(r'DEF\+#',B1('bDef')),(r'MDEF\+#',B1('bMdef')),(r'FLEE\+#',B1('bFlee')),(r'HIT\+#',B1('bHit')),(r'CRI\+#',B1('bCritical')),(r'ASPD\+#',B1('bAspd')),(r'ASPD\+#%|攻擊速度增加\(.*|減少攻擊後延遲#%',B1('bAspdRate')),(r'P\.ATK\+#',B1('bPAtk')),(r'S\.MATK\+#',B1('bSMatk')),(r'RES\+#',B1('bRes')),(r'MRES\+#',B1('bMRes')),
  (r'HP自然恢復速度\+#%',B1('bHPrecovRate')),(r'SP自然恢復速度\+#%',B1('bSPrecovRate')),(r'使用技能(時)?SP消耗(量)?(減少|-)#%',B1('bUseSPrate',1)),(r'技能的?後延遲(減少|-)#%',B1('bDelayrate',1)),(r'變動(詠唱|施法)(時間)?(減少|-)#%',B1('bVariableCastrate',1)),(r'(暴擊傷害\+|必殺技傷害增加)#%',B1('bCritAtkRate')),(r'(治癒量\+|恢復量\+|恢復量增加)#%',B1('bHealPower')),(r'受到治癒量\+#%',B1('bHealPower2')),(r'命中物理傷害\+#%',B1('bNonCritAtkRate')),(r'全屬性魔法傷害\+#%',B2('bMagicAtkEle','Ele_All')),
  (r'近距離(物理)?(攻擊|傷害|攻擊傷害)(\+|增加)#%',B1('bShortAtkRate')),(r'遠距離(物理)?(攻擊|傷害|攻擊傷害)(\+|增加)#%',B1('bLongAtkRate')),(r'擊殺魔物經驗值\+#%',B2('bExpAddRace','RC_All')),
  (r'對所有屬性攻擊的抗性\+#%',B2('bSubEle','Ele_All')),(r'對所有屬性攻擊\(無屬性除外\)的抗性\+#%',''.join(B2('bSubEle','Ele_'+x) for k,x in EC.items() if k!='無'))]
  for p,j in R:
    if re.fullmatch(p,t):return j
  m=re.fullmatch(r'(STR|AGI|VIT|INT|DEX|LUK|POW|STA|WIS|SPL|CON|CRT)\+#',t)
  if m:return B1('b'+m[1].capitalize())
  m=re.fullmatch(el+r'魔法傷害(\+|增加)#%',t)
  if m:return B2('bMagicAtkEle','Ele_'+EC[m[1]])
  m=re.fullmatch('(?:對|給予)'+el+r'怪的(物理|魔法)傷害(\+|增加)?#%',t)
  if m:return B2('bAddEle' if m[2]=='物理' else 'bMagicAddEle','Ele_'+EC[m[1]])
  m=re.fullmatch('對'+el+r'攻擊的抗性\+#%',t)
  if m:return B2('bSubEle','Ele_'+EC[m[1]])
  m=re.fullmatch(r'對(小|中|大)型(魔物|對象)的(物理|魔法)(傷害|攻擊|攻擊傷害)(\+|增加)#%',t)
  if m:return B2('bAddSize' if m[3]=='物理' else 'bMagicAddSize','Size_'+{'小':'Small','中':'Medium','大':'Large'}[m[1]])
  m=re.fullmatch(r'對(一般|首領)(階級|類)?魔物的(物理|魔法)(傷害|攻擊)(\+|增加)#%',t)
  if m:return B2('bAddClass' if m[3]=='物理' else 'bMagicAddClass','Class_'+('Normal' if m[1]=='一般' else 'Boss'))
  m=re.fullmatch(r'(?:無視|對)?(一般|首領)(?:階級魔物|類怪|怪)的(物理|魔法)防禦(率忽視)?#%',t)
  if m:return B2('bIgnoreDefClassRate' if m[2]=='物理' else 'bIgnoreMdefClassRate','Class_'+('Normal' if m[1]=='一般' else 'Boss'))
  m=re.fullmatch(r'擊殺(無|不死|動物|植物|昆蟲|魚貝|惡魔|人類|天使|龍族)型?魔物經驗值\+#%',t)
  if m:return B2('bExpAddRace','RC_'+RK[m[1]])
  raise ValueError(t)
NEW={}
def code(js):
  if js in OLD:return OLD[js]
  return NEW.setdefault(js,110+len(NEW))
FIX={'MATK+1~0':'MATK+1~10','使用技能時SP消耗量 - %':'使用技能時SP消耗量 - 3~10%','MHP + 5~%0':'MHP + 5~10%','攻擊速度增加(攻擊後延遲減少%)3~5%':'攻擊速度增加(攻擊後延遲-3~5%)'}
def pool(k):
  cols=[];tx=[]
  for x in P[k]['Table1']:
    n=x['ItemName'].strip()
    if '隨機能力-' in n:cols.append([]);tx.append({});continue
    if not cols:cols.append([]);tx.append({})
    n=FIX.get(n,n).rstrip(',').strip();w=float(str(x['ItemLevel']).strip().rstrip('%'));m=re.search(r'(\d+)\s*~\s*(\d+)',n) or re.search(r'(\d+)()',n)
    a=int(m[1]);b=int(m[2] or m[1]);assert a<=b,(k,n);t=re.sub(r'\s','',n[:m.start()]+'#'+n[m.end():]);t=re.sub(r'^(MaxHP|MAXHP)','MHP',t);t=re.sub(r'^(MaxSP|MAXSP)','MSP',t)
    js=tojs(t);cols[-1].append([code(js),a,b,w]);tx[-1].setdefault(w,[]).append(re.sub(r'\s+','',n))
  for c in cols:assert abs(sum(q[3] for q in c)-100)<.2,k
  nm=['第一條','第二條'];L=[]
  for i,c in enumerate(tx):
    if i and tx[i]==tx[0]:L=[x.replace('第一條','兩條都是') for x in L];continue
    L.append(f'[{nm[i] if len(tx)>1 else "能力"}（官方機率）]');L+=[f'・各 {w:g}%：'+'、'.join(v) if len(v)>1 else f'・{w:g}%：{v[0]}' for w,v in c.items()]
  return cols,'\n'.join(L)
M={'ro_fire':('煉獄之火',3),'i103152':('王國之力',3),'ro_aura':('鬥魂',15),'ro_holy':('神聖天恩',3),'ro_wind':('念動風神珠',3),'i102644':('自然之力',3),'ro_muta':('變幻魔法石',0),'ro_tomb':('古墓遺物',3),'ro_pot':('植披注射器',0),'ro_sun':('豔陽粉沙',6),'ro_dead':('亡魂的思念記錄',0),'ro_time':('時光超越鑰匙',0),'ro_mech':('機械兵器核心',0),'ro_wing':('聖之羽翼的神秘',2),'graytox':('灰暗劇毒石',0),'i102278':('洛奇的籌碼硬幣',0),'i100487':('洛奇的籌碼硬幣(魔法)',0),'i102343':('洛奇的籌碼硬幣(遠距離)',0),'lokicd':('洛奇的籌碼硬幣(防禦)',0),'i102277':('洛奇的忠告(近距離)',0),'i100488':('洛奇的忠告(魔法)',0),'rokir':('洛奇的忠告(遠距離)',0),'rokid':('洛奇的忠告(防禦)',0),'i100823':('鏡片寶石',2),'i100009':('勝利喜悅',2),'i100481':('戰鬥器超頻',2),'i101670':('強運擦拭布',0),'pendst':('吊墜精工用原石',2),'blkstn':('神奇黑石',2)}
for k,n in(('i100487','魔法'),('i102343','遠距離'),('lokicd','防禦')):
  E['items'][k]={'n':f'洛奇的籌碼硬幣({n})','w':1,'sell':0,'buy':0,'t':'etc','d':f'賭博之神洛奇的籌碼硬幣。幫賭俠紋身附加 2 條隨機能力（{n}系列），卡片和精煉不會消失；再用一次會重抽。\n使用：「附魔」分頁 → 附加能力\n來源：工匠 → 5,000,000z（官方來源、能力和機率查不到，暫定）'}
  E['roi'][k]={'g':'','k':['i410233']};E['qr'].append([k,'裝備改造',5000000,[]])
E['items']['i102278']['n']='洛奇的籌碼硬幣(近距離)'
rog={};one=[]
SR=json.load(open('/tmp/roid.json'))  # 沒放在 E25.items 的道具原本的說明（用 gt.py 倒出 ROI 各道具的 GD.items）
for k,(n,z) in M.items():
  c,t=pool(n);g='O_'+k;rog[g]=c;E['roi'][k]['g']=g
  it=E['items'].get(k)
  if it is None:it=E['items'][k]={**SR[k]}
  d=it['d'].split('\n[')[0]
  if len(c)==1:d=re.sub(r'附加 2 條隨機能力|附加能力，(?=卡片)','附加 1 條隨機能力，' if '附加能力，卡片' in d else '附加 1 條隨機能力',d);one.append(n)
  for q in E['qr']:
    if q[0]==k and z:q[2]=z*1000000
  if z:d=re.sub(r'來源：工匠 → [\d,]+z.*',f'來源：工匠 → {z*1000000:,}z（官方售價）',d)
  else:d=re.sub(r'來源：工匠 → ([\d,]+)z.*',r'來源：工匠 → \1z（官方售價查不到，暫定）',d)
  it['d']=d+'\n'+t;assert '能力和機率' not in it['d'],it['d']
for k,z in(('ro_blood',2),('ro_silver',2),('ro_gold',4)):
  for q in E['qr']:
    if q[0]==k:q[2]=z*1000000
  E['items'][k]['d']=re.sub(r'來源：工匠 → [\d,]+z.*',f'來源：工匠 → {z*1000000:,}z（官方售價；能力和機率查不到，暫定）',E['items'][k]['d'])
E['rog']=rog;E['roc']={str(v):j for j,v in NEW.items()}
E['items']['i100481']['d']=E['items']['i100481']['d'].replace('來源：工匠','來源：邪心獵人軍事基地外圍（闇●邪心獵人 10%，掉落率暫定）、工匠')
E['eq']['i400002']['n']='凱旋之耳';s=json.dumps(E,ensure_ascii=False).replace('勝利之耳','凱旋之耳');E=json.loads(s)
add.save(E);print('單條：',one);print(len(NEW),NEW);print({k:E['raw'][k] for k in('3626','3627','3628')});print(E['items']['i100481']['d']);print(E['items']['graytox']['d'])
