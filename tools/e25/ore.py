# v635：花葉附帶紫水晶、焚化爐用倉庫、兩種保管石、別墅的遺物。只能跑一次（改 data/db10.js 和 index.html）
# 需要 /home/claude/ra/item_group_db.yml、item_db_etc.yml、item_db_equip.yml
import re,json
s=open('/home/claude/ra/item_group_db.yml',encoding='utf8').read();ids={}
for f in ('item_db_etc','item_db_equip'):
  for a,c in re.findall(r'- Id: (\d+)\n\s+AegisName: (\S+)',open(f'/home/claude/ra/{f}.yml',encoding='utf8').read()):ids[c]='i'+a
b=[x for x in re.split(r'\n  - Group: ',s) if x.startswith('DEMI_FREYJA_ANTIQUITY')][0];L=[]
for e in re.split(r'- Index:',b)[1:]:
  n=re.search(r'Item: (\S+)',e)[1];r=int(re.search(r'Rate: (\d+)',e)[1])/100;q=re.search(r'Amount: (\d+)',e);rf=re.search(r'Refine\w*: (\d+)',e)
  k=ids[n];L.append([k,r,0,int(q[1])] if k in('i1000405','i1001478') else [k,r,int(rf[1])] if rf else [k,r])
D=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
js='''/* v635 別墅的遺物（官網 217859，機率同韓版 rAthena）；紫水晶、晶石的說明 */
window.__RD.E25.items.i1001478={"n":"原鑽","w":30,"t":"etc","buy":200000,"sell":100000,"d":"還沒有切割的鑽石原石。\\n可以高價賣給商人。\\n來源：別墅的遺物(扭曲的空間)（欺瞞的別墅副本通關）"};
window.__RD.E25.relic.advs={"n":"別墅的遺物(扭曲的空間)","L":'''+D(L)+'''};
'''
p='data/db10.js';t=open(p,encoding='utf8').read();i=t.rindex('})()');t=t[:i].rstrip('\n')+'\n'+js+t[i:];open(p,'w',encoding='utf8').write(t)
q=open('index.html',encoding='utf8').read()
def r(a,b,n=1):
  global q
  assert q.count(a)==n,(q.count(a),a[:90]);q=q.replace(a,b)
