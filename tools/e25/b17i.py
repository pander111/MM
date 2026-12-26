# v597：倉庫多選賣出、清單不跳動、存檔瘦身（清掉數量 0、統計只留前 100 名）、存檔空間明細、忍者符咒強化忍術。只改 index.html，不能重跑兩次
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
# ---- 存檔瘦身
R("const save=()=>{if(FF||KICKED)return;","""/* v597：存檔瘦身。只清不影響遊戲的東西：數量 0 的道具、「撿到的道具」統計第 100 名以後（統計頁只顯示前 30 名）、和預設一樣的回城設定 */
function slimSave(){for(const c of ROOT.chars||[]){for(const B of [c.inv,c.cart])for(const k in B||{})if(!(B[k]>0))delete B[k];
    const it=c.stats&&c.stats.items;if(it){const ks=Object.keys(it);if(ks.length>130){ks.sort((a,b)=>it[b]-it[a]);for(const k of ks.slice(100))delete it[k]}}
    const h=c.cfg&&c.cfg.ih;for(const k in h||{}){const o=h[k];if(!o||typeof o!=='object')continue;if(o.pick===true)delete o.pick;const t=(ITEMS[k]||{}).t;if(!k.includes('|')&&o.keep==null&&o.pick==null&&(t==='etc'||t==='card')&&!ITEMS[k].keep&&(o.act==null||o.act==='store'))delete h[k]}}}
const save=()=>{if(FF||KICKED)return;""")
R("collSyncAt=Date.now()+60000;try{collSync()}catch(e){}}ROOT.ui.lastSeen","collSyncAt=Date.now()+60000;try{collSync()}catch(e){}try{slimSave()}catch(e){}}ROOT.ui.lastSeen")
# ---- 用量明細
a=s.index("function svUse(){");b=s.index("function rdHead(b,n,g,w){")
s=s[:a]+"""function svParts(){const L=o=>o==null?0:(JSON.stringify(o)||'').length,sum=f=>ROOT.chars.reduce((a,c)=>a+f(c),0),all=L(ROOT),st=L(ROOT.stor),bag=sum(c=>L(c.inv)+L(c.cart)+L(c.eq)),ta=sum(c=>L(c.stats)),ih=sum(c=>L(c.cfg&&c.cfg.ih)),cf=sum(c=>L(c.cfg))-ih,bl=L(ROOT.bossLog);
  return{all,p:[['倉庫',st],['背包和裝備',bag],['統計',ta],['回城處理設定',ih],['其他掛機設定',cf],['BOSS 紀錄',bl],['其他',Math.max(0,all-st-bag-ta-ih-cf-bl)]]}}
let SVP=null;function svUse(){if(!SVP||Date.now()-SVP.t>20000)SVP={t:Date.now(),...svParts()};const len=SVP.all,p=Math.min(100,len/SVCAP*100),pc=x=>{const v=x/SVCAP*100;return v<1?'不到 1%':Math.round(v)+'%'};
  return`<div class="note">存檔空間：已用約 <b class="${p>=70?'bad':'good'}">${p<1?'不到 1':Math.round(p)}%</b>（${SVP.p.slice().sort((a,b)=>b[1]-a[1]).map(([n,x])=>`${n} ${pc(x)}`).join('、')}）。${SVP.p[0][1]/SVCAP<.1?'倉庫佔得很少，不用為了省空間清倉庫。':'倉庫裡能力各不相同的裝備最佔空間，可以把不要的賣掉。'}</div>`}
/* ===== v597 倉庫多選賣出：勾選時不重畫，清單不會跳 ===== */
const smSel=()=>ui.smS||(ui.smS={}),smZ=k=>ITEMS[k]&&ITEMS[k].sell>0?priceSell(k):0;
/* 「全選」不會選到：精煉／插卡／附魔過的、沒有賣價的、任何角色的裝備組合或自動換武器在用的 */
const smUsed=()=>{const u=new Set();const add=x=>{if(typeof x==='string')u.add(x);else if(x&&typeof x==='object')for(const k in x)add(x[k])};for(const c of ROOT.chars){const g=c.cfg||{};add((g.gear||{}).sets);const w=g.wsw||{};add([w.def,w._back,w._sh,w.ele,w.mob]);const a=g.arrows||{};add([a.ele,a.mob])}return u};
const smSafe=(k,u)=>smZ(k)>0&&(!k.includes('|')||rndDrop(k))&&!u.has(k);
const smKeep=()=>Math.max(0,Math.floor(Number(ui.smK)||0));
function smList(){const kp=smKeep(),o=[];for(const k in smSel()){const n=ROOT.stor[k]||0;if(!(n>0)||!ITEMS[k]){delete ui.smS[k];continue}const kn=k.includes('|')?0:kp;/* 能力不同的裝備每件都不一樣，不套用「每種留」 */if(n>kn)o.push([k,n-kn])}return o}
function smRow(k,n){return`<tr class="smr" data-smk="${esc(k)}" data-sn="${esc(ITEMS[k].n)}"><td><span style="display:flex;gap:8px;align-items:center"><input type="checkbox" data-smc="1" ${smSel()[k]?'checked':''} aria-label="選 ${esc(ITEMS[k].n)}" style="width:22px;height:22px;flex:none;margin:0"><span>${icoImg(k,20)}${esc(ITEMS[k].n)}${rdNote(k)}</span></span></td><td class="r">${fmt(n)}</td><td class="r">${smZ(k)?fmt(smZ(k))+'z':'<span class="note">沒有賣價</span>'}</td></tr>`}
function smInfo(){const L=smList(),z=L.reduce((a,[k,n])=>a+smZ(k)*n,0),q=L.reduce((a,x)=>a+x[1],0);return`已選 <b>${fmt(Object.keys(smSel()).length)}</b> 種，可賣 <b>${fmt(q)}</b> 件${z?`，<b class="good">+${zShort(z)}</b>`:''}`}
function smBar(){return`<style>#toTop{bottom:calc(var(--sbH,0px) + 100px)!important}</style><div id="smBar" style="position:fixed;left:8px;right:8px;bottom:calc(var(--sbH,0px) + 6px);max-width:560px;margin:0 auto;z-index:60;background:var(--win);border:2px solid var(--btn-edge);border-radius:8px;padding:8px;box-shadow:0 -2px 8px rgba(0,0,0,.15)"><div id="smInf">${smInfo()}</div><div class="row" style="gap:6px;margin-top:6px;align-items:center"><button type="button" class="sm" data-a="small">全選畫面上的</button><button type="button" class="sm" data-a="smnone">全不選</button><span class="note">每種留</span><input type="number" id="smK" min="0" value="${smKeep()}" inputmode="numeric" aria-label="每種保留幾個" style="width:4em;padding:3px 4px"><span class="note">個</span><button type="button" class="sm pri" data-a="smsell">賣掉…</button></div></div>`}
function smUpd(){const e=$('smInf');if(e)e.innerHTML=smInfo()}
function smTable(rows){return`<div class="note">點一整列就能勾選，換分類或搜尋時勾選會留著。「全選畫面上的」會跳過精煉、插卡、附魔過的，沒有賣價的，還有裝備組合和自動換武器在用的，這些要自己點才會選到。</div><div class="tw"><table><thead><tr><th>倉庫內</th><th class="r">數量</th><th class="r">單價</th></tr></thead><tbody id="smBody">${rows.map(([k,n])=>smRow(k,n)).join('')||'<tr><td class="note" colspan="3">這一類沒有東西。</td></tr>'}</tbody></table></div><div style="height:110px"></div>${smBar()}`}
panel.addEventListener('click',e=>{const tr=e.target.closest('tr.smr');if(!tr)return;const c=tr.querySelector('[data-smc]'),k=tr.dataset.smk;if(e.target!==c)c.checked=!c.checked;if(c.checked)smSel()[k]=1;else delete smSel()[k];smUpd()});
panel.addEventListener('input',e=>{if(e.target.id==='smK'){ui.smK=e.target.value;smUpd()}});
function smAsk(){const L=smList();if(!L.length){toast(Object.keys(smSel()).length?'扣掉要留的數量，沒有可以賣的':'還沒有勾選東西');return}document.getElementById('smPop')?.remove();
  L.sort((a,b)=>smZ(b[0])*b[1]-smZ(a[0])*a[1]);const S1=L.filter(x=>smZ(x[0])),S0=L.filter(x=>!smZ(x[0])),z=S1.reduce((a,[k,n])=>a+smZ(k)*n,0),q=L.reduce((a,x)=>a+x[1],0),sp=L.filter(([k])=>k.includes('|')&&!rndDrop(k)).length,cd=L.filter(([k])=>ITEMS[k].t==='card').length;
  const li=([k,n])=>`<div style="display:flex;justify-content:space-between;gap:8px;border-bottom:1px dotted var(--btn-edge);padding:3px 0"><span>${esc(ITEMS[k].n)} ×${fmt(n)}</span><span class="note">${smZ(k)?'+'+zShort(smZ(k)*n):'<span class="bad">丟掉</span>'}</span></div>`;
  const o=document.createElement('div');o.id='smPop';o.style.cssText='position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:9990;display:flex;align-items:center;justify-content:center;padding:12px';
  o.innerHTML=`<div role="dialog" aria-label="確認賣出" style="background:var(--win,#fff);color:var(--ink,#222);border-radius:10px;padding:14px;max-width:460px;width:100%;max-height:80vh;display:flex;flex-direction:column;gap:8px;line-height:1.6"><b>確定要處理這 ${fmt(L.length)} 種、${fmt(q)} 件嗎？</b>${sp||cd||S0.length?`<div class="bad" style="font-size:14px">注意：${[sp?`精煉／插卡／附魔過的 ${fmt(sp)} 種`:'',cd?`卡片 ${fmt(cd)} 種`:'',S0.length?`沒有賣價、會直接丟掉的 ${fmt(S0.length)} 種`:''].filter(Boolean).join('、')}</div>`:''}<div style="overflow:auto;font-size:14px">${[...S0,...S1].map(li).join('')}</div><div style="display:flex;gap:8px;justify-content:flex-end"><button type="button" data-sm0="1">取消</button><button type="button" class="pri" data-sm1="1">${z?`賣掉 +${zShort(z)}`:'丟掉'}</button></div></div>`;
  o.addEventListener('click',e=>{if(e.target===o||e.target.closest('[data-sm0]')){o.remove();return}if(!e.target.closest('[data-sm1]'))return;o.remove();let g=0,m=0,t=0;for(const [k,n0] of L){const n=Math.min(n0,ROOT.stor[k]||0);if(!(n>0))continue;ROOT.stor[k]-=n;if(!(ROOT.stor[k]>0))delete ROOT.stor[k];const p=smZ(k)*n;g+=p;if(p)m+=n;else t+=n;delete smSel()[k]}
    if(g){S.zeny+=g;zIn('倉庫賣出',g)}const tx=[m?`賣出 ${fmt(m)} 件（+${fmt(g)}z）`:'',t?`丟掉 ${fmt(t)} 件`:''].filter(Boolean).join('、');log('sys',`倉庫多選：${tx}。`);toast(tx);SVP=null;save();renderTab()});document.body.appendChild(o)}
"""+s[b:]
R("  case'storf':","""  case'smtog':ui.sm=!ui.sm;ui.smS={};break;
  case'smnone':ui.smS={};panel.querySelectorAll('[data-smc]').forEach(x=>x.checked=false);smUpd();rr=false;break;
  case'small':{const u=smUsed();let n=0;panel.querySelectorAll('tr.smr').forEach(tr=>{if(tr.hidden||!smSafe(tr.dataset.smk,u))return;smSel()[tr.dataset.smk]=1;tr.querySelector('[data-smc]').checked=true;n++});smUpd();toast(n?`選了 ${fmt(n)} 種`:'畫面上沒有可以全選的東西');rr=false}break;
  case'smsell':smAsk();rr=false;break;
  case'storf':""")
