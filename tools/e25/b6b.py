# 第 6 批（接 b6.py）：防具、戒指、戰魂頭盔、附魔
import copy
TK='四轉裝備兌換員（兌換券 200 張）';NC='（官方取得方式是轉蛋或活動，這裡用兌換券換）'
def armor(i,n,slot,txt,src,ser,note='',tk=1,slots=1,js=None,pos='',cat=None,**o):
  k=f'i{i}';D=clean(txt);r=offi.parse('\n'.join(D),slot);m=offi.parse(txt,slot)['meta']
  e=dict(n=n,w=m.get('w',0),buy=0,sell=0,slot=slot,slots=slots,lv=m.get('lv',1),ser=ser,src=src,al=m.get('al',1));e['def']=m.get('def',0);e.update(o)
  if slot=='acc' and 'al' not in m:e.pop('al',None)
  if pos:e['_pos']=pos
  if js is None:unk(n,r);js=r['js']
  e['d']=body(D)+'\n'+tail(e,note,src);E['eq'][k]=e;E['cj'][k]=js;BY[n]=k
  if tk:E['tk'].append(k)
  return r
def etc(k,n,d,src):E['items'][k]={'n':n,'w':0,'sell':0,'buy':0,'t':'etc','d':d+'\n來源：'+src};BY[n]=k
def key(n):n=re.sub(r'\[\d\]','',n).strip('「」 ');return BY.get(n) or BY.get(n+'卡片') or BY.get(n+'卡')
def sets(k,r):
  for ns,js,ds in r['sets']:
    A=[[x] for x in re.split('或|/',ns[0])] if len(ns)==1 else [ns]
    for a in A:
      ks=[key(x) for x in a]
      if None in ks:U.append((k,'套裝缺',a));continue
      E['combo'].append({'i':[k]+ks,'js':js,'d':ds})
def en(k,sn,n,js,d,use):E['xen']['en'][k]={'sn':sn,'n':n,'e':'；'.join(d),'js':js,'d':'\n'.join(d)+'\n附魔：'+use};EB[re.sub(r'\s','',n)]=k;return k
def pj(t,slot='head'):
  r=offi.parse(t,slot);unk(t[:16],r)
  for ns,js,ds in r['sets']:U.append((t[:12],'套裝',ns))
  return r['js']
# ==== 改名（查到台版正式名稱）
E['nm'].update({'i25786':'生物研究卷宗','i25787':'生物研究零件','i500007':'希波克里希銳劍'})
E['cj']['i500007']='B("bUnbreakableWeapon",[]); B("bShortAtkRate",[3*(r/2)]); B("bCritical",[2*(r/3)]); if(r>=7){B("bAspdRate",[20]);} if(r>=9){B("bAddSize",["Size_Small",25]);B("bAddSize",["Size_Medium",25]);} if(r>=11){B(\'skill\',["KN_BOWLINGBASH",gsl("SM_SWORD")]);}'
E['dsc']['i500007']='霸肋門德大宅的警衛們所使用的單手劍，因受虛幻派安裝的魔力干涉裝置而嚴重變形。\n不可破壞。\n精煉每+2時，近距離物理傷害+3%。\n精煉每+3時，CRI+2。\n精煉+7時，攻擊速度增加(攻擊後延遲-20%)。\n精煉+9時，對小型、中型對象的物理傷害+25%。\n精煉+11時，可使用和單手劍使用熟練度同等級的怪物互擊。\n_\n系列 : 單手劍 攻擊 : 250\n重量 : 300\n武器等級 : 4\n要求等級 : 150\n裝備 : 初學者系列\n來源：霸肋門德大宅的魔物掉落'
NI=['力量','敏捷','魔力','靈巧','幸運','體質']
RUN=[f'en{x}' for x in [4994,4995,4996,4997,4998,4999]+list(range(29000,29012))]
for a,b in enumerate(NI):
  for l in range(3):E['enfix'][RUN[a*3+l]]={'n':f'{b}尼夫{l+1}'}
