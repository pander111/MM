# v604（一）：技能倍率改回台版（泡泡RO圖鑑 20261213 版＋官網公告 217959）。rAthena 是韓版後來的數值。只改 index.html，不能重跑兩次
import re
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def F(c,*ab):  # 只改某一個四轉公式那一行
  global s
  m=re.search(r'\n'+c+r':\(L,t,d,ALT\)=>\{[^\n]*',s);assert m,c;x=m[0]
  for a,b in ab:
    assert x.count(a)==1,(c,a,x.count(a),x);x=x.replace(a,b)
  s=s[:m.start()]+x+s[m.end():]
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
for c in('DK_HACKANDSLASHER','DK_HACKANDSLASHER_ATK'):F(c,('500 + 1000 * L','350 + 820 * L'))
F('DK_DRAGONIC_BREATH',('-100 + 250 + 400 * L','-100 + 50 + 350 * L'))
F('DK_MADNESS_CRUSHER',('1750 + 4350 * L','1000 + 3800 * L'))
F('DK_DRAGONIC_PIERCE',('900 + 730 * L','850 + 600 * L'),('200 + 50 * L','100 + 50 * L'))
F('IG_OVERSLASH',('260 * L','220 * L'),("* 60 * L","* 50 * L"))
F('IG_IMPERIAL_PRESSURE',('3750 + 2650 * L','5600 + 1850 * L'))
F('AG_DESTRUCTIVE_HURRICANE',('600 + 3250 * L','600 + 2850 * L'))
F('AG_SOUL_VC_STRIKE',('50 + 330 * L','300 * L'))
for c in('AG_CRYSTAL_IMPACT','AG_CRYSTAL_IMPACT_ATK'):F(c,('400 + 1400 * L','250 + 1300 * L'))
F('AG_ASTRAL_STRIKE',('700 + 2600 * L','300 + 1800 * L'),('r += 150 * L','r += 100 + 300 * L'))
for c in('EM_DIAMOND_STORM','EM_TERRA_DRIVE'):F(c,('8100 + 2700 * L','7800 + 2600 * L'),('600 + 3000 * L','500 + 2400 * L'))
F('EM_PSYCHIC_STREAM',('1750 + 3850 * L','1000 + 3500 * L'))
F('CD_ARBITRIUM',('1200 * L','1000 * L'),("35 * SLC","10 * SLC"))
F('CD_PETITIO',('1375 * L','1050 * L'))
F('CD_FRAMEN',('1550 * L','1300 * L'))
F('CD_EFFLIGO',('1800 * L','1650 * L'),('200 * L','150 * L'))
F('IQ_SECOND_JUDGEMENT',('2000 + 500 * L','150 + 2600 * L'))
F('IQ_MASSIVE_F_BLASTER',('2500 * L','2300 * L'))
F('IQ_THIRD_CONSECRATION',('1250 * L','700 * L'))
F('SHC_SAVAGE_IMPACT',('130 * L','105 * L'),('30 * L; r += 2','20 * L; r += 2'))
F('SHC_IMPACT_CRATER',('200 * L','80 * L'))
F('SHC_SHADOW_STAB',('650 * L;',"(buffOnC('GC_CLOAKINGEXCEED')||scV('SC_CLOAKINGEXCEED')?650:550) * L;"))
F('ABC_CHAIN_REACTION_SHOT_ATK',('if (L == 4) r += -100 + 11500; else r += -100 + 950 + 2650 * L;','r += -100 + 800 + 2550 * L;'),('1100 * L','700 * L'))
F('ABC_ABYSS_SQUARE',('900 * L','750 * L'),('50 * SLC','40 * SLC'))
F('ABC_FRENZY_SHOT',('350 + 825 * L','250 + 800 * L'))
F('ABC_CHASING_SHOT',('1750 + 850 * L','1500 + 700 * L'),('r += 250 * L','r += 250'))
F('MT_RUSH_STRIKE',('650 + 3750 * L','3500 * L'))
F('MT_POWERFUL_SWING',('300 + 880 * L','300 + 850 * L'))
F('BO_MAYHEMIC_THORNS',('200 + 340 * L','200 + 300 * L'),('r += 200;','r += 150;'))
F('BO_DUST_EXPLOSION',('500 + 620 * L','450 + 600 * L'),('50 + 210 * L','200 * L'))
F('SS_KUNAIKAITEN',('1000 + 1350 * L','950 + 1050 * L'))
F('SS_KUNAIKUSSETSU',('300 + 450 * L','250 + 420 * L'))
for c in('SS_HITOUAKUMU','SS_KAGEAKUMU'):F(c,('22500','18000'))
F('SS_ANKOKURYUUAKUMU',('17500 * L','15500 * L'))
F('NW_THE_VIGILANTE_AT_NIGHT',('350 * L','300 * L'),('850 + 800 * L','800 + 700 * L'))
F('NW_WILD_FIRE',('1500 + 3450 * L','1500 + 3000 * L'),('r += 100 * L','r += 200 * L'))
F('NW_WILD_SHOT',('850 + 230 * L','870 + 180 * L'),('r += 100 * L','r += 60 * L'),('r += 150 * L','r += 100 * L'))
F('NW_MIDNIGHT_FALLEN',('2500 + 850 * L','2400 + 800 * L'))
F('SOA_TALISMAN_OF_BLUE_DRAGON',('1250 + 2650 * L','850 + 2250 * L'),('850 * L','100 + 700 * L'))if 0 else None
def G(c,pairs):
  global s
  m=re.search(r'\n'+c+r':\(L,t,d,ALT\)=>\{[^\n]*',s);x=m[0]
  for a,b in pairs:
    assert x.count(a)==1,(c,a,x.count(a),x);x=x.replace(a,b)
  s=s[:m.start()]+x+s[m.end():]
