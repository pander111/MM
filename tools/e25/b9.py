# 第 9 批（v588）：戰死者之墓三轉 MVP 13 種＋分身 13 種＋卡片 13 張、戰死者之墓王卡卡冊、副本「與白䳸一起巡邏」。不能重跑兩次
# 來源：官網 219694（prob.tab('Fallen_Card_Album_TW') → web/prob9.json）；仙境全書披肩卡；幻想廳 monster/3225、map/lhz_dun_n；巴哈 6307461、6165577、436718
import json,sys;sys.path.insert(0,'/home/claude/mm/tools/e25')
from lib import *;import add
E=add.load();P=json.load(open('/home/claude/web/prob9.json'))['Fallen']['Table1']
R=lambda v:f'B("bAddRace",["RC_All",{v}]);'
# MVP, 分身, 卡片, 真●卡片, 二轉MVP(技能照抄), 台版等級, 靈魂, 名字, 職業代碼, 職業名, 能力, 效果, 變身, 魔法
T=[(3220,3214,4674,4684,1647,205,'i6816','艾勒梅斯','guillotine','十字斬首者','完全迴避+10，對全種族的物理傷害+15%','B("bFlee2",[10]);'+R(15),'十字刺客',0),
(3221,3215,4675,4685,1649,203,'i6819','瑪嘉雷特','arch_bishop','大主教','MHP+10%，治癒量+15%','B("bMaxHPrate",[10]);B("bHealPower",[15]);','神官',1),
(3222,3217,4676,4687,1650,204,'i6818','迪文','ranger','遊俠','CRI+20，弓攻擊力+15%','B("bCritical",[20]);if(wv=="W_BOW"){B("bAtkRate",[15]);}','神射手',0),
(3223,3218,4677,4688,1648,207,'i6815','哈沃得','mechanic','機械工匠','HIT+20，對全種族的物理傷害+15%','B("bHit",[20]);'+R(15),'神工匠',0),
(3224,3216,4678,4686,1651,202,'i6817','凱特莉娜','warlock','咒術士','MDEF+80，MATK+15%','B("bMdef",[80]);B("bMatkRate",[15]);','超魔導師',1),
(3225,3219,4679,4689,1646,206,'i6814','賽依連','rune_knight','盧恩騎士','ASPD+2，對全種族的物理傷害+15%','B("bAspd",[2]);'+R(15),'騎士領主',0),
(3240,3233,4680,4690,2235,206,'i6814','蘭達','royal_guard','皇家禁衛隊','DEF+350，對全種族的物理傷害+10%','B("bDef",[350]);'+R(10),'聖殿十字軍',0),
(3241,3234,4681,4691,2236,207,'i6815','普拉梅姆','genetic','基因學者','FLEE+20，對全種族的物理傷害+15%','B("bFlee",[20]);'+R(15),'創造者',0),
(3242,3235,4671,4692,2237,202,'i6817','西里亞','sorcerer','妖術師','MHP+10%，MATK+10%','B("bMaxHPrate",[10]);B("bMatkRate",[10]);','智者',1),
(3243,3236,4672,4693,2238,203,'i6819','陳理歐','sura','修羅','MHP+10%，對全種族的物理傷害+10%','B("bMaxHPrate",[10]);'+R(10),'武術宗師',0),
(3244,3237,4682,4694,2239,205,'i6816','科迪','shadow_chaser','魅影追蹤者','對全種族的物理傷害+5%，MATK+15%',R(5)+'B("bMatkRate",[15]);','神行太保',0),
(3245,3238,4673,4696,2240,204,'i6818','雅歐帕奇爾','minstrel','宮廷樂師','MHP+15%，MSP+10%','B("bMaxHPrate",[15]);B("bMaxSPrate",[10]);','搞笑藝人',0),
(3246,3239,4683,4695,2241,204,'i6818','特蘭提尼','wanderer','浪姬舞者','MHP+10%，MSP+15%','B("bMaxHPrate",[10]);B("bMaxSPrate",[15]);','冷豔舞姬',0)]
# 二轉 MVP 的技能（遊戲裡的實際資料）
SK={'1646':[["SM_BASH",10,10],["SM_MAGNUM",25,10],["NPC_CRITICALSLASH",1,10],["NPC_STUNATTACK",5,10],["NPC_FIREATTACK",10,10]],'1647':[["AS_SONICBLOW",10,20],["NPC_CRITICALSLASH",1,10],["NPC_STUNATTACK",5,10],["NPC_POISONATTACK",10,10]],'1648':[["NPC_CRITICALSLASH",1,10],["NPC_WATERATTACK",10,10]],'1649':[["PR_LEXDIVINA",10,20],["NPC_CRITICALSLASH",1,10],["NPC_STUNATTACK",5,10],["NPC_HOLYATTACK",10,10]],'1650':[["NPC_CRITICALSLASH",1,10],["NPC_STUNATTACK",5,10],["NPC_WINDATTACK",10,10]],'1651':[["WZ_STORMGUST",10,20],["WZ_VERMILION",21,20],["WZ_METEOR",11,20],["WZ_HEAVENDRIVE",5,20],["WZ_WATERBALL",5,20]],'2235':[["SM_MAGNUM",9,10],["NPC_CRITICALSLASH",1,20],["NPC_STUNATTACK",5,20],["NPC_HOLYATTACK",5,20]],'2236':[["NPC_CRITICALSLASH",1,20],["NPC_STUNATTACK",5,20],["NPC_FIREATTACK",5,20]],'2237':[["MG_FROSTDIVER",40,20],["MG_LIGHTNINGBOLT",10,20],["MG_THUNDERSTORM",20,20],["MG_FIREBOLT",10,20],["WZ_HEAVENDRIVE",5,20]],'2238':[["NPC_COMBOATTACK",5,20],["NPC_CRITICALSLASH",1,20],["NPC_STUNATTACK",5,20],["NPC_WATERATTACK",5,20]],'2239':[["SM_BASH",10,20],["NPC_CRITICALSLASH",1,20],["NPC_STUNATTACK",5,20],["NPC_POISONATTACK",5,20]],'2240':[["NPC_CRITICALSLASH",1,20],["NPC_STUNATTACK",5,20],["NPC_WINDATTACK",5,20]],'2241':[["NPC_CRITICALSLASH",1,20],["NPC_STUNATTACK",5,20],["NPC_WINDATTACK",5,20]]}
cards={};E['tomb']={'mid':[],'mvp':[]}
for mv,md,cd,tc,sk2,lv,soul,nm,job,jn,ds,js,old,mag in T:
  full=f'闇●{jn} {nm}';ck=f'card_{cd}';cards[full]=ck;sk=SK[str(sk2)]
  for i,n in((mv,full),(md,f'{jn} {nm}')):
    m=MOB[i];L=m['Level'];m['Level']=lv;a,r=mob(i,n,[]);m['Level']=L
    a['sk']=sk if i==mv else [[x,l,max(5,p//2)] for x,l,p in sk];a['boss']=1
    if i==mv:
      a['mvp']=1;r['exp']=r['jexp']=3000000
      r['drops']=[[soul,100],[soul,100],[soul,100],['evilfr',50],['i23016',30],['i20748',5],['i20749',1.5],[ck,.01]]
    else:r['drops']=[[soul,50],['evilfr',10],['i23016',10]];r['exp']=r['exp'] or 300000;r['jexp']=r['jexp'] or 150000
    r['aspd']=500 # 和同地圖的真●系列一樣
    E['mobs'][str(i)]=a;E['raw'][str(i)]=r;E['tomb']['mvp' if i==mv else 'mid'].append(i)
  E['items'][ck]={'n':full+'卡片','w':1,'sell':10,'buy':20,'t':'card','ctype':'garment','eff':{},'d':f'若為{jn}系列時，{ds}。\nBase Lv 175以上時，All State+10。\n披肩精煉+10以上時，All State+10。\n搭配「真●{jn}卡片」時，{"魔法" if mag else "物理"}攻擊時，3% 機率 6 秒內變身為闇●{old}（{"M" if mag else ""}ATK+100）。\n裝備 : 披肩\n掉落：戰死者之墓的{full}（0.01%）\n取得：戰死者之墓王卡卡冊'}
  E['cj'][ck]=f'if(cj.includes("{job}")){{{js}}}if(bl>174){{B("bAllStats",[10]);}}if(r>9){{B("bAllStats",[10]);}}'
  b='bMatk' if mag else 'bBaseAtk'
  E['combo'].append({'i':[ck,f'card_{tc}'],'js':f"""B('abon',["{'mag' if mag else 'hit'}",30,6000,'B("{b}",[100]);']);""",'d':[f'{"魔法" if mag else "物理"}攻擊時 3% 機率 6 秒內變身為闇●{old}（{"M" if mag else ""}ATK+100）']})
L=[(' '.join(x['ItemName'].split())[:-2],float(x['ItemLevel'].strip('%'))) for x in P];assert sorted(n for n,_ in L)==sorted(cards),(L,cards)
E['box']['i108754']=[[cards[n],1] for n,_ in L]
E['items']['i108754']={'n':'戰死者之墓王卡卡冊','w':0,'sell':0,'buy':0,'t':'box','d':'裝有戰死者之墓 MVP 卡片的卡冊，打開可以得到 13 種其中一張（每種 7.692%，照官網公告）。\n（官方是活動和商城獎品，這裡用兌換券換，張數暫定）\n來源：工匠 → 兌換券 300 張'}
E['qr'].append(['i108754','王卡卡冊',0,[['t4tk',300]]])
# ==== 與白䳸一起巡邏（官方：跟著巡邏隊走完冰鱗山丘 5 個巡邏點，每天 1 次，雪花的花葉 2 個）
A,B_,C=21523,21524,21525
E['dun']['eagle']={'n':'與白䳸一起巡邏','lv':200,'gift':{'i1000608':[2,2,2]},'st':[
 {'n':'第 1 巡邏點・出發','tx':'白䳸巡邏隊的隊長赫洛請你跟著上兵莫魯、新兵波羅、二兵托里和一兵帕朗，繞冰鱗山丘走一圈。才剛離開冰封之城，路上就有魔物擋著。（官方只要跟著走，不用打怪，這裡改成幫巡邏隊清路）','kill':[[C,4],[B_,3]],'need':10},
 {'n':'第 2 巡邏點・冰柱','tx':'大石頭下面掛滿了尖尖的冰柱，連大聲說話都會讓它們搖晃。放輕腳步，把聚在底下的魔物清掉。','kill':[[C,5],[A,3]],'need':10},
 {'n':'第 3 巡邏點・冰橋','tx':'前面是一座滑溜溜的冰橋。波羅好奇這些冰到底有多老，莫魯答不出來，只好叫大家專心看路。','kill':[[A,4],[B_,3]],'need':10},
 {'n':'第 4 巡邏點・冰河邊','tx':'一兵帕朗不小心一頭撞上冰柱，碎掉的卻是冰柱。聲音引來了一大群魔物。','kill':[[A,4],[B_,4],[C,4]],'need':15},
 {'n':'第 5 巡邏點・回城','tx':'只剩最後一個巡邏點了。清掉城門外的魔物，就可以向赫洛隊長回報，領取雪花的花葉。','kill':[[A,5],[C,5]],'need':15}]}
add.save(E);print(len(cards),E['raw']['3225'],E['raw']['3219'])
