# v639：神獸斗篷／生命循環斗篷附魔（官網 217567、巴哈 2909161、2906454）、金屬狂怒和神力撞擊次數、四轉冷卻照台版實測（巴哈 439322）。只能跑一次（改 data/db10.js 和 index.html）
import json
D=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
W='「附魔」分頁 → 附魔精靈';SE='春夏秋冬';HD=[f'i{480345+i}' for i in range(4)];LF=[f'i{480349+i}' for i in range(4)]
SB=[f'i{1001440+i}' for i in range(4)];GM=[[f'i{1001444+3*i+j}' for j in range(3)] for i in range(4)]
FI,WA,WI,GR='i1001461','i1001462','i1001463','i1001464';EL2=[(WI,GR),(FI,WA),(FI,GR),(WA,WI)]
AM,L,BI,EX,TR,LI,EL,OR='i1001473','i1001456','i1001457','i1001458','i1001459','i1001460','i1001600','i1001601'
it={}
for k,n,g,use in((FI,'火之氣息','阿格尼','夏、秋'),(WA,'水之氣息','阿奎亞','夏、冬'),(WI,'風之氣息','梵圖斯','春、冬'),(GR,'地之氣息','泰拉','春、秋')):
  it[k]={"n":n,"w":0,"sell":0,"buy":0,"t":"etc","d":f'淨化被汙染的{g}之怒得到的{n}。\n用途：神獸斗篷、生命循環斗篷（{use}）的附魔升階。\n來源：工匠 → 時間庭園：被汙染的{g}之怒 10＋凝結的魔力 3＋受汙染的魔力 1＋10,000z 換 1 個'}
qr=[[k,'時間庭園',10000,[[r,10],['i6608',3],['i6755',1]]] for k,r in((FI,'i1001433'),(WA,'i1001434'),(WI,'i1001435'),(GR,'i1001436'))]
en={}
def add(i,n,sn,e,js,at):en[f'i{i}']={"sn":sn,"n":n,"e":e,"js":js,"d":f'{e}\n附魔：{at}（{W}）'}
for mg,nm,A,at in((0,'英雄之力','ATK','春、夏、冬'),(1,'魔力','MATK','秋')):
  B='bMatk' if mg else 'bBaseAtk';R='bMatkRate' if mg else 'bAtkRate';Z='bMagicAddSize' if mg else 'bAddSize';T='魔法' if mg else '物理'
  h=f'神獸斗篷、生命循環斗篷（{at}）第 4 洞';h3=h.replace('第 4','第 3');hl=f'生命循環斗篷（{at}）第 4 洞'
  for l in range(1,11):add((312489 if mg else 312479)+l-1,f'{nm}的種子 Lv.{l}',f'{nm}的種子{l}',f'{A}+{l}、DEF+{5*l}',f'B("{B}",[{l}]); B("bDef",[{5*l}]);',h)
  for l in range(1,6):add((312504 if mg else 312499)+l-1,f'{nm}的葉子 Lv.{l}',f'{nm}的葉子{l}',f'{A}+{10+2*l}、DEF+50',f'B("{B}",[{10+2*l}]); B("bDef",[50]);',h)
  for l in range(1,6):add((312514 if mg else 312509)+l-1,f'{nm}的花 Lv.{l}',f'{nm}的花{l}',f'{A}+{20+2*l}、DEF+50、RES+{5*l}、MRES+{5*l}',f'B("{B}",[{20+2*l}]); B("bDef",[50]); B("bRes",[{5*l}]); B("bMRes",[{5*l}]);',hl)
  for l in range(1,21):
    a=min(30,3*l);d=min(50,5*l);p=min(7,max(0,l-10));z=max(0,l-15)*3
    add((312539 if mg else 312519)+l-1,f'{nm}的果實 Lv.{l}',f'{nm}的果實{l}',f'{A}+{a}、DEF+{d}'+(f'、{A}+{p}%' if p else '')+(f'、對全體型的{T}傷害+{z}%' if z else ''),f'B("{B}",[{a}]); B("bDef",[{d}]);'+(f' B("{R}",[{p}]);' if p else '')+(f' B("{Z}",["Size_All",{z}]);' if z else ''),h3 if l<16 else hl.replace('第 4','第 3'))
