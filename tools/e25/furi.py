# v633 狂怒附魔（阿基奈特）：只能跑一次；重跑前先還原 data/db10.js 和 index.html
import json,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
p='data/db10.js';s=open(p,encoding='utf8').read();assert 'fzH' not in s
D=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
db1=open('data/db1.js',encoding='utf8').read()
IT=[(k,n) for k,n in re.findall(r'"(i\d+)":\{"n":"(狂怒[^"]*)"',db1)]
NO={'i460072','i510153'}  # 狂怒戰盾、狂怒暗器刀(左手)：台版不能附魔
hel=[k for k,n in IT if n.startswith('狂怒頭盔')];shoe=['i470265'];wea=[k for k,n in IT if k not in NO and k not in hel and k not in shoe and re.match(r'i[5-8]',k)]
assert (len(hel),len(wea))==(18,38),(len(hel),len(wea),IT)
en={}
def add(c,n,e,js,w,sn=None):en[c]={'sn':sn or n,'n':n,'e':e,'js':js,'d':e.replace('；','\n')+'\n附魔：'+w+'（「附魔」分頁 → 阿基奈特）'}
EL=[('無','Neutral'),('水','Water'),('風','Wind'),('火','Fire'),('地','Earth'),('不死','Undead'),('暗','Dark'),('念','Ghost'),('聖','Holy'),('毒','Poison')]
RC=[('無型','Formless'),('人類型','DemiHuman'),('龍族型','Dragon'),('植物型','Plant'),('昆蟲型','Insect'),('動物型','Brute'),('魚貝型','Fish'),('天使型','Angel'),('惡魔型','Demon'),('不死型','Undead')]
def g3(b):return '.@v = 5; if (grd>=3) .@v = 10; if (grd>=4) .@v = 15; '+b
def tx(t):return f'對{t}對象的物理和魔法傷害+5%；[B階級] 再+5%；[A階級] 再+5%'
for i,(n,x) in enumerate(EL):add(f'fe{i}',n+'屬性寶石',tx(n+'屬性'),g3(f'B("bAddEle",["Ele_{x}",.@v]); B("bMagicAddEle",["Ele_{x}",.@v]);'),'狂怒武器、狂怒戰靴第 4 洞')
for i,(n,x) in enumerate(RC):add(f'fr{i}',n+'能量',tx(n),g3(f'B("bAddRace",["RC_{x}",.@v]); B("bMagicAddRace",["RC_{x}",.@v]);'),'狂怒武器、狂怒戰靴第 3 洞')
HE=[('POW輔助','pow',7,'RES+1，DEF+3','B("bRes",[.@p]); B("bDef",[3*.@p]);'),
('POW強化','pow',10,'ATK+1%，近／遠距離物理傷害+1%','B("bAtkRate",[.@p]); B("bShortAtkRate",[.@p]); B("bLongAtkRate",[.@p]);'),
('SPL輔助','spl',7,'MRES+1，MDEF+3','B("bMRes",[.@p]); B("bMdef",[3*.@p]);'),
('SPL強化','spl',10,'MATK+1%，全屬性魔法傷害+1%','B("bMatkRate",[.@p]); B("bMagicAtkEle",["Ele_All",.@p]);'),
('STA輔助','sta',7,'P.ATK+1','B("bPAtk",[.@p]);'),('STA強化','sta',10,'MHP+1%','B("bMaxHPrate",[.@p]);'),
('WIS輔助','wis',7,'S.MATK+1','B("bSMatk",[.@p]);'),('WIS強化','wis',10,'MSP+1%','B("bMaxSPrate",[.@p]);'),
('CON輔助','con',7,'CRI+1，C.RATE+1','B("bCritical",[.@p]); B("bCRate",[.@p]);'),
('CON強化(物理)','con',7,'ATK+5，近／遠距離物理傷害+1%','B("bBaseAtk",[5*.@p]); B("bShortAtkRate",[.@p]); B("bLongAtkRate",[.@p]);'),
('CON強化(魔法)','con',7,'MATK+5，全屬性魔法傷害+1%','B("bMatk",[5*.@p]); B("bMagicAtkEle",["Ele_All",.@p]);'),
('CRT輔助','crt',7,'HIT+5，FLEE+5','B("bHit",[5*.@p]); B("bFlee",[5*.@p]);'),
('CRT強化','crt',10,'CRI+1，暴擊傷害+1%','B("bCritical",[.@p]); B("bCritAtkRate",[.@p]);')]
for i,(n,t,d,e,js) in enumerate(HE):add(f'fs{i}',n,f'Base Lv.240 以上，基本 {t.upper()} 每 {d} 點，{e}（算到 {t.upper()} 100）',f'if (bl>=240) {{ .@p = (min(st.{t},100)/{d}); {js} }}','狂怒頭盔第 4 洞')
B2=[['i1001032',30],['i1001031',30]];B3=B2+[['i1001249',30]];Z=500000
T=[['i29061','i29062','i29063'],['i29081','i29082','i29083'],['i29091','i29092','i29093'],['i29071','i29072','i29073'],['en4815','en4814','en4813'],['i29051','i29052','i29053']]
up={}
for a,b,c in T:up[a]=[b,0,[['i1001033',1]]];up[b]=[c,0,[['i1001033',3]]]
pk=lambda m,l:{'m':[],'z':0,'w':[],'pk':{'m':m,'z':Z,'l':l}}
fe=[f'fe{i}' for i in range(10)];fr=[f'fr{i}' for i in range(10)]
X={'fzH':{'it':hel,'n':'akin','min':0,'rs':[B3,Z,0,.8],'up':up,'s':{'4':pk(B3,[f'fs{i}' for i in range(13)]),'3':pk(B3,[t[0] for t in T])}},
   'fzW':{'it':wea+shoe,'n':'akin','min':0,'rs':[B2,Z,0,.8],'up':{},'s':{'4':pk(B2,fe),'3':pk(B2,fr)}}}
