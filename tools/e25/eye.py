# v641：太陽眼鏡[1] i2202、眼鏡[1] i2204（頭中、1 洞）。只能跑一次（改 data/db10.js 和 index.html）
import json,re
D=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
SRC='\n裝備: 全職業\n來源：轉蛋（裝備轉蛋的一般裝備，每件 1%，每期輪替）'
mk=lambda n,d,s:{"n":n,"w":10,"buy":0,"sell":s,"slot":"head","slots":1,"def":0,"nr":1,"al":1,"src":"轉蛋","d":d+SRC}
eq={"i2202":mk("太陽眼鏡[1]","黑色的眼鏡,可用來阻擋太陽用或當做時髦的裝飾品用。",2500),
    "i2204":mk("眼鏡[1]","用玻璃壓縮做成的眼鏡,配帶這眼鏡的人,都是視力不太好的人。",2000)}
# 套裝：照抄無洞版的兩組（暴徒領巾 i28502 在 db8、暴徒領巾-LT i420425 在 db6）
cb=[]
for f in('db8','db6'):
  t=open(f'data/{f}.js',encoding='utf8').read()
  for m in re.finditer(r'\{"i":\[[^\]]*"(i2201|i2203)"[^\]]*\]',t):
    o=json.JSONDecoder().raw_decode(t[m.start():])[0];o['i']=[{'i2201':'i2202','i2203':'i2204'}.get(x,x) for x in o['i']];cb.append(o)
assert len(cb)==4,len(cb)
js='/* v641 太陽眼鏡[1]、眼鏡[1]：說明照仙境全書台版；台版說明沒有效果行，所以清掉 CARDJS 裡 rAthena 的失明抗性。轉蛋池見 index.html GA_NORL */\n{const E=window.__RD.E25;Object.assign(E.eq,'+D(eq)+');Object.assign(E.cj,{i2202:"",i2204:""});Object.assign(E.loc,{i2202:"m",i2204:"m"});E.combo.push(...'+D(cb)+');const H=window.__RD.HGIMG;H.i2202=H.i2201;H.i2204=H.i2203;window.__RD.GA_ALL.push(["i2202",0],["i2204",0])}\n'
p='data/db10.js';t=open(p,encoding='utf8').read();assert '"i2202"' not in t;i=t.rindex('})()');open(p,'w',encoding='utf8').write(t[:i].rstrip('\n')+'\n'+js+t[i:])
q=open('index.html',encoding='utf8').read()
def r(a,b,n=1):
  global q
  assert q.count(a)==n,(q.count(a),a[:90]);q=q.replace(a,b)
r("GA_NORL=gaShuf(GA_ALL.filter(x=>!x[1]).map(x=>x[0]),11);","GA_NEW=['i2202','i2204'],GA_NORL=[...gaShuf(GA_ALL.filter(x=>!x[1]&&!GA_NEW.includes(x[0])).map(x=>x[0]),11),...GA_NEW];/* v641：新加的一律接在最後面，不要放進去一起洗牌，不然每一期的內容都會變 */\n/* v641：第 4 期（到 2027/1/10 24:00）加開洞版眼鏡，各 1%，從戰鬥教範、泡泡糖各扣 1% */\nconst GA_XP=3,gaCons=p=>p===GA_XP?GA_CONS.map((x,i)=>i<2?[x[0],x[1],x[2]-1]:x):GA_CONS;")
r("if(!nor.includes(k))nor.push(k)}return{tops,nor,four,","if(!nor.includes(k))nor.push(k)}if(p===GA_XP)nor.push(...GA_NEW);return{tops,nor,cons:gaCons(p),four,")
r("for(const [k,n,p] of GA_CONS)if((r-=p)<0)return{k,n};","for(const [k,n,p] of pool.cons)if((r-=p)<0)return{k,n};")
r('<div class="note">${GA_CONS.map(([k,n,r])','<div class="note">${pool.cons.map(([k,n,r])')
r("  T(()=>GA_ALL.forEach(([k])=>{if(!A[k]","  T(()=>GA_NEW.forEach(k=>add(k,`轉蛋（裝備轉蛋的一般裝備，每件 ${GA_P_NOR}%，每期輪替；本期到 2027/1/10 24:00 有加開）`)));\n  T(()=>GA_ALL.forEach(([k])=>{if(GA_NEW.includes(k))return;if(!A[k]")
r("附魔石不會從轉蛋出，要靠掛機打。<br>\n","附魔石不會從轉蛋出，要靠掛機打。<br>\n  <b>太陽眼鏡[1]、眼鏡[1]</b>（頭中、1 洞，可以插頭飾卡片）：在一般裝備裡，本期（到 2027/1/10 24:00）加開，之後照一般裝備輪替。搭配暴徒領巾、暴徒領巾-LT 一樣有套裝效果。商店賣的是沒有洞的。<br>\n")
open('index.html','w',encoding='utf8').write(q);print('ok')