E['enfix']['en29008'].update(e='精煉+7時，LUK+7；精煉+12時，再暴擊傷害+8%，LUK+1；精煉+13時，再暴擊傷害+2%，LUK+1',js='if(r>=7){B("bLuk",[7]);} if(r>=12){B("bCritAtkRate",[8]);B("bLuk",[1]);} if(r>=13){B("bCritAtkRate",[2]);B("bLuk",[1]);}')
# ==== 塔諾斯頭盔
TH=[('近戰',400134,400135),('遠程',400141,400142),('魔法',400146,400145),('暴力',400150,400151)]
for a,b,c in TH:
  n=f'塔諾斯{a}頭盔'
  fx=lambda t:t.replace('++','+').replace('- 15%','-15%').replace('，武器精煉每','。\n_W武器精煉每').replace('(玩家型除外)','').replace('。.','。').replace('傷害+15% 。','傷害+15%。').replace('S.MATK+ 2','S.MATK+2')
  for i,nn,s,nt in((b,n,TK,NC),(c,n+'-LT',f'「附魔」分頁 → 裝備改造（+9 以上的{n}）','')):
    raw=TW[str(i)][2];main=[];st=[];g=0
    for x in clean(raw):
      if re.search('階級.追加能力',x):g=1;main.append('[各階級追加能力]');continue
      if not g and (st or x.startswith('搭配')):
        if x.startswith('搭配'):st.append([x,''])
        else:st[-1][1]+=x
      else:main.append(x)
    armor(i,nn,'head','\n'.join(main).replace('++','+').replace('S.MATK+ 2','S.MATK+2').replace('。.','。')+'\n'+raw[raw.index('系列'):],s,'塔諾斯',nt,tk=i==b,pos='頭上')
    for h,x in st:
      x=x.replace('- 15%','-15%').replace('怪(玩家型除外)的','對象的').replace('怪的','對象的').replace('對全種族對象','對全種族對象');r=offi.parse('搭配X時，\n'+x.replace('，武器精煉','。\n搭配X時，\n武器精煉'),'head')
      js=' '.join(q[1] for q in r['sets']);unk(nn+h,r)
      for w in re.split('或|、',re.sub('^搭配|時，?$','',h)):
        kk=key(w);assert kk,w;E['combo'].append({'i':[f'i{i}',kk],'js':js,'d':[x.strip('。')]})
  tune(f'i{b}',f'i{c}',n,'a',[('下級',-5,[['i6672',100]]),('中級',-1,[['i6672',300]])])
HE={'近戰':[('塔諾斯大刀-AD','風壓飛刃、死侍武器','近距離物理傷害',(2,4,6)),('塔諾斯戰斧-AD','戰斧颶風、戰斧踏滅','迴旋斧傷害',(6,9,12)),('塔諾斯長矛-AD','黃昏星之光、瞬間斬擊','支配烙印傷害',(6,9,12))],
'遠程':[('塔諾斯寶劍-AD','手推車加農砲、強酸禁地(火)、強酸禁地(水)、強酸禁地(風)、強酸禁地(地)','遠距離物理傷害',(2,4,6)),('塔諾斯戰弓-AD','銳利射擊、漸進狙擊','遠距離物理傷害',(2,4,6)),('塔諾斯小提琴-AD/塔諾斯鞭刃-AD','大暴雨、節奏射擊','遠距離物理傷害',(2,4,6))],
'魔法':[('塔諾斯雙手杖-AD','碧血隕石、焰火之徑、地層震動','地牛翻身傷害',(6,9,12)),('塔諾斯魔杖-AD','聖槍刺擊、雷霆陣地','超自然波傷害',(6,9,12)),('塔諾斯短劍-AD','超自然波、萬丈深淵','全屬性魔法傷害',(2,4,6))],
'暴力':[('塔諾斯鐵鎚-AD','二道聖光、聖光打擊','遠距離物理傷害',(2,4,6)),('塔諾斯拳套-AD','虎砲、第三擊:火焰彈','MHP',(2,3,5)),('塔諾斯拳刃-AD','迴旋刀刃、神力撞擊','反擊斬傷害',(6,9,12))]}
TR={'近戰':('bPow','POW','bPAtk','P.ATK'),'遠程':('bCon','CON','bPAtk','P.ATK'),'魔法':('bSpl','SPL','bSMatk','S.MATK'),'暴力':('bSta','STA','bPAtk','P.ATK')}
EU='塔諾斯頭盔-LT 第 3 洞（「附魔」分頁 → 阿基奈特）';ERT={}
for a,L in HE.items():
  for l in range(3):
    js='';d=[]
    for w,ss,per,v in L:
      ks=[key(x) for x in w.split('/')];p=(15,20,25)[l];x=''
      for s_ in ss.split('、'):
        c=sk(s_);assert c,s_;x+=''.join(f'B("bSkillAtk",["{y}",{p}]);' for y in c)
      y=twp.eff(f'{per}+{v[l]}%','(grf("weapon")/2)');assert y,per
      js+=f' if(isEq({json.dumps(ks)})){{{x}{"".join(y)}}}';d.append(f'搭配{w}時，{ss}傷害+{p}%，武器精煉每+2時，{per}+{v[l]}%')
    q=TR[a];js+=f' if(grd>=1){{B("{q[0]}",[{l+1}]);}} if(grd>=2){{B("{q[2]}",[{l+1}]);}}';d+=[f'[頭具 D階級] {q[1]}+{l+1}',f'[頭具 C階級] {q[3]}+{l+1}']
    ERT[a,l]=en(f'er{"近遠魔暴".index(a[0])}_{l+1}',f'黃土之力({a}){l+1}',f'黃土之力({a})Lv.{l+1}',js,d,EU)
