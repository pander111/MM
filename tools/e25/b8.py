# 第 8 批（v587）：邪靈手套、新鮮玫瑰、巨神蟒的氣息／蛇皮、封印卡片 72 種＋封印王卡卡冊、超高頻推進翼 3 種、研究錄秘笈改回官方做法、週五副本、白晝升起的半月、中央實驗室、幻想叢書 10 本
# 來源：官網 215707、215701（prob.py → web/prob.json、web/prob8.json）、216433、216719、219680、219712、20171031_weekEvent、20171008_eddaMoon、20240305_VRBooks；仙境全書；幻想廳；巴哈 436208、436660。不能重跑兩次
import sys,re,json;sys.path.insert(0,'/home/claude/mm/tools/e25')
from lib import *;import add
E=add.load();P=json.load(open('/home/claude/web/prob.json'));P8=json.load(open('/home/claude/web/prob8.json'));PB=__import__('subprocess')
TK='四轉裝備兌換員（兌換券 200 張）';GN='（官方是轉蛋和活動獎品，這裡用兌換券換）'
C=lambda i,js,d:E['combo'].append({'i':i,'js':js,'d':d})
def item(k,n,d,**o):E['items'][k]={'n':n,'w':0,'sell':0,'buy':0,'t':'etc','d':d,**o}
def gear(i,D,tail,src,note,cj,ser,**o):
  k=f'i{i}';n=o.pop('n');E['eq'][k]=eq(i,n,'\n'.join(D+['_']+tail+([note] if note else [])+['來源：'+src]),src,ser,**o);E['cj'][k]=cj
# ==== 裝備
gear(2980,['MSP+200，MHP+500。','可使用「易燃之網」。','攻擊時、受到攻擊時，會自動發動基米的混亂之心（攻擊時：超自然波 1 級 2%、霜凍之術 10 級 3%、魔力增幅 1 級 1%；被打時：驚聲尖叫 1 級 5%。台版沒寫細節，照公開資料庫）。','搭配「席琳的胸針」時，ATK、MATK+50，攻擊時有機率自動施放聖槍刺擊 1 級、大地墳場 1 級、魔法省悟 1 級，被打時有機率自動施放泥沼地 3 級。','搭配「席琳的胸針-LT」時，ATK、MATK+250，7% 機率自動施放聖槍刺擊 10 級、大地墳場 5 級，1% 機率自動施放魔法省悟 1 級。','搭配「席琳的沾血黑禮服」時，MATK+50，2% 機率自動施放靈魂爆炸 3 級、終極念力 1 級。','搭配「席琳的沾血黑禮服-LT」時，MATK+100，5% 機率自動施放靈魂爆炸 5 級、靈魂連擊 3 級，1% 機率自動施放終極念力 3 級。'],['系列 : 飾品 防禦 : 0','重量 : 10','要求等級 : 110','裝備 : 全職業'],'恐怖玩具工廠的席琳基米（1%）','（掉落地點照官方公告，掉落率官方沒公布，暫定）','B("bMaxHP",[500]); B("bMaxSP",[200]); B(\'skill\',["PF_SPIDERWEB",1]); B("bAutoSpell",["SO_PSYCHIC_WAVE",1,20]); B("bAutoSpell",["HW_MAGICPOWER",1,10]); B("bAutoSpell",["WZ_FROSTNOVA",10,30]); B("bAutoSpellWhenHit",["DC_SCREAM",1,50]);','席琳',n='邪靈手套')
E['dr'].append(['i2980','2996',1])
gear(18848,['MATK+20，精煉每+1，MATK再+5。','用魔法攻擊打倒敵人時，恢復 HP 100。','裝備後每 5 秒消耗 50 HP。','搭配「席琳的胸針」時，固定詠唱-50%；新鮮玫瑰精煉+7以上時，對首領階級的魔法傷害+20%。'],['系列 : 頭具 防禦 : 0','位置 : 頭上','重量 : 20','要求等級 : 1','裝備 : 全職業'],'工匠 → 頭飾製作（沾血硬幣 10 個）','（官方在薑餅城用沾血硬幣換，數量查不到，暫定 10 個）','B("bMagicHPGainValue",[100]); B("bMatk",[20+(r*5)]); B("bHPLossRate",[50,5000]);','席琳',n='新鮮玫瑰')
E['qr'].append(['i18848','頭飾製作',0,[['i7642',10]]])
TX=['基本屬性STR每20，ATK+5。','基本屬性AGI每20，攻擊速度增加（攻擊後延遲-3%）。','基本屬性VIT每20，對無屬性攻擊的抗性+1%。','基本屬性INT每20，變動詠唱-4%。','基本屬性DEX每20，遠距離物理傷害+1%。','基本屬性LUK每20，暴擊傷害+3%。']
VT=['MHP+5%，遠距離物理傷害+8%，天龍氣息傷害+20%','武器精煉每+2，天龍氣息傷害再+8%','武器精煉+9時，天龍氣息傷害再+20%','武器精煉+9以上、A階級時，MHP+3%，MSP+5%，天龍氣息冷卻時間-0.15秒']
gear(19268,['火屬性魔法傷害+1%。','搭配「巨神蟒蛇皮」時：']+TX+['搭配「驚駭森靈皇后魂矛」時：']+[x+'。' for x in VT],['系列 : 頭具 防禦 : 2','位置 : 頭下','重量 : 30','要求等級 : 1','裝備 : 全職業'],'工匠 → 頭飾製作（斷角 150 個＋鍺金石 30 個）','（材料照官方「巨神蟒的氣息秘笈」）','B("bMagicAtkEle",["Ele_Fire",1]);','巨神蟒',n='巨神蟒的氣息');E['loc']['i19268']='l'
E['qr'].append(['i19268','頭飾製作',0,[['i6649',150],['i25731',30]]])
bre=next(c for c in RA['item_combos'] if any(q['Combo']==['FaceWorm_Breath','FaceWorm_Skin'] for q in c['Combos']));bjs=conv(bre['Script'])
H=have();boots=[k for i in [*range(22000,22012),*range(22107,22119),22202] if (k:=f'i{i}') in H]
for i,p in((20717,3),(20718,1)):
  gear(i,['MDEF+10。','搭配時光戰靴、高階時光戰靴系列時，MHP+15%，MSP+5%。','搭配「巨神蟒的氣息」時：']+TX,['系列 : 披肩 防禦 : 38','重量 : 40','要求等級 : 1','裝備 : 全職業'],f'驚駭森靈巢穴的驚駭森靈皇后（{p}%）','（掉落率官方沒公布，暫定）','B("bMdef",[10]);','巨神蟒',n='巨神蟒蛇皮')
  E['dr'].append([f'i{i}','2529',p]);C(['i19268',f'i{i}'],bjs,[x.rstrip('。') for x in TX])
  for b in boots:C([f'i{i}',b],'B("bMaxHPrate",[15]); B("bMaxSPrate",[5]);',['MHP+15%，MSP+5%'])
