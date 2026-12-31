# v638：循環徽章附魔（官網 217567、巴哈 438754）、星團＋生命之證加成、四轉技能次數照台版實測（巴哈 439322）、變異卡利斯格攻擊間隔。只能跑一次（改 data/db10.js 和 index.html）
import json
D=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
W='「附魔」分頁 → 附魔精靈';SE=['春','夏','秋','冬'];SK=[f'i{1001440+i}' for i in range(4)];AM='i1001473';WR='i1001432'
et=lambda n,d:{"n":n,"w":0,"sell":0,"buy":0,"t":"etc","d":d}
it={k:et(f'{s}天氣息',f'充滿{s}天神獸結晶化的{s}天氣息寶珠。\n用途：循環徽章第 4 洞附魔（四季各 10 個）。\n來源：烈焰湖通關獎勵（當天出現{s}天的神獸才有，每人 5／10／15 個，數量是遊戲自訂）；工匠 → 時間庭園：另外三季各 1＋時光結晶 50＋50,000z 換 1 個') for s,k in zip(SE,SK)}
it[AM]=et('精靈護身符','精靈們的祝福凝聚成的護身符。\n用途：循環徽章第 4 洞附魔（30 個）。\n來源：烈焰湖通關獎勵（每人 1／2／3 個，代替官方的每日任務，數量是遊戲自訂）；工匠 → 時間庭園：被汙染的精靈之怒 10＋超時空魔力 3＋超時空寶石原石 3＋血腥詛咒水晶 3＋30,000z')
it[WR]=et('被汙染的精靈之怒','被次元汙染的精靈留下的憤怒。\n用途：10 個用來換 1 個精靈護身符（工匠 → 時間庭園）。\n來源：時間庭園的精靈（1%；官方只有次元汙染時的精靈才掉，遊戲沒有次元汙染，機率是遊戲自訂）')
qr=[[k,'時間庭園',50000,[[x,1] for x in SK if x!=k]+[['i6607',50]]] for k in SK]+[[AM,'時間庭園',30000,[[WR,10],['i25866',3],['chsore',3],['i25739',3]]]]
dr=[[WR,str(m),1] for m in list(range(22192,22208))+list(range(22216,22232))]
en={};combo=[];cv={}
en['i312981']={"sn":"生命之證","n":"生命之證","e":"All State+5，所有特性屬性+3；P.ATK+3、S.MATK+3；對全體型敵人的物理和魔法傷害+5%","js":'B("bAllStats",[5]); B("bAllTraitStats",[3]); B("bPAtk",[3]); B("bSMatk",[3]); B("bAddSize",["Size_All",5]); B("bMagicAddSize",["Size_All",5]);',"d":f"All State+5，所有特性屬性+3。\nP.ATK+3、S.MATK+3。\n對全體型敵人的物理和魔法傷害+5%。\n搭配星際徽章第 2 洞的堅毅、天運、賢明、抵禦的星團還有加成（看星團說明）。\n附魔：循環徽章第 4 洞（{W}）"}
B=[('威力',312982,310676,'phy','bShortAtkRate','近距離物理傷害'),('專注',312987,310682,'phy','bLongAtkRate','遠距離物理傷害'),('咒術',312992,310688,'mag',None,'全屬性魔法傷害'),('耐力',312997,310679,'hp',None,None),('創造',313002,310685,'phy','bCritAtkRate','暴擊傷害'),('智慧',313007,310691,'sp',None,None)]
P=[1,3,6,10,15];PA=[0,0,0,10,15];CR=[0,0,10,15,20];CP=[0,0,5,7,10]
for n,b,cl,kd,fn,zh in B:
  for i in range(5):
    k=f'i{b+i}';p=P[i];pa=PA[i]
    if kd=='phy':e=(f'P.ATK+{pa}、' if pa else '')+f'ATK+{p}%，{zh}+{p}%';js=(f'B("bPAtk",[{pa}]); ' if pa else '')+f'B("bAtkRate",[{p}]); B("{fn}",[{p}]);';cj=f'B("bAddRace",["RC_All",{CR[i]}]);';ct=f'對全種族的物理傷害+{CR[i]}%'
    elif kd=='mag':e=(f'S.MATK+{pa}、' if pa else '')+f'MATK+{p}%，{zh}+{p}%';js=(f'B("bSMatk",[{pa}]); ' if pa else '')+f'B("bMatkRate",[{p}]); B("bMagicAtkEle",["Ele_All",{p}]);';cj=f'B("bMagicAddRace",["RC_All",{CR[i]}]);';ct=f'對全種族的魔法傷害+{CR[i]}%'
    elif kd=='hp':
      h=[1000,3000,6000,10000,15000][i];r=[0,0,0,25,50][i];d=[10,30,60,100,150][i];e=f'MHP+{h}'+(f'、RES+{r}' if r else '')+f'、DEF+{d}';js=f'B("bMaxHP",[{h}]); B("bDef",[{d}]);'+(f' B("bRes",[{r}]);' if r else '');cj=f'B("bMaxHPrate",[{CP[i]}]);';ct=f'MHP+{CP[i]}%'
    else:
      h=[100,250,450,700,1000][i];r=[0,0,0,25,50][i];d=[5,15,30,50,75][i];e=f'MSP+{h}'+(f'、MRES+{r}' if r else '')+f'、MDEF+{d}';js=f'B("bMaxSP",[{h}]); B("bMdef",[{d}]);'+(f' B("bMRes",[{r}]);' if r else '');cj=f'B("bMaxSPrate",[{CP[i]}]);';ct=f'MSP+{CP[i]}%'
    en[k]={"sn":f"{n}徽章{i+1}","n":f"{n}徽章 Lv.{i+1}","e":e,"js":js,"d":e+(f'\n搭配{n}星團 Lv.3（星雲鎧甲第 2 洞）時，{ct}' if i>1 else '')+f'\n附魔：循環徽章第 3 洞（{W}）'}
    if i>1:combo.append({"i":[k,f'i{cl}'],"js":cj,"d":[ct]})