etc('i100479','薩克萊憤怒','蘊含著薩克萊憤怒的寶石。塔諾斯頭盔-LT 附魔升階、幫懺悔覺醒武器附加物理能力的材料。','懺悔之墓通關獎勵（數量暫定）')
etc('i100485','薩克萊悔恨','蘊含著薩克萊悔恨的寶石。塔諾斯頭盔-LT 附魔升階、幫懺悔覺醒武器附加魔法能力的材料。','懺悔之墓通關獎勵（數量暫定）')
UX='附加隨機能力，卡片和精煉不會消失；再用一次會重抽。\n使用：「附魔」分頁 → 附加能力'
E['items']['i100479']['d']=E['items']['i100479']['d'].replace('\n來源','\n對懺悔覺醒武器'+UX+'（2 條）\n來源');E['items']['i100485']['d']=E['items']['i100485']['d'].replace('\n來源','\n對懺悔覺醒武器'+UX+'（2 條）\n來源')
etc('i100480','精華薩克萊憤怒','由眾多薩克萊憤怒凝聚而成的寶石。對懺悔覺醒武器'+UX+'（3 條）','懺悔之墓通關獎勵（數量暫定）')
etc('i100486','精華薩克萊悔恨','由眾多薩克萊悔恨凝聚而成的寶石。對懺悔覺醒武器'+UX+'（3 條）','懺悔之墓通關獎勵（數量暫定）')
CW=sorted(k for k,v in H.items() if v[0].startswith('懺悔覺醒') and k!='i460013')
E['roi']={'i100479':{'g':'SAKP2','k':CW},'i100485':{'g':'SAKM2','k':CW},'i100480':{'g':'SAKP3','k':CW},'i100486':{'g':'SAKM3','k':CW}}
E['gift']['tomb']={'i100479':[2,4,6],'i100485':[2,4,6],'i100480':[1,1,2],'i100486':[1,1,2]}
T7=['i29061','i29101','i29071','i29081','i29091','i29111','i29051'];tk1=lambda n:[['entk',1],['i6672',n]]
up={}
for b in T7:
  i=int(b[1:]);up[b]=[f'i{i+1}',0,tk1(150)+[['i100479',2],['i100485',2]]];up[f'i{i+1}']=[f'i{i+2}',0,tk1(300)+[['i100479',4],['i100485',4]]]
