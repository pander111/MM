# v593：元素・符咒上架、兌換可輸入數量／全換、掉落附加隨機能力的裝備自動存倉。只改 index.html 和 tools/wiki.py，不能重跑兩次
import re
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
# ---- 1. 商店
R("\nconst SLC=c=>{const ids=SKBY[c];","""
/* v593：四屬性靈礦石、靈原石在所有城鎮道具商人上架（召喚精靈用）；原石 6,000z（低於 5,800z 時，折扣買＋元素分析拆成礦石賣會無限賺錢） */
const ELORE=['i994','i995','i996','i997','i990','i991','i992','i993'];
{for(const k of ELORE){const b=BASE[k];if(!b)continue;b.w=0;if(['i994','i995','i996','i997'].includes(k))b.buy=6000;if(!SHOP.tool.includes(k))SHOP.tool.push(k);for(const T of GD.towns){const w=T.s.tool;if(w&&!w.includes(k))w.push(k)}}}
/* 商店「元素・符咒」分頁：只是把道具商人賣的同類東西集中列出來 */
const ELSH=[['契靈士（獵靈士四轉）的符咒技能',['i1000563']],['妖術師召喚精靈',ELORE],['紋章、屬性附加',['i6360','i6361','i6362','i6363']],['元素支配者召喚元素',['i1000293','i1000295','i1000291','i1000292','i1000294']],['忍者系列',['x1','x2','x3','x4','i1000566','i1000567','i1000569','i1000568','i1000565']]];
const SHALIAS={i1000563:' 符文 獵靈士 獵靈師 契靈士'};for(const k of ELORE)SHALIAS[k]=' 妖術師 屬性原石 屬性礦石';

const SLC=c=>{const ids=SKBY[c];""")
R("if(!it||!it.n.toLowerCase().includes(q))continue;(hit[k]=","if(!it||!(it.n+(SHALIAS[k]||'')).toLowerCase().includes(q))continue;(hit[k]=")
R("['armor','防具商人'],['j3','三轉裝備商人']].filter(([c])=>(tw.s[c]||[]).length);\n  if(!cats","['armor','防具商人'],['j3','三轉裝備商人'],['elem','元素・符咒']].filter(([c])=>c==='elem'||(tw.s[c]||[]).length);\n  if(!cats")
R("||((ITEMS[a].lv||0)-(ITEMS[b].lv||0))):tw.s[st];\n  const list=srcList.map(k=>{const it=ITEMS[k],p=priceBuy(k);","||((ITEMS[a].lv||0)-(ITEMS[b].lv||0))):st==='elem'?ELSH.flatMap(([h,L])=>[{h},...L.filter(k=>ITEMS[k])]):tw.s[st];\n  const list=srcList.map(k=>{if(k.h)return `<tr><td colspan=\"2\"><b>${k.h}</b></td></tr>`;const it=ITEMS[k],p=priceBuy(k);")
R("（${c==='j3'?'你能用的':tw.s[c].length}）","（${c==='j3'?'你能用的':c==='elem'?ELSH.reduce((a,x)=>a+x[1].length,0):tw.s[c].length}）")
# ---- 2. 兌換數量
R("const qHave=k=>","""/* v593：兌換共用：輸入數量、全換（要再按一次確認）；一次扣完材料，不用一個一個換 */
const exMax=(req,z)=>{let m=Infinity;for(const [k,n] of req)m=Math.min(m,Math.floor(qHave(k)/n));if(z>0)m=Math.min(m,Math.floor(S.zeny/z));return Number.isFinite(m)?Math.max(0,m):0};
function exCtl(a,i,req,z,g){const m=exMax(req,z),id='xq_'+a+(g||'')+'_'+i,ak='xa_'+id,dis=m<1?'disabled':'',at=`data-a="${a}" data-k="${i}"${g?` data-g="${g}"`:''}`;
  return `<div style="display:flex;flex-wrap:wrap;gap:4px;align-items:center;margin-top:4px"><button type="button" class="sm" ${at} ${dis}>換 1</button><input type="number" id="${id}" inputmode="numeric" min="1" max="${Math.max(1,m)}" value="${Math.max(1,Math.min(m,(ui.xq||{})[id]||10))}" style="width:5.2em" aria-label="兌換數量" ${dis}><button type="button" class="sm pri" ${at} data-in="${id}" ${dis}>換</button><button type="button" class="sm" ${at} data-all="${id}" data-m="${m}" ${m<2?'disabled':''}>${armed===ak?`<span class="bad">確定換 ${fmt(m)} 個${z?`？花 ${fmt(z*m)}z`:'？'}</span>`:`全換${m>1?' '+fmt(m):''}`}</button></div>`}
/* 回傳要換的數量；'arm'＝全換第一次按，等確認；0＝沒填數量 */
function exQ(b){if(b.dataset.all){const ak='xa_'+b.dataset.all;if(armed!==ak){armed=ak;return'arm'}return Math.max(1,+b.dataset.m||1)}
  if(!b.dataset.in)return 1;const e=document.getElementById(b.dataset.in),q=Math.floor(Number(e&&e.value)||0);if(q<1){toast('請輸入要換的數量');return 0}(ui.xq=ui.xq||{})[b.dataset.in]=q;return q}
function exDo(o,req,z,n,src,c){ROOT.stor=ROOT.stor||{};const m=Math.min(n,exMax(req,z));if(m<1)return 0;for(const [k,q] of req)qTake(k,q*m);if(z){S.zeny-=z*m;zOut(src,z*m)}addItem(o,(c||1)*m);dirty=true;return m}
const qHave=k=>""")
# 各兌換處理
def fn(name,start,new):
  global s
  i=s.index(start);j=s.index('\n',s.index('toast(`換到',i));assert s.count(start)==1;s=s[:i]+new+s[j:]