# 1. 花葉附帶紫水晶（隊伍分配和自己撿兩條路）
r("withChar(to,()=>{addItem(k,1);log(ITEMS[k].t","withChar(to,()=>{addItem(k,1);petalAm(k);log(ITEMS[k].t")
r("      addItem(k,1);bd.push(ITEMS[k].n);log(ITEMS[k].t","      addItem(k,1);petalAm(k);bd.push(ITEMS[k].n);log(ITEMS[k].t")
r("function giveExp(t,ratio){","/* v635：打怪掉 1 個雪花的花葉，同時得到 5 個紫水晶碎片（遊戲自訂；黯淡冰晶武器附魔的花葉和紫水晶剛好 1：5） */\nconst PETAL_AM=5;function petalAm(k){if(k!=='i1000608'||!ih('i1000405').pick)return;addItem('i1000405',PETAL_AM);log('drop',`撿取物品：${ITEMS.i1000405.n} ×${PETAL_AM}。`)}\nfunction giveExp(t,ratio){")
# 2. 焚化爐：背包＋倉庫，成品放倉庫，預設每種留 1 把
i=q.index("function dBurn(t){");j=q.index("function dglwUp(k)");q=q[:i]+'''/* v635：焚化爐用背包＋倉庫的素裝（鍵值沒有 |，精煉、插卡、附魔過的不會算進來）；預設每種留 1 把；材料放倉庫 */
const dbKeep=()=>ROOT.ui.dburnAll?0:1,dbN=k=>Math.max(0,qHave(k)-Math.max(dbKeep(),(C().enKeep||{})[k]?1:0)),dbSum=()=>ISG_DGLW.reduce((a,k)=>a+dbN(k),0);
function dBurn(t){ROOT.stor=ROOT.stor||{};t=Math.min(t,Math.floor(dbSum()/3));if(t<1){toast('可以分解的黯淡冰晶武器不夠 3 把');return}
  let left=t*3;const got={};for(const k of ISG_DGLW){const n=Math.min(left,dbN(k));if(n>0){qTake(k,n);useC(k,n);left-=n}if(!left)break}
  for(let j=0;j<t;j++){const g=pick(DGLW.burn);got[g]=(got[g]||0)+1}for(const g in got)ROOT.stor[g]=(ROOT.stor[g]||0)+got[g];
  const txt=Object.entries(got).map(([k,n])=>`${ITEMS[k].n} ×${fmt(n)}`).join('、');log('drop',`焚化爐分解 ${fmt(t*3)} 把黯淡冰晶武器：${txt}（已放進倉庫）`);toast(txt);dirty=true;save()}
'''+q[j:]
r("function bjdBox(){const dim=ISG_DGLW.reduce((a,k)=>a+(S.inv[k]||0),0),nb=Math.floor(dim/3);","function bjdBox(){const dim=dbSum(),all=ISG_DGLW.reduce((a,k)=>a+qHave(k),0),nb=Math.floor(dim/3);")
r("放 3 把黯淡冰晶武器（背包裡沒精煉、沒插卡、沒附魔的），隨機得到 1 個材料：","放 3 把黯淡冰晶武器（背包和倉庫裡沒精煉、沒插卡、沒附魔的），隨機得到 1 個材料：")
r("台版機率不公開）。背包有 ${dim} 把。</div>","台版機率不公開），材料放進倉庫。背包＋倉庫有 ${fmt(all)} 把，可以分解 <b>${fmt(dim)}</b> 把。</div>\n    <label class=\"chk\"><input type=\"checkbox\" data-a2=\"dbkeep\" ${ROOT.ui.dburnAll?'':'checked'}> 每種武器留 1 把不分解</label>")
r('data-k="${nb}">全部分解（${nb} 次）</button>','data-k="${nb}">全部分解（${fmt(nb)} 次）</button>')
r("  if(el.dataset.a2==='crall')","  if(el.dataset.a2==='dbkeep'){ROOT.ui.dburnAll=!el.checked;save();renderTab();return}\n  if(el.dataset.a2==='crall')")
# 3. 保管石、別墅遺物
r("function relicGive(I){const D0=DUN[I.id];if(!D0||!D0.relic)return;const rk=","""/* v635：官方副本尾王後的保管石（Divine Pride 韓版 21853、21854、22004、22005）：每人一顆，每樣分開擲。每場幾顆、哪個難度對哪一顆官方資料沒寫，暫定初級／中級用前面、高級用後面 */
const BOXST={isg_air:[{n:'可疑的保管石',L:[['i1001029',20],['i1001029',10],['i1001030',10],['i1001030',5]]},{n:'非常可疑的保管石',L:[['i1001029',20],['i1001029',10],['i1001030',10],['i1001030',5],['i1001031',3],['i1001032',1.5]]}],
 las:[{n:'拉斯甘德的保管石',L:[['i1001029',10],['i1001030',10],['i1001248',15],['i1001031',7.5],['i1001032',7.5],['i1001249',10]]},{n:'拉斯甘德的保管石（高級）',L:[['i1001029',20],['i1001030',20],['i1001248',30],['i1001031',15],['i1001032',15],['i1001249',20]]}]};
function boxstGive(I){const B=BOXST[I.id];if(!B)return;const X=B[I.dv===2?1:0],got={};ROOT.stor=ROOT.stor||{};let n=0;for(const j of I.mem){if(!ROOT.chars[j])continue;n++;for(const [k,p] of X.L)if(Math.random()*100<p){ROOT.stor[k]=(ROOT.stor[k]||0)+1;got[k]=(got[k]||0)+1}}
  const t=Object.entries(got).map(([k,c])=>`${ITEMS[k].n} ×${c}`).join('、');log('lvl',`🎁 打破 ${X.n} ×${n}：${t?t+'（已放進倉庫）':'這次沒有東西'}。`)}
function relicGive(I){boxstGive(I);const D0=DUN[I.id];if(!D0||!D0.relic)return;const rk=I.id==='advs2'?'advs':""")
r("if(DUN[d])DUN[d].relic=1;","if(DUN[d])DUN[d].relic=1;DUN.advs2.relic=1;/* v635：高級別墅開同一份遺物（公告沒有分） */")
r("+'遺物':''}</div>`:''}</td>","+'遺物':''}${BOXST[id]?'・保管石（魔力晶石、魔力結晶）':''}</div>`:''}</td>")
# 4. 取得方式（遊戲和小百科共用）、道具說明
r("  T(()=>GA_ALL.forEach(([k])=>{","  T(()=>{for(const id in BOXST)BOXST[id].forEach((X,i)=>{const o={};for(const [k,p] of X.L)(o[k]=o[k]||[]).push(p+'%');for(const k in o)add(k,`副本「${DUN[id].n}」${i?'高級':'初級／中級'}的${X.n}（每人 ${o[k].join('＋')}）`)});add('i1000405','伊斯加爾特的魔物掉雪花的花葉時，附帶 5 個');DGLW.burn.forEach(k=>add(k,'貝俊德研究所焚化爐（分解 3 把黯淡冰晶武器，10%）'))});\n  T(()=>GA_ALL.forEach(([k])=>{")
r("i1001029:'貝俊德研究所焚化爐（分解黯淡冰晶武器）、伊斯加爾特的遺物(阿奎拉)'","i1001029:'貝俊德研究所焚化爐（分解黯淡冰晶武器）、破壞飛空艇作戰和終極拉斯甘德的保管石、伊斯加爾特的遺物(阿奎拉、阿奎拉-頭等艙)'")
r("/* 雪花的花葉：官方是伊斯加爾特主線","GD.items.i1000405.d=String(GD.items.i1000405.d).replace(/來源：.*$/,'來源：伊斯加爾特的魔物（掉雪花的花葉時附帶 5 個）、欺瞞的別墅魔物和通關獎勵、別墅的遺物、聖域淨化');\n/* 雪花的花葉：官方是伊斯加爾特主線")
open('index.html','w',encoding='utf8').write(q);print('ok',len(L))
