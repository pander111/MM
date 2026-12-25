OVR={('席琳的沾血黑禮服-LT','席琳基米卡片'):'B(\'abon\',["mag",20,10000,\'B("bDelayrate",[-50]);B("bMatkRate",[25]);B("bAutoSpell",["AB_VITUPERATUM",1,80]);\']);'}
def slotof(n):
  k=pk(n);
  return SLT.get(n) or ({'head':'head'}.get(H.get(k,['',''])[1]) if k else None) or SL2.get(k)
def pk(n):
  n=n.strip('「」 ');n=re.sub(r'^(.+星團)(\d)Lv$',r'\1Lv.\2',n)
  for c in(n,n+'卡片',n.replace('席林','席琳'),n.replace('利亞','莉亞'),n.replace('」卡片','卡片')):
    if c in NEW:return NEW[c]
    if c in BY:return BY[c]
SL2={'i18849':'head','i2554':'garment','i5966':'head','i490526':'acc'}
MISS={}
BY.update({'魔神使徒阿哈特卡片':'card_27322','魔神使徒許乃任卡片':'card_27323','闇●神官瑪嘉雷特卡片':'card_4363','闇●創造者 普拉卡片':'card_4563','闇●冷豔舞姬 特蘭提尼卡片':'card_4566'})
for k,n,slot,txt in RAW:
  e=E['eq'][k];r=offi.parse(txt,slot,slotof);m=r['meta'];e['def']=m.get('def',0);e['w']=m.get('w',0);e['lv']=m.get('lv',1);e['al']=m.get('al',e['al'])
  e.update(e.pop('_o'));note=e.pop('_n');ms=[]
  SS=[]
  for ns,js,ds in r['sets']:
    if len(ns)==1 and '或' in ns[0]:SS+=[([x.strip('「」 ')],js,ds) for x in re.split('」?或「?',ns[0])]
    elif ns==['神秘螺絲起子髮夾']:SS+=[([ns[0]+c],js,ds) for c in('(紅)','(黃)')]
    else:SS.append((ns,js,ds))
  for ns,js,ds in SS:
    job=[x[1:] for x in ns if x[0]=='@'];ns=[x for x in ns if x[0]!='@'];ks=[pk(x) for x in ns]
    if None in ks:
      ms+=[x for x,y in zip(ns,ks) if not y];continue
    js=OVR.get((n,ns[0]),js)
    if job:js='if(cj.includes("arch_bishop")){'+js+'}'
    if js.strip():E['combo'].append({'i':[k]+ks,'js':js,'d':ds})
  ms=list(dict.fromkeys(ms))
  if ms:MISS[n]=ms;note+='（'+'、'.join(ms)+'：遊戲裡還沒有，搭配效果先不生效）'
  if slot=='acc' and '精煉' in txt and '不能精煉' not in note and re.search('精煉\+|精煉每',re.sub('(頭具|鞋子|靴子|鎧甲|頭盔).{0,6}精煉','',txt)):note+='（精煉後的能力照台版寫，但這個遊戲的飾品不能精煉）'
  fl=[x for x in r['d']]
  while fl and not re.search(r'\d',fl[0]) and '可使用' not in fl[0] and not fl[0].startswith('['):fl.pop(0)
  # 去掉開頭的敘述文字
  e['d']=mkdesc(e,fl,note,e['src']);E['cj'][k]=r['js']
  u=[x for x in r['unk'] if re.search(r'\d',x[0])]
  if u:U.append((n,[x[0] for x in u]))
RK=[k for k in E['eq'] if '_ra' in E['eq'][k]]
CS=[]
for k in RK:
  e=E['eq'][k];sc=re.sub(r'(?<!\.)@(\w)',r'.@\1',EQ[e['_ra']].get('Script',''));E['cj'][k]=conv(sc) if sc else ''
  CS.append({'i':[k],'js':E['cj'][k] or 'B("bStr",[1]);','d':[]})
autod(CS)
for k,c in zip(RK,CS):
  e=E['eq'][k];note=e.pop('_n');e.pop('_ra');e['d']=mkdesc(e,c['d'],note,e['src'])
have_c={tuple(sorted(c['i'])) for c in E['combo']}

for c in RA['item_combos']:c['Script']=re.sub(r'(?<!\.)@(\w)',r'.@\1',c['Script'])
rc=combos(RK+['timecape'],extra=list(E['eq']))+[c for c in combos(['i480312'],extra=list(E['eq'])) if set(c['i'])=={'i480312','i470183'}];rc=[c for c in rc if tuple(sorted(c['i'])) not in have_c];autod(rc);E['combo']+=rc
json.dump(E,open('/tmp/b5.json','w'),ensure_ascii=False)
print('eq',len(E['eq']),'combo',len(E['combo']),'ra',len(rc),'tune',len(E['tune']));print('MISS',MISS);print('UNK');[print(' ',x) for x in U]
