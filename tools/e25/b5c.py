# 第 5 批：鎧甲附魔（宇宙星團）＋符文獎勵
import json,re,subprocess
import xenp,offi
from lib import have
E=json.load(open('/tmp/b5.json'));d=json.loads(open('/tmp/enx.txt').read().split('\nERR')[0]);A=d['all'];TW=json.load(open('/home/claude/web/tw.json'))
open('/tmp/_q.js','w').write("(()=>{const w=__RD.E22.xen.x.csA.s[4].w.map(x=>x[0]);const o={};for(const k of w)o[k]=(EN_ST[k]||BASE[k]).n;const b={};for(const k in EN_ST)b[EN_ST[k].n]=b[EN_ST[k].n]||k;return JSON.stringify({w,o,b})})()")
q=json.loads(subprocess.run(['python3','gt.py','/tmp/_q.js'],capture_output=True,text=True).stdout.split('\nERR')[0]);RUN=q['w'][24:]
ST=['力量','敏捷','體質','魔力','靈巧','幸運'];print([q['o'][x] for x in RUN])
def rune(n,l):
  n={'魔力':'智力','體質':'體力'}.get(n,n)
  # 遊戲裡的符文名稱：依名稱找
  for k in RUN:
    if q['o'][k].startswith(n) and q['o'][k].endswith(str(l)):return k
  i=ST.index(n)
  return RUN[i*3+l-1] if len(RUN)>=18 else None
COS={};T=open('/home/claude/web/bh1.txt').read()
for i,n in zip(range(315295,315301),('威力','耐力','專注','創造','咒術','智慧')):
  m=re.search(rf'\[ID: {i}\][^\n]*\n(.*?)系列 : 卡片',T,re.S);tx=m[1]
  # 逐階級解析
  js='';ds=[];g=0
  for l in re.split(r'\n(?=若裝備的鎧甲)',tx):
    m=re.match(r'若裝備的鎧甲為([DCBA])階級(?:時)?[，,]?\s*',l);g='DCBA'.index(m[1])+1 if m else 0;body=l[m.end():] if m else l
    body=re.sub(r'裝備的鎧甲等級','',body).replace('且基本','基本')
    r=offi.parse(body,'armor');
    if r['unk']:print('COS',n,r['unk'])
    js+=(f' if(grd>={g}){{{r["js"]}}}' if g else r['js']);ds+=[(f'[鎧甲{"DCBA"[g-1]}階級] ' if g else '')+x.strip('。；') for x in re.sub('\n','',body).split('。') if x.strip()]
  k='cos'+str(i-315294);COS[n]=k;E['xen']['en'][k]={'sn':'宇宙'+n+'1','n':f'宇宙{n}星團Lv.1','e':ds[0],'js':js,'d':'\n'.join(ds)+'\n附魔：七種 LT 鎧甲的第 2 洞，由星團 Lv.3 升階（「附魔」分頁 → 附魔精靈）'}
ALS={'飛刃爆裂':'風壓爆裂','烙印毀滅':'毀滅支配','火神迴旋斧':'火神旋斧','地獄龍捲風':'地獄龍捲','瘋狂加農砲':'瘋狂加農','強酸爆炸':'強酸炸彈','劇毒雲殺':'雲殺猛擊','自然波刺擊':'聖槍自然波','朔月滿月':'朔滿月腳','粉碎風風暴驅逐舞蹈':'風暴驅逐舞蹈','十字飛舞':'幽冥飛舞'}
def N(n):
  n=n.strip(' \u200b')
  if n.startswith('升階') or n in('二洞附魔','三洞附魔','四洞附魔'):return None
  m=re.match(r'^(STR|AGI|VIT|INT|DEX|LUK)\s*\+(\d)$',n)
  if m:return q['b'].get(f'{m[1]}+{m[2]}')
  m=re.match(r'^(..)尼夫(?:Lv\.?)?(\d)(?:Lv)?$',n)
  if m:return rune(m[1],int(m[2]))
  m=re.match(r'^宇宙(..)星團(?:1Lv|Lv\.?1)$',n)
  if m:return COS[m[1]]
  m=re.match(r'^(.+?(?:星團|星雲))(?:Lv\.?)?(\d)(?:Lv)?$',n)
  if m:return BY.get(f'{m[1]}Lv.{m[2]}')
  if n in A:return A[n]
  m=re.match(r'^戰狼結晶體\((.+)\)(?:(\d)Lv)?$',n)
  if m:
    a={'反射傷害':'反射抵免'}.get(m[1],ALS.get(m[1],m[1]));v=f'戰狼結晶體({a})'+(f'Lv.{m[2]}' if m[2] else '')
    return next((A[x] for x in A if re.sub(r'[\s\u200b]','',x).replace('反射抵免','反射抵免')==v or x.replace('彈','彈').strip('\u200b ')==v),None)
  m=re.match(r'^雪花魔力\((.+)\)$',n)
  if m:
    a={'百矛衝擊波':'百矛穿刺','天龍之氣':'天龍氣息'}.get(m[1],m[1]);return next((A[x] for x in A if re.sub(r'\s','',x)==f'雪花魔力({a})'),None)