R("""   ${storTabs(rowsA)}${ocPct()?""","""   ${storTabs(rowsA)}<div class="btns" style="margin:0 0 6px"><button type="button" class="sm ${ui.sm?'on':'pri'}" data-a="smtog">${ui.sm?'✕ 離開多選':'☑ 多選賣出'}</button></div>${ui.sm?smTable(rows):`${ocPct()?""")
R("""${rowsA.length?'這一類沒有東西。':'倉庫是空的。'}</td></tr>`}</tbody></table></div>`)+""","""${rowsA.length?'這一類沒有東西。':'倉庫是空的。'}</td></tr>`}</tbody></table></div>`}`)+""")
# ---- 不跳動
R("""rdHead(k,n,g,'s'):`<tr data-sn=""","""rdHead(k,n,g,'s'):`<tr data-rk="s|${esc(k)}" data-sn=""")
R("""return `<tr data-sn="${esc(ITEMS[b].n)}"><td>${IN(b)}""","""return `<tr data-rk="${w}g|${esc(b)}" data-sn="${esc(ITEMS[b].n)}"><td>${IN(b)}""")
R("""rdHead(k,n,g,'b'):`<tr data-sn=""","""rdHead(k,n,g,'b'):`<tr data-rk="b|${esc(k)}" data-sn=""")
R("top:b.getBoundingClientRect().top,tab}}catch(_){ui.anchor=null}","top:b.getBoundingClientRect().top,tab};/* v597：賣光的那一列會不見，改用下一列頂上來的位置對齊 */const tr=b.closest('tr[data-rk]');if(tr){const n=[];for(let x=tr.nextElementSibling;x&&n.length<5;x=x.nextElementSibling)if(!x.hidden&&x.dataset.rk)n.push(x.dataset.rk);ui.anchor.row=tr.dataset.rk;ui.anchor.next=n;ui.anchor.rtop=tr.getBoundingClientRect().top}}catch(_){ui.anchor=null}")
R("if(ui.anchor){const A=ui.anchor;ui.anchor=null;try{const el=A.tab===tab&&panel.querySelector(A.sel);","if(ui.anchor){const A=ui.anchor;ui.anchor=null;try{let el=A.tab===tab&&panel.querySelector(A.sel);if(A.row&&A.tab===tab){const f=r=>panel.querySelector(`tr[data-rk=\"${CSS.escape(r)}\"]`);let r=f(A.row);if(!r)for(const x of A.next)if(r=f(x))break;if(r){el=r;A.top=A.rtop}}")
R("  if(dirty&&Date.now()-lastTouch>1800&&","  /* v597：倉庫往下捲或多選時不自動重畫，掛機存進來的東西才不會把清單擠走 */if(dirty&&!(tab==='stor'&&(ui.sm||(($('storQ')||panel).getBoundingClientRect().top<60)))&&Date.now()-lastTouch>1800&&")
# ---- 忍者符咒：每張符強化同屬性忍術（rAthena 新版 src/map/skills/ninja）
R("/* 練功估算：背包裡能裝的屬性武器","""/* v597：身上的符強化同屬性忍術：[屬性, 每張 +MATK%（每次施放或每下，照官方算法）, 分成幾下]；地符每張物理傷害 +15%、裝備 DEF +10% */
const CHMAT={NJ_KOUENKA:['火',10,1],NJ_KAENSIN:['火',20,1],NJ_BAKUENRYU:['火',100,3],NJ_HYOUSENSOU:['水',20,1],NJ_HYOUSYOURAKU:['水',100,1],NJ_HUUJIN:['風',10,1],NJ_RAIGEKISAI:['風',20,3],NJ_KAMAITACHI:['風',100,1]};
for(const c in CHMAT)for(const id of SKBY[c]||[]){const s=SK[id],[e,v,h]=CHMAT[c],m0=s.mul,d0=s.d;s.mul=function(...a){const x=charmOf();return m0.apply(this,a)+(x&&x.ele===e?v*x.n/100/h:0)};s.d=function(...a){return d0.apply(this,a)+`；身上每張${e}符${h>1?'合計':s.hits&&s.hits(s.max,{})>1?'每下':''} MATK +${v}%（最多 10 張）`}}
/* 練功估算：背包裡能裝的屬性武器""")
R("  if(S.rb)addEff(e,runeEff());if(S.st4)","  {const x=charmOf();if(x&&x.ele==='地')addEff(e,{atkP:15*x.n,defP:10*x.n})}\n  if(S.rb)addEff(e,runeEff());if(S.st4)")
R("10 張時武器變成火屬性；消耗火符 1 張","每張強化火炎花、火炎陣、爆炎龍；10 張時武器變成火屬性；消耗火符 1 張")
R("10 張時武器變成水屬性；消耗冰符 1 張","每張強化冰閃槍、冰晶落；10 張時武器變成水屬性；消耗冰符 1 張")
R("10 張時武器變成風屬性；消耗風符 1 張","每張強化風刃、雷擊碎、朔風；10 張時武器變成風屬性；消耗風符 1 張")
R("10 張時武器變成地屬性；消耗地符 1 張","每張物理傷害 +15%、裝備 DEF +10%；10 張時武器變成地屬性；消耗地符 1 張")
open(P,'w',encoding='utf8').write(s)
