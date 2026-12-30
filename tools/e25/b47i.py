# v629：箭矢／子彈少於設定數量就補；技能消耗品不夠放一次時戰鬥中直接補。只改 index.html，不能重跑兩次
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# --- 飛刀：要找「夠放這一招」的
r("const kunaiPick=()=>{const ok=k=>ITEMS[k]&&ITEMS[k].t==='kunai'&&(S.inv[k]||0)>=2;","const kunaiPick=(need=2)=>{const ok=k=>ITEMS[k]&&ITEMS[k].t==='kunai'&&(S.inv[k]||0)>=need;/* v629：看這一招要幾支，剩 2～4 支的不會卡住要 5 支的技能 */")
r("s.c==='NJ_KUNAI'?[[kunaiPick(),1]]:s.c==='SS_KUNAIKAITEN'||s.c==='SS_KUNAIKUSSETSU'?[[kunaiPick(),5]]","s.c==='NJ_KUNAI'?[[kunaiPick(1),1]]:s.c==='SS_KUNAIKAITEN'||s.c==='SS_KUNAIKUSSETSU'?[[kunaiPick(5),5]]")
# --- 自動補給：設定太低（少於放一次的量）會卡住，調高
i=s.index("function skItemAutoRs(s,L){");j=s.index("function skItemsAutoAll(){",i)
s=s[:i]+r"""/* v629：還沒設定就加進回城補；已經有設定，但「少於」比放一次要用的量還低（例：先用初階手榴彈設成 10 個，後來放落空手榴彈要 15 個）會永遠補不到，自動調高 */
function rsNeed(k,n){const c=C();if(c.skNoAutoRs||!skItemBuyable(k))return '';let r=c.restock[k];
  if(!r)r=c.restock[k]=n?{on:true,min:n*10,to:rsTo(k,n)}:{on:true,min:1,to:1};
  else if(r.on&&n>0&&!(r.min>=n&&r.to>=n)){r.min=Math.max(Number(r.min)||0,n*10);r.to=Math.max(Number(r.to)||0,rsTo(k,n))}else return '';
  S.restockCD=0;return `${ITEMS[k].n}（少於 ${r.min} 個就買到 ${r.to} 個）`}
function skItemAutoRs(s,L){const add=[];for(const [k,n] of skItems(s,L)){const x=rsNeed(k,n);if(x)add.push(x)}
  if(add.length)log('sys',`${s.n} 要用 ${add.join('、')}：已自動設定回城補給（可在「藥水與補給 → 其他補給」調整）。`);return add.join('、')}
"""+s[j:]
i=s.index("function skItemWarn(s,k){");j=s.index("\n",i)
s=s[:i]+r"""function skItemWarn(s,k){{const q=(s.items||[]).concat(s.c?skItems(s,Math.max(1,SL([].concat(SKBY[s.c]||[])[0])||1)):[]).filter(x=>x[0]===k).map(x=>x[1]),x=rsNeed(k,q.length?Math.max(...q):1);if(x)log('sys',`${s.n} 要用 ${x}：已自動設定回城補給（可在「藥水與補給 → 其他補給」調整）。`)}
  /* v629：不夠放一次就當場補（有開補給的才補；先倉庫再商店），打王、副本不用等打完 */
  {const r=C().restock[k],h=S.inv[k]||0;if(r&&r.on){rsFill(k,r);if((S.inv[k]||0)>h)return}}"""+s[j:]
# --- 回城補一種道具，抽出來共用
a=s.index("let need=r.to-craftHave(k);if(need<=0)continue;");b=s.index("if(craftHave(k)<r.min)fail=true}}",a)
body=s[a:b].replace("if(need<=0)continue;","if(need<=0)return false;")
s=s[:a]+"if(rsFill(k,r))fail=true}"+s[b+len("if(craftHave(k)<r.min)fail=true}}"):]
r("function townStep(){","/* v629：補一種道具（先倉庫、再商店），回傳 true＝Zeny 不夠沒補到；回城整理和戰鬥中共用 */\nfunction rsFill(k,r){const c=C();"+body+"if(craftHave(k)<r.min)return true}\n  return false}\nfunction townStep(){")
# --- 施放前：缺少就補，補到了這次就能放
for v in ("L","lv"):
  r("{const mi=skItemMiss(sk,%s);if(mi){skItemWarn(sk,mi[0]);W("%v,"{let mi=skItemMiss(sk,%s);if(mi){skItemWarn(sk,mi[0]);mi=skItemMiss(sk,%s)}if(mi){W("%(v,v))
