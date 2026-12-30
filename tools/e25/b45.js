/* ===== v625：試打。練功／打寶的排行不只用公式估，前幾名的地圖會用「遊戲本身的掛機程式」在背後快轉試打一段時間，
   死亡（損失經驗、復活、走回去）、坐下休息、範圍技能、隊友補血都算到。
   安全：試打用的是存檔的複本（BOX），每次只借用全域變數幾十毫秒，結束馬上換回來；FF 有值時 save()、log()、toast()、refresh() 都不會動作。
   以後如果在掛機流程（step／fight）裡加「會改到 ROOT 以外的全域變數」的東西，advSwap 也要一起換 ===== */
function advSwap(b,fn){const o={ROOT,CUR,FF,lastLive,dirty,CN,rt:null};saveRT();o.rt={...RT};
  const put=(r,rt,ff,cur)=>{for(const k in RT)delete RT[k];Object.assign(RT,rt);ROOT=r;FF=ff;EBV++;SKV++;loadRT(cur)};
  put(b.R,b.rt,b.FF,b.cur);CN=null;
  try{return fn()}finally{saveRT();b.rt={...RT};put(o.ROOT,o.rt,o.FF,o.CUR);lastLive=o.lastLive;dirty=o.dirty;CN=o.CN}}
/* base＝存檔文字；mi＝地圖；party＝用目前隊伍 */
function advBox(base,mi,party,mvp){const b={R:JSON.parse(base),rt:{},cur:CUR,FF:{now:0,q:[],hl:[],t0:Date.now(),sk:0,sk0:0,acc:{},st:{},bst:{}},wall:0,why:''};
  const R1=b.R;R1.cur=CUR;R1.inst=null;R1.ibatch=null;delete R1.bb;delete R1.wound;R1.parties=party?(R1.parties||[]).filter(p=>p.members.includes(CUR)):[];
  advSwap(b,()=>{b.run=RUNNERS();b.lv=S.lv;b.k0={};const pg=passOf(mi),big=((MAPS[mi]||{}).mons||[]).filter(m=>m.mvp||m.boss).map(m=>m.n);
    for(const j of b.run)withChar(j,()=>{const c=C();c.map=mi;c.deathStop=0;c.autoRevive=true;c.stopLv=c.stopJlv=0;c.mc={...(c.mc||{})};for(const n of big){if(!mvp)c.mc[n]='flee';else if(['flee','skip'].includes(c.mc[n]))delete c.mc[n]}
      S.auto=true;S.vend.on=false;S.revived=false;S.sts={};S.tombQ=[];S.cultQ=0;S.summonQ=0;S.deathLog=[];S.stopLog=[];if(pg){S.pass=S.pass||{};S.pass[pg[2]]=1e18}
      const d=D();S.hp=d.maxHp;S.sp=d.maxSp;b.k0[j]={d:S.stats.deaths,k:Object.values(S.stats.kills).reduce((a,x)=>a+x,0)};target=null;mode='search';sitting=false;timer=null;schedule(step,200)})});return b}
/* 往前快轉，最多用 ms 毫秒的真實時間；跑到遊戲時間 g 就回傳 true */
function advRun(b,ms,g){const t0=performance.now();let end=false;advSwap(b,()=>{const F=FF;let guard=0;
    do{let bi=-1,ba=Infinity;for(let k=0;k<F.q.length;k++){const e=F.q[k];if(e.dead){F.q.splice(k,1);k--;continue}if(e.at<ba){ba=e.at;bi=k}}
      if(bi<0||ba>g){F.now=bi<0?F.now:g;end=true;break}
      const ev=F.q.splice(bi,1)[0];F.now=ev.at;const i=ROOT.chars.indexOf(ev.ch);if(i<0)continue;withChar(i,()=>{timer=null;try{tick(ev.ms);ev.fn()}catch(e){b.err=1;stepErr(e)}});
      if(!ROOT.chars[b.cur].auto){const L=ROOT.chars[b.cur].stopLog||[];b.why=(L[L.length-1]||{}).why||'停止掛機';end=true;break}
    }while(++guard<1e6&&performance.now()-t0<ms)});b.wall+=performance.now()-t0;return end}
function advRes(b){return advSwap(b,()=>{const h=Math.max(1,FF.now)/3600000,a=FF.acc[CUR]||{be:0,je:0},dn=S.stats.deaths-b.k0[CUR].d,loss=b.lv<maxBase()?Math.floor(nextBase(b.lv)*.01)*dn:0;let k=0,pd=0;
    for(const j of b.run){const s=ROOT.chars[j].stats;k+=Object.values(s.kills).reduce((x,y)=>x+y,0)-b.k0[j].k;pd+=s.deaths-b.k0[j].d}
    return{eh:(a.be-loss)/h,jh:a.je/h,dh:dn/h,pd:pd/h,kh:k/h,min:FF.now/60000,why:b.why,n:b.run.length}})}
