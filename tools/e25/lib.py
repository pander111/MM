import re,sys
sys.path.insert(0,'/home/claude/mm/tools/e25')
from ra import load
RA=load();EQ={x['Id']:x for x in RA['item_db_equip']};AE={x['AegisName']:x['Id'] for x in RA['item_db_equip']}
ETC={x['Id']:x for x in RA['item_db_etc']};AE.update({x['AegisName']:x['Id'] for x in RA['item_db_etc']})
def split(a):
  o=[];d=0;c='';q=''
  for ch in a:
    if q:
      c+=ch
      if ch==q:q=''
      continue
    if ch in'"\'':q=ch
    if ch in'([{':d+=1
    if ch in')]}':d-=1
    if ch==','and d==0:o.append(c.strip());c=''
    else:c+=ch
  if c.strip():o.append(c.strip())
  return o
CONST=re.compile(r'^(RC2?_|Ele_|Size_|Class_|Eff_|BF_|ATF_)\w+$')
def arg(a):
  a=a.strip()
  if CONST.match(a):return f'"{a}"'
  return a
def ex(s):
  s=re.sub(r'\.@(\w+)\[(\d+)\]',r'.@\1_\2',s)
  s=re.sub(r'\bgetrefine\(\)','r',s);s=re.sub(r'\bgetenchantgrade\(\)','grd',s)
  s=re.sub(r'\bBaseLevel\b','bl',s);s=re.sub(r'\bJobLevel\b','jl',s)
  s=re.sub(r'\breadparam\(b(\w)(\w+)\)',lambda m:'st.'+m[1].lower()+m[2],s)
  s=re.sub(r'\bgetskilllv\(','gsl(',s);return s
def bon(s,inner=False):
  m=re.match(r'^bonus\d?\s+(\w+)\s*(?:,(.*))?$',s,re.S)
  if m:
    A=[arg(x) for x in split(m[2] or '')]
    if m[1]=='bAutoSpell':A=A[:3]+(['"short"'] if any('BF_SHORT' in x for x in A[3:]) and 0 else [])
    if m[1]=='bAutoSpellWhenHit':A=A[:3]
    if m[1]=='bAddEff':A=A[:2]
    return f'B("{m[1]}",[{",".join(A)}])'
  m=re.match(r'^skill\s+"(\w+)"\s*,\s*([^,]+).*$',s,re.S)
  if m:return f'B(\'skill\',["{m[1]}",{m[2]}])'
  return None
def conv(sc):
  sc=re.sub(r'/\*.*?\*/','',sc,flags=re.S);sc=re.sub(r'//.*','',sc);sc=ex(sc)
  # autobonus
  def ab(m):
    kind,body,rest=m[1],m[2],split(m[3])
    body=body.replace('\\"','"');parts=[bon(x.strip()) for x in body.strip().strip('{}').split(';') if x.strip()]
    if None in parts:raise ValueError('ab '+body)
    code=''.join(p+';' for p in parts)
    fl=rest[2] if len(rest)>2 else ''
    k='hurt' if kind=='autobonus2' else ('sk:'+fl.strip('"') if kind=='autobonus3' else ('mag' if 'BF_MAGIC' in fl and 'BF_WEAPON' not in fl else 'hit'))
    code=re.sub(r'\[([^\[\]]*)\]',lambda q:'['+','.join((f"'+({a})+'" if re.search(r'\.@|\br\b|\bbl\b|grd|gsl|grf|getequip',a) and not a.startswith('"') else a) for a in split(q[1]))+']',code)
    return f'\x01abon\x02["{k}",{rest[0]},{rest[1]},\'{code}\']\x03'
  sc=re.sub(r'\b(autobonus[23]?)\s+"\{(.*?)\}"\s*,((?:[^;"]|"\w+")*?)(?:,\s*"\{.*?\}")?\s*;',lambda m:ab(m),sc,flags=re.S)
  out=re.sub(r'(?<![\w"])(bonus\d?\s+\w+[^;{}]*|skill\s+"[^;{}]*);',lambda m:(bon(m[1].strip()) or m[0])+';',sc)
  out=re.sub('\x01abon\x02(.*?)\x03',lambda m:"B('abon',"+m[1]+');',out,flags=re.S)
  return re.sub(r'\s*\n\s*',' ',out).strip()