for a in HE:up[ERT[a,0]]=[ERT[a,1],0,tk1(150)+[['i100479',5],['i100485',5]]];up[ERT[a,1]]=[ERT[a,2],0,tk1(300)+[['i100479',10],['i100485',10]]]
E['xen']['x']['thh']={'it':[f'i{c}' for _,_,c in TH],'n':'akin','min':0,'rs':[[],500000,0,1],'up':up,'s':{'4':{'m':[],'z':0,'w':[],'pk':{'m':tk1(100),'z':0,'l':T7}},'3':{'m':[],'z':0,'w':[],'pk':{'m':tk1(100),'z':0,'l':[ERT[a,0] for a in HE]}}}}
# ==== 第 5 批留下的一般版
G='\n系列 : 頭具 防禦 : 35\n重量 : 40\n要求等級 : 1'
armor(400011,'將領軍帽','head','裝備時每5秒HP消耗10。\n精煉每+2時，ATK+5、MATK+5。\n精煉+7時，ATK+5%、MATK+5%。\n精煉+9時，物理攻擊時，以5%機率將傷害的5%吸收為HP、1%機率將傷害的3%吸收為SP。\n精煉+9時，魔法攻擊時，以4%機率每1秒恢復HP 300、SP 70，共四次。'+G,TK,'將領軍帽',NC,pos='頭上',js='B("bHPLossRate",[10,5000]); B("bBaseAtk",[5*(r/2)]); B("bMatk",[5*(r/2)]); if(r>=7){B("bAtkRate",[5]);B("bMatkRate",[5]);} if(r>=9){B("bHPDrainRate",[50,5]);B("bSPDrainRate",[10,3]);B(\'abon\',["mag",40,4000,\'B("bHPRegenRate",[300,1000]);B("bSPRegenRate",[70,1000]);\']);}')
armor(19427,'瘋兔家族氣球','head','基本屬性VIT每18，變動詠唱-1%。\n基本屬性VIT108以上時，技能後延遲-2%。\n基本屬性VIT120以上時，技能後延遲再-2%。\n基本屬性VIT130以上時，技能後延遲再-2%。\n系列 : 頭具 防禦 : 0\n重量 : 20\n要求等級 : 99',TK,'瘋兔',NC,slots=0,pos='頭下',js='B("bVariableCastrate",[-(st.vit/18)]); if(st.vit>=108){B("bDelayrate",[-2]);} if(st.vit>=120){B("bDelayrate",[-2]);} if(st.vit>=130){B("bDelayrate",[-2]);}');E['loc']['i19427']='l'
armor(470086,'守護精靈祈禱之鞋','shoes','MATK+30。\n「魔法保存」等級每3，MATK+2%、技能後延遲-2%。\n系列 : 鞋子 防禦 : 20\n重量 : 20\n要求等級 : 100',TK,'守護精靈',NC,js='.@s = gsl("HW_SOULDRAIN"); B("bMatk",[30]);')
mp=sk('魔法保存');print('魔法保存',mp);E['cj']['i470086']=f'B("bMatk",[30]); B("bMatkRate",[2*(gsl("{mp[0]}")/3)]); B("bDelayrate",[-2*(gsl("{mp[0]}")/3)]);'
E['combo']+=[{'i':['i470086','i5966'],'js':'B("bMatk",[30]); B("bSkillCooldown",["WL_COMET",-20000]);','d':['MATK+30，毀滅彗星冷卻時間-20秒']},{'i':['i470086','card_4456'],'js':'B("bMagicAddClass",["Class_Boss",40]); B("bSubEle",["Ele_All",-20]);','d':['對首領階級的魔法傷害+40%，對全屬性攻擊的抗性-20%']}]
armor(22071,'尼羅河貴族高跟鞋','shoes','MDEF+10。\n精煉+11時，技能後延遲-4%。\n精煉+12時，技能後延遲再-4%。\n精煉+13時，技能後延遲再-4%。\n系列 : 鞋子 防禦 : 7\n重量 : 20\n要求等級 : 1',TK,'尼羅河',NC)
E['combo'].append({'i':['i22071','card_4144'],'js':'B("bDelayrate",[-5]); .@r = grf("shoes"); B("bAllStats",[.@r]); B("bAtkRate",[.@r]); B("bMatkRate",[.@r]);','d':['技能後延遲-5%，精煉每+1時，ALL STATE+1、ATK+1%、MATK+1%']})
def tn(f,t,g,L,mn=9):
  for a,d,m in L:E['tune'].append({'f':f,'t':t,'min':mn,'dr':d,'m':m,'g':f'{g}（{a}）'})
