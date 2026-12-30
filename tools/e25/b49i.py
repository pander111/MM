# v631：製作（背包 → 製作、黃昏製藥、自動製作）材料不夠時從倉庫拿。只改 index.html，不能重跑兩次
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const bestKit=()=>KITS.find(([k])=>(S.inv[k]||0)>0)||KITS[4];","""/* v631：製作時背包不夠就用倉庫的。手動製作看 ROOT.ui.craftStor（預設開），自動製作看 cfg.craftStor（預設關）；CRST＝自動製作時暫時指定 */
let CRST=null;const crSt=()=>CRST==null?ROOT.ui.craftStor!==false:CRST;
const crH=k=>(S.inv[k]||0)+(crSt()?(ROOT.stor||{})[k]||0:0);
const crB=()=>FF&&FF.bs?FF.bs.find(b=>b.i===CUR):null;
/* 先用背包的，不夠的從倉庫扣；回傳從倉庫拿了幾個 */
function crTake(k,q){const a=Math.min(S.inv[k]||0,q),f=q-a;if(a){S.inv[k]-=a;if(!S.inv[k])delete S.inv[k]}if(f>0){ROOT.stor[k]-=f;if(!(ROOT.stor[k]>0))delete ROOT.stor[k]}useC(k,q);return f}
/* 成品：用了倉庫材料、身上又放不下就直接進倉庫（回傳 true） */
function crGive(k,q,f){if(f>0&&(ITEMS[k].w||0)>0&&weight()+ITEMS[k].w*q>D().maxW){ROOT.stor=ROOT.stor||{};ROOT.stor[k]=(ROOT.stor[k]||0)+q;S.stats.items[k]=(S.stats.items[k]||0)+q;dirty=true;return true}addItem(k,q);return false}
const crHT=k=>`身上 ${fmt(S.inv[k]||0)}${crSt()?`＋倉庫 ${fmt((ROOT.stor||{})[k]||0)}`:''}`;
const bestKit=()=>KITS.find(([k])=>crH(k)>0)||KITS[4];""")
r("const anv=S.inv.i988?5:S.inv.i987?3:0;","const anv=crH('i988')?5:crH('i987')?3:0;")
r("for(const [k,q] of craftMats(r)){const h=S.inv[k]||0;if(q===0)","for(const [k,q] of craftMats(r)){const h=crH(k);if(q===0)")
r("function doCraft(r,times,quiet){const d=D();let ok=0,fail=0,got=0;","function doCraft(r,times,quiet){const d=D();let ok=0,fail=0,got=0,fs=0,ts=0;")
r("""    for(const [k,q] of craftMats(r))if(q>0){useI(k,q);if(!S.inv[k])delete S.inv[k]}
    S.sp-=""","""    if(quiet&&crSt()&&weight()+(ITEMS[r.out].w||0)*r.n>d.maxW)break;
    const b=quiet&&crSt()?crB():null;let f=0;
    /* 離線推算：從倉庫拿材料做的（材料、成品）不放大，不然倉庫材料不夠時會憑空多出成品 */
    for(const [k,q] of craftMats(r))if(q>0){const x=crTake(k,q);f+=x;if(b)b.inv[k]=(b.inv[k]||0)-(q-x)}fs+=f;
    S.sp-=""")
r("if(q>0){addItem(r.out,q);ok++;got+=q}else fail++}","if(q>0){const h0=S.inv[r.out]||0;if(crGive(r.out,q,fs))ts+=q;else if(b)b.inv[r.out]=(b.inv[r.out]||0)+(S.inv[r.out]||0)-h0;ok++;got+=q}else fail++}")
r("${fail?`、失敗 ${fail} 次`:''}。`);dirty=true;return ok}","${fail?`、失敗 ${fail} 次`:''}${fs?`；有 ${fmt(fs)} 個材料從倉庫拿`:''}${ts?`；身上太重，${fmt(ts)} 個成品直接存進倉庫`:''}。`);dirty=true;return ok}")
r("""    const have=craftHave(r.out);if(e.min>0&&have>=e.min)continue;
    let want=craftMax(r);if(e.to>0)want=Math.min(want,Math.ceil(Math.max(0,e.to-have)/r.n));
    if(want>0)doCraft(r,want,true)}}""","""    /* 0／0（有材料就一直做）和成品會被賣掉的不用倉庫材料，免得把倉庫搬空；成品會存倉的，倉庫的也算進「有幾個」 */
    const act=ih(r.out).act;CRST=!!c.craftStor&&e.to>0&&act!=='sell';
    try{const have=craftHave(r.out)+(CRST&&act==='store'?(ROOT.stor||{})[r.out]||0:0);if(e.min>0&&have>=e.min)continue;
    let want=craftMax(r);if(e.to>0)want=Math.min(want,Math.ceil(Math.max(0,e.to-have)/r.n));
    if(want>0)doCraft(r,want,true)}finally{CRST=null}}}""")
# 黃昏製藥
r("guide.filter(k=>!(S.inv[k]>0)).map","guide.filter(k=>!(crH(k)>0)).map")
r("Object.keys(need).filter(k=>(S.inv[k]||0)<need[k]).map(k=>`${ITEMS[k]?ITEMS[k].n:k} ${S.inv[k]||0}/${need[k]}`)]","Object.keys(need).filter(k=>crH(k)<need[k]).map(k=>`${ITEMS[k]?ITEMS[k].n:k} ${crH(k)}/${need[k]}`)]")
r("for(const k in need){useI(k,need[k]);if(!S.inv[k])delete S.inv[k]}\n  const d=D(),out=[];","let fs=0,ts=0;for(const k in need)fs+=crTake(k,need[k]);\n  const d=D(),out=[];")
r("if(ok)addItem(o,ok);out.push(","if(ok&&crGive(o,ok,fs))ts+=ok;out.push(")
r("`施放 ${TWIN[code]}：${out.join('、')}。`","`施放 ${TWIN[code]}：${out.join('、')}${fs?`；有 ${fmt(fs)} 個材料從倉庫拿`:''}${ts?`；身上太重，${fmt(ts)} 個成品直接存進倉庫`:''}。`")
# 畫面
r("list=list.filter(r=>r.mats.every(([k])=>(S.inv[k]||0)>0));","list=list.filter(r=>r.mats.every(([k])=>crH(k)>0));")
r("""`<span class="${(S.inv[k]||0)<Math.max(1,q)?'bad':''}">${MN(k)}${q?` ${q}`:'（不消耗）'}（有 ${S.inv[k]||0}）</span>`""","""`<span class="${crH(k)<Math.max(1,q)?'bad':''}">${MN(k)}${q?` ${q}`:'・不消耗'}（${crHT(k)}）</span>`""")
r("""      ${big?`<label class="chk"><input type="checkbox" data-a2="crall" ${ui.craftAll?'checked':''}> 顯示全部（不勾只顯示身上有材料的）</label>`:''}""","""      <label class="chk"><input type="checkbox" data-a2="crstor" ${crSt()?'checked':''}> 材料不夠時從倉庫拿（先用身上的）</label>
      ${big?`<label class="chk"><input type="checkbox" data-a2="crall" ${ui.craftAll?'checked':''}> 顯示全部（不勾只顯示有材料的）</label>`:''}""")
r("""'<div class="note">身上沒有可以做的材料。</div>'}
      ${ui.craftSk""","""`<div class="note">${crSt()?'身上和倉庫都':'身上'}沒有可以做的材料。</div>`}
      ${ui.craftSk""")
r("失敗時材料一樣會消耗。想掛機時","失敗時材料一樣會消耗。用了倉庫材料、身上又放不下時，成品直接存進倉庫。想掛機時")
r("  if(el.dataset.a2==='crall')","  if(el.dataset.a2==='crstor'){ROOT.ui.craftStor=el.checked;save();renderTab();return}\n  if(el.dataset.a2==='crall')")
r("""    <div class="row"><select id="crSel">""","""    <div class="row">${cC('craftStor','材料不夠時從倉庫拿')}<span class="note">只用在有填「做到幾個」的項目（填 0 的只用身上的材料，免得把倉庫搬空）；成品設定成「存倉」的，倉庫裡的也算進數量。</span></div>
    <div class="row"><select id="crSel">""")
r("'自動製作':['craft']","'自動製作':['craft','craftStor']")
r("""  <p><b>工匠</b>（「工匠」分頁）：""","""  <p><b>製作</b>（「背包」分頁 → 製作）：學會製作技能就能用。材料先用身上的，不夠的從倉庫拿（可以關掉）；掛機時自動做要另外在「掛機設定 → 自動製作」勾選。</p>
  <p><b>工匠</b>（「工匠」分頁）：""")
open(p,'w',encoding='utf8').write(s)