C(['i630060','i19268'],'B("bMaxHPrate",[5]);B("bLongAtkRate",[8]);B("bSkillAtk",["DK_DRAGONIC_BREATH",20+8*(grf("weapon")/2)]);if(grf("weapon")>=9){B("bSkillAtk",["DK_DRAGONIC_BREATH",20]);if(ggr("weapon")>=4){B("bSkillCooldown",["DK_DRAGONIC_BREATH",-150]);B("bMaxHPrate",[3]);B("bMaxSPrate",[5]);}}',VT)
W={480124:('超高頻物理推進翼','物理',['精煉每+2時，ATK+5、ATK+1%。','精煉每+3時，對全體型對象的物理傷害+3%。','精煉+7時，攻擊速度增加（攻擊後延遲-7%）。','精煉+9時，對無屬性攻擊的抗性+7%。','精煉+11時，近／遠距離物理傷害+10%。'],'B("bBaseAtk",[5*(r/2)]);B("bAtkRate",[(r/2)]);if(r>=3){B("bAddSize",["Size_All",3*(r/3)]);}if(r>=7){B("bAspdRate",[7]);}if(r>=9){B("bSubEle",["Ele_Neutral",7]);}if(r>=11){B("bShortAtkRate",[10]);B("bLongAtkRate",[10]);}','ATK+7%','B("bAtkRate",[7]);','近／遠距離物理傷害+5%','B("bShortAtkRate",[5]);B("bLongAtkRate",[5]);'),
480125:('超高頻魔法推進翼','魔法',['精煉每+2時，MATK+5、MATK+1%。','精煉每+3時，對全體型對象的魔法傷害+3%。','精煉+7時，變動詠唱-7%。','精煉+9時，對無屬性攻擊的抗性+7%。','精煉+11時，全屬性魔法傷害+10%。'],'B("bMatk",[5*(r/2)]);B("bMatkRate",[(r/2)]);if(r>=3){B("bMagicAddSize",["Size_All",3*(r/3)]);}if(r>=7){B("bVariableCastrate",[-7]);}if(r>=9){B("bSubEle",["Ele_Neutral",7]);}if(r>=11){B("bMagicAtkEle",["Ele_All",10]);}','MATK+7%','B("bMatkRate",[7]);','全屬性魔法傷害+5%','B("bMagicAtkEle",["Ele_All",5]);'),
480197:('超高頻強運推進翼','暴擊',['精煉每+2時，ATK+5、CRI+2。','精煉每+3時，對全體型對象的物理傷害+3%。','精煉+7時，攻擊速度增加（攻擊後延遲-7%）。','精煉+9時，對無屬性攻擊的抗性+7%。','精煉+11時，近／遠距離物理傷害+10%。'],'B("bBaseAtk",[5*(r/2)]);B("bCritical",[2*(r/2)]);if(r>=3){B("bAddSize",["Size_All",3*(r/3)]);}if(r>=7){B("bAspdRate",[7]);}if(r>=9){B("bSubEle",["Ele_Neutral",7]);}if(r>=11){B("bShortAtkRate",[10]);B("bLongAtkRate",[10]);}','暴擊傷害+7%','B("bCritAtkRate",[7]);','近／遠距離物理傷害+5%','B("bShortAtkRate",[5]);B("bLongAtkRate",[5]);')}
for i,(n,p,D,js,a,aj,c,cj) in W.items():
  S3=[('i410080','深藍太陽眼鏡','變動詠唱-15%','B("bVariableCastrate",[-15]);'),('i400002','凱旋之耳','技能後延遲-15%','B("bDelayrate",[-15]);'),('i410017','戰鬥核心處理器',c,cj)]
  gear(i,[f'安裝了{p}程序，可與各種道具相容。']+D+[f'搭配「{m}」時，{a}，{t}。' for _,m,t,_ in S3],['系列 : 披肩 防禦 : 38','重量 : 40','防具等級 : 1','要求等級 : 150','裝備 : 全職業'],TK,GN,js,'超高頻',n=n);E['tk'].append(f'i{i}')
  for k,m,t,j in S3:C([f'i{i}',k],aj+j,[a+'，'+t])
# ==== 席琳系列套裝
SP=lambda *L:''.join(f'B("bAutoSpell",["{s}",{l},{r}]);' for s,l,r in L)
C(['i28513','i2980'],'B("bBaseAtk",[50]);B("bMatk",[50]);'+SP(('SO_VARETYR_SPEAR',1,20),('SO_EARTHGRAVE',1,20),('WL_RECOGNIZEDSPELL',1,10))+'B("bAutoSpellWhenHit",["WZ_QUAGMIRE",3,50]);',['ATK、MATK+50','攻擊時 2% 機率自動施放聖槍刺擊 1 級、大地墳場 1 級，1% 機率魔法省悟 1 級','被打時 5% 機率自動施放泥沼地 3 級'])
C(['i28513','i18848'],'B("bFixedCastrate",[-50]);if(grf("head")>=7){B("bMagicAddClass",["Class_Boss",20]);}',['固定詠唱-50%','新鮮玫瑰精煉+7時，對首領階級的魔法傷害+20%'])
C(['i490866','i2980'],'B("bBaseAtk",[250]);B("bMatk",[250]);'+SP(('SO_VARETYR_SPEAR',10,70),('SO_EARTHGRAVE',5,70),('WL_RECOGNIZEDSPELL',1,10)),['ATK、MATK+250','7% 機率自動施放聖槍刺擊 10 級、大地墳場 5 級，1% 機率魔法省悟 1 級'])
C(['i450135','i2980'],'B("bMatk",[50]);'+SP(('WL_SOULEXPANSION',3,20),('WL_TELEKINESIS_INTENSE',1,20)),['MATK+50','2% 機率自動施放靈魂爆炸 3 級、終極念力 1 級'])
C(['i450272','i2980'],'B("bMatk",[100]);'+SP(('WL_SOULEXPANSION',5,50),('AG_SOUL_VC_STRIKE',3,50),('WL_TELEKINESIS_INTENSE',3,10)),['MATK+100','5% 機率自動施放靈魂爆炸 5 級、靈魂連擊 3 級，1% 機率終極念力 3 級'])
E['cj']['i28513']='B("bMaxHP",[500]); B("bMaxSP",[250]); B("bMatkRate",[5]); B("bAspd",[1]); B("bVariableCastrate",[-10]);'
# ==== 封印卡片
import glob
TD={}
for f in glob.glob('/home/claude/web/oi/card_*.txt'):
  for q in re.split(r'\n(?=\| [^|\n-])',open(f).read()):
    m=re.match(r'\| (封印[^|\n]+)\n(封印[^|\n]*?)\s*\| +(?:([-左右]) +\| +)?(.*)',q.strip(),re.S)
    if m:TD[m[1].strip()]=(re.split(r'/|_',f)[-1][:-4],re.sub(r'\n\|.*','',m[4],flags=re.S))