KD=[('bPAtk','P.ATK','近距離物理傷害',lambda v:f'B("bShortAtkRate",[{v}]);'),('bPAtk','P.ATK','遠距離物理傷害',lambda v:f'B("bLongAtkRate",[{v}]);'),('bSMatk','S.MATK','全屬性魔法傷害',lambda v:f'B("bMagicAtkEle",["Ele_All",{v}]);'),('bPAtk','P.ATK','暴擊傷害',lambda v:f'B("bCritAtkRate",[{v}]);')]
for s in range(4):
  b,pn,dn,f=KD[s]
  for l in range(1,21):
    v=min(10,l)+3*max(0,l-15)
    add(312559+20*s+l-1,f'{SE[s]}天的生命 Lv.{l}',f'{SE[s]}天的生命{l}',f'{pn}+{l}、{dn}+{v}%',f'B("{b}",[{l}]); {f(v)}',(f'神獸斗篷、生命循環: {SE[s]}' if l<16 else f'生命循環: {SE[s]}')+' 第 2 洞')
# 如○的生命：(季, 名稱, 鎧甲, 鎧甲名, 效果種類)；官網「如秋(創造)」是貼錯，照巴哈、rAthena 用智慧
AR={'威力':('i450169','星雲威力鎧甲'),'耐力':('i450170','星雲耐力鎧甲'),'專注':('i450171','星雲專注外套'),'創造':('i450172','星雲創造外套'),'咒術':('i450173','星雲咒術長袍'),'智慧':('i450174','星雲智慧長袍')}
FULL=[(0,'威力','威力','p'),(0,'耐力','耐力','h'),(0,'創造','創造','c'),(1,'專注','專注','p'),(1,'耐力','耐力','h'),(1,'創造','創造','c'),(2,'咒術','咒術','m'),(2,'耐力','耐力','h'),(2,'智慧','智慧','d'),(3,'威力','威力','c'),(3,'專注','專注','c'),(3,'創造','創造','p')]
EF={'p':('對全屬性敵人的物理傷害+2%','對全屬性敵人的物理傷害再+3%','B("bAddEle",["Ele_All",2]);','B("bAddEle",["Ele_All",3*.@n]);'),'m':('對全屬性敵人的魔法傷害+2%','對全屬性敵人的魔法傷害再+3%','B("bMagicAddEle",["Ele_All",2]);','B("bMagicAddEle",["Ele_All",3*.@n]);'),'c':('暴擊傷害+3%','暴擊傷害再+3%','B("bCritAtkRate",[3]);','B("bCritAtkRate",[3*.@n]);'),'h':('MHP+3%','RES+20、MHP 再+1%','B("bMaxHPrate",[3]);','B("bRes",[20*.@n]); B("bMaxHPrate",[.@n]);'),'d':('技能後延遲-3%','技能後延遲再-2%、MSP+1%','B("bDelayrate",[-3]);','B("bDelayrate",[-2*.@n]); B("bMaxSPrate",[.@n]);')}
combo=[];FK=[[],[],[],[]]
for j,(s,n,a,k) in enumerate(FULL):
  b,pn,dn,f=KD[s];K=313012+j;FK[s].append(f'i{K}');x=EF[k];ai,an=AR[a]
  t=[f'搭配{an}時，{x[0]}',f'{an} A 階級以上時，鎧甲精煉每+2，{x[1]}']
  add(K,f'如{SE[s]}的生命({n})',f'如{SE[s]}的生命({n})',f'{pn}+20、{dn}+25%',f'B("{b}",[20]); {f(25)}',f'生命循環: {SE[s]} 第 2 洞');en[f'i{K}']['d']=en[f'i{K}']['d'].replace('\n附魔','\n'+'\n'.join(t)+'\n附魔',1)
  combo.append({"i":[f'i{K}',ai],"js":x[2]+' if (getenchantgrade(EQI_ARMOR)>=ENCHANTGRADE_A) { .@n = Math.floor(getequiprefinerycnt(EQI_ARMOR)/2); '+x[3]+' }',"d":t})