G('SOA_TALISMAN_OF_BLUE_DRAGON',[('-100 + 1250 + 2650 * L','-100 + 850 + 2250 * L'),('r += 850 * L','r += 100 + 700 * L')])
G('SOA_TALISMAN_OF_WHITE_TIGER',[('600 + 1200 * L','400 + 1000 * L'),('r += 400 + 400 * L','r += 400 * L')])
G('SOA_TALISMAN_OF_RED_PHOENIX',[('1650 + 2150 * L','1400 + 1450 * L'),('r += 600 + 500 * L','r += 200 + 400 * L')])
G('SH_CHUL_HO_SONIC_CLAW',[('1450 + 2650 * L','1100 + 2200 * L'),('-50 + 350 * L','400 * L')])
G('SH_HYUN_ROK_CANNON',[('1450 + 2250 * L','1100 + 2050 * L'),('450 * L','400 * L')])
G('SH_CHUL_HO_BATTERING',[('550 + 250 * L','480 + 160 * L')])
G('HN_SHIELD_CHAIN_RUSH',[('600 + 1300 * L','850 + 1050 * L')])
G('SKE_TWINKLING_GALAXY',[('250 + 600 * L','300 + 500 * L')])
G('SKE_NOON_BLAST',[('1750 + 1550 * L','1600 + 1250 * L')])
G('SKE_MIDNIGHT_KICK',[('850 + 1700 * L','800 + 1500 * L'),('950 + 300 * L','950 + 250 * L')])
G('SKE_SUNSET_BLAST',[('1200 + 500 * L','950 + 400 * L')])
G('SKE_DAWN_BREAK',[('750 + 850 * L','600 + 700 * L'),('200 + 200 * L','200 * L')])
G('SKE_STAR_CANNON',[('150 + 650 * L','250 + 550 * L')])
G('SKE_SKY_SUN',[('250 + 1650 * L','1500 * L')])
G('SKE_SKY_MOON',[('1250 + 500 * L','1200 + 450 * L')])
# ---- 三轉（公式＋說明一起改）
def J(c,*ab):
  global s
  m=re.search(r'\n '+c+r':\{[^\n]*',s);assert m,c;x=m[0]
  for a,b,n in ab:
    assert x.count(a)==n,(c,a,x.count(a),x);x=x.replace(a,b)
  s=s[:m.start()]+x+s[m.end():]
J('SR_DRAGONCOMBO',('200+80*L','100+80*L',2))
J('SR_EARTHSHAKER',('400*L','300*L',2))
J('SR_KNUCKLEARROW',('600+200*L','500+200*L',2))
J('WL_CHAINLIGHTNING',('500+100*L','400+100*L',2))
J('WL_HELLINFERNO',('200*L','600*L',2))
J('SC_FATALMENACE',('100+120*L','120*L',2))
J('GC_COUNTERSLASH',('200+150*L','300+150*L',2))
J('NC_BOOSTKNUCKLE',('260*L','100+240*L',2))
J('NC_AXEBOOMERANG',('250+50*L','160+40*L',2))
J('RL_R_TRIP',('350*L','500+200*L',2))
J('SP_SWHOO',('1100+200*L','1500+200*L',2))
open(P,'w',encoding='utf8').write(s)