ID='''4480 齊爾-D-01|4481 水晶龍|4482 闇●劍士賽尼亞|4483 德古拉伯爵|4484 蜂后|4485 幽暗夢魘|4486 貝雷傑|4487 伊夫利特|4488 黑暗之王|4489 法老王|4490 月夜貓|4491 闇●神射手 迪文|4492 獸人英雄|4493 塔奧群卡|4494 烏龜將軍|4495 古埃及王|4497 冰暴騎士|4498 嗒妮小姐|4499 元靈武士|4500 獸人酋長|4501 闇●神官 瑪嘉雷特|4502 闇●神工匠 哈沃得|4503 貝思波|4504 虎王|4535 巴基力 蘭特克力斯|4536 阿特羅斯|4537 皮里恩|4538 白素貞|4539 墮落大神官 悉潘|4540 死靈騎士|4541 闇●超魔導師 凱特莉娜|4542 迪塔勒泰晤勒斯|4543 卡崙|27209 女王甲蟲|27210 魔劍士 達納托斯的記憶|27211 巴風特|27212 蟻后|27213 闇●搞笑藝人 雅歐帕奇爾|27214 闇●智者 西里亞|27215 闇●武術宗師 陳理歐|27216 闇●創造者 普拉梅姆|27217 闇●神行太保 科迪|27218 闇●聖殿十字軍 蘭達|27219 闇●冷豔舞姬 特蘭提尼|27220 將軍大賢|27221 喬伊亞|27222 淘汰者傅立葉|27224 守護者卡德斯|27225 時間支配者|300194 劇毒凱美拉|300195 波伊塔塔|300196 憤怒月夜貓|300197 憤怒德古拉伯爵|300198 青冠龍|300199 蜘蛛戰車|300200 甦醒水晶龍|300201 汙染蜘蛛女王|300202 汙染黑暗之王|300203 堅硬穆希貝斯寇|300204 古代伍坦防禦者|300205 不祥烏龜將軍|300206 R-48-85-BESTIA|300207 光芒泰迪熊|300208 古代塔奧群卡|300209 滅絕古埃及王'''
ID={int(x.split(' ',1)[0]):'封印'+x.split(' ',1)[1] for x in ID.split('|')}
rr='(r>=15?{}:{})'.format
def many(f,L,v):return ''.join(f'B("{f}",["{x}",{v}]);' for x in L)
SZ=['Size_Small','Size_Medium','Size_Large'];mdr='B("bSubSize",["Size_All",{0}]);B("bMagicSubSize",["Size_All",{0}]);'.format
OV={4482:f'B("bMaxHPrate",[{rr(7,5)}]);B("bMaxSPrate",[{rr(7,5)}]);B("bHPRegenRate",[50,{rr(10000,15000)}]);B("bSPRegenRate",[10,{rr(10000,15000)}]);',
4493:f'B("bMaxHPrate",[{rr(75,50)}]);B("bDef",[-50]);B("bMdef",[-50]);',4494:f'B("bAddClass",["Class_All",{rr(15,10)}]);B("bAutoSpell",["SM_MAGNUM",10,15]);',
4541:f'B("bIgnoreMdefClassRate",["Class_Normal",100]);B("bVariableCastrate",[{rr(120,150)}]);B("bSPrecovRate",[-{rr(120,150)}]);',
27209:f'B("bAddRace2",["RC2_SCARABA",{rr(25,15)}]);',
27213:f'if(["W_MUSICAL","W_WHIP"].includes(wv)){{B(\'skill\',["BA_POEMBRAGI",{rr(7,5)}]);}}B("bFlee",[{rr(15,10)}*(st.vit>=110?2:1)]);',
27214:f'B("bAutoSpellWhenHit",["SA_LANDPROTECTOR",{rr(3,1)},50]);B("bMatkRate",[{rr(5,3)}*(st.dex>=110?2:1)]);',
27215:f'B("bAutoSpellWhenHit",["MO_INVESTIGATE",{rr(3,1)},50]);B("bAddClass",["Class_All",{rr(5,3)}*(st.agi>=110?2:1)]);',
27216:f'B("bAutoSpellWhenHit",["AM_ACIDTERROR",{rr(3,1)},50]);B("bCritical",[{rr(15,10)}*(st.str>=110?2:1)]);',
27217:f'B("bAutoSpellWhenHit",["ST_FULLSTRIP",1,50]);B("bHit",[{rr(15,10)}*(st.luk>=110?2:1)]);',
27218:f'B("bAutoSpellWhenHit",["CR_GRANDCROSS",{rr(7,5)},50]);B("bMaxHPrate",[{rr(7,5)}+(st.int>=110?5:0)]);',
27219:f'if(["W_MUSICAL","W_WHIP"].includes(wv)){{B(\'skill\',["DC_FORTUNEKISS",{rr(7,5)}]);}}B("bFlee",[{rr(15,10)}*(st.vit>=110?2:1)]);',
27220:f'if(["W_1HSWORD","W_2HSWORD"].includes(wv)){{B("bBaseAtk",[{rr(75,50)}]);}}',
27224:many('bSubEle',['Ele_Holy','Ele_Ghost'],-100)+many('bSubEle',['Ele_'+x for x in('Fire','Water','Earth','Wind','Dark','Undead')],rr(30,20)),
300196:f'B(\'skill\',["PA_PRESSURE",{rr(3,2)}]);',300197:f'B(\'skill\',["PF_HPCONVERSION",1]);B("bMaxSP",[{rr(-500,-1500)}]);',
300200:'B("bMagicAtkEle",["Ele_Water",10+2*r+(r>=15?10:0)]);',300201:many('bMagicAtkEle',['Ele_Water','Ele_Earth'],rr(75,50))+f'B("bSubEle",["Ele_All",{rr(-40,-60)}]);',
300203:''.join(f'B("bSubRace",["RC_{x}",{rr(22,15)}]);' for x in('Dragon','Demon','Brute')),300204:'B("bSubClass",["Class_Boss",15+(r>=10?10:0)+(r>=15?10:0)]);',
300205:'B("bDef",[15]);B("bMdef",[3]);'+mdr(rr(19,15)),300206:f'B("bAddEle",["Ele_Poison",{rr(30,20)}]);',300207:'B("bUseSPrate",[15]);B("bMagicAtkEle",["Ele_Holy",2*r+(r>=15?7:0)]);',
300208:'B("bIgnoreDefClassRate",["Class_Boss",15+(r>=10?10:0)+(r>=15?10:0)]);',300195:many('bAddRace',['RC_Brute','RC_Insect'],rr(30,20))+many('bAddEle',['Ele_Wind','Ele_Earth'],rr(30,20)),
4498:f'B("bMaxHPrate",[{rr(-50,-60)}]);B("bMaxSPrate",[50]);B("bAddMonsterDropItem",["i513",100]);',300194:'B("bMaxHP",[500]);B("bMaxSP",[100]);B("bMaxHPrate",[(r>=15?12:r>=12?8:0)]);B("bMaxSPrate",[(r>=15?12:r>=12?8:0)]);'}
CT={'helmet':'head','body':'armor','cloak':'garment','shoes':'shoes','weapon':'weapon','shield':'shield','acc':'acc'};CN={'head':'頭具','armor':'鎧甲','garment':'披肩','shoes':'鞋子','weapon':'武器','shield':'盾牌','acc':'飾品'}
AL=[(x['ItemName'].strip()[:-2],float(x['ItemLevel'].strip('%'))) for x in P8['Sealed_Card']['Table1']];NAME={v:f'card_{k}' for k,v in ID.items()}
def fix(t):
  t=t.replace('／','/');t=re.sub(r'\s*\n\s*','\n',t.strip());t=re.sub(r'(?<=[，,])\n','',t);t=t.replace('對象對象','對象').replace('。。','。').replace('自動唸咒、','自動唸咒 ').replace(', ','，').replace(',','，').replace('、霜','，霜');t=re.sub(r' +%','%',t);return t.rstrip('，')
