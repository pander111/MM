# v636：塔內小怪掉浮塵、未知碎片只給高級、發光隕石碎片、變異白色騎士（卡片）、兌換入口。只能跑一次（改 data/db10.js 和 index.html）
import json
D=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
it={"i106202":{"n":"發光隕石碎片","w":0,"sell":0,"buy":0,"t":"etc","d":"散發光芒的隕石碎片。\n打開得到威力、耐力、專注、創造、咒術、智慧隕石碎片各 1 個，可以一次全部打開。\n來源：轉蛋（一般池 5%）"},
 "card_27384":{"n":"變異白色騎士卡片","w":1,"sell":1500000,"t":"card","ctype":"weapon","eff":{},"d":"MATK +15\n對中型、大型對象的魔法傷害 +20%\n搭配變異卡利斯格卡片時，對中型、大型對象的魔法傷害再 +5%，受到中型、大型對象的物理和魔法傷害再 -5%\n掉落：變異白色騎士（0.01%）\n來源：古代吉拉斯海姆（挑戰）；工匠 → 超時空魔力 50 個兌換","buy":20}}
cj='B("bMatk",[15]); B("bMagicAddSize",["Size_Medium",20]); B("bMagicAddSize",["Size_Large",20]);'
cb={"i":["card_27384","card_27385"],"js":'B("bMagicAddSize",["Size_Medium",5]); B("bMagicAddSize",["Size_Large",5]); B("bSubSize",["Size_Medium",5]); B("bSubSize",["Size_Large",5]);',"d":["對中型的魔法傷害 +5%","對大型的魔法傷害 +5%","受到中型的傷害 -5%","受到大型的傷害 -5%"]}
mob={"n":"變異白色騎士","ele":"暗3","race":"不死","size":"大","beh":"主動","rng":2,"ws":300,"sk":[["KN_BRANDISHSPEAR",10,5],["NPC_DARKNESSATTACK",5,5],["NPC_ARMORBRAKE",10,5],["CR_AUTOGUARD",10,5]]}
raw={"lv":185,"hp":2450483,"atk":8578,"batk":550,"matk":2205,"rdef":802,"rmdef":77,"vdef":269,"smdef":90,"flee":514,"hit":681,"exp":175034,"jexp":122524,"int":176,"aspd":1750,"drops":[["i25867",5],["i1064",50],["i6609",30],["i6610",15],["i1004",0.3],["card_27384",0.01]]}
js='/* v636 發光隕石碎片（幻想廳 106202）、變異白色騎士和卡片（幻想廳、Divine Pride 20574／27384） */\n{const E=window.__RD.E25;Object.assign(E.items,'+D(it)+');E.cj.card_27384='+D(cj)+';E.combo.push('+D(cb)+');E.mobs["20574"]='+D(mob)+';E.raw["20574"]='+D(raw)+';E.qr.push(["card_27384","古代吉拉斯海姆（挑戰）",0,[["i25866",50]]]);E.pack.i106202=["i1000442","i1000443","i1000444","i1000445","i1000446","i1000447"].map(k=>[k,1])}\n'
p='data/db10.js';t=open(p,encoding='utf8').read();assert 'i106202' not in t;i=t.rindex('})()');open(p,'w',encoding='utf8').write(t[:i].rstrip('\n')+'\n'+js+t[i:])
q=open('index.html',encoding='utf8').read()
def r(a,b,n=1):
  global q
  assert q.count(a)==n,(q.count(a),a[:90]);q=q.replace(a,b)