tn('i400011','i400445','將領軍帽',[('下級',-5,[['i7161',100],['i1000434',100]]),('中級',-1,[['i7161',200],['i1000435',100]])])
tn('i19427','i420260','瘋兔家族氣球',[('上級',0,[['dstone3',200],['i622',50],['i949',777],['i1001256',1]])],0)
A_=[['i25731',1000],['i1068',100],['i6395',100],['i1001319',20],['i1001256',3]];tn('i470086','i470341','守護精靈祈禱之鞋',[('下級',-5,[['i1000434',300]]+A_),('中級',-1,[['i1000435',300]]+A_)])
A_=[['i25731',1000],['i930',30],['i7113',50],['i7211',50],['i1001256',3]];tn('i22071','i470354','尼羅河貴族高跟鞋',[('下級',-5,[['i1000434',300]]+A_),('中級',-1,[['i1000435',300]]+A_)])
# ==== 外袍四件
RS='（官方在普隆德拉監獄／克萊納兌換）'
REQ='\n系列 : 鎧甲 防禦 : 0\n重量 : 10\n要求等級 : 100'
HON='EP16.1 外袍兌換（榮譽之證 1,200 個）';SCH='EP16.2 外袍兌換（秀發茲榮譽之證 1,000 個）'
armor(15146,'奉承外袍','armor','可使用霸體Lv1。\nMATK+50。\nLv120以上時，MATK再+50。\nLv140以上時，MATK再+50。'+REQ,HON,'外袍',tk=0)
armor(15147,'惡言外袍','armor','可使用心神凝聚Lv1。\n精煉每+1時，無視人類型、惡魔型、不死型對象的物理防禦力4%。'+REQ,HON,'外袍',tk=0,js='B(\'skill\',["AC_CONCENTRATION",1]); B("bIgnoreDefRaceRate",["RC_DemiHuman",4*r]); B("bIgnoreDefRaceRate",["RC_Demon",4*r]); B("bIgnoreDefRaceRate",["RC_Undead",4*r]);')
armor(15163,'議程外袍','armor','可使用念咒拆除Lv1。\nMATK+5%。\nLv120以上時，MATK再+4%。\nLv140以上時，MATK再+5%。'+REQ,SCH,'外袍',tk=0)
armor(15164,'喬事外袍','armor','可使用捨命攻擊Lv1。\nVIT+5。\n精煉每+1時，對火、暗屬性攻擊的抗性+3%。'+REQ,SCH,'外袍',tk=0,js='B(\'skill\',["PA_SACRIFICE",1]); B("bVit",[5]); B("bSubEle",["Ele_Fire",3*r]); B("bSubEle",["Ele_Dark",3*r]);')
for a,m,c in(('i15146','i6919',1200),('i15147','i6919',1200),('i15163','i25155',1000),('i15164','i25155',1000)):E['qr'].append([a,'監獄外袍',0,[[m,c]]])
IG=lambda v:''.join(f'B("bIgnoreDefRaceRate",["RC_{x}",{v}]);' for x in('DemiHuman','Demon','Undead'));R_='.@r = grf("armor"); '
CP=[('i2507','i20840'),('i480138','i20847'),('i2519','i480054'),('i2524',)]
RC_=[('i15146','i2507',R_+'B("bMaxSPrate",[10+.@r]); B("bFlee",[10+.@r]);','MSP+10%、FLEE+10，鎧甲精煉每+1時，MSP+1%、FLEE+1'),
('i15146','生存斗篷',R_+'B("bMaxHPrate",[10+.@r]); B("bMatkRate",[2+.@r]);','MHP+10%、MATK+2%，鎧甲精煉每+1時，MHP+1%、MATK+1%'),
('i15147','i2519',R_+IG(15)+' B("bLuk",[3+.@r]); B("bCritical",[10+.@r]);','無視人類型、惡魔型、不死型對象的物理防禦力15%，LUK+3、CRI+10，鎧甲精煉每+1時，LUK+1、CRI+1'),
('i15147','i2524',R_+IG(15)+' B("bMaxHPrate",[10+.@r]); B("bAtkRate",[2+.@r]);','無視人類型、惡魔型、不死型對象的物理防禦力15%，MHP+10%、ATK+2%，鎧甲精煉每+1時，MHP+1%、ATK+1%'),
('i15163','i2507',R_+'B("bVariableCastrate",[-2*.@r]); B("bNoCastCancel",[]);','鎧甲精煉每+1時，變動詠唱-2%，詠唱不會中斷'),
('i15163','生存斗篷',R_+'B("bAutoSpell",["AL_HEAL",1,10*.@r]);','攻擊時有機率（鎧甲精煉值%）對自己施展治癒術Lv1（機率暫定）'),
('i15164','i2519',R_+'B("bFlee",[2*.@r]); B("bAgi",[.@r]); B("bDefEle",["Ele_Ghost"]);','鎧甲精煉每+1時，FLEE+2、AGI+1，鎧甲變成念屬性'),
('i15164','i2524',R_+'B("bVit",[5+.@r]); B("bLuk",[.@r]); B("bSubEle",["Ele_Neutral",10]);B("bSubEle",["Ele_Fire",10]);B("bSubEle",["Ele_Dark",10]); if(.@r>=10)B("bSubEle",["Ele_Neutral",10]);','VIT+5，對無、火、暗屬性攻擊的抗性+10%，鎧甲精煉每+1時，VIT+1、LUK+1，精煉+10以上時，對無屬性抗性再+10%')]
SVV=next((k for k,v in H.items() if re.sub(r'\[\d\]','',v[0]) in('生存斗篷','生存披肩','生存外套')),None) or ('i2509' if 'i2509' in H else None);print('生存斗篷',SVV,H.get(SVV))
for a,b,js,d in RC_:
  b=SVV if b=='生存斗篷' else b
  if b:E['combo'].append({'i':[a,b],'js':js,'d':[d]})