JB={'Swordman':['sword'],'Knight':['knight'],'Crusader':['crusader'],'Mage':['mage'],'Wizard':['wizard'],'Sage':['sage'],'Archer':['archer'],'Hunter':['hunter'],'BardDancer':['bard','dancer'],'Acolyte':['acolyte'],'Priest':['priest'],'Monk':['monk'],'Merchant':['merch'],'Blacksmith':['smith'],'Alchemist':['alchemist'],'Thief':['thief'],'Assassin':['assassin'],'Rogue':['rogue'],'Novice':['novice'],'SuperNovice':['super_novice'],'Taekwon':['taekwon'],'StarGladiator':['star_gladiator','star_emperor'],'SoulLinker':['soul_linker','soul_reaper'],'Ninja':['ninja'],'KagerouOboro':['kagerou','oboro'],'Gunslinger':['gunslinger'],'Rebellion':['rebellion'],'Summoner':['summoner'],'Spirit_Handler':['summoner']}
ALL=[j for k in JB for j in JB[k]]
WC={'Dagger':('dagger',0),'1hSword':('sword',0),'2hSword':('two',1),'1hSpear':('spear',0),'2hSpear':('spear',1),'1hAxe':('axe',0),'2hAxe':('axe',1),'Mace':('mace',0),'Staff':('staff',0),'2hStaff':('staff',1),'Bow':('bow',1),'Knuckle':('knuckle',0),'Musical':('instrument',0),'Whip':('whip',0),'Book':('book',0),'Katar':('katar',1),'Revolver':('gun',1),'Rifle':('gun',1),'Gatling':('gun',1),'Shotgun':('gun',1),'Grenade':('gun',1),'Huuma':('huuma',1)}
SL={'Head_Top':'head','Head_Mid':'head','Head_Low':'head','Armor':'armor','Garment':'garment','Shoes':'shoes','Left_Accessory':'acc','Right_Accessory':'acc','Both_Accessory':'acc'}
def jobs(x):
  J=x.get('Jobs')
  if not J or list(J)==['All']:return None
  if J.get('All'):
    no=[j for k,v in J.items() if v is False for j in JB.get(k,[])];return [j for j in dict.fromkeys(ALL) if j not in no]
  return list(dict.fromkeys(j for k,v in J.items() if v for j in JB[k]))
