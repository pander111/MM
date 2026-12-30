# v618：買來的箭被存倉後整疊被隊友拿走、賣掉又重買（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("const sellQty=k=>{const h=ih(k);","""/* v618：掛機設定有在用的箭（預設、依屬性、指定怪物），回城整理時身上固定留 amKeep() 支不賣、不存；裝著的不算在內 */
const amKeep=()=>Math.max(2000,2*(Math.floor(Number((C().arrows||{}).n))||0));
const amUse=k=>{const a=C().arrows||{},it=ITEMS[k];return !!it&&it.t===needAmmo(wcls())&&(a.type===k||Object.values(a.ele||{}).includes(k)||Object.values(a.mob||{}).includes(k))};
const stoQty=k=>ih(k).act==='store'?Math.max(0,(S.inv[k]||0)-(amUse(k)?amKeep():0)):0;
const sellQty=k=>{const h=ih(k);""")
rep("return Math.max(0,S.inv[k]-Math.max(h.keep,r&&r.on?r.to:0))};","return Math.max(0,S.inv[k]-Math.max(h.keep,r&&r.on?r.to:0,amUse(k)?amKeep():0))};")
import re
n=s.count("S.inv[k]>0&&(ih(k).act==='store'||sellQty(k)>0)");print('store checks',n);assert n>=3
s=s.replace("S.inv[k]>0&&(ih(k).act==='store'||sellQty(k)>0)","stoQty(k)>0||sellQty(k)>0")
rep("filter(k=>S.inv[k]>0&&ih(k).act==='store');","filter(k=>stoQty(k)>0);")
rep("const l=(c.enKeep||{})[k]?1:0,q=S.inv[k]-l;","const l=(c.enKeep||{})[k]?1:S.inv[k]-stoQty(k),q=S.inv[k]-l;")
# 從倉庫拿箭只拿夠用的，留給隊友
rep("if(fromS){n=ROOT.stor[k];delete ROOT.stor[k];if(FF","if(fromS){n=Math.min(ROOT.stor[k],amKeep());ROOT.stor[k]-=n;if(!(ROOT.stor[k]>0))delete ROOT.stor[k];if(FF")
open(p,'w',encoding='utf8').write(s)
# 一次最多買 10 萬；修正存檔的門檻放寬（一次買 5 萬的人正常就可能超過 10 萬）
s=open(p,encoding='utf8').read()
rep("const amKeep=()=>Math.max(2000,2*(Math.floor(Number((C().arrows||{}).n))||0));","const amBuyN=()=>Math.min(1e5,Math.max(1,Math.floor(Number((C().arrows||{}).n))||500)),amKeep=()=>Math.max(2000,2*amBuyN());")
rep("const n=Math.max(1,a.n||500),cost=priceBuy(k)*n;","const n=amBuyN(),cost=priceBuy(k)*n;")
rep("if(a.on&&ty&&S.zeny>=priceBuy(ty)*a.n){S.zeny-=priceBuy(ty)*a.n;zOut('箭矢／子彈',priceBuy(ty)*a.n);S.ammo={id:ty,n:a.n};log('sys',`${nm}用完，購買並裝上 ${ITEMS[ty].n} ×${a.n}。`)}","const bn=amBuyN(),bz=priceBuy(ty)*bn;if(a.on&&ty&&S.zeny>=bz){S.zeny-=bz;zOut('箭矢／子彈',bz);S.ammo={id:ty,n:bn};log('sys',`${nm}用完，購買並裝上 ${ITEMS[ty].n} ×${bn}。`)}".replace("priceBuy(ty)*bn;","(ty?priceBuy(ty):0)*bn;"))
rep("身上一種超過 10 萬改成 1 萬，倉庫一種超過 100 萬改成 10 萬","一種超過 1000 萬的，身上改成 10 萬、倉庫改成 100 萬")
rep("amFix(ROOT.stor,1e6,1e5)","amFix(ROOT.stor,1e7,1e6)")
rep("amFix(c.inv,1e5,1e4);amFix(c.cart,1e5,1e4);if(c.ammo&&c.ammo.n>1e5)c.ammo.n=1e4;","amFix(c.inv,1e7,1e5);amFix(c.cart,1e7,1e5);if(c.ammo&&c.ammo.n>1e7)c.ammo.n=1e5;")
rep("（預設${nm}不是商店賣的時","（最多 100000；預設${nm}不是商店賣的時")
open(p,'w',encoding='utf8').write(s)