# 挑戰古城：騎士團宿舍加變異白色騎士
r("DUN.ogch.st[4].tx+='牠撐不住的時候，還會叫出變異卡利斯格。';","DUN.ogch.st[4].tx+='牠撐不住的時候，還會叫出變異卡利斯格。';\n/* v636：變異白色騎士在騎士團宿舍（全部 25 隻裡大約 3～4 隻） */DUN.ogch.st[1].kill.push([20574,2]);DUN.ogch.st[1].tx+='其中還混著被汙染扭曲的變異白色騎士。';")
# 塔內小怪掉浮塵
r("  else{INST.bq=[];M.mons=(st.kill==='p'?","  else{INST.bq=[];const dust=TDUST[I.id];M.mons=(st.kill==='p'?")
r("instMon({...MON[id],count:c},I.dv));I.need=st.need}\n  M.n=`${DUN[I.id].n}","instMon({...MON[id],...(dust&&!(MON[id].drops||[]).some(d=>d[0]==='i1000372')?{drops:[...(MON[id].drops||[]),['i1000372',dust]]}:{}),count:c},I.dv));I.need=st.need}\n  M.n=`${DUN[I.id].n}")
r("function dunFloor(I){","/* v636：星座之塔塔內的一般魔物都會掉隕石浮塵（官方：副本內所有魔物；機率沒公布，10% 是比照參宿四的亡魂，暫定） */const TDUST={stw:10,stb:10};\nfunction dunFloor(I){")
# 通關獎勵：這個難度是 0 的不列
r("...Object.entries(D0.gift||{}).map(([k,v])=>`${MN(k)} ${v[dv]||v[0]}`)","...Object.entries(D0.gift||{}).filter(([,v])=>v[dv]!==0).map(([k,v])=>`${MN(k)} ${v[dv]||v[0]}`)")
r("DUN.stb.gift={...DUN.stb.gift,i1001599:[1,3,5]};","DUN.stb.gift={...DUN.stb.gift,i1001599:[0,0,5]};/* v636：官方 600 分以上的寶箱才有（官網 217569），用高級當作 600 分以上；數量官方沒公布 */")
r("${BOXST[id]?'・保管石（魔力晶石、魔力結晶）':''}</div>`:''}","${BOXST[id]?'・保管石（魔力晶石、魔力結晶）':''}</div>`:''}${TDUST[id]?`<div class=\"note\">塔內一般魔物有 ${TDUST[id]}% 機率掉隕石浮塵${id==='stb'?'；未知的隕石碎片只有高級才有':''}。</div><button type=\"button\" class=\"sm\" data-a=\"metjump\">☄ 去隕石兌換</button>`:''}")
r("  case'secjump':{","  case'metjump':{const d=panel.querySelector('#metTop');if(d){const c=d.closest('.card')||d,nav=panel.querySelector('.cfgNav');if(c.tagName==='DETAILS')c.open=true;safeJump(c,(nav?nav.getBoundingClientRect().height:0)+8)}rr=false}break;\n  case'secjump':{")
r("if(/^(secjump|goreset)$/.test(a))","if(/^(secjump|metjump|goreset)$/.test(a))")
# 說明
r("來源：星座之塔通關獎勵、沉沒之塔（Lv 200 以上）、分解隕石碎片（1 個換 40 個）`","來源：星座之塔的魔物（一般魔物 ${TDUST.stw}%）和通關獎勵、沉沒之塔（Lv 200 以上）、分解隕石碎片（1 個換 40 個）`")
r("星座之塔的寶箱、50 個${n}隕石浮塵換 1 個（${W}）`","星座之塔的寶箱、50 個${n}隕石浮塵換 1 個（${W}）、打開發光隕石碎片（轉蛋）`")
r("用途：星團升到宇宙星團。\\n來源：星座之塔（參宿四）通關獎勵，每人初級 1、中級 3、高級 5 個'","用途：LT 鎧甲的星團 Lv3 升到宇宙星團（1,000 個，另外要六種屬性隕石碎片各 1,000 個）。\\n來源：星座之塔（參宿四）高級通關獎勵，每人 5 個（官方 600 分以上才有）'")
# 兌換畫面：分解、合成分開列
i=q.index("function metBox(){");j=q.index("function qMake(i,n){")
q=q[:i]+'''function metBox(){const L=QREC.map((r,i)=>[r,i]).filter(([r])=>r.g===METG),
  row=([r,i])=>`<tr><td><b>${r.req.map(([k,n])=>`${ITEMS[k].n} ${n} 個`).join('＋')} → ${ITEMS[r.k].n} ${r.c||1} 個</b><div class="note">有 ${r.req.map(([k,n])=>`<span class="${qHave(k)>=n?'good':'bad'}">${MN(k)} ${fmt(qHave(k))}</span>`).join('、')}・成品 ${fmt(qHave(r.k))}</div>${exCtl('qmake',i,r.req,r.z,'met')}</td></tr>`,
  sec=(t,f)=>`<tr><th style="text-align:left">${t}</th></tr>${L.filter(([r])=>f(r)).map(row).join('')}`;
  return box('☄ 隕石兌換',`<div id="metTop" class="note">可以一次換很多：填數量按「換」，或按「全換」。材料用背包和倉庫的，換到的放進「${esc(S.name)}」的背包。</div><div class="tw"><table><tbody>${sec(`分解（每個有 ${METP}% 機率多得到 1 個屬性隕石浮塵）`,r=>r.k==='i1000372')}${sec('合成隕石碎片',r=>r.k==='i1000373')}${sec('合成屬性隕石碎片',r=>METS.includes(r.k))}</tbody></table></div>`)}
'''+q[j:]
r("const gs=[...new Set(['頭飾製作',","const gs=[...new Set(['頭飾製作',METG,")
# 轉蛋
r("['i6635',1,1],['i608',1,10],/*","['i6635',1,1],['i608',1,5],['i106202',1,5],/* v636：發光隕石碎片 5%（使用者決定，台版機率沒公布），從天地樹芽扣 *//*")
r("add(k,'轉蛋（安慰獎）')","add(k,k==='i106202'?'轉蛋（一般池 5%）':'轉蛋（安慰獎）')")
r("T(()=>GA_CONS.forEach(","T(()=>{add('i1000372',`星座之塔的一般魔物（${TDUST.stw}%）`);METS.forEach(k=>add(k,'打開 發光隕石碎片（六種各 1 個）'))});\n  T(()=>GA_CONS.forEach(")
# 說明同步
r("function dunBox(){","{const I=GD.items;if(I.card_27385)I.card_27385.d=I.card_27385.d.replace('\\n掉落：','\\n搭配變異白色騎士卡片時，對中型、大型對象的魔法傷害 +5%，受到中型、大型對象的物理和魔法傷害再 -5%\\n掉落：');\n if(I.i25866)I.i25866.d=I.i25866.d.replace('\\n來源：','\\n換卡片（工匠 → 古代吉拉斯海姆（挑戰））：變異白色騎士卡片 50 個、變異卡利斯格卡片 70 個。\\n來源：古代吉拉斯海姆（挑戰）通關獎勵、');\n if(I.i25867)I.i25867.d=I.i25867.d.replace('\\n來源：','\\n來源：古代吉拉斯海姆（挑戰）通關獎勵、變異白色騎士和變異卡利斯格、')}\nfunction dunBox(){")
r("add(k,`副本「${DUN[id].n}」通關獎勵（每人 ${DUN[id].gift[k][0]} 個起）`)","{const v=DUN[id].gift[k],i=v.findIndex(x=>x>0);add(k,`副本「${DUN[id].n}」${i>0?IDIFF[i].n+'':''}通關獎勵（每人 ${v[i]||v[0]} 個${i===2?'':'起'}）`)}")
open('index.html','w',encoding='utf8').write(q);print('ok')