# 附魔和升階
xen={}
for s in range(4):
  S=SB[s];G=GM[s];E=EL2[s];mg=s==2;sd=312489 if mg else 312479;lf=312504 if mg else 312499;fl=312514 if mg else 312509;fr=312539 if mg else 312519;lv=312559+20*s
  def m(S_=0,e=0,g=0,A=0,L_=0,F=0,T=0,K=0,O=0,Y=0):return [[a,q] for a,q in[(S,S_),(E[0],e),(E[1],e)]+[(x,g) for x in G]+[(AM,A),(L,L_),(BI,F),(EX,F),(TR,T),(LI,K),(EL,O),(OR,Y)] if q]
  up={}
  def U(a,b,ms,p=100):up[f'i{a}']=[f'i{b}',0,ms]+([None,[[f'i{b}',p],[f'i{a}',100-p]]] if p<100 else [])
  for l in range(1,10):U(sd+l-1,sd+l,m(l,8+2*l))
  U(sd+9,lf,m(12,30,3))
  for l,(q,e,a) in enumerate(((14,35,2),(16,40,4),(18,45,6),(20,50,8))):U(lf+l,lf+l+1,m(q,e,0,a))
  for l,(q,e,a) in enumerate(((2,12,0),(3,13,0),(5,15,0),(8,18,0),(12,22,2),(17,27,4),(23,33,6),(30,40,8),(38,48,10))):U(fr+l,fr+l+1,m(q,e,0,a))
  for l,p in enumerate((85,80,75,70,65)):U(fr+9+l,fr+10+l,m(20,25,0,5),p)
  for l,(q,e,a,g) in enumerate(((4,14,0,0),(5,16,0,0),(7,19,0,0),(10,23,5,0),(14,28,7,0),(19,34,9,0),(25,41,11,1),(32,49,13,3),(40,58,15,5))):U(lv+l,lv+l+1,m(q,e,g,a))
  for l,p in enumerate((75,70,65,60,55)):U(lv+9+l,lv+10+l,m(30,45,2 if l>2 else 0,10),p)
  sl={"4":{"m":[],"z":0,"w":[],"pk":{"m":[],"z":0,"l":[f'i{sd}'],"c":{f'i{sd}':[m(60,0,10),0]}}},"3":{"m":[],"z":0,"w":[],"pk":{"m":[],"z":0,"l":[f'i{fr}'],"c":{f'i{fr}':[m(90,0,15),0]}}},"2":{"m":[],"z":0,"w":[],"pk":{"m":[],"z":0,"l":[f'i{lv}'],"c":{f'i{lv}':[m(140,0,25),0]}}}}
  xen[f'capH{s}']={"it":[HD[s]],"n":"cyn","min":0,"sure":1,"up":dict(up),"s":sl}
  U(lf+4,fl,m(25,0,3,0,10));U(fl,fl+1,m(30,L_=12));U(fl+1,fl+2,m(35,L_=14,F=3));U(fl+2,fl+3,m(40,L_=16,F=6,T=3));U(fl+3,fl+4,m(45,L_=18,F=9,T=5,K=3))
  U(fr+14,fr+15,m(30,A=10,L_=15,O=10),60);U(fr+15,fr+16,m(30,A=10,L_=15,F=10,O=10),55);U(fr+16,fr+17,m(30,L_=15,F=10,O=15,T=5),50)
  for l,p in((17,45),(18,40)):U(fr+l,fr+l+1,m(30,L_=15,F=10,T=5,K=3),p)
  U(lv+14,lv+15,m(30,A=20,L_=25,O=15),50);U(lv+15,lv+16,m(30,A=20,L_=25,F=15,O=15),45);U(lv+16,lv+17,m(30,A=20,L_=25,F=15,T=10,O=15),40)
  for l,p in((17,35),(18,30)):U(lv+l,lv+l+1,m(30,L_=25,F=15,T=10,K=5,O=20),p)
  FM=m(30,L_=30,T=20,K=15,O=30,Y=10);top=f'i{lv+19}'
  up[top]=[FK[s][0],0,FM,None,[[k,20] for k in FK[s]]+[[top,40]],None,f'如{SE[s]}的生命（三種隨機，各 20%；40% 沒變）']
  for k in FK[s]:o=[x for x in FK[s] if x!=k];up[k]=[o[0],0,FM,None,[[x,30] for x in o]+[[top,40]],None,f'另外兩種如{SE[s]}的生命（各 30%；40% 變回{SE[s]}天的生命 20）']
  xen[f'capL{s}']={"it":[LF[s]],"n":"cyn","min":0,"sure":1,"up":up,"s":sl}