if 'i22222' in H:E['combo'].append({'i':['i22222','i15163'],'js':'B("bSkillCooldown",["AB_ADORAMUS",-1000]); B("bMagicAtkEle",["Ele_Holy",10*(grf("shoes")/3)]);','d':['謳歌的冷卻時間-1秒，審判決議長靴精煉每+3時，聖屬性魔法傷害+10%']})
NW=[[RUN[a*3+l],(9,5,2.6)[l]] for a in range(6) for l in range(3)]
for k,it,m,rs in(('rbH',['i15146','i15147'],'i6919',10),('rbS',['i15163','i15164'],'i25155',50)):
  s_=lambda:{'m':[[m,20]],'z':0,'w':NW,'sf':.8};E['xen']['x'][k]={'it':it,'n':'robe','min':0,'rs':[[[m,rs]],0,0,1],'up':{},'s':{'4':s_(),'3':s_()}}
# ==== 霸肋門德戒指
RG=[('靈魂','遠距離物理傷害','B("bLongAtkRate",[%d]);','i1001182','i1001185',490299,'bl_soul'),('劇毒','近距離物理傷害','B("bShortAtkRate",[%d]);','i1001180','i1001184',490300,'bl_venom'),('聖殿','全屬性魔法傷害','B("bMagicAtkEle",["Ele_All",%d]);','i1001178','i1001183',490301,'bl_temple')]
etc('acstone4','飾品強化石(頂級)','霸肋門德戒指改造的材料。','工匠 → 防具強化石(頂級) 1 個（官方來源查不到，暫定）');E['qr'].append(['acstone4','裝備改造',0,[['i1000437',1]]])
armor(490297,'霸肋門德盧恩戒指','acc','霸肋門德盧恩魔力刻印的戒指，可以刻上靈魂、劇毒、聖殿符文。\n系列 : 飾品 防禦 : 10\n重量 : 10\n防具等級 : 2\n要求等級 : 200','生物圈標本環境（靈魂、劇毒、聖殿）的魔物（掉落率暫定）','霸肋門德',tk=0,slots=0,js='')
E['eq']['i490297']['d']='霸肋門德盧恩魔力刻印的戒指，本身沒有能力，可以刻上靈魂、劇毒或聖殿符文。\n'+E['eq']['i490297']['d']
E['dr']+=[['i490297',str(m),.5] for m in list(range(21920,21944))]
GEM=[('龍之漁獵','龍族、魚貝','Dragon Fish'),('驅魔者','惡魔、植物','Demon Plant'),('振盪者','無形、天使','Formless Angel'),('經文教派','人類、昆蟲','DemiHuman Insect'),('獵魔教','動物、不死','Brute Undead')]
RU='霸肋門德戒指（盧恩、魔力）第 2 洞'
GK={}
for a,(g,t,rc) in enumerate(GEM):
  for l,(p,v) in enumerate((('破碎的',15),('',30),('明亮',45))):
    GK[a,l]=en(f'bg{a}_{l+1}',f'{p}生物圈寶石({g})',f'{p}生物圈寶石({g})',''.join(f'B("{b}",["RC_{x}",{v}]);' for x in rc.split() for b in('bAddRace','bMagicAddRace')),[f'對{t}型對象的物理／魔法傷害+{v}%'],RU+('、時間裂縫武器第 4 洞' if l==1 else ''))