fn('t4','function t4Bar(i,n,g){',"function t4Bar(i,n,g){const r=(g==='tha'?BARTHA:BAR4)[i];if(!r)return;const c=exDo(r[0],r[2],r[1],n,'兌換');\n  if(!c){toast('材料或 Zeny 不夠');return}log('sys',`換到 ${ITEMS[r[0]].n}×${fmt(c)}。`);toast(`換到 ${ITEMS[r[0]].n}×${fmt(c)}`)}")
fn('vm','function varmDo(i,n){',"function varmDo(i,n){const r=VARM_R[i];if(!r)return;const c=exDo(r[0],r[2],r[1],n,'兌換');\n  if(!c){toast('材料或 Zeny 不夠');return}log('lvl',`🔥 霸肋門德符文兌換：${ITEMS[r[0]].n}×${fmt(c)}`);toast(`換到 ${ITEMS[r[0]].n}×${fmt(c)}`)}")
fn('th','function thOre(i,n){',"function thOre(i,n){const [o,r,z]=ORE[i],c=exDo(o,[[r,5]],z,n,'兌換');if(!c){toast('原石或 Zeny 不夠');return}toast(`換到 ${ITEMS[o].n}×${fmt(c)}`)}")
fn('mc','function mocDo(i,n){',"function mocDo(i,n){const r=MOC_R[i];if(!r)return;const c=exDo(r[0],r[2],r[1],n,'兌換');\n  if(!c){toast('材料或 Zeny 不夠');return}log('lvl',`⚒️ 鐵匠習內松：${ITEMS[r[0]].n}×${fmt(c)}`);toast(`換到 ${ITEMS[r[0]].n}×${fmt(c)}`)}")
# 工匠 → 任務兌換：材料類（不是裝備）可以一次做很多
i=s.index('function qMake(i){');j=s.index('/* ===== 神器工匠',i)
s=s[:i]+"""function qMake(i,n){const r=QREC[i];if(!r)return;for(const [k,q] of r.req)if(qHave(k)<q){toast(`材料不夠：${ITEMS[k]?ITEMS[k].n:k}`);return}if(S.zeny<r.z){toast('Zeny 不夠');return}
  const c=exDo(r.k,r.req,r.z,n||1,r.g,r.c||1),t=(r.c||1)*c;if(!c)return;log('drop',`🎩 ${r.g}：做出 ${ITEMS[r.k].n}${t>1?' ×'+fmt(t):''}！`);toast(`得到 ${ITEMS[r.k].n}${t>1?' ×'+fmt(t):''}`)}
"""+s[j:]
for a,f in (('t4bar','t4Bar(+k,Q,b.dataset.g)'),('vmbuy','varmDo(+k,Q)'),('thore','thOre(+k,Q)'),('mcbuy','mocDo(+k,Q)')):
  old={'t4bar':"t4Bar(+k,+(b.dataset.n||1),b.dataset.g)",'vmbuy':'varmDo(+k,+(b.dataset.n||1))','thore':'thOre(+k,+(b.dataset.n||1))','mcbuy':'mocDo(+k,+(b.dataset.n||1))'}[a]
  R("case'%s':%s;break;"%(a,old),"case'%s':{const Q=exQ(b);if(Q==='arm'){keepArm=true;break}if(Q)%s;else rr=false}break;"%(a,f))