SH=dict(zip('威力 耐力 專注 創造 咒術 智慧'.split(),[f'i{1000442+i}' for i in range(6)]))
tune=[{"f":HD[s],"t":LF[s],"min":0,"dr":0,"m":[[SH[x],50] for x in c.split()]+[[L,30],[BI,15],[EX,15]],"g":"換成生命循環斗篷"} for s,c in enumerate(('威力 耐力 智慧','耐力 專注 咒術','創造 咒術 智慧','威力 專注 創造'))]
js='/* v639 神獸／生命循環斗篷附魔（能力：官網 217567；材料、機率：巴哈 2909161；搭配：巴哈 2906454）、四種元素氣息（兌換：巴哈 2910163） */\n{const E=window.__RD.E25;Object.assign(E.items,'+D(it)+');E.qr.push(...'+D(qr)+');Object.assign(E.xen.en,'+D(en)+');E.combo.push(...'+D(combo)+');Object.assign(E.xen.x,'+D(xen)+');E.tune.push(...'+D(tune)+')}\n'
p='data/db10.js';t=open(p,encoding='utf8').read();assert 'i312479' not in t;i=t.rindex('})()');open(p,'w',encoding='utf8').write(t[:i].rstrip('\n')+'\n'+js+t[i:])
q=open('index.html',encoding='utf8').read()
def r(a,b,n=1):
  global q
  assert q.count(a)==n,(q.count(a),a[:90]);q=q.replace(a,b)