H=have();BY={}
for k,(n,t) in H.items():BY.setdefault(n,k)
for k,v in E['items'].items():BY[v['n']]=k
def M(n):return {'鍺金石':'i25731','次元精髓(灰)':BY.get('次元精髓(灰)')}.get(n) or BY.get(n)
A={re.sub(r'\s','',k):v for k,v in A.items()}
for k in list(A):
  if '雷光散' in k:A['戰狼結晶體(雷光散彈)']=A[k]
from twp import sk
for i in range(313790,313830):
  v=TW.get(str(i))
  if not v or not v[0].startswith('雪花魔力(') or re.sub(r'\s','',v[0]) in A:continue
  r=offi.parse(v[2].replace('每+4，','每+4時，'),'armor');n=v[0].strip();k=f'i{i}'
  if r['unk'] or not r['js']:print('ORB',n,r['unk']);continue
  ds=[x for x in r['d']];E['xen']['en'][k]={'sn':n[5:-1],'n':n,'e':ds[0].strip('。'),'js':r['js'],'d':'\n'.join(ds)+'\n附魔：月全蝕魔力外袍-LT 第 3 洞'};A[n]=k
miss=set();ARM={216475:(['i450263'],'azlun'),216499:(['i450358','i450357'],'azdra'),216714:(['i450272'],'azcel'),216917:(['i450385'],'azast'),217535:(['i450299'],'aztim'),218308:(['i450538'],'azore')}
for i,(ks,x) in ARM.items():
  t=open(f'/home/claude/web/en/{i}.txt').read();t=t[t.index('日期'):];ms=set();s,up,rs=xenp.parse(t,N,M,ms);miss|=ms
  E['xen']['x'][x]={'it':ks,'n':'armx','min':0,'rs':rs,'up':up,'s':s};print(i,{k:(v['m'],v['z'],len(v['w']),round(sum(w[1] for w in v['w']),1),'pk' in v) for k,v in s.items()},len(up),rs)
