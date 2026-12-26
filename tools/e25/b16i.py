# v596：存檔失敗警告、空間不夠先捨棄最佳進度備份、倉庫顯示存檔用量、同款隨機能力裝備留最好的 N 件其餘賣掉。只改 index.html，不能重跑兩次
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
R("const save=()=>{if(FF||KICKED)return;","""/* v596：存檔寫進瀏覽器。空間滿了先丟掉「最佳進度」備份再試一次；還是失敗就跳出警告（以前默默失敗）。
   SVCAP＝一份存檔的保守上限（字數）：Chrome 每個網站約 520 萬字、iPhone 約 260 萬字，備份那份可以捨棄 */
const SVCAP=2500000,SV={len:0,bad:0,why:'',nobest:0,hide:0,cl:0,lv:0};
const svFull=e=>!!e&&(/quota/i.test(e.name||'')||e.code===22||e.code===1014);
function putSave(txt){SV.len=txt.length;try{localStorage.setItem(KEY,txt)}catch(e){if(!svFull(e)){SV.bad++;SV.why='block';return false}
    try{localStorage.removeItem(KEY+'-best');localStorage.removeItem(KEY+'-bestsc')}catch(_){}SV.nobest=1;
    try{localStorage.setItem(KEY,txt)}catch(e2){SV.bad++;SV.why='full';return false}}
  SV.bad=0;SV.why='';return true}
/* 存檔狀態提示：連續失敗 2 次才跳；雲端存檔正常時進度還在，只寫一行紀錄 */
function svWarn(){const o=document.getElementById('svBar');if(!SV.bad){if(o)o.remove();SV.cl=0;const p=SV.len/SVCAP,lv=p>=.9?2:p>=.7?1:0;if(lv>SV.lv){SV.lv=lv;log('warn',`⚠ 存檔空間已用約 ${Math.min(100,Math.round(p*100))}%。能力各不相同的裝備最佔空間，請到「倉庫」把不要的賣掉。`)}return}
  if(SV.bad<2||!CLOUD.checked)return;
  if(CLOUD.ok&&!CLOUD.err){if(o)o.remove();if(!SV.cl){SV.cl=1;log('warn',SV.why==='full'?'⚠ 這台裝置的存檔空間滿了，目前只靠雲端存檔。請到「倉庫」把不要的裝備賣掉。':'⚠ 這個瀏覽器不讓網頁存資料，目前只靠雲端存檔。')}return}
  if(o||Date.now()<SV.hide)return;
  const d=document.createElement('div');d.id='svBar';d.setAttribute('role','alert');d.style.cssText='position:fixed;left:8px;right:8px;top:calc(env(safe-area-inset-top,0px) + 8px);z-index:9980;background:#b3261e;color:#fff;border-radius:10px;padding:10px 12px;line-height:1.6;box-shadow:0 4px 14px rgba(0,0,0,.35);max-width:560px;margin:0 auto';
  d.innerHTML=`<b>⚠ 存檔失敗，現在的進度沒有存進這台裝置</b><div style="font-size:14px">${SV.why==='full'?'瀏覽器給的空間滿了。請先備份存檔，再到倉庫把不要的裝備賣掉。':'瀏覽器不讓網頁存資料（可能是無痕模式，或封鎖了網站資料）。請先備份存檔。'}備份好之前先不要關掉或重新整理。</div><div style="display:flex;gap:6px;margin-top:6px;flex-wrap:wrap"><button type="button" class="sm" data-sv="chars">去備份</button>${SV.why==='full'?'<button type="button" class="sm" data-sv="stor">去倉庫清理</button>':''}<button type="button" class="sm" data-sv="">10 分鐘後再提醒</button></div>`;
  d.addEventListener('click',e=>{const b=e.target.closest('[data-sv]');if(!b)return;const t=b.dataset.sv;SV.hide=Date.now()+(t?120000:600000);d.remove();if(t){tab=t;renderTab();panel.scrollIntoView({block:'start'});if(t==='chars')setTimeout(()=>{const x=panel.querySelector('[data-a="svtxt"]');if(x)x.scrollIntoView({block:'center'})},400)}});
  document.body.appendChild(d)}
const save=()=>{if(FF||KICKED)return;""")
R("try{const txt=JSON.stringify(ROOT);localStorage.setItem(KEY,txt);const sc=progScore(ROOT);if(!LOCAL_FRESH&&sc>=","try{const txt=JSON.stringify(ROOT),ok=putSave(txt);try{svWarn()}catch(e){}if(!ok)return;const sc=progScore(ROOT);if(!LOCAL_FRESH&&!SV.nobest&&sc>=")
R("try{localStorage.setItem(KEY,JSON.stringify(obj));stored=","try{putSave(JSON.stringify(obj));stored=")
# 倉庫：用量
R("function rdHead(b,n,g,w){","""/* 隨機能力裝備排名：每條能力的數值除以那種裝備可能出現的最大值，加起來越高越好 */
const RDMX={};function rdMax(b){if(RDMX[b])return RDMX[b];const m={},put=(i,v)=>{if(!(m[i]>=v))m[i]=v};
  if(E24.ero[b]){const h=BASE[b].two?2:0;for(const T of Object.values(E24.ero[b]).flat())for(const L of Object.values(ER_P[T]))for(const q of L)for(const i of q[0])put(i,q[2+h])}
  else for(const sl of RO_G[ITEMS[b].matk?'PONTIFEX_BELIEF':'PONTIFEX_TENACITY']||[])for(const q of sl)put(q[0],q[2]);return RDMX[b]=m}
const rdScore=k=>{const m=rdMax(baseOf(k));return roOf(k).reduce((a,o)=>{const [i,v]=o.split('-').map(Number);return a+v/Math.max(1,m[i]||v)},0)};
/* 要賣的清單：分數最高的 keep 件留著，回傳 [[代碼, 賣幾件]…] */
function rdSellList(b,keep){let left=keep;const o=[];for(const k of rdOf('s',b).sort((x,y)=>rdScore(y)-rdScore(x))){const n=ROOT.stor[k],r=Math.min(n,left);left-=r;if(n>r)o.push([k,n-r])}return o}
const rdKeep=b=>{const v=(ui.rdN||{})[b];return v==null?5:v};
document.addEventListener('input',e=>{const b=e.target&&e.target.dataset&&e.target.dataset.rdn;if(b)(ui.rdN=ui.rdN||{})[b]=Math.max(0,Math.floor(Number(e.target.value)||0))});
function svUse(){const len=SV.len||JSON.stringify(ROOT).length,p=Math.min(100,len/SVCAP*100),n=Object.keys(ROOT.stor).filter(k=>k.includes('|')).length;
  return`<div class="note">存檔空間：已用約 <b class="${p>=70?'bad':'good'}">${p<1?'不到 1':Math.round(p)}%</b>（${(len/1e6).toFixed(2)}／${(SVCAP/1e6).toFixed(1)} 百萬字）。倉庫沒有數量上限，同一種道具疊再多也不佔空間；精煉、插卡、附魔、隨機能力不同的裝備才會一件一件佔，目前 ${fmt(n)} 種。${p>=70?'<span class="bad">快滿了，請把不要的裝備賣掉。</span>':''}</div>`}
function rdHead(b,n,g,w){""")
R("""<div class="note">隨機能力不同的共 ${fmt(n)} 件</div></td>""","""<div class="note">隨機能力不同的共 ${fmt(n)} 件</div>${w==='s'?`<div class="row" style="gap:4px;margin-top:4px;align-items:center"><span class="note">留最好的</span><input type="number" data-rdn="${b}" id="rdn_${b}" min="0" value="${rdKeep(b)}" inputmode="numeric" aria-label="保留幾件" style="width:3.8em;padding:3px 4px"><span class="note">件</span>${(()=>{const kp=rdKeep(b),q=Math.max(0,n-kp),p1=priceSell(b);return`<button type="button" class="sm" data-a="rdkeep" data-k="${b}">${armed==='rdk_'+b+'_'+kp?`<span class="bad">確定${p1?'賣':'丟'} ${fmt(q)} 件？${p1?'+'+zShort(p1*q):''}</span>`:p1?'其餘賣掉':'其餘丟掉'}</button>`})()}</div>`:''}</td>""")
R("  case'rddel':","""  case'rdkeep':{const kp=rdKeep(k),L=rdSellList(k,kp),q=L.reduce((a,x)=>a+x[1],0);if(!q){toast(`只有 ${fmt(rdOf('s',k).reduce((a,x)=>a+ROOT.stor[x],0))} 件，沒有多的可以賣`);break}const ak='rdk_'+k+'_'+kp;if(armed!==ak){armed=ak;keepArm=true;break}
    for(const [x,m] of L){ROOT.stor[x]-=m;if(!(ROOT.stor[x]>0))delete ROOT.stor[x]}const pz=priceSell(k)*q;if(pz){S.zeny+=pz;zIn('倉庫賣出',pz)}log('sys',`從倉庫${pz?'賣出':'丟掉'} ${ITEMS[k].n} ×${fmt(q)}，留下數值最好的 ${fmt(kp)} 件${pz?`（+${fmt(pz)}z）`:''}。`);toast(`${pz?'賣出':'丟掉'} ${fmt(q)} 件${pz?`，+${zShort(pz)}`:''}`)}break;
  case'rddel':""")
R("手動隨時可以存取；自動回城存倉每次收 40z。</div>","手動隨時可以存取；自動回城存倉每次收 40z。</div>${svUse()}")
open(P,'w',encoding='utf8').write(s)