# ---- 技能 ----
r("/* v607：官方資料的範圍欄位和台版說明不同的","""/* v639：冷卻照台版實測（巴哈 439322），和 rAthena 不同的 13 招。啟動攻擊裝置（遊戲用 0.7 秒打一次代替官方的持續傷害）、迷惑魅影（實測只有滿級）不改 */
{const C={MT_RUSH_QUAKE:[700],SKE_SKY_SUN:[500],EM_PSYCHIC_STREAM:[12500,10000,7500,5000,2500],CD_ARBITRIUM:[1000],IQ_THIRD_CONSECRATION:[1000],IQ_OLEUM_SANCTUM:[1500],IQ_MASSIVE_F_BLASTER:[5000],MT_RUSH_STRIKE:[2000,1750,1500,1250,1000],SKE_STAR_LIGHT_KICK:[1000],NW_MIDNIGHT_FALLEN:[750],BO_CREEPER:[60000],BO_WOODEN_FAIRY:[60000],BO_WOODENWARRIOR:[60000]};for(const c in C)DB4[c].cd=C[c]}
/* v607：官方資料的範圍欄位和台版說明不同的""")
r("AG_CRYSTAL_IMPACT:()=>buffLvC('AG_CLIMAX')===2?2:1};","AG_CRYSTAL_IMPACT:()=>buffLvC('AG_CLIMAX')===2?2:1,\n /* v639：金屬狂怒＝主目標有混聲烙印打 2 下（波及的 1 下，看 aoeSplash）；神力撞擊＝迴旋刀刃的旋轉次數，沒有實際目標（說明、估算）用最多 10 */TR_METALIC_FURY:(L,n,t)=>t&&t.id&&tscV(t,'SC_SOUNDBLEND')?2:1,SHC_IMPACT_CRATER:(L,n,t)=>t&&t.id?Math.max(1,rcutN()):10};")
r("hN=sk.hitsN?(t.h4","hN=sk.c==='TR_METALIC_FURY'?1:sk.hitsN?(t.h4")
r("const NEED4={","const NEED4={SHC_IMPACT_CRATER:()=>rcutN()>0,/* v639：台版說明「無旋轉反擊無法使用」 */")
r("const NEED4TXT={","const NEED4TXT={SHC_IMPACT_CRATER:'次數＝迴旋刀刃的旋轉次數（最多 10 下），沒有旋轉次數不能放，放完不會用掉旋轉次數',TR_METALIC_FURY:'主目標有混聲烙印時打 2 下，旁邊的打 1 下',")
# ---- 副本獎勵 ----
r("n:[5,10,15]};\nconst dunGift=","n:[5,10,15],/* v639：神獸素材三種各給（使用者決定） */x:{22177:['i1001444','i1001445','i1001446'],22178:['i1001447','i1001448','i1001449'],22179:['i1001450','i1001451','i1001452'],22180:['i1001453','i1001454','i1001455']},xn:[1,2,3]};\nconst dunGift=")
r("return k?{...(D0.gift||{}),[k]:s.n}:D0.gift};","return k?{...(D0.gift||{}),[k]:s.n,...Object.fromEntries(((s.x||{})[I.wb[0]]||[]).map(x=>[x,s.xn]))}:D0.gift};")
r("...(D0.sgift?[`當季的天氣息 ${D0.sgift.n[dv]}`]:[])","...(D0.sgift?[`當季的天氣息 ${D0.sgift.n[dv]}`,`當季的神獸素材三種各 ${D0.sgift.xn[dv]}`]:[])")
r("時，每人 ${s.n[0]} 個起）`)}});","時，每人 ${s.n[0]} 個起）`);if(s&&s.x)for(const m in s.x)for(const k of s.x[m])add(k,`副本「${DUN[id].n}」通關獎勵（出現${MON[m].n}時，每人 ${s.xn[0]} 個起）`)}});")
# ---- 附魔畫面 ----
r("${x===a?'不變':esc(enName(x))} ${p}%`).join('、')}`:c.n==='osc8'?","${x===a?'不變':u[6]?MN(x):esc(enName(x))} ${p}%`).join('、')}`:c.n==='osc8'||c.sure?")
r("洞 ${esc(enName(a))} 升階成 ${esc(enName(u[0]))}（${xeCT(u[2]||[],u[1])}）`","洞 ${esc(enName(a))} 升階成 ${esc(u[6]||enName(u[0]))}（${xeCT(u[2]||[],u[1])}）`")
r("else if(!up){log('warn',`升階失敗：${enName(a)} 退成","else if(u[6]){const g=u[4].length&&!/20$/.test(enName(to));log(g?'lvl':'warn',`附魔改變：${enName(a)} → ${enName(to)}（${enEff(to)}）`);toast(`附魔變成 ${enName(to)}`)}/* v639：如春、如夏、如秋、如冬的生命 */else if(!up){log('warn',`升階失敗：${enName(a)} 退成")
r("生命之證可以加強星際徽章第 2 洞的星團。'","生命之證可以加強星際徽章第 2 洞的星團。<br>【神獸斗篷、生命循環斗篷】春、夏、秋、冬各 4 種，不用精煉，順序第 4 → 3 → 2 洞，每一洞都是固定的 1 級附魔，再慢慢升級，不收 Zeny。第 4 洞：英雄之力（秋天是魔力）的種子 1～10 → 葉子 1～5 → 花 1～5，一定成功。第 3 洞：果實 1～20，10 級以前一定成功，之後 85% 一路降到 40%。第 2 洞：當季的生命 1～20，10 級以前一定成功，之後 75% 降到 30%；20 級可以再變成三種「如○的生命」（各 20%），不滿意可以再換。失敗只用掉材料，等級不變。神獸斗篷第 4 洞只能到葉子 5、第 3 和第 2 洞只能到 15；下面「裝備改造」換成生命循環斗篷後才能繼續升，附魔、卡片、精煉、階級都會保留。官方沒有清除附魔。能力照台版公告，材料和機率照台版玩家整理。'")
r("/* 分解 c 個隕石碎片後，額外擲屬性浮塵 */","""/* v639：神獸斗篷、生命循環斗篷和材料的說明 */
{const A=(k,f)=>{if(BASE[k])BASE[k].d=f(String(BASE[k].d||''))},U=t=>d=>/\\n來源：/.test(d)?d.replace('\\n來源：','\\n'+t+'\\n來源：'):(d?d+'\\n':'')+t,Q='「附魔」分頁 → 附魔精靈',SN=['春','夏','秋','冬'],CP='神獸斗篷、生命循環斗篷';
 for(let i=0;i<4;i++){const H=i===2?'魔力':'英雄之力';A('i'+(480345+i),U(`附魔：第 4 洞${H}的種子～葉子 5，第 3 洞${H}的果實 1～15，第 2 洞${SN[i]}天的生命 1～15。${Q}。\\n改造：「附魔」分頁 → 裝備改造，可以換成生命循環: ${SN[i]}，附魔、卡片、精煉、階級都保留（工匠的兌換只收沒附魔、沒精煉的）`));
  A('i'+(480349+i),U(`附魔：第 4 洞${H}的種子～花 5，第 3 洞${H}的果實 1～20，第 2 洞${SN[i]}天的生命 1～20 和如${SN[i]}的生命（三種）。${Q}`));
  A('i'+(1001440+i),d=>d.replace('用途：循環徽章第 4 洞附魔（四季各 10 個）。',`用途：循環徽章第 4 洞附魔（四季各 10 個）；${SN[i]}天的${CP}附魔和升階。`));
  for(let j=0;j<3;j++)A('i'+(1001444+3*i+j),d=>U(`用途：${SN[i]}天的${CP}附魔和升階。`)(d).replace(/來源：烈焰湖的(.+)$/,'來源：烈焰湖的$1（60%）；$1出現時，通關獎勵三種素材每人各 1／2／3 個（數量是遊戲自訂）'))}
 const C={i1001456:'生命循環斗篷升階',i1001457:'生命循環斗篷升階',i1001458:'生命循環斗篷升階',i1001459:'生命循環斗篷升階',i1001460:'生命循環斗篷升階',i1001601:'生命循環斗篷變成如○的生命（10 個）',i1001600:'生命循環斗篷第 3、2 洞升階',i1001473:CP+'升階',i6608:'風、火、水、地之氣息（3 個，工匠 → 時間庭園）',i6755:'風、火、水、地之氣息（1 個，工匠 → 時間庭園）'};for(const k in C)A(k,d=>U((d?'另外可以用在：':'用途：')+C[k]+'。')(d));
 [['火','阿格尼'],['水','阿奎亞'],['風','梵圖斯'],['地','泰拉']].forEach(([e,g],i)=>A('i'+(1001433+i),d=>U(`用途：${e}之氣息（10 個，工匠 → 時間庭園）、元素的氣息（四種怒各 10 個）。`)(d)))}
/* 分解 c 個隕石碎片後，額外擲屬性浮塵 */""")
open('index.html','w',encoding='utf8').write(q);print('ok')