def eq(i,n,d,src,ser,**o):
  x=EQ[i];L=x.get('Locations',{});e={'n':n,'w':x.get('Weight',0)//10,'buy':0,'sell':0,'slots':x.get('Slots',0),'lv':x.get('EquipLevelMin',1),'ser':ser,'src':src,'d':d}
  if x['Type']=='Weapon':
    wc,two=WC[x['SubType']];e.update(slot='weapon',wc=wc,atk=x.get('Attack',0),matk=x.get('MagicAttack',0),wl=x.get('WeaponLevel',1))
    if two:e['two']=1
  else:
    e['slot']='shield' if 'Left_Hand' in L else next((SL[k] for k in SL if k in L),None);assert e['slot'],(i,L)
    e['def']=x.get('Defense',0)
    if e['slot']!='acc':e['al']=x.get('ArmorLevel',1)
  j=jobs(x)
  if j:e['jobs']=j
  if x.get('Classes',{}).get('Fourth') and len(x['Classes'])==1:e['j4']=1
  e.update(o);return e
import json,subprocess,os
HAVE=None
def have():
  global HAVE
  if HAVE is None:
    p='/tmp/have.json'
    open('/tmp/_h.js','w').write("JSON.stringify(Object.fromEntries(Object.keys(BASE).filter(k=>!k.includes('|')).map(k=>[k,[BASE[k].n.replace(/\\[\\d\\]$/,''),BASE[k].t]])))")
    o=subprocess.run(['python3','/home/claude/mm/tools/e25/gt.py','/tmp/_h.js'],capture_output=True,text=True).stdout
    HAVE=json.loads(o.split('\nERR')[0])
  return HAVE
# 遊戲裡用自訂代號的裝備
AL={'Temporal_Cape_TW':'timecape','Ultio_Cape_TW':'ulti','Devil_Flame_Manteau_TW':'dfire','Battle_Aura_Manteau_TW':'aura'}
def key(aeg,extra=()):
  if aeg in AL:return AL[aeg]
  i=AE.get(aeg)
  if i is None:return None
  H=have()
  for k in(f'i{i}',f'card_{i}',f'en{i}'):
    if k in H or k in extra:return k
  return None
def bothfix(js):
  m=re.search(r'\.@sum = (getequiprefinerycnt\(\w+\))\+(getequiprefinerycnt\(\w+\));',js)
  if m:js=re.sub(r'if ?\(\.@sum ?>= ?7\)',f'if ({m[1]}>=7 && {m[2]}>=7)',js)
  return js
def combos(new,skip=lambda ks:False,extra=()):
  """rAthena combos touching any of new keys, all members known"""
  new=set(new);ex_=set(extra)|new;out=[]
  for c in RA['item_combos']:
    for q in c['Combos']:
      ks=[key(a,ex_) for a in q['Combo']]
      if None in ks or not new&set(ks) or skip(ks):continue
      js=bothfix(conv(c['Script']));out.append({'i':ks,'js':js,'d':[]})
  return out
def autod(cs,extra_js=''):
  open('/tmp/_c.json','w').write(json.dumps([c['js'] for c in cs]))
  js='''(()=>{const L=%s;const Z=t=>t.split('、').filter(x=>x&&!/[+-]0(\\.0+)?( ?%%| 秒)?$/.test(x)).join('、');return JSON.stringify(L.map(js=>{let sl=new Set();const st=Object.fromEntries([...STN,'pow','sta','wis','spl','con','crt'].map(s=>[s,1]));let bad='';const T=(n,g)=>{const e={},u=new Set();try{new Function('B','r','st','bc','bj','isEq','wv','gsl','jl','bl','up','wlv','grf','grd','ggr','cj','eid',rsJS(js))((a,b)=>cardB(e,u,a,b),n,st,'x','x',()=>0,'',()=>0,1,1,0,1,s=>{sl.add(s);return n},g||0,s=>g||0,['rogue','rogue','rogue'],()=>0)}catch(x){bad=String(x)}return [Z(effText(e)),[...u].join('、')]};
  const t=[];for(let n=0;n<=15;n++)t.push(T(n));const o=[];if(bad)return{bad};if(t[0][0]||t[0][1])o.push([t[0][0],t[0][1]?'（'+t[0][1]+'：本遊戲不計）':''].join(''));let C=[];for(let n=1;n<=15;n++)if(t[n][0]!==t[n-1][0])C.push(n);if(C.length>5)C=C.filter(n=>[7,9,10,11,12].includes(n));const k=sl.size;let pv=t[0][0];for(const n of C){const a=pv.split('、'),b=t[n][0].split('、').filter(x=>!a.includes(x));if(b.length)o.push((k>1?`精煉各 +${n}（合計 ${n*k}）`:`精煉 +${n}`)+'：'+b.join('、'));pv=t[n][0]}const g=T(0,4);if(g[0]!==t[0][0])o.push('階級 A：'+g[0]);return{d:o}}))})()'''%open('/tmp/_c.json').read()
  open('/tmp/_c.js','w').write(js);o=subprocess.run(['python3','/home/claude/mm/tools/e25/gt.py','/tmp/_c.js'],capture_output=True,text=True)
  try:R=json.loads(o.stdout.split('\nERR')[0])
  except Exception:print(o.stdout[-500:],o.stderr[-1500:]);raise
  for c,r in zip(cs,R):
    if 'bad' in r:print('BAD',c['i'],r['bad'],c['js'][:200]);c['d']=['套裝效果']
    else:c['d']=r['d'] or ['套裝效果']
  return cs
MOB={x['Id']:x for x in RA['mob_db']}
EL={'Neutral':'無','Water':'水','Earth':'地','Fire':'火','Wind':'風','Poison':'毒','Holy':'聖','Dark':'暗','Ghost':'念','Undead':'不死'}
RC={'Formless':'無形','Undead':'不死','Brute':'動物','Plant':'植物','Insect':'昆蟲','Fish':'魚貝','Demon':'惡魔','Demihuman':'人形','Angel':'天使','Dragon':'龍'}
def mob(i,n,drops,rate=1,**o):
  m=MOB[i];s={k:m.get(k,1) for k in('Str','Agi','Vit','Int','Dex','Luk')};lv=m['Level']
  a={'n':n,'ele':EL[m.get('Element','Neutral')]+str(m.get('ElementLevel',1)),'race':RC[m.get('Race','Formless')],'size':{'Small':'小','Medium':'中','Large':'大'}[m.get('Size','Small')],'beh':'主動','rng':m.get('AttackRange',1),'ws':m.get('WalkSpeed',200),'sk':[]}
  if m.get('Modes',{}).get('Mvp'):a['boss']=1;a['mvp']=1
  elif m.get('Class')=='Boss':a['boss']=1
  D=list(drops)
  for d in m.get('MvpDrops',[])+m.get('Drops',[]):
    k=key(d['Item'],o.get('extra',()))
    if k and not any(x[0]==k for x in D):D.append([k,round(d['Rate']/100,2)])
  r={'lv':lv,'hp':m['Hp'],'atk':m.get('Attack',1),'batk':s['Str']+lv,'matk':m.get('Attack2',1),'rdef':m.get('Defense',0),'rmdef':m.get('MagicDefense',0),'vdef':(lv+s['Vit'])//2,'smdef':(lv+s['Int'])//4,'flee':100+lv+s['Agi'],'hit':150+lv+s['Dex'],'exp':m.get('BaseExp',0),'jexp':m.get('JobExp',0),'int':s['Int'],'aspd':m.get('AttackDelay',1000),'drops':D}
  return a,r