AB=set(n for n,_ in AL)
for i,n in ID.items():
  s,d=TD[n];ct=CT[s];k=f'card_{i}';src='封印王卡卡冊' if n in AB else '四轉裝備兌換員（兌換券）'
  js=OV.get(i) or conv(ETC[i]['Script'])
  E['items'][k]={'n':n+'卡片','w':1,'sell':10,'buy':20,'t':'card','ctype':ct,'eff':{},'d':fix(d)+f'\n裝備 : {CN[ct]}\n'+('' if n in AB else '（官方是活動獎品，這裡用兌換券換）\n')+'取得：'+src};E['cj'][k]=js
  if n not in AB:E['t4c'][k]=150
miss=[n for n in AB if n not in NAME];assert not miss,miss;assert abs(sum(p for _,p in AL)-100)<.6,sum(p for _,p in AL)
E['box']['i22829']=[[NAME[n],round(p*10)] for n,p in AL]
item('i22829','封印王卡卡冊','襄銀的卡冊，打開可以得到 41 種封印卡片其中一張（機率照官網公告）。\n（官方是活動和消費獎品，這裡用兌換券換，張數暫定）\n來源：工匠 → 兌換券 100 張',t='box');E['qr'].append(['i22829','封印卡片',0,[['t4tk',100]]])
q=lambda n:NAME['封印'+n]
C(['i480341',q('齊爾-D-01')],'B("bDelayrate",[8]);B("bAddClass",["Class_Boss",12]);',['技能後延遲+8%，對首領階級的物理傷害+12%'])
C(['i480341','card_4403',q('齊爾-D-01')],'B("bDelayrate",[-30]);B("bPAtk",[15]);',['技能後延遲-30%，P.ATK+15'])
C(['i480939',q('齊爾-D-01')],'B("bAddClass",["Class_Boss",12]);',['對首領階級的物理傷害+12%'])
C(['i480939','card_4403',q('齊爾-D-01')],'B("bDelayrate",[-30]);B("bPAtk",[15]);',['技能後延遲-30%，P.ATK+15'])
C(['i400109',q('波伊塔塔')],'B("bAddEle",["Ele_Poison",25]);B("bAddEle",["Ele_Water",25]);',['對毒屬性、水屬性對象的物理傷害+25%'])
C(['i400110',q('貝雷傑')],'B("bAddClass",["Class_Boss",8]);',['對首領階級的物理傷害+8%'])
C(['i400111',q('貝思波')],'B("bVariableCastrate",[-3]);B("bMagicAddClass",["Class_Boss",5]);',['變動詠唱-3%，對首領階級的魔法傷害+5%'])
C(['i400511',q('女王甲蟲')],'B("bAddClass",["Class_Boss",30]);',['對首領階級的物理傷害+30%'])
C(['i470122',q('月夜貓')],'B("bFixedCast",[-200]);',['固定詠唱-0.2秒'])
C(['i470204',q('墮落大神官 悉潘')],'B("bMaxSPrate",[15]);B("bMagicAddEle",["Ele_Holy",10]);',['MSP+15%，對聖屬性對象的魔法傷害+10%'])
C(['card_4169',q('黑暗之王')],'B("bMaxHPrate",[(grf("shoes")>=15?15:10)]);B("bMaxSPrate",[(grf("shoes")>=15?15:10)]);',['MHP、MSP+10%；鞋子精煉+15以上時，MHP、MSP再+5%'])
C([q('黑暗之王'),q('汙染黑暗之王')],'B("bMagicAtkEle",["Ele_Fire",(grf("shoes")>=15?12:8)]);B("bSkillAtk",["WZ_METEOR",(grf("shoes")>=15?12:8)]);',['火屬性魔法傷害、隕石術傷害+8%；鞋子精煉+15以上時再+4%'])
C([q('月夜貓'),q('憤怒月夜貓')],"B('abon',[\"hit\",20,5000,'B(\"bFlee2\",[5]);']);",['攻擊時 2% 機率 5 秒內變身為月夜貓（完全迴避+5）'])
C([q('烏龜將軍'),q('不祥烏龜將軍')],mdr(3)+'B("bHit",[15]);B("bAddSize",["Size_All",10]);',['受到全體型對象的傷害再-3%，HIT+15，對全體型對象的物理傷害+10%'])
for b in('i2346','i2347'):C([b,q('甦醒水晶龍')],'B("bAutoSpellWhenHit",["WZ_WATERBALL",3,10]);',['受到物理攻擊時 1% 機率自動施放水球術 3 級'])
# ==== 研究錄：亡者邪惡氣息（官方機率）、兩本秘笈改回製作配方
src=open('/home/claude/mm/tools/e25/b7.py',encoding='utf8').read();a=src.index('OLD={');b=src.index("M={'ro_fire'");g=dict(P=P);g['re']=re
s=src[a:b].replace('NEW={}','NEW={j:int(k) for k,j in ROC.items()}');g['ROC']=E['roc'];exec(s,g)
_t=g['tojs']
def tj(t):
  t=t.replace('++','+');m={'攻擊速度增加(減少攻擊後延遲-#%)':'ASPD+#%','對所有屬性(無屬性除外)攻擊的抗性+#%':'對所有屬性攻擊(無屬性除外)的抗性+#%'}.get(t,t);m=re.sub('^遠距離攻擊增加\\+','遠距離攻擊+',m);return _t(m)