GN=en('bgN','明亮生物圈寶石(一般型)','明亮生物圈寶石(一般型)','B("bAddClass",["Class_Normal",30]); B("bMagicAddClass",["Class_Normal",30]);',['對一般型對象的物理／魔法傷害+30%'],RU);GB=en('bgB','明亮生物圈寶石(Boss型)','明亮生物圈寶石(Boss型)','B("bAddClass",["Class_Boss",30]); B("bMagicAddClass",["Class_Boss",30]);',['對首領型對象的物理／魔法傷害+30%'],RU)
QL=[('堅忍','bRes','RES',3,'bSta','STA'),('強韌','bPAtk','P.ATK',3,'bPow','POW'),('聰慧','bSMatk','S.MATK',3,'bSpl','SPL'),('專注','bCRate','C.RATE',2,'bCrt','CRT'),('敏捷','bPAtk','P.ATK',3,'bCon','CON'),('意志','bMRes','MRES',2,'bWis','WIS')]
QK=[[en(f'bq{a}_{l}',f'霸肋門德的{n}{l}',f'霸肋門德的{n}Lv.{l}',f'B("{b}",[{v*l}]); B("{c}",[{l}]);',[f'{t}+{v*l}、{u}+{l}'],'霸肋門德戒指第 3 洞') for l in range(1,6)] for a,(n,b,t,v,c,u) in enumerate(QL)]
P5=[10,4.5,1.5,.5,.2]
W4=[[f'vf{x}{l+1}',P5[l]] for x in('POW','CON','CRT','STA','SPL','WIS') for l in range(5)];W3=[[QK[a][l],P5[l]] for a in range(6) for l in range(5)]
W2=[[GK[a,l],(14.7,4.5,.76)[l]] for a in range(5) for l in range(3)]+[[GN,.1],[GB,.1]]
for t,d,js,ru,es,i,_ in RG:
  wt=f'mwater{"靈劇聖".index(t[0])}';etc(wt,f'{t}魔力水',f'霸肋門德的{t}魔力水，把符文戒指改造成魔力戒指、幫戒指附魔的材料。',f'工匠 → {t}精華 5 個＋20,000z');E['qr'].append([wt,'霸肋門德戒指',20000,[[es,5]]])
  T_=lambda v:f'{d}+{v}%。\n變動詠唱-5%。\n攻擊速度增加(攻擊後延遲-5%)。\n系列 : 飾品 防禦 : 10\n重量 : 20\n防具等級 : 2\n要求等級 : '
  J=lambda v:js%v+' B("bVariableCastrate",[-5]); B("bAspdRate",[5]);'
  a=f'i{i}';armor(i,f'霸肋門德{t}符文戒指','acc',T_(10)+'210',f'工匠 → 霸肋門德戒指（霸肋門德盧恩戒指＋{t}符文 20＋200,000z）','霸肋門德',tk=0,js=J(10));E['qr'].append([a,'霸肋門德戒指',200000,[['i490297',1],[ru,20]]])
  b,c=f'i{i+3}',f'i{i+6}'
  for x,nn,m in((i+3,f'{t}盧恩戒指',[[ru,20],[es,50]]),(i+6,f'{t}魔力戒指',[[ru,5],[wt,10]])):
    armor(x,nn,'acc',T_(15)+'230',f'「附魔」分頁 → 裝備改造（霸肋門德{t}符文戒指）','霸肋門德','（官方分左手、右手飾品，這裡不分）',tk=0,js=J(15));tn(a,f'i{x}',nn,[('改造',0,[['acstone4',100]]+m+[['i25731',300],['i1000103',500]])],0)
  E['xen']['x'][f'br{i%10}']={'it':[a],'n':'barm','min':0,'rs':[[[ru,2]],1000000,0,.7],'up':{},'s':{'4':{'m':[[ru,2]],'z':100000,'w':W4},'3':{'m':[[ru,5]],'z':300000,'w':W3}}}
  E['xen']['x'][f'bR{i%10}']={'it':[b,c],'n':'barm','min':0,'rs':[[[ru,2]],1000000,0,.8],'up':{},'s':{'4':{'m':[[ru,1],[wt,1]],'z':100000,'w':W4},'3':{'m':[[ru,3],[wt,3]],'z':300000,'w':W3},'2':{'m':[[ru,5],[wt,3]],'z':300000,'w':W2}}}
