# 官網附魔公告（web/en/ID.txt）→ xen.x 資料。parse(文字, 名稱→代碼函式, 材料→代碼函式, 查不到清單)
import re
def mats(L,M,miss):
  z=0;o=[]
  for l in L:
    for a,b in re.findall(r'([^\s|*]+(?:\([^)]*\))?)\s*\*\s*(\d+)',l):
      k=M(a.strip('\u200b'))
      if k:
        if k not in[x[0] for x in o]:o.append([k,int(b)])
      else:miss.add('材料:'+a)
    m=re.search(r'([\d,]{5,})\s*[Zz]eny',l)
    if m:z=int(m[1].replace(',',''))
  return o,z
def parse(t,N,M,miss):
  t=t.replace('\u200b','');t=t[t.index('階段'):] if '階段' in t else t
  s={};up={};rs=None
  body,_,ups=t.partition('升階附魔(')
  B=re.split(r'\n\| (?=第.次附魔|重置附魔)',body)
  for b in B[1:]:
    if b.startswith('重置'):
      m=[l for l in b.split('\n')];ms,z=mats(m,M,miss);r=re.search(r'(\d+)%',b);rs=[ms,z,0,int(r[1])/100 if r else 1];continue
    m=re.search(r'\((.)洞附魔\)',b);n={'四':4,'三':3,'二':2,'一':1}[m[1]]
    main,_,pk=b[m.end():].partition('| 指定附魔');main=main.replace('| 隨機附魔：','')
    i=main.index(' | ',2) if ' | ' in main[2:] else 0
    p=main.rsplit(' | ',1) if main.count(' | ')>=2 else main.split(' | ',1)
    parts=main.split(' | ');mt=parts[1] if len(parts)>2 else parts[0];ef=parts[-1]
    ms,z=mats(mt.split('\n'),M,miss);w=[]
    E=[x.strip() for x in ef.split('\n') if x.strip() and '機率皆' not in x]
    for x in E:
      y=re.match(r'^(.+?)\s*\((\d+(?:\.\d+)?)%\)$',x);nm,r=(y[1],float(y[2])) if y else (x,1)
      k=N(nm)
      if k:w.append([k,r])
      else:miss.add(nm)
    q={'m':ms,'z':z,'w':w}
    if pk:pm,pz=mats(pk.split('\n'),M,miss);q['pk']={'m':pm,'z':pz,'l':[x[0] for x in w]}
    s[str(n)]=q
  for u in re.split(r'升階附魔\(',ups) if ups else []:
    # 每段：表頭＋多列；材料寫在第一列
    for tb in re.split(r'\| 階段[^\n]*\n',u)[1:]:
      ms,z=mats(tb.split('\n'),M,miss)
      for a,b in re.findall(r'(?:^|\| )[ ]*([^|\n*]+?)[ ]*\| ([^|\n*]+?)[ ]*(?=\n|\||$)',re.sub(r'洞附魔\s*\| ','洞附魔\n| ',tb)):
        ka,kb=N(a.strip()),N(b.strip())
        if ka and kb:up[ka]=[kb,z,ms]
        elif re.search(r'\d',a) and not (ka and kb):miss.add(f'升階 {a}→{b}')
  return s,up,rs