g['tojs']=tj
c,t=g['pool']('亡者邪惡氣息');E['rog']['O_deadaura']=c;E['roc']={str(v):j for j,v in g['NEW'].items()}
B1=['i32285','i490094','i32286','i32287','i32288','i490095'];B2=['i490170','i490173','i490175','i490191','i490192','i490198']
item('deadaura','亡者邪惡氣息','含有在戰死者之墓蘊涵的邪惡氣息。幫思念體破壞因子、忿恨因子研究錄附加 2 條隨機能力，卡片不會消失；再用一次會重抽。\n使用：「附魔」分頁 → 附加能力\n來源：保羅協夫的研究室通關獎勵（數量暫定）、工匠 → 5,000,000z（官方售價查不到，暫定）\n'+t)
E['roi']['deadaura']={'g':'O_deadaura','k':B1+B2};E['gift'].setdefault('lab4',{})['deadaura']=[1,1,2]
for k in('bookro1','i102791'):del E['roi'][k]
E['qr']=[x for x in E['qr'] if x[0] not in('bookro1','i102791')]+[['deadaura','裝備改造',5000000,[]]]
for k,n,mm,mt,L,ob,sp in(('bookro1','思念體破壞因子研究錄',[['evilfr',200],['i23016',200],['i25731',30]],'邪念碎片 200、咒怨碎片 200、鍺金石 30',B1,'bkbox1',10),('i102791','思念體忿恨因子研究錄',[['evilfr',300],['i23016',1000],['i25731',1000],['i25729',1000]],'邪念碎片 300、咒怨碎片 1,000、鍺金石 1,000、影子神秘金屬 1,000',B2,'bkbox2',10)):
  item(k,n+'秘笈',f'記載{n}做法的秘笈。\n拿去工匠 → 研究錄製作，加上{mt}，可以做出 6 種{n}其中一本（材料照官方）。\n來源：工匠 → 神秘咒語集 {sp} 本（官方是用神秘咒語集隨機抽，機率查不到，暫定）')
  item(ob,n+'（未鑑定）',f'照秘笈做出來的研究錄，打開才知道是哪一篇（6 種，每種機率一樣）。\n來源：工匠 → 研究錄製作（{n}秘笈＋材料）',t='box',w=1);E['box'][ob]=[[x,1] for x in L]
  E['qr']+=[[k,'研究錄製作',0,[['i23817',sp]]],[ob,'研究錄製作',0,[[k,1]]+mm]]
# ==== 週五副本、白晝升起的半月
item('i25235','附魔原石','可鑲嵌在附魔飾品上的寶石原石。資深附魔師可以用它幫國王守護之戒和一般飾品附魔。\n來源：週五副本')
item('i25088','夢境碎片','從某人殷切期望的夢中取得之碎片，感到有一股未知的力量。用來幫主教項鍊附魔。\n來源：副本「白晝升起的半月」')
item('i23063','冰凍之夢','從某人的夢中掉落之碎片，看得出許多夢想在浮動著。使用後得到 17 個夢境碎片（官方隨機 15～20 個）。\n來源：白晝升起的半月（困難）的憤怒的水晶龍幻影（15%）',t='box');E['pack']={'i23063':[['i25088',17]]}
gear(28483,['古代某位國王所戴的守護之戒。','Base Lv每25，MHP+1%、MSP+1%（最多算到 Lv175）。','附魔：「附魔」分頁的資深附魔師，用附魔原石鑲第 4 → 3 洞。'],['系列 : 飾品（右邊） 防禦 : 0','重量 : 1','要求等級 : 99','裝備 : 全職業'],'週五副本的亡者君王（Lv99 版 1%、Lv160 版 30%）','','B("bMaxHPrate",[min(bl/25,7)]);B("bMaxSPrate",[min(bl/25,7)]);','週五副本',n='國王守護之戒')
gear(28387,['依女神弗蕾亞的項鍊而製作的聖物。','本身沒有能力，要去「附魔」分頁找神殿物品管理員，用夢境碎片附上女神的力量。'],['系列 : 飾品 防禦 : 0','重量 : 20','要求等級 : 80','裝備 : 全職業'],'白晝升起的半月的憤怒的大神官（1%）','','','白晝升起的半月',n='主教項鍊')
E['items']['card_27025']={'n':'亡者君王卡片','w':1,'sell':10,'buy':20,'t':'card','ctype':'acc','eff':{},'d':'DEF+30、MDEF+10。\n受到物理和魔法攻擊時，20% 機率讓敵人沉默。\n裝備 : 飾品\n掉落：週五副本的亡者君王（0.01%）'};E['cj']['card_27025']='B("bDef",[30]); B("bMdef",[10]); B("bAddEffWhenHit",["Eff_Silence",2000]);'
X={'i25235','i25088'}
def mo(i,n,D=(),lv=0,**o):
  s=MOB[i];L=s['Level']
  if lv:s['Level']=lv
  a,r=mob(i,n,list(D),extra=X);s['Level']=L
  for k in('sk','boss','mvp'):
    if k in o:a[k]=o[k]
  a.setdefault('sk',[]);E['mobs'][str(i)]=a;E['raw'][str(i)]=r
for x,b in((0,3660),(1,3661)):mo(b,'夢魘',sk=[['NPC_DARKNESSATTACK',3,10]]);mo(b+2,'南瓜先生',sk=[['NPC_FIREATTACK',3,10]]);mo(b+4,'綠腐屍',sk=[['NPC_POISON',3,10]]);mo(b+6,'紅蝙蝠',sk=[['NPC_BLOODDRAIN',1,5]])
for i,p in((3658,1),(3659,30)):mo(i,'亡者君王',[['i28483',p],['card_27025',.01]],sk=[['NPC_DARKBREATH',5,10],['NPC_BLEEDING',3,10],['WZ_STORMGUST',5,5]],boss=1,mvp=1)
FR='大地生命最活躍的星期五，吉芬塔地下出現了古代國王的傳聞。瑪利亞久在吉芬塔裡打開了通往那裡的門。'
def fri(n,lv,b,k,gf):return {'n':n,'lv':lv,'days':[5],'gift':{'i25235':gf},'st':[{'n':'吉芬塔地下','tx':FR+'先打倒 100 隻徘徊的魔物。','kill':[[b,4],[b+2,6],[b+4,6],[b+6,4]],'need':100},{'n':'亡者君王','tx':'寶箱旁邊的怪異雕像裂開了，沉睡的亡者君王睜開眼睛。（官方要用附魔原石喚醒雕像，每次 10% 機率，這裡改成一定出現）','boss':[k]}]}
E['dun']['fri']=fri('週五副本',99,3660,3658,[12,18,24]);E['dun']['fri2']=fri('週五副本（Lv160）',160,3661,3659,[16,24,32])
MB=lambda e:(3510+e,3511+e,3512+e,3513+e,3514+e,3515+e,3516+e)
for e,L in((0,(0,68,65,0,75,0,80)),(8,(0,100,100,0,105,0,110))):
  A=MB(e)
  for i,n,l in zip(A,('神殿護衛','憤怒的信徒','憤怒的信徒','憤怒的狗','憤怒的大神官','冰凍之心','憤怒的儒閔'),L):
    D=[['i25088',100]] if i in(A[4],A[6]) else [];
    if i==A[4]:D.append(['i28387',1])
    mo(i,n,D,l,sk={A[4]:[['AL_HEAL',5,10],['PR_LEXDIVINA',3,10]],A[6]:[['WZ_FROSTNOVA',5,10],['WZ_STORMGUST',5,10]],A[3]:[['SM_BASH',5,15]]}.get(i,[]),boss=1 if i in(A[4],A[6]) else False)