# ==== 時間裂縫武器附魔
etc('i1001600','元素的氣息','淨化阿格尼、阿奎亞、梵圖斯、泰拉之怒，凝聚而成的純淨元素氣息。時間裂縫武器附魔的材料。','工匠 → 四種被汙染的怒各 1 個（官方在次元空間販賣機換，比例查不到，暫定）');E['qr'].append(['i1001600','裝備改造',0,[['i1001433',1],['i1001434',1],['i1001435',1],['i1001436',1]]])
CS=[('火燄','火、暗','Fire Dark'),('草原','風、地','Wind Earth'),('冰凍','水、聖','Water Holy'),('死靈','念、不死','Ghost Undead'),('劇毒','無、毒','Neutral Poison')];CK=[]
for a,(n,t,el) in enumerate(CS):
  f=lambda v:''.join(f'B("{b}",["Ele_{x}",{v}]);' for x in el.split() for b in('bAddEle','bMagicAddEle'))
  CK.append(en(f'bcr{a}',f'霸肋門德結晶({n})3',f'霸肋門德結晶({n})Lv.3',f(10)+''.join(f' if(grd>={g}){{{f(v)}}}' for g,v in((1,4),(2,4),(3,6),(4,6))),[f'對{t}屬性對象的物理／魔法傷害+10%','[D階級] 再+4%','[C階級] 再+4%','[B階級] 再+6%','[A階級] 再+6%'],'時間裂縫武器第 3 洞'))
DR={'風暴':'i1001309','寒氣':'i1001308','劇毒':'i1001313','墮落':'i1001312','淨化':'i1001311','靈魂':'i1001310','火焰':'i1001306','大地':'i1001307'}
PM={GK[a,1]:[[[DR[x],15],[DR[y],15],['tdrune',10]],0] for a,(x,y) in enumerate((('風暴','寒氣'),('劇毒','墮落'),('淨化','靈魂'),('劇毒','火焰'),('靈魂','大地')))}
OLD=[k for k,v in H.items() if v[0].startswith('時間裂縫') and '|' not in k];TWS=OLD+[f'i{i}' for i in TJ if i not in(510166,510172)];print('時間裂縫',len(OLD),len(TWS))
E['xen']['x']['tgw']={'it':TWS,'n':'hiki','min':0,'rs':[[['i25729',50],['i25731',50],['i1000322',100]],5000000,0,1],'up':{},'s':{'4':{'m':[],'z':0,'w':[],'pk':{'m':[],'z':0,'l':list(PM),'c':PM}},'3':{'m':[],'z':0,'w':[],'pk':{'m':[['i1001600',10],['tdrune',15]],'z':0,'l':CK}}}}
exec(open('/home/claude/mm/tools/e25/b6c.py').read())