R("case'qmake':qMake(+k);break;","case'qmake':{const Q=exQ(b);if(Q==='arm'){keepArm=true;break}if(Q)qMake(+k,Q);else rr=false}break;")
B1='<button type="button" class="sm" data-a="%s"%s data-k="${i}" ${ok?\'\':\'disabled\'}>換 1</button>'
B10='<button type="button" class="sm" data-a="%s"%s data-k="${i}" data-n="10" ${ok?\'\':\'disabled\'}>換 10</button>'
RQ="${req.map(([k,n])=>`${MN(k)}×${n}（有 ${fmt(qHave(k))}）`).join('、')}"
# 達納托斯塔、乙太材料
R('<tr><td>${IN(o)}</td><td class="note">'+RQ+'</td><td class="r">'+B1%('t4bar',' data-g="tha"')+B10%('t4bar',' data-g="tha"')+'</td></tr>',
  '<tr><td>${IN(o)}<div class="note">'+RQ+"</div>${exCtl('t4bar',i,req,z,'tha')}</td></tr>")
R('<tr><td>${IN(o)}</td><td class="note">'+RQ+"${z?`＋${fmt(z)}z`:''}</td><td class=\"r\">"+B1%('t4bar','')+B10%('t4bar','')+'</td></tr>',
  '<tr><td>${IN(o)}<div class="note">'+RQ+"${z?`＋${fmt(z)}z`:''}</div>${exCtl('t4bar',i,req,z)}</td></tr>")
# 霸肋門德、鐵匠習內松：材料類可輸入數量，裝備維持換 1
R('＋${fmt(z)}z</div></td><td class="r">'+B1%('vmbuy','')+"${tab==='符文'||tab==='深層材料'?`"+B10%('vmbuy','')+"`:''}</td></tr>",
  "＋${fmt(z)}z</div>${tab==='符文'||tab==='深層材料'?exCtl('vmbuy',i,req,z):''}</td>${tab==='符文'||tab==='深層材料'?'':`<td class=\"r\">"+B1%('vmbuy','')+"</td>`}</tr>")
R("${z?'＋'+fmt(z)+'z':''}</div></td><td class=\"r\">"+B1%('mcbuy','')+"${tab==='材料合成'?`"+B10%('mcbuy','')+"`:''}</td></tr>",
  "${z?'＋'+fmt(z)+'z':''}</div>${tab==='材料合成'?exCtl('mcbuy',i,req,z):''}</td>${tab==='材料合成'?'':`<td class=\"r\">"+B1%('mcbuy','')+"</td>`}</tr>")
