# v592：手機分頁按鈕難點（長按選字、碰分頁時還在重畫）。不能重跑兩次
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def r(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
r("button:hover:not(:disabled){filter:brightness(1.04)}","""button,summary,.pill,#tabs,#statusBar{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
@media(hover:hover){button:hover:not(:disabled){filter:brightness(1.04)}}
button:active:not(:disabled){background:var(--btn-on)}button.pri:active:not(:disabled){background:var(--accent);filter:brightness(.88)}
@media(pointer:coarse){#tabs button{min-height:40px;padding-inline:12px}}""")
r("tab=b.dataset.t;armed=null;$('panelWin').classList.remove('min');renderTab();try{window.scrollTo(0,0);setTimeout(fixStuck,300)}catch(err){}};","""tab=b.dataset.t;armed=null;$('panelWin').classList.remove('min');renderTab();try{window.scrollTo(0,0);setTimeout(fixStuck,300)}catch(err){}};
/* v592：手機上手指放開就算點到，不等瀏覽器判斷是不是長按；手指有滑動、畫面有捲動就不算。preventDefault 會擋掉後面的 click，所以只會觸發一次 */
function tapFix(box){let t0=null;box.addEventListener('touchstart',e=>{const b=e.touches.length===1&&e.target.closest('button');t0=b?{b,x:e.touches[0].clientX,y:e.touches[0].clientY,s:scrollY}:null},{passive:true});
  box.addEventListener('touchcancel',()=>t0=null,{passive:true});
  box.addEventListener('touchend',e=>{const t=t0,c=e.changedTouches[0];t0=null;if(!t||!e.cancelable||t.b.disabled||Math.hypot(c.clientX-t.x,c.clientY-t.y)>14||Math.abs(scrollY-t.s)>4)return;e.preventDefault();t.b.click()},{passive:false})}
tapFix($('tabs'));tapFix($('statusBar'));""")
r("panel.addEventListener('pointerdown',()=>lastTouch=Date.now());","for(const ev of ['pointerdown','pointerup','touchmove'])document.addEventListener(ev,()=>lastTouch=Date.now(),{capture:true,passive:true});")
# 自動重畫：畫一次越久，隔越久才再自動畫
r("  if(dirty&&Date.now()-lastTouch>1800&&!panel","  if(dirty&&Date.now()-lastTouch>1800&&Date.now()-(ui.rAt||0)>Math.min(10000,(ui.rMs||0)*50)&&!panel")
r("'cart','party'].includes(tab))renderTab();","'cart','party'].includes(tab)){const a=performance.now();renderTab();ui.rMs=performance.now()-a;ui.rAt=Date.now()}")
open(p,'w',encoding='utf8').write(s)