R=lambda k,p,ns:[[k,p,0,n] for n in ns]
rel={'fas':R('catwhisk',1,range(16,21))+R('i1001248',1.5,range(3,8))+R('i1001249',1.5,range(3,8))+R('i1001037',1.5,range(6,11))+R('i1001034',1.5,range(6,11))+R('i1001035',1.5,range(5,8))+R('i1001036',1.5,(4,5)),
 'las':R('catwhisk',1,range(21,26))+R('i1001248',1,(5,6,7))+R('i1001249',1,(5,6,7))+R('i1001037',1,range(8,13))+R('i1001034',1,range(8,13))+R('i1001035',1,(5,6,7))+R('i1001036',1,(5,6)),
 'lasH':R('catwhisk',1.5,range(31,36))+R('i1001248',1.5,range(7,11))+R('i1001249',1.5,range(7,11))+R('i1001037',1.51,range(11,16))+R('i1001034',1.51,range(11,16))+R('i1001035',1.5,(7,8,9))+R('i1001036',1.5,(8,9))}
note=lambda k:'\\n附魔：「附魔」分頁 → 阿基奈特（第 4、3 洞自己指定）'
js=f'''/* v633 狂怒附魔（官網 217600～217602）、終極拉斯甘德／墮落天使冰蛞蝓補材料（官網 217859，機率同韓版） */
Object.assign(E.xen.en,{D(en)});
Object.assign(E.xen.x,{D(X)});
E.npc.akin.note+={D('狂怒系列 57 件（頭盔 18、武器 38、戰靴）也在這裡：兩洞都自己指定，一定成功，順序第 4 → 3 洞。武器和戰靴每洞要中和、被侵蝕的魔力結晶各 30＋50 萬 Zeny，第 4 洞選屬性、第 3 洞選種族，傷害 +5%，B、A 階級各再 +5%。頭盔再加純粹魔力結晶 30，第 4 洞是 POW～CRT 的輔助或強化（Base 240 以上才有效，看自己點的基本素質），第 3 洞是霸氣、銳氣、精弓、魔精、魔力、不屈，用毒氣魔力升階到 3 級。清除附魔材料同一次附魔，成功率 80%，失敗裝備不會消失。狂怒戰盾、狂怒暗器刀(左手)照台版不能附魔。')};
{{const G=window.__RD.EQ4;for(const k of {D(hel+wea+shoe)})G[k].d+='\\n附魔：「附魔」分頁 → 阿基奈特（第 4、3 洞自己指定）';
const M=window.__RD.NEWMAP10.items;M.i1001248.d='魔力很純的能源石。\\n「附魔」分頁的貝俊德研究所：5 個可以換 1 個純粹魔力結晶（遊戲自訂，暫定）。\\n來源：聖地清潔隊長、暴風雪天使、終極拉斯甘德、墮落天使冰蛞蝓，伊斯加爾特的遺物（墮落天使冰蛞蝓、終極拉斯甘德）';
M.i1001249.d='純粹魔力晶石凝結成的結晶。狂怒頭盔附魔用的材料。\\n來源：聖地清潔隊長、暴風雪天使、終極拉斯甘德、墮落天使冰蛞蝓，伊斯加爾特的遺物（墮落天使冰蛞蝓、終極拉斯甘德），貝俊德研究所兌換（純粹魔力晶石 5 個換 1 個，暫定）'}}
/* 晶石官方是 40%＋30% 兩格，同一隻不能加兩筆同道具，合成 70% */
E.dr.push({','.join(D(x) for m in ('21981','21982') for x in (['i1001248',m,70],['i1001249',m,20]))});
E.relicadd={D(rel)};
window.__RD.DGLW.cvt.push(["i1001249",[["i1001248",5],["i1000608",5],["i1000405",25]]]);
'''
# 接在 E25 最後面（IIFE 結尾前）
i=s.rindex('})()');s=s[:i].rstrip('\n')+'\n'+js+s[i:];open(p,'w',encoding='utf8').write(s)
q=open('index.html',encoding='utf8').read()
def r(a,b):
  global q
  assert q.count(a)==1,(q.count(a),a);q=q.replace(a,b)
r("Object.assign(RELIC,E22.relic);","Object.assign(RELIC,E22.relic);for(const k in __RD.E25.relicadd)RELIC[k].L.push(...__RD.E25.relicadd[k]);/* v633 */")
r("（台版，巴哈玩家整理）：</div>${cv}","（台版，巴哈玩家整理；純粹魔力結晶的換法台版查不到，是遊戲自訂，暫定）：</div>${cv}")
r("'這次沒開到冰晶裝備'","'這次沒開到東西'")
r("  T(()=>ORE.forEach(([o,r,z])=>add(o,'礦石研究員',[[r,5]],z)));","  T(()=>ORE.forEach(([o,r,z])=>add(o,'礦石研究員',[[r,5]],z)));T(()=>DGLW.cvt.forEach(([o,ms])=>add(o,'「附魔」分頁 → 貝俊德研究所兌換',ms)));")
open('index.html','w',encoding='utf8').write(q);print('ok',len(en))
