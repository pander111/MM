# v634 捲動亂跳：接在 egg.py 後面，只能跑一次
import os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
q=open('index.html',encoding='utf8').read();assert 'viewPin' not in q
def r(a,b):
  global q
  assert q.count(a)==1,(q.count(a),a[:90]);q=q.replace(a,b)
CORE=r'''/* v634：重畫時釘住畫面上看到的東西。重畫前記住「分頁按鈕列下面第一個看得到的東西」，重畫後找回同一個、把捲動補回原位；
   上面的內容變長變短都不會把畫面推走。找不到同一個就退回用它所在的卡片。 */
let lastScroll=0;addEventListener('scroll',()=>{lastScroll=Date.now()},{passive:true,capture:true});
const pinTx=e=>e.textContent.slice(0,300).replace(/[\d,.%]+/g,'#');
const pinCards=()=>[...panel.querySelectorAll('section.card,details.card')].filter(c=>!c.parentElement.closest('.card'));
const pinCk=c=>c.dataset.ck||(c.dataset.advbox?'adv':secTitle(c));
const pinSc=el=>{let o=el.parentElement;while(o&&!(o.scrollHeight>o.clientHeight+2&&/auto|scroll/.test(getComputedStyle(o).overflowY)))o=o.parentElement;return o&&o!==document.body&&o!==document.documentElement?o:document.scrollingElement};
const pinTop=()=>{const n=panel.querySelector('.cfgNav');return n?Math.max(0,n.getBoundingClientRect().bottom):0};
function viewPin(){try{const pr=panel.getBoundingClientRect(),y0=Math.max(pinTop(),pr.top),so=pinSc(panel);if(!so||so.scrollTop<=0||pr.bottom<=y0||y0>innerHeight-40)return null;
  const x=pr.left+pr.width/2;let el=null;for(let y=y0+6;y<Math.min(innerHeight,pr.bottom);y+=14){const e=document.elementFromPoint(x,y);if(e&&e!==panel&&panel.contains(e)&&!e.closest('.cfgNav')&&!e.matches('section.card,details.card')&&e.getBoundingClientRect().height<innerHeight){el=e;break}}
  const cs=pinCards();if(!el){const c=cs.find(c=>c.getBoundingClientRect().bottom>y0);if(!c)return null;const k=pinCk(c);return{ck:k,ci:cs.filter(z=>pinCk(z)===k).indexOf(c),ct:c.getBoundingClientRect().top}}
  /* 在框內小捲軸裡面的，改用那個框 */for(let e=el.parentElement;e&&e!==panel;e=e.parentElement)if(e.scrollHeight>e.clientHeight+2&&/auto|scroll/.test(getComputedStyle(e).overflowY))el=e;
  const near=el.closest('tr,li,p,h3,summary');if(near&&panel.contains(near)&&near.getBoundingClientRect().height<innerHeight)el=near;
  const c=cs.find(z=>z.contains(el))||null,root=c||panel,k=c?pinCk(c):null,L=root.getElementsByTagName(el.tagName);
  return{ck:k,ci:c?cs.filter(z=>pinCk(z)===k).indexOf(c):0,ct:c?c.getBoundingClientRect().top:0,tag:el.tagName,ix:Array.prototype.indexOf.call(L,el),n:L.length,tx:pinTx(el),cl:el.className,rk:el.dataset.rk,top:el.getBoundingClientRect().top}}catch(e){return null}}
function viewUnpin(P){if(!P)return;try{let c=null;if(P.ck!=null){const m=pinCards().filter(z=>pinCk(z)===P.ck);c=m[P.ci]||m[0]||null}
  let el=null;const root=P.ck!=null?c:panel;if(P.tag&&root){const L=root.getElementsByTagName(P.tag),ok=e=>e&&e.getClientRects().length>0&&(P.rk?e.dataset.rk===P.rk:e.className===P.cl&&pinTx(e)===P.tx);
    for(let d=0;d<=Math.max(P.ix,L.length);d++){if(ok(L[P.ix+d])){el=L[P.ix+d];break}if(d&&ok(L[P.ix-d])){el=L[P.ix-d];break}}
    if(!el&&L.length===P.n)el=L[P.ix]}
  const d=el&&el.getClientRects().length?el.getBoundingClientRect().top-P.top:c?c.getBoundingClientRect().top-P.ct:0;if(Math.abs(d)>1)pinSc(panel).scrollTop+=d}catch(e){}}
/* 上方的卡片自己變高變矮（圖片載入、試打進度、晚一步補上的按鈕）：iPhone 的瀏覽器不一定會自己補捲動。
   一直記著畫面最上面那個東西的位置，卡片高度變了就看它有沒有真的被推走，有才補，不會跟瀏覽器重複補。 */
const pinRO=(()=>{if(typeof ResizeObserver==='undefined')return null;const H=new WeakMap();let R=null,dh=0,q=0,W=0,wt=0;
  const ref=()=>{R=null;try{const so=pinSc(panel);if(!so||so.scrollTop<=0)return;const pr=panel.getBoundingClientRect(),y0=Math.max(pinTop(),pr.top),x=pr.left+pr.width/2;for(let y=y0+6;y<Math.min(innerHeight,pr.bottom);y+=14){const e=document.elementFromPoint(x,y);if(e&&e!==panel&&panel.contains(e)&&!e.closest('.cfgNav')&&!e.matches('section.card,details.card')&&e.getBoundingClientRect().height<innerHeight){R={e,t:e.getBoundingClientRect().top};return}}}catch(e){}};
  /* 剛重畫完的 0.15 秒內保留重畫當下的位置，晚一步補上的內容才量得到 */addEventListener('scroll',()=>{if(performance.now()-W>150)ref()},{passive:true,capture:true});
  const ro=new ResizeObserver(L=>{for(const x of L){const el=x.target,h=el.offsetHeight,o=H.get(el);H.set(el,h);if(o!=null&&o!==h&&el.isConnected)dh+=h-o}
    if(dh&&!q)q=requestAnimationFrame(()=>{q=0;const D=dh;dh=0;if(R&&R.e.isConnected){const d=R.e.getBoundingClientRect().top-R.t;if(Math.abs(d)>1&&Math.abs(d-D)<=2)pinSc(panel).scrollTop+=d}ref()})});
  return{watch(){ro.disconnect();dh=0;ref();W=performance.now();clearTimeout(wt);wt=setTimeout(ref,170);for(const e of pinCards()){H.set(e,e.offsetHeight);ro.observe(e)}for(const e of $('panelWin').parentElement.children)if(e!==$('panelWin')&&e.compareDocumentPosition($('panelWin'))&4){H.set(e,e.offsetHeight);ro.observe(e)}}}})();
'''
r("function renderTab(){try{suFix()}",CORE+"function renderTab(){try{suFix()}")
# 按鈕的位置紀錄只在「按下後馬上重畫、而且沒捲動」時有效
r("  panel.innerHTML=fn();\n  for(const [e,st] of anc)","  if(ui.anchor&&(ui.anchor.tab!==tab||Date.now()-ui.anchor.t>600||ui.anchor.s!==scrollY))ui.anchor=null;\n  const same=tab===ui.lastTab,pin=same?viewPin():null;let pinned=!!ui.anchor;\n  panel.innerHTML=fn();\n  for(const [e,st] of anc)")
r("  if(ui.anchor){const A=ui.anchor;ui.anchor=null;try{let el=","  if(!pinned)viewUnpin(pin);\n  if(ui.anchor){const A=ui.anchor;ui.anchor=null;try{let el=")
r("if(A.row&&A.tab===tab){const f=","if(el&&!el.getClientRects().length)el=null;if(A.row&&A.tab===tab){const f=")
r("if(r){el=r;A.top=A.rtop}}if(el){const d=","if(r){el=r;A.top=A.rtop}}if(!el)viewUnpin(pin);if(el){const d=")
r("  if(tab==='main'){drawSprite('sprMain');arenaStart()}\n  refresh();\n}","  if(tab==='main'){drawSprite('sprMain');arenaStart()}\n  const p2=same&&!pinned?viewPin():null;refresh();viewUnpin(p2);if(pinRO)pinRO.watch();\n}")
r("top:b.getBoundingClientRect().top,tab};/* v597","top:b.getBoundingClientRect().top,tab,t:Date.now(),s:scrollY};if(/^(secjump|goreset)$/.test(a))ui.anchor=null;/* v597")
r("const tr=b.closest('tr[data-rk]');if(tr){const n=[]","const tr=b.closest('tr[data-rk]');if(tr&&ui.anchor){const n=[]")
# 還在慣性捲動時不自動重畫
r("&&Date.now()-lastTouch>1800&&Date.now()-(ui.rAt","&&Date.now()-lastTouch>1800&&Date.now()-lastScroll>700&&Date.now()-(ui.rAt")
# 回到最上面：補捲時如果玩家已經開始滑就不再拉回去
r("go();setTimeout(go,120);setTimeout(go,450);setTimeout(fixStuck,700)}","const t0=Date.now(),ag=()=>{if(lastTouch<=t0+60)go()};go();setTimeout(ag,120);setTimeout(ag,450);setTimeout(fixStuck,700)}")
open('index.html','w',encoding='utf8').write(q);print('ok')