for l,js,e in ((3,'B("bPerfectHitAddRate",[9]); B("bHit",[15]);','完美命中+9%、HIT+15'),(4,'B("bPerfectHitAddRate",[12]); B("bHit",[20]);','完美命中+12%、HIT+20')):en[f'i{311394+l}']={"sn":f"HIT{l}","n":f"HIT Lv.{l}","e":e,"js":js,"d":f'{e}\n附魔：循環徽章第 3 洞（{W}）'}
# 星團＋生命之證
for b,kd in ((313024,'p'),(313029,'p'),(313034,'m'),(313039,'r')):
  for i in range(5):
    v=3*(i+1)
    if kd=='p':js=f'B("bAddClass",["Class_Normal",{v}]); B("bAddClass",["Class_Boss",{v}]);';t=f'對一般與首領階級的物理傷害+{v}%'
    elif kd=='m':js=f'B("bMagicAddClass",["Class_All",{v}]);';t=f'對一般與首領階級的魔法傷害+{v}%'
    else:js=f'B("bMaxHPrate",[{i+1}]); B("bMaxSPrate",[{i+1}]);';t=f'MHP+{i+1}%、MSP+{i+1}%'
    combo.append({"i":["i312981",f'i{b+i}'],"js":js,"d":[t]});cv[f'i{b+i}']=t
