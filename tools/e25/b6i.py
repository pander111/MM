# 第 6 批：index.html 的程式改動（只跑一次）＋把第 5 批用兌換券直接換 -LT 的四件改回官方改造
import json,sys;sys.path.insert(0,'/home/claude/mm/tools/e25');import add
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def r(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
r("""if(st){if(!s.pk||!s.pk.l.includes(st)||!xePay(s.pk.m,s.pk.z))return}else{""","""if(st){const pc=xePk(s,st);if(!s.pk||!s.pk.l.includes(st)||!xePay(pc[0],pc[1]))return;if(s.pk.f&&R()>=s.pk.f){dirty=true;log('warn',`附魔失敗……材料用掉了，${ITEMS[k].n} 沒事。`);toast('附魔失敗，裝備沒事');save();return}}else{""")
r("""const pf=alt==='b'?s.b.f:s.f;if(pf&&R()>=pf){const n=ITEMS[k].n;dirty=true;if(alt==='b'){""","""const pf=alt==='b'?s.b.f:s.f||s.sf;if(pf&&R()>=pf){const n=ITEMS[k].n;dirty=true;if(alt==='b'||s.sf){""")
r("function xeRoll(k,st,alt){","/* v585：pk.c＝每個選項自己的材料，pk.f／sf＝失敗裝備沒事的成功率 */const xePk=(s,x)=>s.pk&&s.pk.c&&s.pk.c[x]||(s.pk?[s.pk.m,s.pk.z]:[[],0]);\nfunction xeRoll(k,st,alt){")
r("up=lv(to)>lv(a);es[i]=to;","up=to===u[0]||lv(to)>lv(a);es[i]=to;")
r("""${s.m.length?`<div class="note">${s.m.map(([m])=>`${MN(m)} 有 ${fmt(qHave(m))}`).join('、')}</div>`:''}`;
    if(s.pk){const no=lo||!!xeLack(s.pk.m,s.pk.z),row=x=>`""","""${s.sf?`<div class="note">成功率 ${s.sf*100}%，失敗只會用掉材料，裝備沒事。</div>`:''}${s.m.length?`<div class="note">${s.m.map(([m])=>`${MN(m)} 有 ${fmt(qHave(m))}`).join('、')}</div>`:''}`;
    if(s.pk){const pc=x=>xePk(s,x),no=x=>lo||!!xeLack(...pc(x)),row=x=>`""")
r("""'$1')),no,0,1)}<span class="note" style="margin:0">${esc(enEff(x))}</span></div>`""","""'$1')),no(x),0,1)}<span class="note" style="margin:0">${esc(enEff(x))}${s.pk.c?`<br>材料：${pc(x)[0].map(([m,n])=>`${MN(m)} ${fmt(n)}（有 ${fmt(qHave(m))}）`).join('、')}`:''}</span></div>`""")
r("""<div class="note">費用：${s.pk.m.map(([m,n])=>`${MN(m)} ${fmt(n)}（有 ${fmt(qHave(m))}）`).join('、')}、${fmt(s.pk.z)}z</div>""","""<div class="note">${s.pk.c?'每一種要的材料不一樣，一定成功。':`費用：${[...s.pk.m.map(([m,n])=>`${MN(m)} ${fmt(n)}（有 ${fmt(qHave(m))}）`),...(s.pk.z?[fmt(s.pk.z)+'z']:[])].join('、')}${s.pk.f?`；成功率 ${s.pk.f*100}%，失敗裝備沒事`:''}`}</div>""")
r("""<span class="note">精煉 ${u.dr}（+${rf} → +${Math.max(0,rf+u.dr)}）</span>""","""<span class="note">精煉 ${u.dr>0?'+':''}${u.dr}（+${rf} → +${upgRf(rf,u.dr)}）</span>""")
r("mkKey(u.t,cardsOf(x),Math.max(0,rf+u.dr),","mkKey(u.t,cardsOf(x),upgRf(rf,u.dr),")
r("function upgList(){","const upgRf=(r,d)=>d>0?Math.max(r,Math.min(20,r+d)):Math.max(0,r+d);\nfunction upgList(){")
r("（身上和背包沒有被侵蝕的武器或漆黑腐蝕斗篷）","（身上和背包沒有可以改造的裝備）")
r("下級 -5、中級 -1、增強型 -5。","下級 -5、中級 -1、英雄武器上級 +1、增強型 -5。")
r("生體工學研究文件 50＋生體工學實驗碎片 50","生物研究卷宗 50＋生物研究零件 50")
r(" EN_NPC.wolf={"," Object.assign(EN_NPC,__RD.E25.npc);/* v585：附魔師資料 */\n EN_NPC.wolf={")
r("（效果數字用公開資料庫的符文）；第 3 洞六種星雲（月全蝕","（1～3 級）；第 3 洞六種星雲（月全蝕")
r("（公告叫「尼夫」；台版沒公布效果數字，先用公開資料庫的符文）","")if s.count("（公告叫「尼夫」；台版沒公布效果數字，先用公開資料庫的符文）") else None
r("六種符文 1～3，獼猴桃果實 2 個","六種「尼夫」1～3，獼猴桃果實 2 個")
r("/* v580：英文名稱改成中文（資料來源分散，統一在這裡改） */","/* v585：附魔改成台版名稱、修正數字 */for(const k in __RD.E25.enfix){const f=__RD.E25.enfix[k],a=EN_ST[k],b=BASE[k];if(!a||!b)continue;a.n=f.n;b.sn=f.n;b.n=f.n;if(f.e){a.e=f.e;b.d=f.e}if(f.js){CARDJS[k]=f.js;delete _cfn[k]}}\n/* v580：英文名稱改成中文（資料來源分散，統一在這裡改） */")
r("RO_G.GMIX3=[...RO_G.GMIX,","/* v585：薩克萊憤怒（物理）、悔恨（魔法），官方能力池查不到，暫定 */RO_G.SAKP2=RO_G.GPHYS;RO_G.SAKP3=[...RO_G.GPHYS,[[2,3,8],[100,2,6],[103,3,8],[19,3,8]]];RO_G.SAKM2=RO_G.GRAYTOX;RO_G.SAKM3=[...RO_G.GRAYTOX,[[31,3,8],[101,2,6],[33,3,8],[20,2,5]]];RO_G.GMIX3=[...RO_G.GMIX,")
open(P,'w',encoding='utf8').write(s)
E=add.load();F={'i400445':'+9 以上的將領軍帽','i420260':'瘋兔家族氣球','i470341':'+9 以上的守護精靈祈禱之鞋','i470354':'+9 以上的尼羅河貴族高跟鞋'}
E['qr']=[q for q in E['qr'] if q[0] not in F]
import re
for k,b in F.items():
  e=E['eq'][k];o=e['src'];e['src']=f'「附魔」分頁 → 裝備改造（{b}）';e['d']=e['d'].replace(o,e['src']);e['d']=re.sub(r'（官方是拿一般版改造；[^）]*）\n?','',e['d']);assert '兌換券' not in e['d']
  if '還沒有，搭配效果' in e['d'] and not e['d'].split('不生效）')[1].startswith('\n'):e['d']=e['d'].replace('不生效）來源','不生效）\n來源')
e=E['eq']['i490404'];e['d']=re.sub(r'（餓熊威力、[^）]*）\n','',e['d'])
add.save(E)