/* 照掛機設定，這樣死下去會不會自動停掉 */
const advHalts=s=>{const c=C();return !!s.why||s.dh>0&&(!c.autoRevive||c.deathStop>0&&s.dh>=c.deathStop)};
const advSort=(a,b)=>(!!b.sim-!!a.sim)||(a.sim?(advHalts(a.sim)-advHalts(b.sim)):0)||(a.ph!=null&&b.ph!=null?b.ph-a.ph:b.eh-a.eh);
const advVis=A=>A.simD&&A.top.some(m=>m.sim)?A.top.filter(m=>m.sim):A.top;
let ADVT=0;
function advSimGo(A){if(!A||!A.top.length)return A;const tk=++ADVT,solo=!A.pt,N=solo?8:4,G=(solo?60:30)*60000,GM=(solo?12:5)*60000,W0=solo?500:1500,drop=A.key!=null;
  const L=[];for(const lv of [1,2,3])L.push(...A.top.filter(m=>advRkLv(m.risk)===lv).slice(0,N));L.sort((a,b)=>drop?b.ph-a.ph:b.eh-a.eh);
  if(A.cur&&A.cur.i!=null){const c=A.top.find(m=>m.i===A.cur.i);if(c)A.cur=c;const w=L.indexOf(A.cur);if(w>=0)L.splice(w,1);L.unshift(A.cur)}
  A.simN=L.length;A.simI=0;A.simD=0;A.luk=(D().st||{}).luk||0;let b=null,base=null,k=0,who=CUR,shown=0;
  const root=ROOT,live=()=>ADVT===tk&&ROOT===root&&CUR===who&&(ui.adv===A||ui.advDrop===A);
  const show=f=>{const n=Date.now();if(tab!=='char'||!f&&(n-shown<1500||n-lastTouch<1800))return;shown=n;const el=document.getElementById(drop?'advDropRes':'advRes');if(!el)return;const t=document.createElement('template');t.innerHTML=advHtml();const x=t.content.getElementById(el.id);if(x)el.innerHTML=x.innerHTML};
  const loop=()=>{if(!live())return;if(FF||hiddenAt||document.hidden||tab!=='char'){setTimeout(loop,600);return}
    try{if(k>=L.length||A.simStop){A.simD=1;A.top.sort(advSort);show(true);return}
      const m=L[k];if(!b){base=base||JSON.stringify({...ROOT,fun:undefined,coll:undefined,ui:{}});b=advBox(base,m.i,!!A.pt,advMvp())}
      const end=advRun(b,45,G);
      if(end||b.wall>W0&&b.FF.now>=GM||b.wall>W0*3){const s=advRes(b);b=null;k++;A.simI=k;m.sim=s;m.eh=s.eh;m.jh=s.jh;m.risk=s.dh<1?.1:s.dh<5?.4:.9;if(drop)m.ph=advSimPh(A,m,s);A.top.sort(advSort);show(k===L.length)}
    }catch(e){console.error(e);b=null;k++;A.simI=k}
    setTimeout(loop,8)};
  setTimeout(loop,60);return A}
/* 打寶：試打的每小時擊倒數 × 那隻怪的出現比例 × 掉落率（比直接數掉幾個穩定） */
function advSimPh(A,m,s){const ms=MAPS[m.i].mons.filter(x=>x.hp>0&&(advMvp()||!(x.mvp||x.boss))),W=ms.reduce((a,x)=>a+(x.count||1),0)||1,ix=dropIx()[A.key]||[];let p=0;
  for(const x of ms){const r=ix.find(q=>q[0]===x.id);if(r)p+=(x.count||1)/W*Math.min(1,r[1]*(1+A.luk*.005)*DROPB()/100)}return s.kh*p}
const advN1=x=>x<10?x.toFixed(1):String(Math.round(x));
const advDie=m=>{const s=m.sim,w=x=>`<span style="white-space:nowrap">${x}</span>`;if(!s)return m.risk<.25?w('<span class="good">低</span>'):m.risk<.6?'中':w('<span class="bad"><b>高</b></span>');
  return w(s.dh<.05?'<b class="good">0 次</b>':`<b class="${s.dh>=5?'bad':''}">${advN1(s.dh)} 次</b>`)+(s.n>1&&s.pd>s.dh+.05?`<div class="note">${w(`全隊 ${advN1(s.pd)}`)}</div>`:'')};
/* 地圖名稱下面的提醒：會自動停止掛機、命中不足 */
const advWarn=m=>{const s=m.sim,c=C();return (m.hitL!=null&&m.hitL<99.5?`<div class="note">命中 ${Math.round(m.hitL)}%</div>`:'')+(!s?'':s.why?`<div class="bad note">會停：${esc(s.why)}</div>`:advHalts(s)?`<div class="bad note">${c.autoRevive?`約 ${Math.max(1,Math.round(c.deathStop/s.dh*60))} 分鐘會自動停止掛機`:'死一次就停止掛機'}</div>`:'')};
const advSimBar=A=>A.simN?`<div class="note" style="margin:6px 0">${A.simD?`已經試打 ${A.simI} 張地圖${A.simStop?'（中途停止）':''}，排行只列試打過的。`:`<b>試打中 ${A.simI}／${A.simN}</b>：用你現在的設定在背後快轉掛機，結果會一張一張更新（離開這頁會暫停）。 <button type="button" class="sm" data-a="advsimstop">停止</button>`}</div>`:'';