w=[[k,11.75] for k in('en4813','en4834','i311397','en4816')]+[[k,3.5] for k in('en4812','en4835','i311398','en4843')]+[[f'i{b}',6] for _,b,*_ in B]+[[f'i{b+1}',.5] for _,b,*_ in B]
assert abs(sum(x[1] for x in w)-100)<1e-9 and len(w)==20
L,BI,EX,TR,LI,OR,EL='i1001456','i1001457','i1001458','i1001459','i1001460','i1001601','i1001600'
FR=dict(威力='i1000442',耐力='i1000443',專注='i1000444',創造='i1000445',咒術='i1000446',智慧='i1000447');up={}
for n,b,*_ in B:
  for i,(f,c,g,t,li,el,o,z,p) in enumerate([(8,5,4,0,0,10,0,500000,80),(16,10,8,3,1,20,0,750000,65),(24,20,16,6,3,40,2,1500000,45),(32,35,28,12,5,80,5,3000000,25)]):
    up[f'i{b+i}']=[f'i{b+i+1}',z,[[a,q] for a,q in((FR[n],f),(L,c),(BI,g),(EX,g),(TR,t),(LI,li),(EL,el),(OR,o)) if q],None,[[f'i{b+i+1}',p],[f'i{b+i}',100-p]]]
circ={"it":[f'i{490483+i}' for i in range(4)],"n":"cyn","min":0,"rs":[[[EL,20],[L,10]],500000,0,.8],"up":up,"s":{"4":{"m":[],"z":0,"w":[],"pk":{"m":[],"z":0,"l":["i312981"],"c":{"i312981":[[[k,10] for k in SK]+[[L,15],[BI,5],[EX,5],[AM,30]],500000]}}},"3":{"m":[[L,10]],"z":1000000,"w":w}}}
js='/* v638 循環徽章附魔（官網 217567；材料、機率：巴哈 438754）、星團＋生命之證、季節氣息和精靈護身符（兌換：巴哈 2910163）、變異卡利斯格攻擊間隔（Divine Pride 每秒 0.65 下） */\n{const E=window.__RD.E25;Object.assign(E.items,'+D(it)+');E.qr.push(...'+D(qr)+');E.dr.push(...'+D(dr)+');Object.assign(E.xen.en,'+D(en)+');E.combo.push(...'+D(combo)+');E.xen.x.circ='+D(circ)+';const cv='+D(cv)+';for(const k in cv)E.xen.en[k].d=E.xen.en[k].d.replace(/\\n官方搭配「生命之證」.*/,`\\n搭配生命之證（循環徽章第 4 洞）時，${cv[k]}`);E.gift.flake={"i1001473":[1,2,3]};const r=E.qr.find(x=>x[0]==="i1001600");r[3]=["i1001433","i1001434","i1001435","i1001436"].map(k=>[k,10]).concat([["i6755",5]]);E.items.i1001600.d="淨化阿格尼、阿奎亞、梵圖斯、泰拉之怒，凝聚而成的純淨元素氣息。\\n用途：時間裂縫武器附魔、循環徽章第 3 洞升階和清除附魔。\\n來源：工匠 → 四種被汙染的怒各 10 個＋受汙染的魔力 5 個";window.__RD.E23.raw["20576"].aspd=1538}\n'
p='data/db10.js';t=open(p,encoding='utf8').read();assert 'i312981' not in t;i=t.rindex('})()');open(p,'w',encoding='utf8').write(t[:i].rstrip('\n')+'\n'+js+t[i:])
q=open('index.html',encoding='utf8').read()
def r(a,b,n=1):
  global q
  assert q.count(a)==n,(q.count(a),a[:90]);q=q.replace(a,b)