for i,l in((3517,65),(3525,90)):mo(i,'憤怒的冰巨人',[],l,sk=[['SM_BASH',5,15]])
mo(3526,'憤怒的水晶龍幻影',[['i23063',15],['i616',15],['i617',25],['i607',25]],120,sk=[['WZ_STORMGUST',10,15],['WZ_FROSTNOVA',10,15]],boss=1,mvp=1)
def moon(n,e,**o):
  g,b1,b2,dog,bp,ic,lu=MB(e);st=[{'n':'夢中的神殿','tx':'阿盧納貝茲教皇越睡越沉，尼樂研大神官請你們走進教皇的夢裡。夢中的神殿裡，護衛和信徒正在攻擊教皇！','kill':[[g,6],[b1,4],[b2,4]],'need':26},{'n':'神殿的大神官','tx':'帶頭的大神官擋住了出口。打倒他，讓教皇逃出去。','boss':[bp]},
   {'n':'拉赫的街道','tx':'教皇的雙胞胎哥哥儒閔也加入了。一路上的護衛越來越多，連狗都追了上來。','kill':[[g,8],[dog,2],[b1,3],[b2,3]],'need':84},{'n':'街口的大神官','tx':'又一位憤怒的大神官守在街口，不讓教皇離開城鎮。','boss':[bp]},
   {'n':'冰之洞窟','tx':'逃進冰洞之後，溫柔的儒閔忽然變了一個人。冰凍的心一顆一顆亮了起來。','kill':[[ic,6]],'need':6},{'n':'憤怒的儒閔','tx':'「為什麼只有妳……」憤怒的儒閔朝教皇走過來。阻止他！','boss':[lu]}]
  if e:st.append({'n':'憤怒的水晶龍幻影','tx':'夢還沒有醒。洞窟深處，隱藏在夢裡的水晶龍幻影展開了翅膀。','boss':[3526]})
  return {'n':n,'lv':o['lv'],**o,'gift':{'i25088':[2,4,6]},'st':st}
E['dun']['moon']=moon('白晝升起的半月',0,lv=80,max=129);E['dun']['moonh']=moon('白晝升起的半月（困難）',8,lv=130)
# ==== 中央實驗室（三輪隨機王，權重照公開資料庫；庫布林遊戲裡沒有，先不放）
MN=[1089,1092,1088,1096,1093,1120,1090];rd=lambda L:[[i,7] for i in L]+[[i,2] for i in MN]
E['dun']['clab']={'n':'中央實驗室','lv':140,'rnds':[rd([1087,1147,1190,1115,1086,1038,1159,1389,1046,1059,1150,1688,1039]),rd([1157,1112,1251,2068,1373,2156,1272,1630,1252,1779,1708]),rd([1623,1418,1312,1785,1734,1719,1768,2087,1751,2253,2255,1832,1874])],'st':[
 {'n':'第一階段','tx':'輸入密碼、拉下主開關，優配擂斯的中央實驗室重新運轉了。MA-4885：「開始轉換，第一階段。」身分不明的生物出現在實驗臺上！（每次隨機出現 20 種魔物其中一隻，13 種是 MVP）','boss':'w0'},{'n':'第二階段','tx':'機器的聲音越來越大。「第二階段。」這次出現的東西更加危險。','boss':'w1'},{'n':'第三階段','tx':'「最終階段，轉換程序。」整座實驗室都在震動。','boss':'w2'}]}
