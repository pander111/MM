# v634 四種新轉蛋（強化裝備、卡片、影子、附魔材料）、大量連抽、票根。只能跑一次
import os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
q=open('index.html',encoding='utf8').read();assert 'EGG_Z' not in q
def r(a,b):
  global q
  assert q.count(a)==1,(q.count(a),a[:90]);q=q.replace(a,b)
CORE=r'''/* ===== v634 新轉蛋：單價照台版 39P；A 階狂怒 0.075%／0.05%、卡片 0.005% 照台版公告，其他機率和票根張數是遊戲自訂 ===== */
const EGG_Z=39,EGG_N=[1,11,110,1100],eggCost=(n,z=EGG_Z)=>z*(n-Math.floor(n/11));
const EGG={eq:{n:'強化裝備蛋',tk:2000,tn:'A 階級狂怒裝備'},card:{n:'卡片蛋',tk:300,tn:'一般卡片'},sh:{n:'影子蛋',tk:1000,tn:'+9 影子裝備'},mt:{n:'附魔材料蛋',tk:300,tn:'附魔票'}};
/* 道具：[代碼, 數量, %]，最後一項吃剩下的機率 */
const EGG_C={
 eq:[['rfp3',1,.005],['rfp2',1,.03],['rfp1',1,.3],['i1000336',1,3],['t4tk',3,5],['i6635',1,5],['i1000334',1,8],['i1000322',5,15],['i7619',2,15],['i7620',2,15],['i6226',1,8],['i6225',1,8],['i608',3,0]],
 card:[['i6443',1,.5],['i25239',1,5],['i25238',1,10],['idrop2',1,14],['i12210',2,25],['iwtup',1,10],['i12208',2,0]],
 sh:[['i25729',5,20],['i25731',5,20],['i6226',1,10],['i6225',1,10],['i607',2,14],['i608',3,0]],
 mt:[['entk',1,.05],['i1001033',1,1],['i1001249',3,10],['i1001031',3,12],['i1001032',3,12],['i1001248',3,8],['i1001037',1,4],['i1001034',1,4],['i1001035',1,4],['i1001036',1,4],['i1000405',25,12],['i1000608',5,0]]};
let EGL=null;
function eggL(){if(EGL)return EGL;const F=Object.keys(BASE).filter(k=>!k.includes('|')&&BASE[k].t==='eq'&&/^狂怒/.test(BASE[k].n)),w=F.filter(k=>BASE[k].slot==='weapon'),h=F.filter(k=>BASE[k].slot==='head');
  const mv=new Set(),bo=new Set(),no=new Set();for(const id in MON){const m=MON[id];for(const d of m.drops||[])if(BASE[d[0]]&&BASE[d[0]].t==='card')(m.mvp?mv:m.boss?bo:no).add(d[0])}
  const mvp=[...mv].filter(k=>!no.has(k)&&!bo.has(k)).sort(),boss=[...bo].filter(k=>!mv.has(k)&&!no.has(k)).sort(),nor=[...no].filter(k=>!mv.has(k)&&!bo.has(k)).sort();
  return EGL={w,h,mvp,boss,nor,ws:gaShuf(w,31),hs:gaShuf(h,37),ms:gaShuf(mvp,41)}}
const eggRot=(a,n,p)=>Array.from({length:Math.min(n,a.length)},(_,i)=>a[(p*n+i)%a.length]);
const eggKey=(k,rf,gr)=>mkKey(k,[],rf,[],gr);
/* 影子裝備只出隊伍職業穿得到的 */
function eggFit(all){const set=new Set();for(const c of ROOT.chars||[]){let j=c.job,g=0;while(j&&g++<12){set.add(j);j=PARENT[j]}}const f=all.filter(k=>{const js=BASE[k].jobs;return !js||!js.length||js.length>=20||js.some(x=>set.has(x))});return f.length?f:all}
/* 大獎：[名稱, 清單, 每件或合計 %, 是否每件] → 抽獎表 */
function eggTable(e,p=gaPer()){const L=eggL(),T=[];
  if(e==='eq'){for(const k of eggRot(L.ws,4,p))T.push({p:.075,l:[eggKey(k,0,4)],top:1});for(const k of eggRot(L.hs,2,p))T.push({p:.05,l:[eggKey(k,0,4)],top:1})}
  if(e==='card'){for(const k of eggRot(L.ms,3,p))T.push({p:.005,l:[k],top:1});T.push({p:.5,l:L.boss,top:1,t:'BOSS 卡片'});T.push({p:10,l:L.nor,eq:1,t:'一般卡片'})}
  if(e==='sh'){const f=eggFit(SH_EX);T.push({p:.2,l:f.map(k=>eggKey(k,9,0)),top:1,t:'+9 影子裝備'});T.push({p:2,l:f.map(k=>eggKey(k,7,0)),eq:1,t:'+7 影子裝備'});T.push({p:8,l:f,eq:1,t:'影子裝備'})}
  let s=T.reduce((a,x)=>a+x.p,0);for(const [k,n,q] of EGG_C[e]){const v=q||100-s;s+=v;T.push({p:v,l:[k],n,top:k==='entk'||k==='rfp3'||k==='rfp2'?1:0})}
  return T}
function eggRoll(T){let x=Math.random()*100;for(const t of T)if((x-=t.p)<0)return{t,k:t.l[Math.floor(Math.random()*t.l.length)]};const t=T[T.length-1];return{t,k:t.l[0]}}
function gaArm(id,cost,times){if(times<110)return true;const a=ui.gaArm;if(a&&a.id===id&&Date.now()-a.t<5000){ui.gaArm=null;return true}ui.gaArm={id,t:Date.now()};toast(`要花 ${fmt(cost)} 枚商城幣，再按一次確認`);return false}
/* 同樣的獎品合併，大獎排前面 */
function gaMerge(L){const M=new Map();for(const o of L){const x=M.get(o.k);if(x){x.n+=o.n;if(o.isNew)x.isNew=1}else M.set(o.k,{...o})}return[...M.values()].sort((a,b)=>(b.top||0)-(a.top||0)||(b.eq||0)-(a.eq||0))}
function eggPull(e,times){const X=EGG[e];if(!X||!EGG_N.includes(times))return;const cost=eggCost(times);ROOT.coin=ROOT.coin||0;if(ROOT.coin<cost){toast(`商城幣不夠（需要 ${fmt(cost)} 枚，有 ${fmt(ROOT.coin)} 枚）`);return}
  if(!gaArm(e+times,cost,times))return;
  ROOT.coin-=cost;ROOT.stor=ROOT.stor||{};const T=eggTable(e),res=[];for(let i=0;i<times;i++){const {t,k}=eggRoll(T);res.push({k,n:t.n||1,top:t.top||0,eq:t.eq||0})}
  const M=gaMerge(res);for(const o of M)ROOT.stor[o.k]=(ROOT.stor[o.k]||0)+o.n;
  ROOT.gaTk=ROOT.gaTk||{};ROOT.gaTk[e]=(ROOT.gaTk[e]||0)+times;ROOT.eggLast=ROOT.eggLast||{};ROOT.eggLast[e]=M.slice(0,60);ROOT.gaCnt=(ROOT.gaCnt||0)+times;EBV++;
  const tops=M.filter(o=>o.top).map(o=>ITEMS[o.k].n+(o.n>1?'×'+o.n:'')),nm=(tops.length?M.filter(o=>o.top):M).slice(0,12).map(o=>ITEMS[o.k].n+(o.n>1?'×'+fmt(o.n):'')).join('、');
  log(tops.length?'lvl':'sys',`🎰 ${X.n} ${fmt(times)} 抽（花 ${fmt(cost)} 枚商城幣）：${tops.length?'★ ':''}${nm}${M.length>12||tops.length?' 等':''}。獎勵已放進倉庫，票根 +${fmt(times)}。`);
  toast(tops.length?`★ 抽中大獎：${tops.slice(0,3).join('、')}${tops.length>3?` 等 ${tops.length} 種`:''}！`:'轉蛋完成，獎勵已放進倉庫');dirty=true;save()}
/* 票根兌換 */
function eggTkL(e){const L=eggL();return e==='eq'?[...L.h,...L.w].map(k=>eggKey(k,0,4)):e==='card'?L.nor:e==='sh'?SH_EX.map(k=>eggKey(k,9,0)):['entk']}
function eggTk(e){const X=EGG[e];if(!X)return;const L=eggTkL(e),k=L.length===1?L[0]:(ui.eggK||{})[e];if(!L.includes(k)){toast('先選要換的東西');return}ROOT.gaTk=ROOT.gaTk||{};if((ROOT.gaTk[e]||0)<X.tk){toast(`票根不夠（要 ${fmt(X.tk)} 張，有 ${fmt(ROOT.gaTk[e]||0)} 張）`);return}
  ROOT.gaTk[e]-=X.tk;ROOT.stor=ROOT.stor||{};ROOT.stor[k]=(ROOT.stor[k]||0)+1;EBV++;log('lvl',`🎟 用 ${fmt(X.tk)} 張${X.n}票根換了 ${ITEMS[k].n}（已放進倉庫）。`);toast(`換到 ${ITEMS[k].n}`);dirty=true;save()}
const gaBtns=(a,pre,z,coin)=>EGG_N.map(n=>`<button type="button" class="pri" data-a="${a}" data-k="${pre}${n}" ${coin<eggCost(n,z)?'disabled':''}>抽 ${fmt(n)} 次（${fmt(eggCost(n,z))} 枚）</button>`).join('');
const eggP=p=>+p.toFixed(3)+'%';
function eggTabs(){const on=ui.gaE||'o',b=(v,n)=>`<button type="button" class="sm ${on===v?'on':''}" data-a="gae" data-k="${v}">${n}</button>`;return`<div class="btns" style="margin-bottom:8px;flex-wrap:wrap">${b('o','裝備轉蛋')}${Object.keys(EGG).map(e=>b(e,EGG[e].n)).join('')}</div>`}
function eggView(e){const X=EGG[e],coin=ROOT.coin||0,p=gaPer(),left=Math.max(0,Math.ceil((GA_EPOCH+(p+1)*GA_DAYS*864e5-Date.now())/864e5)),T=eggTable(e,p),tk=(ROOT.gaTk||{})[e]||0,last=(ROOT.eggLast||{})[e]||[],L=eggTkL(e),sel=(ui.eggK||{})[e]||'',rot=e==='eq'||e==='card';
  const G=T.filter(t=>!t.n),big=G.filter(t=>t.l.length===1),grp=G.filter(t=>t.l.length>1),C=T.filter(t=>t.n);
  return box(X.n,`<div class="row" style="align-items:center"><span style="font-size:16px">🪙 商城幣：<b>${fmt(coin)}</b> 枚</span><span>🎟 ${X.n}票根：<b>${fmt(tk)}</b> 張</span></div>
    ${rot?`<div class="note">第 ${p+1} 期・還剩 ${left} 天換大獎（每 ${GA_DAYS} 天換一次）</div>`:''}
    <div class="row" style="margin-top:6px;flex-wrap:wrap;gap:6px">${gaBtns('eggpull',e+':',EGG_Z,coin)}</div>
    ${last.length?`<div style="margin-top:8px"><b>上次結果</b><div class="gaGrid" style="margin-top:4px">${last.filter(o=>ITEMS[o.k]).map(o=>`<span class="gaCell ${o.top?'top':''}">${IN(o.k)}${o.n>1?' ×'+fmt(o.n):''}</span>`).join('')}</div>${last.length>=60?'<div class="note">種類太多，只列前 60 種，其他都在倉庫。</div>':''}</div>`:''}
    <div class="note" style="margin-top:6px">獎勵直接放進倉庫。每抽 1 次送 1 張票根，四種蛋分開算。</div>`)
   +'<div style="height:10px"></div>'+box('票根兌換',`<div>${fmt(X.tk)} 張票根換 1 個${X.tn}${L.length>1?'（自己選）':''}，現在有 <b>${fmt(tk)}</b> 張。</div><div class="row" style="margin-top:6px;flex-wrap:wrap;gap:6px">${L.length>1?`<select data-a2="eggk" data-k="${e}" style="max-width:100%"><option value="">選要換的${X.tn}</option>${L.slice().sort((a,b)=>ITEMS[a].n.localeCompare(ITEMS[b].n,'zh-Hant')).map(k=>`<option value="${esc(k)}" ${k===sel?'selected':''}>${esc(ITEMS[k].n)}</option>`).join('')}</select>`:''}<button type="button" class="pri" data-a="eggtk" data-k="${e}" ${tk<X.tk?'disabled':''}>兌換</button></div>${sel&&ITEMS[sel]?`<div style="margin-top:4px">${IN(sel)}</div>`:''}${e==='card'?'<div class="note">BOSS、MVP 卡片不能用票根換。</div>':''}`)
   +'<div style="height:10px"></div>'+box('內容與機率',`${big.length?`<div><b>本期大獎</b></div><div class="gaGrid" style="margin:4px 0 8px">${big.map(t=>`<span class="gaCell top">${icoImg(t.l[0],22)}<span class="iname" data-ii="${esc(t.l[0])}">${esc(ITEMS[t.l[0]].n)}</span><span class="note">${eggP(t.p)}</span></span>`).join('')}</div>`:''}
    ${grp.map(t=>`<details style="margin-bottom:6px"><summary><b>${t.t}</b> 合計 ${eggP(t.p)}（${fmt(t.l.length)} 種平均）</summary><div class="note" style="margin-top:4px">${e==='sh'&&t.t!=='影子裝備'?'和下面「影子裝備」同一份清單。':t.l.map(k=>`<span class="iname" data-ii="${esc(k)}">${esc(ITEMS[k].n)}</span>`).join('、')}</div></details>`).join('')}
    <div class="tw"><table><tbody>${C.map(t=>`<tr><td>${IN(t.l[0])}${t.n>1?' ×'+t.n:''}</td><td class="r">${eggP(t.p)}</td></tr>`).join('')}</tbody></table></div>
    <div class="note" style="margin-top:6px">${e==='eq'?'單價和狂怒裝備的機率照台版轉蛋，':e==='card'?'單價和 MVP 卡片的機率照台版轉蛋，':'單價照台版轉蛋，'}其他機率和票根張數是遊戲自訂。${e==='sh'?'影子裝備只會出你隊伍裡的職業穿得到的；票根可以換全部種類。':''}</div>`)}
'''
r("function gachaView(){collSync();","%sfunction gachaView(){collSync();if(EGG[ui.gaE])return eggTabs()+eggView(ui.gaE);"%CORE)
r("return pullBox+'<div style=\"height:10px\"></div>'+poolBox","return eggTabs()+pullBox+'<div style=\"height:10px\"></div>'+poolBox")
r("""const pullBox=box('轉蛋',""","""const pullBox=box('裝備轉蛋',""")
r("""<div class="row" style="margin-top:6px"><button type="button" class="pri" data-a="gapull" data-k="1" ${coin<20?'disabled':''}>抽 1 次（20 枚）</button><button type="button" class="pri" data-a="gapull" data-k="11" ${coin<200?'disabled':''}>抽 11 次（200 枚）</button></div>""","""<div class="row" style="margin-top:6px;flex-wrap:wrap;gap:6px">${gaBtns('gapull','',20,coin)}</div>""")
r("function gaPull(times){const cost=times===11?200:20*times;","function gaPull(times){const cost=eggCost(times,20);")
r("  ROOT.coin-=cost;ROOT.coll=ROOT.coll||{};","  if(!gaArm('o'+times,cost,times))return;\n  ROOT.coin-=cost;ROOT.coll=ROOT.coll||{};")
r("  ROOT.gaLast=res;ROOT.gaCnt","  const MG=times>11?gaMerge(res):res;ROOT.gaLast=MG.slice(0,60);ROOT.gaCnt")
r("const tops=res.filter(o=>o.top).map(o=>ITEMS[o.k].n);\n  log(","const tops=MG.filter(o=>o.top).map(o=>ITEMS[o.k].n+(o.n>1?'×'+o.n:''));\n  log(")
r("枚商城幣）：${res.map(o=>(ITEMS[o.k]?ITEMS[o.k].n:o.k)+(o.n>1?'×'+o.n:'')).join('、')}。獎勵已放進倉庫。","枚商城幣）：${MG.slice(0,12).map(o=>(ITEMS[o.k]?ITEMS[o.k].n:o.k)+(o.n>1?'×'+o.n:'')).join('、')}${MG.length>12?' 等':''}。獎勵已放進倉庫。")
r("`★ 抽中頂級裝備：${tops.join('、')}！`","`★ 抽中頂級裝備：${tops.slice(0,3).join('、')}${tops.length>3?` 等 ${tops.length} 種`:''}！`")
r("case'gapull':gaPull(+k===11?11:1);break;","case'gapull':gaPull(EGG_N.includes(+k)?+k:1);break;\n  case'gae':ui.gaE=k;break;case'eggtk':eggTk(k);break;case'eggpull':{const [e,n]=k.split(':');eggPull(e,+n);break}")
r("  <p><b>轉蛋</b>：抽 1 次 20 枚、抽 11 次 200 枚。","  <p><b>新轉蛋</b>（「轉蛋」分頁上面切換，1 抽 39 枚，每 11 抽只收 10 抽的錢，最多一次 1,100 抽）：強化裝備蛋（A 階級狂怒裝備）、卡片蛋（MVP 卡片）、影子蛋（+9、+7 影子裝備）、附魔材料蛋（魔力結晶、毒氣魔力、附魔票）。每抽送 1 張該種蛋的票根，存夠可以換指定的獎品：A 階級狂怒裝備 2,000 張、+9 影子裝備 1,000 張、一般卡片 300 張、附魔票 300 張。</p>\n  <p><b>裝備轉蛋</b>：抽 1 次 20 枚、抽 11 次 200 枚，也可以一次抽 110、1,100 次。")
r("  T(()=>SH_EX.forEach(k=>add(k,'轉蛋（影子裝備，每期輪替 8 件、每件 0.25%）')));","  T(()=>SH_EX.forEach(k=>add(k,'轉蛋（影子裝備，每期輪替 8 件、每件 0.25%）')));T(()=>{const L=eggL();SH_EX.forEach(k=>add(k,'影子蛋（隨機；票根 1,000 張換指定 +9）'));L.w.forEach(k=>add(k,'強化裝備蛋（A 階級，每期輪替 4 把、每把 0.075%；票根 2,000 張換指定）'));L.h.forEach(k=>add(k,'強化裝備蛋（A 階級，每期輪替 2 頂、每頂 0.05%；票根 2,000 張換指定）'));L.mvp.forEach(k=>add(k,'卡片蛋（每期輪替 3 張、每張 0.005%）'));L.boss.forEach(k=>add(k,'卡片蛋（BOSS 卡片合計 0.5%）'));L.nor.forEach(k=>add(k,'卡片蛋（一般卡片合計 10%；票根 300 張換指定）'));for(const e in EGG_C)for(const [k,n,p] of EGG_C[e])add(k,EGG[e].n+(p?`（${p}%${n>1?`，一次 ${n} 個`:''}）`:''))});")
r("if(el.dataset.a2==='crmsrc'){","if(el.dataset.a2==='eggk'){ui.eggK=ui.eggK||{};ui.eggK[el.dataset.k]=el.value;renderTab();return}if(el.dataset.a2==='crmsrc'){")
open('index.html','w',encoding='utf8').write(q)
w=open('wiki/index.html',encoding='utf8').read()
a='  <div class="card"><h3>四轉裝備兌換員</h3>';assert w.count(a)==1
w=w.replace(a,'  <div class="card"><h3>影子蛋</h3><div class="big">+9 0.2%</div><p>1 抽 39 枚商城幣（11 抽 390 枚）。+9 影子裝備合計 0.2%、+7 合計 2%、沒精煉的合計 8%，只出隊伍職業穿得到的。</p><p class="mut">每抽送 1 張票根，1,000 張換指定的 +9 影子裝備。</p></div>\n'+a)
open('wiki/index.html','w',encoding='utf8').write(w);print('ok')