# ---- 四轉技能（台版說明＋巴哈 439322 實測）----
r("/* v607：官方資料的範圍欄位和台版說明不同的","""/* v638：打擊數照台版（說明沒寫「每1次」、實測是虛段的＝整份傷害分段顯示，只算一次）；負數＝虛段 */
{const H={IG_RADIANT_SPEAR:-2,EM_PSYCHIC_STREAM:-5,TR_RHYTHMICAL_WAVE:-5,MT_RUSH_STRIKE:-7,CD_ARBITRIUM:1,SKE_SKY_MOON:3,SKE_STAR_LIGHT_KICK:7,NW_HASTY_FIRE_IN_THE_HOLE:3};for(const c in H)DB4[c].hit=H[c];
 for(const c of ['TR_RHYTHMSHOOTING','TR_SOUNDBLEND'])DB4[c].fct=[0];/* 台版說明：只有可變詠唱 */U4.SKE_STAR_BURST.d1=4500}
/* v607：官方資料的範圍欄位和台版說明不同的""")
r("SS_KUNAIKAITEN:1,SS_SHIMIRU:0}","SS_KUNAIKAITEN:1,SS_SHIMIRU:0,CD_ARBITRIUM:0/* v638：第一段單體，第二段才是範圍 */}")
r("SKE_ALL_IN_THE_SKY:(L,n,t)=>t&&(t.race==='人形'||t.race==='惡魔')?3:1,","SKE_ALL_IN_THE_SKY:(L,n,t)=>t&&(t.race==='人形'||t.race==='惡魔')?3:1,/* v638：次數＝剩下的劍氣體；沒有實際目標（說明、估算）用 5 */DK_SERVANT_W_PHANTOM:(L,n,t)=>t&&t.id?Math.max(1,S.svb||0):5,DK_SERVANT_W_DEMOL:(L,n,t)=>t&&t.id?Math.max(1,S.svb||0):5,")
r("'SS_FUUMASHOUAKU','SS_KUNAIWAIKYOKU','SS_KUNAIKAITEN','SS_KUNAIKUSSETSU','BO_ACIDIFIED_ZONE_WATER','BO_ACIDIFIED_ZONE_GROUND','BO_ACIDIFIED_ZONE_WIND','BO_ACIDIFIED_ZONE_FIRE',","'SS_FUUMASHOUAKU','SS_KUNAIKAITEN','SS_KUNAIKUSSETSU','SKE_STAR_BURST','WH_DEEPBLINDTRAP','WH_SOLIDTRAP','WH_SWIFTTRAP','WH_FLAMETRAP',")
r("const ticks4=(c,L)=>{const u=U4[c];","/* v638：台版實測的次數和「持續÷間隔」不同的 */const TICK4={AG_MYSTERY_ILLUSION:[7,7,10,10,14],SKE_TWINKLING_GALAXY:[8],SS_FUUMASHOUAKU:[21],SH_HYUN_ROKS_BREEZE:[16],SKE_STAR_CANNON:[6,6,6,12,12],HN_METEOR_STORM_BUSTER:[3,3,4,4,5,5,5,6,6,6]};\nconst ticks4=(c,L)=>{if(TICK4[c])return d4a(TICK4[c],L);const u=U4[c];")
r("if(c==='HN_JACK_FROST_NOVA')return f(L,t,d,0)+f(L,t,d,1)*ticks4(c,L);","if(c==='HN_JACK_FROST_NOVA')return f(L,t,d,1)+f(L,t,d,0)*ticks4(c,L);/* v638：冰球 1 次＋爆炸每 0.3 秒 1 次（以前乘反） */")
r("if(c==='HN_METEOR_STORM_BUSTER')return f(L,t,d,0)+f(L,t,d,1);","if(c==='HN_METEOR_STORM_BUSTER')return(f(L,t,d,0)+f(L,t,d,1))*ticks4(c,L);/* v638：3～6 顆隕石 */")
r("function follow4(sk,L,t,d){","const folN4=(c,fc,L)=>fc==='AG_ASTRAL_STRIKE_ATK'?ticks4(c,L):fc==='AG_CRIMSON_ARROW_ATK'&&buffLvC('AG_CLIMAX')?2:Math.max(1,(DB4[fc]||{}).hit||1);/* v638：追加攻擊的次數 */\nfunction follow4(sk,L,t,d){")
r("const n=fc==='AG_ASTRAL_STRIKE_ATK'?ticks4(c,L):fc==='AG_CRIMSON_ARROW_ATK'&&buffLvC('AG_CLIMAX')?2:1;","const n=folN4(c,fc,L);")
r("const n=FOLLOW4[c]==='AG_ASTRAL_STRIKE_ATK'?ticks4(c,L):1;log(","const n=folN4(c,FOLLOW4[c],L);log(")
r("if(c==='DK_SERVANT_W_PHANTOM'||c==='DK_SERVANT_W_DEMOL')S.svb=0;","if(c==='DK_SERVANT_W_PHANTOM')S.svb=0;if(c==='DK_SERVANT_W_DEMOL')S.svb=Math.min(5,(t&&t.mk4)||1);/* v638：破滅打到幾隻就恢復幾把 */")
r("if(!others.length)return;let tot=0,kill=0;const single=","if(sk.c==='DK_SERVANT_W_DEMOL')t.mk4=others.length+1;if(!others.length)return;let tot=0,kill=0;const single=")
r("const NEED4={","const NEED4={DK_SERVANT_W_PHANTOM:()=>(S.svb||0)>=3,DK_SERVANT_W_DEMOL:()=>(S.svb||0)>=3,/* v638：次數＝劍氣體數，官方 1 把就能放，掛機等到 3 把 */")
r("DK_SERVANT_W_PHANTOM:'目標要有死侍武器-標記'","DK_SERVANT_W_PHANTOM:'次數＝剩下的劍氣體（最多 5），掛機時等到 3 把以上才放；目標要有死侍武器-標記'")
r("DK_SERVANT_W_DEMOL:'目標要有死侍武器-標記'","DK_SERVANT_W_DEMOL:'次數＝剩下的劍氣體（最多 5），掛機時等到 3 把以上才放，打到幾隻就恢復幾把；目標要有死侍武器-標記'")
r("c==='SHC_ETERNAL_SLASH'?Math.max(1,scV('SC_E_SLASH_COUNT')):nh(L,t)","c==='SHC_ETERNAL_SLASH'?(t&&t.id?Math.min(5,scV('SC_E_SLASH_COUNT')+1):5):nh(L,t)")
r("${FOLLOW4[c]?'，另有追加攻擊':''}","${c==='SHC_ETERNAL_SLASH'?'，3 秒內連續施放依序打 1、2、3、4、5 下':''}${c==='HN_METEOR_STORM_BUSTER'?`（${ticks4(c,L)} 顆隕石合計）`:''}${FOLLOW4[c]?`，另有追加攻擊${folN4(c,FOLLOW4[c],L)>1?` ${folN4(c,FOLLOW4[c],L)} 下`:''}`:''}")
# 狀態、增益持續時間
r("ms=Math.max(1000,d4a(db.d1,L)||d4a(db.d2,L)||10000)","ms=du4(db,L)",2)
r("function flush4(){","/* v638：d1 不到 1 秒的是地面效果的時間，狀態要看 d2（玄武符的保佑以前只有 1 秒） */const du4=(db,L)=>{const a=d4a(db.d1,L)||0;return Math.max(1000,(a>=1000?a:0)||d4a(db.d2,L)||a||10000)};\nfunction flush4(){")
r("db.d1.every(v=>v>=10000)?xdu(c)","db.d1.every(v=>v>=1000)?xdu(c)")
# ---- 副本獎勵 ----
r("const G=DUN[I.id].gift;if(G){","const G=dunGift(I);if(G){")
r("function dunStart(id,dv){","/* v638：烈焰湖＝當天出現的神獸給那一季的天氣息（數量官方沒公布，使用者決定） */\nDUN.flake.sgift={m:{22177:'i1001440',22178:'i1001441',22179:'i1001442',22180:'i1001443'},n:[5,10,15]};\nconst dunGift=I=>{const D0=DUN[I.id],s=D0.sgift,k=s&&s.m[(I.wb||[])[0]];return k?{...(D0.gift||{}),[k]:s.n}:D0.gift};\nfunction dunStart(id,dv){")
r("...(D0.xp?['Bonus 經驗（看等級）']:[])].join('、')}","...(D0.sgift?[`當季的天氣息 ${D0.sgift.n[dv]}`]:[]),...(D0.xp?['Bonus 經驗（看等級）']:[])].join('、')}")
r("  T(()=>{for(const id in RELIC){","  T(()=>{for(const id in DUN){const s=DUN[id].sgift;if(s)for(const m in s.m)add(s.m[m],`副本「${DUN[id].n}」通關獎勵（出現${MON[m].n}時，每人 ${s.n[0]} 個起）`)}});\n  T(()=>{for(const id in RELIC){")
# ---- 附魔師和說明 ----
r("清除附魔：獼猴桃果實 3，成功率 80%，失敗裝備不會壞。材料打星座之塔、生命殿堂。'","清除附魔：獼猴桃果實 3，成功率 80%，失敗裝備不會壞。材料打星座之塔、生命殿堂。<br>【循環徽章】春、夏、秋、冬 4 種，不用精煉，順序第 4 → 3 洞，一定附得上。第 4 洞固定是生命之證：四季天氣息各 10＋生命循環 15＋誕生果實 5＋毀滅果實 5＋精靈護身符 30＋50 萬 Zeny。第 3 洞隨機：生命循環 10＋100 萬 Zeny，魔力、銳利、神射手、HIT 3～4 級，或六種徽章 1～2 級；徽章可以升到 5 級，成功率 80%、65%、45%、25%，失敗只用掉材料，等級不變。清除附魔：元素的氣息 20＋生命循環 10＋50 萬 Zeny，成功率 80%，失敗裝備和附魔都還在。能力照台版公告，材料和機率照台版玩家整理。生命之證可以加強星際徽章第 2 洞的星團。'")
r("/* 分解 c 個隕石碎片後，額外擲屬性浮塵 */","""/* v638：循環徽章和材料的說明 */
{const A=(k,f)=>{if(BASE[k])BASE[k].d=f(String(BASE[k].d||''))},U=(t)=>d=>/\\n來源：/.test(d)?d.replace('\\n來源：','\\n'+t+'\\n來源：'):d+'\\n'+t;
 for(let i=490483;i<=490486;i++)A('i'+i,U('附魔：第 4 洞生命之證，第 3 洞魔力、銳利、神射手、HIT 或六種徽章（隨機，徽章可升到 5 級）。「附魔」分頁 → 附魔精靈'));
 const C={i1001456:'循環徽章第 4 洞（15 個）、第 3 洞（10 個）附魔、升階和清除',i1001457:'循環徽章第 4 洞附魔（5 個）、第 3 洞升階',i1001458:'循環徽章第 4 洞附魔（5 個）、第 3 洞升階',i1001459:'循環徽章第 3 洞升階（2 級以上）',i1001460:'循環徽章第 3 洞升階（2 級以上）',i1001601:'循環徽章第 3 洞升階（3 級以上）'};for(const k in C)A(k,U('用途：'+C[k]+'。'));
 for(let i=1000442;i<=1000447;i++)A('i'+i,d=>d.replace('（星際徽章第 2 洞也用得到）','（星際徽章第 2 洞、循環徽章第 3 洞升階也用得到）'));
 for(const [k,t] of [['i6607','四季天氣息互換（50 個，工匠 → 時間庭園）'],['i6755','元素的氣息（5 個，工匠 → 裝備改造）'],['i25866','精靈護身符（3 個，工匠 → 時間庭園）'],['chsore','精靈護身符（3 個，工匠 → 時間庭園）'],['i25739','精靈護身符（3 個，工匠 → 時間庭園）']])A(k,d=>U((d?'另外可以做：':'用途：')+t+'。')(d).replace(/^\\n/,''))}
/* 分解 c 個隕石碎片後，額外擲屬性浮塵 */""")
open('index.html','w',encoding='utf8').write(q);print('ok')