r("{const mi=skItemMiss(sk,lv);if(mi){skItemWarn(sk,mi[0]);break}}","{let mi=skItemMiss(sk,lv);if(mi){skItemWarn(sk,mi[0]);mi=skItemMiss(sk,lv)}if(mi)break}")
r("const miss=skItemMiss(sk,L);if(miss){skItemWarn(sk,miss[0]);return false}","let miss=skItemMiss(sk,L);if(miss){skItemWarn(sk,miss[0]);miss=skItemMiss(sk,L)}if(miss)return false;")
r("if(S.sp<spc(sk,L)||skItemMiss(sk,L))return 0;\n","if(S.sp<spc(sk,L))return 0;{const mi=skItemMiss(sk,L);if(mi){const r=C().restock[mi[0]];if(r&&r.on)rsFill(mi[0],r);if(skItemMiss(sk,L))return 0}}\n")
# --- 箭矢／子彈
r("function autoAmmo(quiet,t){",r"""/* v629：少於 arrows.min（預設 50，最低 10＝技能一次最多用 10 發）就補：背包 → 倉庫 → 箭矢筒／彈藥桶 → 回城補設定 → 商店一次購買 */
const amMin=()=>{const v=Math.floor(Number((C().arrows||{}).min??50));return Math.max(10,Math.min(1e5,v>=0?v:50))};
const amNeed=()=>{const c=C();let n=1;for(const x of (c.atk&&c.atk.rules)||[]){const k=x&&SK[x.sk];if(k&&k.ammoN>n&&SL(x.sk)&&needOk(k))n=k.ammoN}for(const id in c.buffs||{}){const k=SK[id];if(c.buffs[id]&&c.buffs[id].on&&k&&k.ammoN>n&&SL(id)&&needOk(k))n=k.ammoN}return n};
const amEn=k=>craftHave(k)+(ROOT.stor[k]||0)>=amNeed()||quivHave(k);/* 夠放一次技能 */
function ammoLow(t){const nd=needAmmo(wcls());if(!nd)return;if(!ammoOk()){autoAmmo(false,t);if(!ammoOk())return}
  const mn=amMin();if(S.ammo.n>=mn)return;const c=C(),a=c.arrows||{},k=S.ammo.id,nm=nd==='bullet'?'子彈':'箭矢';
  for(let i=0;i<4&&S.ammo.n<mn;i++){if(!ammoAvail(k)){const r=c.restock[k];if(r&&r.on)rsFill(k,r);if(!(S.inv[k]>0)&&!ammoBuy(k))break}ammoTake(k,`${nm}少於 ${mn} 發，`)}
  /* 補不到（商店沒賣、Zeny 不夠），剩下的又不夠放技能：換夠用的 */
  const q=amNeed();if(S.ammo.n>=q)return;const pf=ammoPref(t).filter(x=>x!==k),ty=x=>x!==k&&ITEMS[x]&&ITEMS[x].t===nd;
  const x=pf.find(amEn)||pf.find(ammoBuy)||SHOP.tool.find(x=>ty(x)&&ammoBuy(x))||(a.anyInv?Object.keys(S.inv).find(x=>ty(x)&&S.inv[x]>=q):null);
  if(x)ammoTake(x,`${ITEMS[k].n} 只剩 ${S.ammo.n} 發，不夠放技能，`)}
function autoAmmo(quiet,t){""")
r("if(mk&&cur!==mk&&!ammoAvail(mk))ammoBuy(mk);\n  if(mk&&(cur===mk||ammoAvail(mk))){","if(mk&&cur!==mk&&!amEn(mk))ammoBuy(mk);\n  if(mk&&(cur===mk||amEn(mk))){")
r("&&!pref.includes(cur)){const k=pref.find(ammoAvail);","&&!pref.includes(cur)){const k=pref.find(amEn);")
r("  autoBoost();storRs();\n","  autoBoost();storRs();ammoLow(null);\n")
r("const c=C();autoBoost();storRs();\n","const c=C();autoBoost();storRs();ammoLow(target);\n")
# --- 設定畫面、說明
r("arrows:{on:true,type:'arrow',n:500}","arrows:{on:true,type:'arrow',n:500,min:50}")
r("c.arrows.ele=c.arrows.ele||{};\n    const erows","c.arrows.ele=c.arrows.ele||{};if(c.arrows.min==null)c.arrows.min=50;\n    const erows")
r("${cC('arrows.on',nm+'用完時一次購買')} ${cN('arrows.n',70)} 發並裝上（最多 100000；預設${nm}不是商店賣的時，改買商店的普通${nm}）</div>",
"${nm}少於 ${cN('arrows.min',64)} 發就自動補（戰鬥中也會；最低 10）</div><div class=\"note\">順序：背包 → 倉庫 → ${nm==='箭矢'?'箭矢筒':'彈藥桶'} → 商店。預設、依屬性、指定怪物用的${nm}都一樣。</div>\n      <div class=\"row\">${cC('arrows.on','不夠時跟商店買，一次')} ${cN('arrows.n',70)} 發（最多 100000；商店沒賣的${nm}用到不夠放技能時，改買商店的普通${nm}）</div>")
r("${nm}用完時自動打開背包或倉庫裡的","${nm}不夠時自動打開背包或倉庫裡的")
r("就自動設定回城補，少於每次用量 ×10 就買到 ×50。</span>","就自動設定回城補，少於每次用量 ×10 就買到 ×50；戰鬥中不夠放一次時會當場補，不用等打完。</span>")
open(p,'w',encoding='utf8').write(s)