# ==== 幻想叢書
def vm(i,n,lv,hp,df,md,ele,race,size,atk,sk,boss=0):
  E['mobs'][str(i)]={'n':n,'ele':ele,'race':race,'size':size,'beh':'主動','rng':1,'ws':200,'sk':sk,**({'boss':1} if boss else {})}
  E['raw'][str(i)]={'lv':lv,'hp':hp,'atk':atk,'batk':lv+50,'matk':atk//3,'rdef':df,'rmdef':md,'vdef':lv//2+20,'smdef':lv//4+15,'flee':100+lv+60,'hit':150+lv+70,'exp':hp//12,'jexp':hp//12,'int':40,'aspd':900,'drops':[]}
vm(990301,'萊比',105,210000,300,100,'無1','人形','中',700,[['SM_BASH',10,20],['KN_PIERCE',5,10]],1);vm(990302,'萊比分身',105,54000,150,75,'無1','人形','中',500,[['SM_BASH',5,15]]);vm(990303,'那時的記憶',99,12000,66,34,'無1','惡魔','中',350,[['NPC_DARKNESSATTACK',2,15]]);vm(990304,'無名惡魔',105,189000,300,100,'暗2','惡魔','中',700,[['NPC_DARKBREATH',3,15],['NPC_BLEEDING',3,10]],1);vm(990305,'公文',100,10000,62,20,'無1','無形','小',300,[['NPC_PIERCINGATT',2,10]])
S={1000933:'小筆記本和鋼筆',1000935:'橘子巧克力',1000936:'茶壺和茶杯套組',1000932:'四葉幸運草書籤',1000926:'咪咪貼紙',1000998:'白色手帕',1000927:'讀書記錄表',1000928:'手環',1000929:'金屬方塊',1000930:'愛心餅乾',1000931:'迷你加農砲組',1000941:'封印繃帶',1000945:'深淵之鏡',1000952:'白三葉草戒指',1000950:'小型傑勒比結晶',1000951:'吃一口的蘋果',1000946:'叉匙',1000948:'舊領帶',1001016:'紓壓果凍',1001043:'克里圖拉學院娃娃',1001340:'童話書',1001339:'手製肉乾',1001338:'冒險家的背包'}
sub='（官方沒公布這本的魔物，用相近的魔物代替）'
BK=[('001','富家千金想安靜過生活',[1000933,1000935,1000936,1000932],[{'n':'利利姆宮花園','tx':'阿格妮絲拉著你一起讀這本羅曼史：你們成了大公爵家的公主和護衛騎士。花園裡，四個一模一樣的人影圍了上來。','kill':[[990302,4]],'need':4},{'n':'萊比','tx':'一連串的神秘事件都不是巧合。兇手萊比終於露出真面目！','boss':[990301]}]),
('002','某個科學家的逃生記錄',[1000926,1000998],[{'n':'毀葛原野','tx':'櫻櫻美蝶子，開始記錄。科學家從非法實驗室逃了出來，正在毀葛原野上找撤退點，諾博斯擋住了去路。（官方是野外任務）','kill':[[1715,4],[1718,5]],'need':15}]),
('003','埃琳娜 博克巴，偉大的火焰',[1000927,1000928,1000929],[{'n':'阿米希提婭秘密實驗室','tx':'賈娜和伊利亞寫了一本讚美大隊長的傳記。跟著埃琳娜潛入秘密實驗室，搜出文件和金庫！'+sub,'kill':[[3627,5]],'need':10}]),
('004','誰都可以輕鬆培養觀賞用植物（實務篇）',[1000930,1000931],[{'n':'觀賞用植物實務','tx':'德布梨絲：「任何人都能種植植物，連貓咪也能做到！」鬆土、澆水、施肥，還要把雜草拔乾淨。（官方是純對話，沒有戰鬥）','kill':[[1080,4],[1078,3],[1081,3]],'need':10}]),
('005','我與我',[1000941,1000945],[{'n':'那時的記憶','tx':'「跟隨我，你就能變得強大。」修道者走進旅館、酒館、會客室、宅邸，每個房間裡都有那時的記憶。','boss':[990303]*4},{'n':'無名惡魔','tx':'明鏡修道院的最深處，耳邊那道甜美的聲音現出原形。','boss':[990304]}]),
('006','生研餐～賽依連溫莎的毀葛度假料理篇～',[1000952],[{'n':'採集食材','tx':'賽依連、瑪嘉雷特和凱特莉娜在毀葛的海灘度假。今天的菜單需要蛤蜊 10 隻、螃蟹 5 隻。（官方是野外任務）','kill':[[1074,4],[1073,2]],'need':15}]),
('007','飼育天使波利～作夢的波利～',[1000950,1000951],[{'n':'波利德拉','tx':'天才宮廷魔法師邁倫寫的養成遊戲。陪小波利在波利德拉度過 10 個月！'+sub,'kill':[[1002,4],[1031,3],[1113,3]],'need':15},{'n':'勇士修行會','tx':'小波利報名了勇士修行會，最後的對手是一隻天使波利。','boss':[1096]}]),
('008','只有我是學院的純種人類',[1000946,1000948],[{'n':'對戰房間','tx':'「若不假裝戰鬥，他們不會放過我們。」伊芙和 326 號被帶進了對戰房間。'+sub,'kill':[[3627,4],[3626,1]],'need':8}]),
('009','克里圖拉業務手冊',[1001016,1001043],[{'n':'克里圖拉學院','tx':'馬布侖老師帶新人導覽學院。二樓的公文堆得太高，自己動了起來！','kill':[[990305,6]],'need':10}]),
('012','彩虹彼端的大冒險',[1001340,1001339,1001338],[{'n':'越過沙漠','tx':'在小小村裡懷有夢想的蒂比，和同伴一起出發去找彩虹湖泊。第一次離開村子，先越過沙漠。'+sub,'kill':[[1106,4],[1107,4]],'need':12},{'n':'爬上雪山','tx':'「我的耳朵要掉了！」雪山上的風又冷又強。','kill':[[1243,4]],'need':8},{'n':'蓊鬱的森林','tx':'彩虹湖泊就在森林的某處。趕走擋路的魔物，讓蒂比許下願望。','kill':[[1060,3],[1306,3]],'need':8}])]
wh={}
for n,t,L,st in BK:
  E['dun']['vr'+n]={'n':f'幻想叢書{n} {t}','lv':100,'vr':[f'i{x}' for x in L],'st':st}
  for x in L:wh[x]=f'幻想叢書{n}《{t}》'
BU={'001':(1000932,'INT+5、FLEE+30。',{'int':5,'flee':30}),'002':(1000998,'MHP+10%，MSP+5%。',{'hpP':10,'spP':5}),'003':(1000927,'遠距離物理傷害+10%。',{'longP':10}),'005':(1000945,'ASPD+3，誘導攻擊機率+10%。',{'aspdA':3,'sureP':10}),'006':(1000952,'全能力+5，ATK+2%，MATK+2%。',{**{k:5 for k in('str','agi','vit','int','dex','luk')},'atkP':2,'matkP':2}),'007':(1000951,'暗、聖、水、地、火屬性魔法傷害+10%。',{'mEle':{k:10 for k in'暗聖水地火'}}),'008':(1000948,'對人形的物理、魔法傷害+7%，受到人形的傷害-7%。',{'race':{'人形':7},'mRace':{'人形':7},'resRace':{'人形':7}}),'009':(1001043,'DEF+400，MDEF+100。',{'def':400,'mdef':100})}
BI={'001':101522,'002':101523,'003':101524,'005':101835,'006':101705,'007':101706,'008':101837,'009':101834}
G='幻想叢書';bs={v[0] for v in BU.values()}
item('i1000924','幻想叢書書籤','幻想叢書專用書籤，每次看書籤時，都會想起在幻想叢書中經歷的片刻。\n用途：工匠 → 幻想叢書\n來源：幻想叢書各本通關（每人 1 個）');item('i1000925','幻想叢書閱讀紀念小卡','為感謝完讀幻想叢書的讀者贈送的紀念小卡，收集越多，就可以炫耀你的閱讀量！\n用途：工匠 → 幻想叢書\n來源：幻想叢書各本通關（每人 1 張）')
for x,n in S.items():
  item(f'i{x}',n,(f'幻想叢書的紀念品，可以在工匠 → 幻想叢書換主角 BUFF 小卡。' if x in bs else '幻想叢書的紀念品，1 個可以在工匠 → 幻想叢書換 1 張閱讀紀念小卡（官方拿來換服飾小娃娃，遊戲沒有服飾，改成換小卡）。')+f'\n來源：{wh[x]}通關時隨機得到一種')
  if x not in bs:E['qr'].append(['i1000925',G,0,[[f'i{x}',1]]])
for k,i in BI.items():
  s,t,e=BU[k];item(f'i{i}',f'幻想叢書 {k}',f'使用後 30 分鐘：{t}\n主角 BUFF 只能有一種，用新的會蓋掉舊的。\n（官方一張小卡 10 天內無限次使用，這裡改成一次換 20 張，用一次少一張）\n來源：工匠 → 幻想叢書（閱讀紀念小卡 10、書籤 10、{S[s]} 20）')
  E.setdefault('bufi',{})[f'i{i}']={'d':1800,'e':e};E['qr'].append([f'i{i}',G,0,[['i1000925',10],['i1000924',10],[f'i{s}',20]],20])
for i,n,f in((101404,'幻想成長藥水','be'),(101406,'幻想職業成長藥水','je')):
  item(f'i{i}',n,f'使用後獲得 {"Base" if f=="be" else "Job"} 經驗 100,000（Base Lv 200 以上只有 10,000）。\n來源：'+('幻想叢書各本通關（Lv130～149 1 瓶、150～169 2 瓶、170 以上 5 瓶）、' if f=='be' else '')+'工匠 → 幻想叢書（閱讀紀念小卡 7 張）',t='xpel',w=1,xv=[100000,10000],**{f:1});E['qr'].append([f'i{i}',G,0,[['i1000925',7]]])
# ==== 附魔：國王守護之戒、一般飾品（機率照公開資料庫，系列照官網）、主教項鍊
EN=E['xen']['en'];ex=json.loads(PB.run(['python3','/home/claude/mm/tools/e25/gt.py','/tmp/_en.js'],capture_output=True,text=True).stdout.split('\nERR')[0]) if not PB.run(['bash','-c','echo "JSON.stringify(Object.keys(EN_ST))" > /tmp/_en.js']).returncode else []
def en(k,n,e,js,wh):
  if k not in ex and k not in EN:EN[k]={'sn':n,'n':n,'e':e,'js':js,'d':e+'\n附魔：'+wh}
RS='國王守護之戒、一般飾品（「附魔」分頁的資深附魔師）'
for b,s in((4700,'Str'),(4710,'Int'),(4720,'Dex'),(4730,'Agi'),(4740,'Vit'),(4750,'Luk')):
  for j in(6,7):en(f'en{b+j-1}',f'{s.upper()}+{j}',f'{s.upper()} +{j}',f'B("b{s}",[{j}]);',RS)
en('en4883','MATK+1%','MATK +1%','B("bMatkRate",[1]);',RS);en('en4896','MATK+2%','MATK +2%','B("bMatkRate",[2]);',RS);en('en4897','MATK+3%','MATK +3%','B("bMatkRate",[3]);',RS);en('en4929','MSP+1%','MaxSP +1%','B("bMaxSPrate",[1]);',RS);en('en29047','致命','爆擊傷害 +2%','B("bCritAtkRate",[2]);',RS)
fd=open('/home/claude/ra/FridayDungeon.txt',encoding='utf8').read();fd=fd[fd.index('function\tF_enchant {'):];F={}
for bl in re.split(r'\n\tcase ',fd)[1:]:
  n=int(bl[0]);tot=int(re.search(r'rand\((\d+)\)',bl)[1]);p=0;L={}
  for a,b,x in re.findall(r'(?:< (\d+)\)|(else)) \.@enchant = (\d+);',bl):
    hi=int(a) if a else tot;w=hi-p;p=hi;k='en'+{'4882':'4819'}.get(x,x)
    if w>0:L[k]=L.get(k,0)+w
  assert p==tot;F[n]=[[k,round(w*100/tot,2)] for k,w in L.items()]
for L in F.values():
  for k,_ in L:assert k in ex or k in EN,k
cost=dict(m=[['i25235',10]],z=100000)
def grp(a,b,c):
  g=[{'n':n,'w':F[i]} for n,i in(('物理能力',a),('魔法能力',b),('遠距離能力',c))];u={}
  for x in g:
    for k,w in x['w']:u[k]=max(u.get(k,0),w)
  return {**cost,'w':[[k,w] for k,w in u.items()],'g':g}
XX=E['xen']['x'];XX['ringK']={'it':['i28483'],'n':'gefa','min':0,'rs':[[['i25235',10]],100000,0,.8],'brk':1,'up':{},'s':{'4':grp(3,5,7),'3':grp(2,4,6)}}
AC=[f'i{i}' for i in json.load(open('/tmp/acc.json')) if f'i{i}' in H and i!=28483];XX['accK']={'it':AC,'n':'gefa','min':0,'rs':[[['i25235',10]],100000,0,.2],'brk':1,'up':{},'s':{'4':{**cost,'w':F[1]}}}
GD=[('正義','B("bBaseAtk",[{}]);B("bHit",[{}]);B("bMaxHP",[{}]);','ATK+{}，HIT+{}，MHP+{}',(20,2,300)),('慈愛','B("bMatk",[{}]);B("bHealPower",[{}]);B("bMaxSP",[{}]);','MATK+{}，治癒量+{}%，MSP+{}',(20,4,20)),('洞悉','if(wv=="W_BOW"){{B("bLongAtkRate",[{}]);}}B("bCritical",[{}]);','裝備弓時，遠距離物理傷害+{}%，CRI+{}',(5,5))]
up={};A=[]
for j,(n,js,t,v) in enumerate(GD):
  for r,m in(('A',1),('S',2)):
    x=[q_*m for q_ in v];en(f'gdss{j}{r}',f'女神的{n}{r}',t.format(*x),js.format(*x),'主教項鍊（「附魔」分頁的神殿物品管理員）')
  A.append(f'gdss{j}A');up[f'gdss{j}A']=[f'gdss{j}S',0,[['i25088',1000]]]
XX['bishN']={'it':['i28387'],'n':'rach','min':0,'rs':None,'up':up,'s':{'4':{'m':[],'z':0,'w':[],'pk':{'m':[['i25088',100]],'z':0,'l':A}}}}
E['npc']['gefa']={'n':'資深附魔師','town':'吉芬塔','cost':0,'note':'週五副本的附魔原石可以幫飾品附魔，每次附魔原石 10＋10 萬 Zeny，一定附得上，效果隨機。國王守護之戒有第 4 → 3 兩洞，每一洞可以選物理、魔法、遠距離能力系列；一般飾品只有第 4 洞。清除附魔也要附魔原石 10＋10 萬 Zeny：國王守護之戒 20% 機率損毀，一般飾品 80% 機率損毀（照官方）。能力系列照官網，各項機率照公開資料庫。'}
E['npc']['rach']={'n':'神殿物品管理員','town':'拉赫','cost':0,'note':'主教項鍊的附魔。第一階段用夢境碎片 100 個，自己選女神的正義、慈愛、洞悉 A；第二階段用夢境碎片 1,000 個升成 S（照官網）。不能清除，選之前想清楚。'}
# ==== 舊說明清掉「還沒有」
add.save(E);print(len(E['dun']),{k:len(v) for k,v in E.items()});print('acc',len(AC),'boots',len(boots));print(t[:600])