R('＋${fmt(z)}z</div></td><td class="r">'+B1%('thore','')+B10%('thore','')+'</td></tr>',"＋${fmt(z)}z</div>${exCtl('thore',i,[[r,5]],z)}</td></tr>")
R("""${r.z?`、${fmt(r.z)}z`:''}</div></td><td class="r" style="white-space:nowrap"><button type="button" class="sm pri" data-a="qmake" data-k="${i}" ${can?'':'disabled'}>製作</button></td></tr>""",
  """${r.z?`、${fmt(r.z)}z`:''}</div>${ITEMS[r.k].t!=='eq'?exCtl('qmake',i,r.req,r.z):''}</td>${ITEMS[r.k].t!=='eq'?'<td></td>':`<td class="r" style="white-space:nowrap"><button type="button" class="sm pri" data-a="qmake" data-k="${i}" ${can?'':'disabled'}>製作</button></td>`}</tr>""")
# ---- 3. 附加隨機能力的掉落裝備
R("const ihR=k=>{const it=ITEMS[k];","""/* v593：掉落時就帶隨機能力、還沒精煉／插卡／附魔的裝備（每件代碼都不同），撿取和回城處理照原型裝備的設定。穿過、手動從倉庫拿出來的（ih 有自己的設定）和裝備組合、自動換武器用到的不動 */
const rndDrop=k=>{k=String(k);if(!k.includes('|'))return false;const b=baseOf(k);return !!(E24.ero[b]||VIVSET.has(b))&&roOf(k).length>0&&!refineOf(k)&&!gradeOf(k)&&!cardsOf(k).length&&!enchOf(k).length};
const gearUse=k=>{const c=C(),g=(c.gear&&c.gear.sets)||{},w=c.wsw||{};for(const n in g)for(const s in g[n]||{})if(g[n][s]===k)return true;return [w.def,w._back,w._sh,...Object.values(w.ele||{}),...Object.values(w.mob||{})].includes(k)};
const rdMine=k=>{if(k&&rndDrop(k))C().ih[k]=Object.assign(C().ih[k]||{},{act:'none'})};
/* 整理後清掉數量 0 的代碼和已經不在身上的設定，存檔才不會一直變大 */
function rdClean(){const e=new Set(Object.values(S.eq));for(const k in S.inv)if(!(S.inv[k]>0)&&k.includes('|'))delete S.inv[k];const h=C().ih;for(const k in h)if(k.includes('|')&&!(S.inv[k]>0)&&!e.has(k)&&!gearUse(k)&&rndDrop(k))delete h[k]}
const ihR=k=>{if(!C().ih[k]&&rndDrop(k)){if(gearUse(k))return{pick:true,act:'none',keep:0};const b=baseOf(k),o=ihR(b);return{pick:o.pick,act:o.act==='sell'&&VIVSET.has(b)?'store':o.act,keep:0}}const it=ITEMS[k];""")
R("  autoCraft();autoAmmo();\n  if(fail)","  rdClean();autoCraft();autoAmmo();\n  if(fail)")
R("case'uneq':{const it=S.eq[k];if(it){","case'uneq':{const it=S.eq[k];if(it){rdMine(it);")
R("const old=S.eq[sl];S.inv[k]--;if(old)S.inv[old]=(S.inv[old]||0)+1;S.eq[sl]=k;\n","const old=S.eq[sl];rdMine(k);rdMine(old);S.inv[k]--;if(old)S.inv[old]=(S.inv[old]||0)+1;S.eq[sl]=k;\n")
R("const old=S.eq.shield;S.inv[k]--;if(!S.inv[k])","const old=S.eq.shield;rdMine(k);rdMine(old);S.inv[k]--;if(!S.inv[k])")
R("if(!ROOT.stor[k])delete ROOT.stor[k];S.inv[k]=(S.inv[k]||0)+m}break;","if(!ROOT.stor[k])delete ROOT.stor[k];if(m>0)rdMine(k);S.inv[k]=(S.inv[k]||0)+m}break;")
R("S.inv[k]-=m;ROOT.stor[k]=(ROOT.stor[k]||0)+m}break;","S.inv[k]-=m;ROOT.stor[k]=(ROOT.stor[k]||0)+m;rdClean()}break;")
# 設定畫面：只列原型一行
R("...mapMonsX(map).flatMap(m=>m.drops.map(x=>x[0]))])].filter(k=>ITEMS[k].t!=='tool');","...mapMonsX(map).flatMap(m=>m.drops.map(x=>x[0]))].map(k=>rndDrop(k)&&!c.ih[k]?baseOf(k):k))].filter(k=>ITEMS[k].t!=='tool');")
R("const ihRows=known.map(k=>{const h=ihR(k);return `<tr><td>${IN(k)}</td>","const ihRows=known.map(k=>{const h=ihR(k);return `<tr><td>${IN(k)}${E24.ero[k]||VIVSET.has(k)?'<div class=\"note\">掉落的不管附加什麼能力，都照這一行處理</div>':''}</td>")
# 倉庫：同一種收成一行
R("${rows.length?rows.map(([k,n])=>`<tr data-sn","${rows.length?rdRows(rows,'s').map(([k,n,g])=>g?rdHead(k,n,g,'s'):`<tr data-sn")
R("${inv.length?inv.map(([k,n])=>`<tr data-sn","${inv.length?rdRows(inv,'b').map(([k,n,g])=>g?rdHead(k,n,g,'b'):`<tr data-sn")
R("""<td>${IN(k)}${ITEMS[k].sell>0?`<div class="note">賣價""","""<td>${IN(k)}${rdNote(k)}${ITEMS[k].sell>0?`<div class="note">賣價""")
R("""<tr data-sn="${esc(ITEMS[k].n)}"><td>${IN(k)}</td><td class="r">${n}</td><td class="r"><span class="btns" style="justify-content:flex-end">${n>1?`<input type="number" id="sd_""","""<tr data-sn="${esc(ITEMS[k].n)}"><td>${IN(k)}${rdNote(k)}</td><td class="r">${n}</td><td class="r"><span class="btns" style="justify-content:flex-end">${n>1?`<input type="number" id="sd_""")
R("function storFilter(){","""/* v593：倉庫裡「同一種裝備、隨機能力不同」的收成一行，按「展開」才一件一件列 */
const rdOf=(w,b)=>Object.keys(w==='s'?ROOT.stor:S.inv).filter(k=>(w==='s'?ROOT.stor:S.inv)[k]>0&&baseOf(k)===b&&rndDrop(k)&&(w==='s'||!C().ih[k]));
function rdRows(L,w){const g={},o=[];for(const [k,n] of L){if(!rndDrop(k)||w==='b'&&C().ih[k]){o.push([k,n]);continue}const b=baseOf(k);if(!g[b]){g[b]=[];o.push([b,0,g[b]])}g[b].push([k,n])}
  return o.flatMap(r=>{if(!r[2])return[r];if(r[2].length<2)return[r[2][0]];r[1]=r[2].reduce((a,x)=>a+x[1],0);return(ui.rdO||{})[w+r[0]]?[r,...r[2]]:[r]})}
const rdNote=k=>rndDrop(k)?`<div class="note">${roOf(k).map(roTxt).join('；')}</div>`:'';
function rdHead(b,n,g,w){const op=(ui.rdO||{})[w+b],ak='rdx_'+b,sell=priceSell(b)*n,bt=(a,t)=>`<button type="button" class="sm" data-a="${a}" data-k="${b}" data-g="${w}">${t}</button>`;
  return `<tr data-sn="${esc(ITEMS[b].n)}"><td>${IN(b)}<div class="note">隨機能力不同的共 ${fmt(n)} 件</div></td><td class="r">${fmt(n)}</td><td class="r"><span class="btns" style="justify-content:flex-end">${bt('rdtog',op?'收起':'展開')}${w==='s'?bt('rdwd','全取')+bt('rddel',armed===ak?`<span class="bad">確定${sell?`全賣？+${zShort(sell)}`:`丟掉 ${fmt(n)} 件？`}</span>`:sell?'全賣':'全丟'):bt('rddep','全存')}</span></td></tr>`}
function storFilter(){""")
R("  case'dep':{const qn=","""  case'rdtog':{ui.rdO=ui.rdO||{};const x=b.dataset.g+k;ui.rdO[x]=!ui.rdO[x]}break;
  case'rddep':for(const x of rdOf('b',k)){ROOT.stor[x]=(ROOT.stor[x]||0)+S.inv[x];delete S.inv[x]}break;
  case'rdwd':for(const x of rdOf('s',k)){rdMine(x);S.inv[x]=(S.inv[x]||0)+ROOT.stor[x];delete ROOT.stor[x]}break;
  case'rddel':{if(armed!=='rdx_'+k){armed='rdx_'+k;keepArm=true;break}let q=0;for(const x of rdOf('s',k)){q+=ROOT.stor[x];delete ROOT.stor[x]}const pz=priceSell(k)*q;if(pz){S.zeny+=pz;zIn('倉庫賣出',pz)}log('sys',`從倉庫${pz?'賣出':'丟掉'} ${ITEMS[k].n} ×${fmt(q)}${pz?`（+${fmt(pz)}z）`:''}。`)}break;
  case'dep':{const qn=""")
