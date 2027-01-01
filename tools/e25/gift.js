/* v640：禮品碼。清單不寫在遊戲裡：GitHub 版讀 gift.json、Claude 版讀資料庫 meta/gift，發新碼不用更新遊戲。清單只放雜湊，看不到碼；領過的記在 ROOT.gift（跟著存檔走，每個存檔一次） */
const GIFT={L:null,err:'',busy:0,msg:''};
const giNorm=s=>String(s||'').normalize('NFKC').toUpperCase().replace(/[^\p{L}\p{N}]/gu,'');
const giHash=async s=>[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode('xhc-gift:'+giNorm(s))))].map(x=>x.toString(16).padStart(2,'0')).join('').slice(0,32);
const giTO=(p,ms)=>Promise.race([p,new Promise((_,f)=>setTimeout(()=>f(new Error('timeout')),ms))]);
async function giLoad(){let L=null;
  if(GHM){const r=await giTO(fetch('gift.json',{cache:'no-store'}),12000);if(!r.ok)throw new Error('net');L=(await r.json()).gifts}
  else{const db=await giTO(claude.use('db'),12000);if(!db)throw new Error('db');const sn=await giTO(db.doc('meta/gift').get(),12000);L=sn.exists?sn.data().gifts:[]}
  if(!Array.isArray(L))throw new Error('bad');GIFT.L=L;return L}
const giNm=(k,n)=>`${k==='coin'?'商城幣':k==='zeny'?'Zeny':ITEMS[k]?ITEMS[k].n:'新道具（請更新遊戲）'} ×${fmt(n)}`;
const giDay=ms=>{const d=new Date(ms+288e5-1);return `${d.getUTCFullYear()}/${d.getUTCMonth()+1}/${d.getUTCDate()} 24:00`};
const giOn=(g,n)=>n>=g.st&&n<g.end;
function giGive(g){ROOT.stor=ROOT.stor||{};for(const [k,n] of g.r){if(k==='coin')ROOT.coin=(ROOT.coin||0)+n;else if(k==='zeny')S.zeny+=n;else ROOT.stor[k]=(ROOT.stor[k]||0)+n}
  (ROOT.gift=ROOT.gift||{})[g.h]={t:Math.round(ntNow()),n:g.n}}
async function giUse(txt){if(GIFT.busy)return;const say=(m,ok)=>{GIFT.msg=`<span class="${ok?'good':'bad'}">${esc(m)}</span>`;toast(m)};
  if(!giNorm(txt)){say('請先輸入禮品碼');renderTab();return}
  GIFT.busy=1;GIFT.msg='確認中…';renderTab();
  try{const [L,h]=await Promise.all([giLoad(),giHash(txt)]);const g=L.find(x=>x.h===h);
    if(!g)say('沒有這個禮品碼，請檢查有沒有打錯');
    else if((ROOT.gift||{})[h])say(`「${g.n}」這個帳號已經領過了，每個帳號只能領一次`);
    else{let t=NaN;try{t=(await giTO(ntGet(),12000)).t}catch(e){if(GHM)throw e}if(!(t>Date.UTC(2026,11,29))){if(GHM)throw new Error('time');t=ntNow()}/* Claude 版只能看的玩家拿不到伺服器時間，用手機時間 */
      if(t<g.st)say(`「${g.n}」還沒開始`);else if(t>=g.end)say(`「${g.n}」已經過期了（到 ${giDay(g.end)}）`);
      else if(g.r.some(([k])=>k!=='coin'&&k!=='zeny'&&!ITEMS[k]))say('這個禮物需要新版遊戲，請重新整理後再領');
      else if(!(ROOT.gift||{})[h]){giGive(g);ui.giCode='';const r=g.r.map(([k,n])=>giNm(k,n)).join('、');log('lvl',`🎁 禮品碼「${g.n}」：得到 ${r}（道具已放進倉庫）。`);say(`領取成功：${r}（道具在倉庫）`,1);dirty=true;save()}}
  }catch(e){say('連不上網路，沒有領到，請稍後再試一次')}finally{GIFT.busy=0;if(tab==='gift')renderTab()}}
function giView(){if(!GIFT.L&&!GIFT.ask){GIFT.ask=1;giLoad().catch(()=>{GIFT.err='目前讀不到活動清單，請檢查網路。'}).finally(()=>{netSoft('gift')})}
  const n=ntNow(),G=ROOT.gift||{},on=(GIFT.L||[]).filter(g=>giOn(g,n)),old=Object.values(G).sort((a,b)=>b.t-a.t);
  return box('🎁 禮品碼',`<div class="note">輸入活動發的禮品碼就能領獎品，<b>每個帳號（存檔）每個碼只能領一次</b>，全部角色共用。大小寫、空白、橫線都不分。</div>
   <div class="row" style="margin-top:8px"><input id="giCode" type="text" maxlength="40" autocapitalize="characters" autocorrect="off" autocomplete="off" spellcheck="false" placeholder="輸入禮品碼" aria-label="禮品碼" value="${esc(ui.giCode||'')}" style="flex:1 1 160px;min-width:0;font-size:16px;padding:8px"><button type="button" class="pri" data-a="giuse" ${GIFT.busy?'disabled':''}>領取</button></div>
   <div class="note" style="margin-top:6px" aria-live="polite">${GIFT.msg||'要連網才能領。道具放進倉庫。'}</div>`)
  +`<div style="height:10px"></div>`+box('進行中的活動',on.length?on.map(g=>`<div style="margin:6px 0"><b>${esc(g.n)}</b>（領到 ${giDay(g.end)}）${G[g.h]?' <span class="good">已領取</span>':''}<div class="note">${g.r.map(([k,c])=>k==='coin'||k==='zeny'||!ITEMS[k]?giNm(k,c):IN(k)+' ×'+fmt(c)).join('、')}</div></div>`).join(''):`<div class="note">${GIFT.L?'目前沒有活動。':GIFT.err||'讀取中…'}</div>`)
  +(old.length?`<div style="height:10px"></div>`+box('領取紀錄',old.slice(0,50).map(x=>`<div>${esc(x.n)} <span class="note">${new Date(x.t+288e5).toISOString().slice(0,10).replace(/-/g,'/')}</span></div>`).join('')):'')}
document.addEventListener('input',e=>{if(e.target&&e.target.id==='giCode')ui.giCode=e.target.value});
document.addEventListener('keydown',e=>{if(e.target&&e.target.id==='giCode'&&e.key==='Enter'&&!e.isComposing){e.preventDefault();e.target.blur();giUse(e.target.value)}});
setTimeout(()=>giLoad().then(L=>{const n=ntNow(),g=L.filter(g=>giOn(g,n)&&!(ROOT.gift||{})[g.h]);if(g.length)log('lvl',`🎁 禮品碼活動：${g.map(x=>x.n+'（到 '+giDay(x.end)+'）').join('、')}，拿到碼後在「🎁 禮品碼」分頁領取。`)}).catch(()=>{}),6000);
