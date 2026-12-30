# v628：聖誕活動改用網路時間判斷。只改 index.html，不能重跑兩次
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def r(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r("const xmNow=()=>FF?FF.t0+FF.now:Date.now(),xmOn=()=>{const n=xmNow();return n>=XM.st&&n<XM.end},xmEx=()=>Date.now()<XM.ex;",
"""/* v628：活動時間看網路時間，抓不到才看手機時間。NT.t＝伺服器時間、p＝當時的 performance.now()、d＝和手機時鐘的差。
   GitHub 版讀網站回應的 Date（HEAD 不經過 sw.js 的快取）；Claude 版用雲端資料庫短租約的到期時間倒推 */
var NT={t:null,p:0,d:0,at:0,run:null};
const ntOn=()=>Date.now()<XM.ex+864e5;/* 活動全部結束後就不用再抓 */
/* 取兩種推算比較晚的：手機時間往回調時 performance 不受影響；手機睡眠時 performance 可能停住，改看時鐘 */
function ntNow(){const n=Date.now();return NT.t==null?Math.max(n,(ROOT.ui&&ROOT.ui.lastNet)||0):Math.max(NT.t+performance.now()-NT.p,n+NT.d)}
async function ntGet(){const p0=performance.now();let t=NaN;
  if(GHM){const x=await fetch('version.json?t='+Date.now()+Math.random().toString(36).slice(2,7),{method:'HEAD',cache:'no-store'});if(x.ok)t=Date.parse(x.headers.get('date')||'')+500}
  else{const db=await claude.use('db'),us=await claude.use('user'),id=db&&us&&await us.id();if(id){const p1=performance.now(),a=await db.doc('data/users/'+id+'/clock').acquire({holder:'clock',ttlMs:1000});if(a&&a.acquired)t=Date.parse(a.expiresAt||'')-1000;return{t,rt:performance.now()-p1}}}
  return{t,rt:performance.now()-p0}}
function ntSync(){if(!ntOn())return null;if(NT.run)return NT.run;
  const q=(async()=>{try{const{t,rt}=await ntGet();if(!(t>Date.UTC(2026,11,29))||rt>10000)return;const first=NT.t==null;NT.t=t+rt/2;NT.p=performance.now();NT.d=NT.t-Date.now();if(FF&&FF.gap!=null)ffTime();if(first&&tab==='xmas'&&!FF)renderTab()}catch(e){}finally{NT.run=null}})();
  return NT.run=q}
/* 離線快轉：FF.xt＝離開那一刻的真正時間（網路時間往回推），FF.n0＝上次存檔記的網路時間，比它早的不算（防手機時間往後調） */
function ffTime(){FF.xt=ntNow()-(performance.now()-FF.p0)-FF.gap}
const ffT0=()=>FF.xt==null?FF.t0:FF.xt,xmSt=()=>Math.max(XM.st,FF&&FF.n0||0);
const xmNow=()=>FF?ffT0()+FF.now:ntNow(),xmOn=()=>{const n=xmNow();return n>=xmSt()&&n<XM.end},xmEx=()=>ntNow()<XM.ex;""")
r("Math.min(FF.t0+b,XM.end)-Math.max(FF.t0+a,XM.st))","Math.min(ffT0()+b,XM.end)-Math.max(ffT0()+a,xmSt()))")
r("function xmView(){const n=Date.now(),","function xmView(){const n=ntNow(),")
r("""   <div class="note">已經換到的聖誕禮盒沒有期限，活動結束後也能打開。</div>""",
"""   <div class="note">已經換到的聖誕禮盒沒有期限，活動結束後也能打開。</div>
   <div class="note">時間判斷：${NT.t==null?'手機時間（目前抓不到網路時間）':'網路時間'}，台灣 ${new Date(n+288e5).toISOString().slice(5,16).replace('-','/').replace('T',' ')}</div>""")
r("if(Date.now()<XM.ex||(ROOT.stor||{}).xmasbox>0)TABS","if(ntNow()<XM.ex||(ROOT.stor||{}).xmasbox>0)TABS")
r("ROOT.ui.lastSeen=lastLive;","ROOT.ui.lastSeen=lastLive;if(NT&&NT.t!=null)ROOT.ui.lastNet=Math.round(lastLive+ntNow()-Date.now());")
r("FF={now:0,q:[],hl:[],t0:Date.now()-gap,sk:0,sk0:0};","FF={now:0,q:[],hl:[],t0:Date.now()-gap,sk:0,sk0:0,gap,p0:performance.now(),n0:ROOT.ui.lastNet||0};ntSync();")
r("  const slice=()=>{const t0=Date.now();\n    while(Date.now()-t0<250){let bi=-1",
"""  const slice=()=>{const t0=Date.now();
    if(FF.xt==null){if(NT.run&&performance.now()-FF.p0<5000){setTimeout(slice,50);return}ffTime()}/* v628：先等網路時間，最多 5 秒 */
    while(Date.now()-t0<250){let bi=-1""")
r("sknFix();cloudInit();netInit();\n","sknFix();cloudInit();netInit();\nntSync();setInterval(()=>{if(!document.hidden)ntSync()},600000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)ntSync()});\n")
open(p,'w',encoding='utf8').write(s)