# 離線推算：每件代碼不同的不能直接放大（會變成一樣能力的很多件），照推算擊殺數重新擲
R("if(!ITEMS[it]||ITEMS[it].t==='card')continue;const d=(S.inv[it]||0)-(b.inv[it]||0);","if(!ITEMS[it]||ITEMS[it].t==='card'||rndDrop(it))continue;const d=(S.inv[it]||0)-(b.inv[it]||0);")
R("for(const it in S.stats.items){if(!ITEMS[it]||ITEMS[it].t==='card')continue;","for(const it in S.stats.items){if(!ITEMS[it]||ITEMS[it].t==='card'||E24.ero[it])continue;")
R("for(const [it,r] of m.drops){if(!ITEMS[it]||ITEMS[it].t!=='card'||!ih(it).pick)continue;","for(const [it,r] of m.drops){if(E24.ero[it]){const h=ih(it);if(!h.pick||!S.cfg.loot.on)continue;const c=binom(kn,Math.min(1,r*luk*db/100));if(!c)continue;LOOT_ID=m.id;if(h.act==='sell'){S.stats.items[it]=(S.stats.items[it]||0)+c;const z=priceSell(it)*c;if(z){S.zeny+=z;zIn('回城賣東西',z)}}else{const had=new Set(Object.keys(S.inv));addItem(it,c);if(h.act==='store'&&S.cfg.storeOn)for(const x of Object.keys(S.inv))if(!had.has(x)&&rndDrop(x)){ROOT.stor=ROOT.stor||{};ROOT.stor[x]=(ROOT.stor[x]||0)+S.inv[x];delete S.inv[x]}}continue}if(!ITEMS[it]||ITEMS[it].t!=='card'||!ih(it).pick)continue;")
open(P,'w',encoding='utf8').write(s)
# 小百科：商店、價錢、重量、賣價也要同步
W='/home/claude/mm/tools/wiki.py';w=open(W,encoding='utf8').read()
for a,b in ((".slice(0,25),[],b.buy||0",".slice(0,25),SHP[k]||[],b.buy||0"),("for(const k in BASE){if(!real(k))continue;const b=BASE[k];","const SHP={};for(const t of GD.towns)for(const c of ['tool','weapon','armor','j3'])for(const k of t.s[c]||[]){const a=SHP[k]=SHP[k]||[];if(!a.includes(t.n))a.push(t.n)}\nfor(const k in BASE){if(!real(k))continue;const b=BASE[k];")):
  assert w.count(a)==1,a;w=w.replace(a,b)
open(W,'w',encoding='utf8').write(w)