print('缺',sorted(miss))
T=open('/home/claude/web/rune.txt').read()
def RW(a,ids):
  seg=T[T.index(a):];seg=seg[:seg.index('\n-\n')];G=re.split(r'\n\|\n',seg)[1:]
  for g,i in zip(G,ids):
    o={'s':{}};unk=0
    for st,v in re.findall(r'\| (\S+)\s*\| ([^\n]+)',g):
      L=[]
      for x in v.split('、'):
        m=re.match(r'(完整的符文|不穩定的符文|原鑽|金鑽)(\d+)?$',x.strip())
        if not m or not m[2]:unk=1;continue
        c=int(m[2]);L.append(['i1001283',c] if m[1][0]=='完' else ['i1001282',c] if m[1][0]=='不' else ['t4tk',c] if m[1]=='原鑽' else ['i6635',c//10] if c>=10 else ['t4tk',c*2])
      if not L:continue
      z={}
      for a_,b_ in L:z[a_]=z.get(a_,0)+b_
      L=[[a_,b_] for a_,b_ in z.items()]
      if st=='啟用':o['a']=L
      elif st=='完成':o['d']=L
      else:o['s'][st[0]]=L
    o['nt']='有幾個階段台版資料沒寫數量，先不發' if unk else ''
    E['runew'][i]=o;print(i,g.split('\n')[0],o)
RW('EP19收集系統 達成獎勵',[f'r{i}' for i in range(1922,1932)]);RW('EP20收集系統 達成獎勵',[f'r{i}' for i in range(2032,2040)])
# 附加能力道具
def RO(k,n,d,g,ks,x=None,src='工匠 → 5,000,000z（官方來源、能力和機率查不到，暫定）'):
  E['items'][k]={'n':n,'w':0,'sell':0,'buy':0,'t':'etc','d':d+'附加 2 條隨機能力，卡片和精煉不會消失；再用一次會重抽。\n使用：「附魔」分頁 → 附加能力\n來源：'+src};E['roi'][k]={'g':g,'k':ks,**({'x':x} if x else {})};E['qr'].append([k,'裝備改造',5000000,[]])
RO('i102278','洛奇的籌碼硬幣','賭博之神洛奇的籌碼硬幣。幫賭俠紋身','GMIX',['i410233']);RO('i102277','洛奇的忠告(近距離)','賭博之神洛奇的忠告。幫紅心Ace','GPHYS',['i420210']);RO('i100488','洛奇的忠告(魔法)','賭博之神洛奇的忠告。幫黑桃Ace','GMIX',['i420213']);RO('rokir','洛奇的忠告(遠距離)','賭博之神洛奇的忠告。幫方塊Ace','GPHYS',['i420220']);RO('rokid','洛奇的忠告(防禦)','賭博之神洛奇的忠告。幫梅花Ace','GMIX',['i420269'])
RO('i100823','鏡片寶石','可以加工深藍太陽眼鏡鏡片的寶石。幫深藍太陽眼鏡','GMIX',['i410080']);RO('i100009','勝利喜悅','塑造成勝利喜悅的紀念品。幫勝利之耳','GMIX',['i400002']);RO('i100481','戰鬥器超頻','提升戰鬥核心處理器性能的加速器。幫戰鬥核心處理器','GMIX',['i410017']);RO('i101670','強運擦拭布','擦亮波利墨鏡用的布。幫波利墨鏡','GMIX',['i19118'])
RO('pendst','吊墜精工用原石','精工達納托斯吊墜的原石，有低機率變成紅色陽剛吊墜或藍色心靈吊墜（各 5%，機率暫定）。幫達納托斯吊墜','GMIX',['i490099'],[['i490100',.05],['i490101',.05]]);RO('blkstn','神奇黑石','幫紅色陽剛吊墜、藍色心靈吊墜（含 -LT）','GMIX',['i490100','i490101','i490382','i490383'])
bk=[k for k,_,_ in E['relic']['lab4']['L']];n1=[k for k in bk if '破壞' in E['eq'][k]['n']];n2=[k for k in bk if k not in n1]
RO('bookro1','思念體破壞因子研究錄秘笈','寫滿破壞因子研究心得的秘笈。幫思念體破壞因子研究錄','GMIX',n1);RO('i102791','思念體忿恨因子研究錄秘笈','寫滿忿恨因子研究心得的秘笈。幫思念體忿恨因子研究錄','GMIX',n2)
# 阿斯特莉亞鎧甲：rAthena 沒有腳本，照 RagnaPlace twRO 頁
E['cj']['i15367']='B("bSubSize",["Size_Medium",5]);';e=E['eq']['i15367'];e['d']=e['d'].replace(e['d'].split('\n_\n')[0],'受到中型對象的物理傷害-5%。\n搭配闇神官卡片時，鎧甲精煉每+2，MHP+3%（最高到 +14）。\n搭配闇●神官 瑪嘉雷特卡片時，鎧甲精煉+10以上，MHP+（精煉值-5）×（精煉值-5）%（最高到 +14）。\n搭配阿斯特莉亞斗篷、阿斯特莉亞戰靴時，全素質+3、MHP+15%。').replace('（這件沒有台版說明原文，能力照台服的公開資料庫）\n','')
E['combo']=[c for c in E['combo'] if 'i15367' not in c['i']]+[{'i':['i15367','card_4141'],'js':'.@r = min(grf("armor"),14); B("bMaxHPrate",[3*(.@r/2)]);','d':['鎧甲精煉每 +2，MHP +3%（最高到 +14）']},{'i':['i15367','card_4363'],'js':'.@r = min(grf("armor"),14); if(.@r>=10)B("bMaxHPrate",[(.@r-5)*(.@r-5)]);','d':['鎧甲精煉 +10 以上，MHP +（精煉值-5）×（精煉值-5）%（最高到 +14）']},{'i':['i15367','i20905','i22167'],'js':'B("bAllStats",[3]); B("bMaxHPrate",[15]);','d':['全素質 +3、MHP +15%']}]
for c in E['combo']:
  if c['i']==['i450385','card_4363']:c['js']+=' .@r = min(grf("armor"),14); if(.@r>=10)B("bMaxHPrate",[(.@r-4)*(.@r-4)]);'
E['loc']={k:'m' for k in('i400002','i410017','i410080','i19118','i410233')}|{k:'l' for k in('i420210','i420213','i420220','i420269','i420260')}
for k,v in E['loc'].items():
  e=E['eq'][k]
  if '位置' not in e['d']:e['d']=e['d'].replace('\n重量 : ','\n位置 : '+{'m':'頭中','l':'頭下'}[v]+'\n重量 : ',1)
E['combo']=[c for c in E['combo'] if set(c['i'])!={'i480312','i470183'}]
for c in E['combo']:
  if set(c['i'])=={'timecape','i22202'}:c['d']=['斗篷和靴子精煉合計 22 以上時，依六種素質（各 108 以上）追加能力：STR 是 ATK +50、AGI 是 ASPD +1、VIT 是技能後延遲 -5%、INT 是 MATK +50、DEX 是遠距離物理傷害 +7%、LUK 是爆擊傷害 +7%']
print({'eq':len(E['eq']),'items':len(E['items']),'en':len(E['xen']['en'])})
E['gift']={'gnight':{'gefcert':[20,40,60],'moonpw':[2,4,6]}}
E['cj']['i32288']+=f' B(\'abon\',["sk:{sk("羅剎破凰擊")[0]}",1000,5000,\'B("bMaxHPrate",[20]);\']);' if sk('羅剎破凰擊') else ''
print(E['cj']['i32288'][-120:])
json.dump(E,open('/tmp/b5x.json','w'),ensure_ascii=False)
