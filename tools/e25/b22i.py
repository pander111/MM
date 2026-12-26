# v602：開聖誕禮盒動畫、精煉動畫。素材 img/gb0-3、rf0-2、rf4、rf5、rfh。只改 index.html，不能重跑兩次
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
FX=r"""/* ===== v602 動畫：開禮盒、精煉。結果都是先算好、存檔後才播，中途關掉也不影響。ROOT.ui.noFx.box／.rf＝不播 ===== */
const fxOn=t=>!FF&&!document.hidden&&!((ROOT.ui.noFx||{})[t]);
const fxChk=(t,l)=>`<label class="chk"><input type="checkbox" data-a2="fxtog" data-k="${t}" ${(ROOT.ui.noFx||{})[t]?'':'checked'}> ${l}</label>`;
const FXCSS=`#fxPop{position:fixed;inset:0;z-index:9995;background:radial-gradient(circle at 50% 40%,rgba(58,40,92,.98),rgba(10,8,22,.985));color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:calc(env(safe-area-inset-top,0px) + 12px) 12px calc(env(safe-area-inset-bottom,0px) + 76px);overflow:hidden;touch-action:manipulation;animation:fxIn .15s}
#fxPop *{box-sizing:border-box}#fxPop img{pointer-events:none;user-select:none;-webkit-user-select:none}
#fxPop .fxb{position:absolute;left:12px;right:12px;bottom:calc(env(safe-area-inset-bottom,0px) + 14px);display:flex;justify-content:flex-end;align-items:center;gap:8px;z-index:5}
#fxPop .fxb button{min-height:44px;padding:8px 16px;border-radius:22px;border:1px solid rgba(255,255,255,.55);background:rgba(20,16,40,.75);color:#fff;font-size:15px;font-weight:600;white-space:nowrap}#fxPop .no{position:absolute;right:10px;top:calc(env(safe-area-inset-top,0px) + 8px);min-height:44px;z-index:5;border:0;font-size:13px;font-weight:400;background:none;color:#cfc8e6;padding:8px}
#fxPop .st{position:relative;flex:none}#fxPop .st>*{position:absolute}
#fxPop .fl{left:50%;top:45%;width:20px;height:20px;margin:-10px;border-radius:50%;background:radial-gradient(#fff,#ffe27a 40%,rgba(255,190,40,0) 70%);opacity:0;pointer-events:none}#fxPop .fl.go{animation:fxFl .5s ease-out}
#fxPop .sp{width:9px;height:9px;left:50%;top:50%;margin:-4px;background:#ffe27a;clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%);animation:fxSp var(--t,.7s) ease-out forwards;pointer-events:none}
#fxPop .gb{height:var(--h);bottom:0;left:50%;transform:translateX(-50%)}#fxPop .gb.hide{visibility:hidden}#fxPop .gb0.go{animation:fxShk .65s ease-in forwards;transform-origin:50% 90%}#fxPop .gb1.go,#fxPop .gb2.go{animation:fxPopB .25s ease-out}
#fxPop .rw{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;width:min(100%,520px);max-height:44vh;overflow-y:auto;margin-top:14px;min-height:118px;align-content:flex-start;padding:4px}
#fxPop .rc{--c:#e8e8f0;width:98px;padding:8px 5px 6px;border-radius:12px;border:2px solid var(--c);background:rgba(16,12,34,.82);box-shadow:0 0 12px var(--c);text-align:center;font-size:13px;line-height:1.3;visibility:hidden}#fxPop .rc.r1{--c:#4aa8ff}#fxPop .rc.r2{--c:#c07bff}#fxPop .rc.r3{--c:#ffc93c;box-shadow:0 0 20px var(--c)}
#fxPop .rc img{width:44px;height:44px;display:block;margin:0 auto 3px;object-fit:contain}#fxPop .rc i{font-style:normal;font-size:36px;line-height:44px;display:block;margin-bottom:3px}#fxPop .rc b{display:block;color:var(--c);font-size:15px}#fxPop .rc.go{visibility:visible;animation:fxFly .5s cubic-bezier(.2,.9,.3,1.15)}#fxPop.end .rc{visibility:visible}
#fxPop .ttl{font-size:22px;font-weight:800;text-align:center;line-height:1.35;margin-top:12px;min-height:30px;text-shadow:0 2px 6px #000;max-width:520px}#fxPop .sub{font-size:14px;line-height:1.5;text-align:center;color:#ddd6f0;margin-top:4px;min-height:42px;max-width:480px}#fxPop .ttl.ok{color:#ffd95a}#fxPop .ttl.dn{color:#ffab6b}#fxPop .ttl.bk{color:#ff8080}#fxPop .ttl.sv{color:#8fd2ff}#fxPop .ttl.go{animation:fxPopB .3s ease-out}
#fxPop .an{left:0;top:0;width:260px;height:300px}#fxPop .an.go{animation:fxHit .12s}#fxPop .hm{width:104px;left:128px;top:86px;transform-origin:92% 92%;transform:rotate(38deg)}#fxPop .hm.go{animation:fxHam .3s cubic-bezier(.6,0,.9,.5) 3}
#fxPop .it{left:100px;top:112px;width:60px;height:60px;object-fit:contain;filter:drop-shadow(0 2px 3px #000)}#fxPop .it.ok{animation:fxUp .7s cubic-bezier(.2,.9,.3,1.1) forwards}#fxPop .it.dn{animation:fxQk .5s 2;filter:grayscale(.6) brightness(.75)}#fxPop .it.sv{animation:fxQk .4s 1}
#fxPop .pc{left:100px;top:112px;width:60px;height:60px;animation:fxPc .9s cubic-bezier(.2,.7,.6,1) forwards}#fxPop .sm{width:210px;left:24px;top:20px;opacity:0;animation:fxSm 1.2s ease-out forwards}#fxPop .bk4{width:190px;left:35px;top:-34px;animation:fxPopB .35s ease-out}
#fxPop .sv5{width:92px;height:92px;left:84px;top:14px;border-radius:50%;border:3px solid #8fd2ff;background:rgba(60,120,220,.35);box-shadow:0 0 24px #6ab8ff;display:grid;place-items:center;animation:fxPopB .35s ease-out}#fxPop .sv5 img{width:56px;height:56px;object-fit:contain}
#fxPop .lv{left:166px;top:-6px;background:#151a3c;border:2px solid #ffc93c;border-radius:8px;color:#ffd95a;font-weight:900;font-size:22px;padding:1px 8px;animation:fxPopB .3s .3s both}
@keyframes fxIn{from{opacity:0}}@keyframes fxFl{0%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(34)}}@keyframes fxSp{from{opacity:1;transform:translate(0,0) scale(1.4)}to{opacity:0;transform:translate(var(--x),var(--y)) scale(.4) rotate(120deg)}}
@keyframes fxShk{0%{transform:translateX(-50%)}15%{transform:translateX(-53%) rotate(-4deg)}30%{transform:translateX(-47%) rotate(4deg) scale(1.04)}45%{transform:translateX(-53%) rotate(-5deg) scale(1.08)}60%{transform:translateX(-47%) rotate(5deg) scale(1.12)}75%{transform:translateX(-52%) rotate(-5deg) scale(1.16)}100%{transform:translateX(-50%) scale(1.22,1.1)}}
@keyframes fxPopB{0%{scale:.6;opacity:.3}70%{scale:1.1}100%{scale:1;opacity:1}}@keyframes fxFly{from{opacity:0;transform:translate(var(--x),-130px) scale(.2) rotate(-25deg)}60%{opacity:1}to{transform:none}}
@keyframes fxHam{0%{transform:rotate(38deg)}55%{transform:rotate(58deg)}85%,100%{transform:rotate(0)}}@keyframes fxHit{50%{transform:translateY(3px)}}@keyframes fxUp{to{transform:translateY(-112px) scale(1.6);filter:drop-shadow(0 0 14px #ffd95a)}}@keyframes fxQk{0%,100%{transform:none}20%{transform:translateX(-7px) rotate(-7deg)}40%{transform:translateX(7px) rotate(7deg)}60%{transform:translateX(-5px)}80%{transform:translateX(5px)}}
@keyframes fxPc{to{transform:translate(var(--x),var(--y)) rotate(var(--r));opacity:0}}@keyframes fxSm{0%{opacity:0;transform:translateY(40px) scale(.6)}35%{opacity:1}100%{opacity:.75;transform:translateY(-6px) scale(1.05)}}
@media (max-height:560px){#fxPop{padding-top:6px}#fxPop .st.g{--h:120px!important;height:150px!important}#fxPop .rw{max-height:42vh}}`;
let fxCur=null;
function fxClose(){const f=fxCur;if(!f)return;fxCur=null;f.T.forEach(clearTimeout);document.removeEventListener('keydown',f.key,true);f.el.remove();if(f.back&&f.back.isConnected)try{f.back.focus({preventScroll:true})}catch(_){}}
/* o：t 種類（box／rf）、html 內容、steps [[毫秒,函式]]、end 直接跳到結果、auto 結果出來幾毫秒後自動關、btns 結果畫面的按鈕 */
function fxShow(o){fxClose();const el=document.createElement('div');el.id='fxPop';el.setAttribute('role','dialog');el.setAttribute('aria-modal','true');el.setAttribute('aria-label',o.label);
  el.innerHTML=`<style>${FXCSS}</style>${o.html}<button type="button" class="no" data-f="no">以後不播動畫</button><div class="fxb"><span style="display:flex;gap:8px"><span class="xb" style="display:flex;gap:8px"></span><button type="button" data-f="skip">跳過動畫</button></span></div>`;
  const f={el,T:[],done:0,back:document.activeElement};fxCur=f;const $f=q=>el.querySelector(q);
  const fin=()=>{if(f.done||fxCur!==f)return;f.done=1;f.T.forEach(clearTimeout);f.T=[];el.classList.add('end');o.end($f,el);$f('[data-f=skip]').textContent='關閉';(o.btns||[]).forEach(([n,fn])=>{const b=document.createElement('button');b.type='button';b.textContent=n;b.onclick=()=>{fxClose();fn()};$f('.xb').append(b)});if(o.auto)f.T.push(setTimeout(()=>{if(fxCur===f)fxClose()},o.auto))};
  f.key=e=>{if(e.key==='Escape'){e.preventDefault();e.stopPropagation();f.done?fxClose():fin()}};document.addEventListener('keydown',f.key,true);
  el.addEventListener('click',e=>{e.stopPropagation();const b=e.target.closest('button');const k=b&&b.dataset.f;if(b&&!k)return;if(k==='no'){(ROOT.ui.noFx=ROOT.ui.noFx||{})[o.t]=1;dirty=true;save();fxClose();toast('以後直接顯示結果，要再看動畫可以在同一頁勾回來');renderTab();return}if(f.done){if(k||!e.target.closest('.rw'))fxClose()}else if(k==='skip')fin()});
  document.body.append(el);$f('[data-f=skip]').focus({preventScroll:true});
  const go=()=>{if(fxCur!==f||f.done)return;for(const [ms,fn] of o.steps)f.T.push(setTimeout(()=>fn($f,el),ms));f.T.push(setTimeout(fin,o.len))};
  if(matchMedia('(prefers-reduced-motion:reduce)').matches){fin();return}
  /* 圖先載好再開始，最多等 1.5 秒 */
  Promise.race([Promise.all([...el.querySelectorAll('img')].map(i=>i.decode?i.decode().catch(()=>{}):0)),new Promise(r=>setTimeout(r,1500))]).then(go)}
const fxSpark=(box,n,x,y,r,cs)=>{for(let i=0;i<n;i++){const s=document.createElement('span'),a=Math.random()*6.283,d=r*(.5+Math.random()*.6);s.className='sp';s.style.cssText=`left:${x};top:${y};--x:${Math.cos(a)*d}px;--y:${Math.sin(a)*d-r*.25}px;--t:${.45+Math.random()*.5}s;background:${cs[i%cs.length]}`;box.append(s);setTimeout(()=>s.remove(),1000)}};
const FXG=['#ffe27a','#fff','#ffb52e'];
/* 開禮盒：L=[[代碼,數量,機率%]]。光色照機率：2% 以下金、5% 以下紫、8% 以下藍、其他白 */
const fxRar=p=>p<=2?3:p<=5?2:p<=8?1:0,FXRN=['一般','少見','稀有','超稀有'];
function fxGift(q,L){L=L.slice().sort((a,b)=>L.length>6?a[2]-b[2]:b[2]-a[2]);/* 種類多時稀有的排最上面 */const left=qHave('xmasbox'),gap=Math.min(120,1100/L.length);
  const h=`<div class="st g" style="width:min(340px,92vw);height:240px;--h:190px"><div class="fl"></div><img class="gb gb0" src="img/gb0.webp" alt="" style="height:calc(var(--h)*.79)"><img class="gb gb1 hide" src="img/gb1.webp" alt=""><img class="gb gb2 hide" src="img/gb2.webp" alt=""><img class="gb gb3 hide" src="img/gb3.webp" alt="" style="height:calc(var(--h)*.79)"></div>
   <div class="ttl">&nbsp;</div><div class="rw">${L.map(([k,n,p],i)=>`<div class="rc r${fxRar(p)}" style="--x:${((L.length-1)/2-i)*30%160}px">${k==='coin'?'<i>🪙</i>':`<img src="${icoSrc(k)}" alt="">`}${k==='coin'?'商城幣':esc(ITEMS[k].n)}<b>×${fmt(n)}</b><span style="font-size:11px;color:#cfc8e6">${FXRN[fxRar(p)]}</span></div>`).join('')}</div>`;
  const only=($f,n)=>{for(let i=0;i<4;i++)$f('.gb'+i).classList.toggle('hide',i!==n)};
  const end=$f=>{only($f,3);const t=$f('.ttl');t.className='ttl ok';t.textContent=q>1?`打開 ${fmt(q)} 個聖誕禮盒`:'得到獎勵！'};
  const steps=[[0,$f=>$f('.gb0').classList.add('go')],[650,($f)=>{only($f,1);$f('.gb1').classList.add('go');$f('.fl').classList.add('go');fxSpark($f('.st'),22,'50%','45%',150,FXG)}],[1000,$f=>{only($f,2);$f('.gb2').classList.add('go')}]];
  L.forEach((x,i)=>steps.push([1050+i*gap,($f,el)=>{const c=el.querySelectorAll('.rc')[i];c.classList.add('go');if(L.length>8)c.scrollIntoView({block:'nearest'});if(fxRar(x[2])===3)fxSpark($f('.st'),14,'50%','60%',140,FXG)}]));
  const go=n=>()=>{xmOpen(n);renderTab()};
  fxShow({t:'box',label:'打開聖誕禮盒',html:h,steps,len:1050+L.length*gap+500,end,btns:left?[['再開 1 個',go(1)],...(left>1?[[`全開（${fmt(left)}）`,go(left)]]:[])]:[]})}
/* 精煉：o={r 結果 ok 成功／dn 退級／bk 碎掉／sv 有保護, k 裝備代碼, a 原本, b 結果, by 保護道具, ttl, sub, stay 不自動關} */
function fxRef(o){const wp=ITEMS[o.k]&&ITEMS[o.k].slot==='weapon',ic=icoSrc(o.k);
  const h=`<div class="st r" style="width:260px;height:300px"><img class="an an0" src="img/rf0.webp" alt=""><img class="an an1" src="img/${o.r==='bk'&&wp?'rf2':'rf1'}.webp" alt="" style="visibility:hidden"><img class="it" src="${ic}" alt=""><img class="hm" src="img/rfh.webp" alt=""><div class="fl" style="top:45%"></div></div><div class="ttl">&nbsp;</div><div class="sub">${esc(o.nm||ITEMS[o.k].n)}</div>`;
  const add=($f,x)=>$f('.st').insertAdjacentHTML('beforeend',x);
  const end=$f=>{const it=$f('.it'),t=$f('.ttl');$f('.hm').remove();t.textContent=o.ttl;t.className='ttl go '+o.r;if(o.sub)$f('.sub').textContent=o.sub;
    if(o.r==='ok'){$f('.an1').style.visibility='visible';it.classList.add('ok');$f('.fl').classList.add('go');fxSpark($f('.st'),26,'50%','45%',160,FXG);if(o.b!=null)add($f,`<span class="lv">+${o.b}</span>`)}
    else{if(o.r==='bk'){it.remove();if(wp){$f('.an0').style.visibility='hidden';$f('.an1').style.visibility='visible';add($f,'<img class="bk4" src="img/rf4.webp" alt="">')}else add($f,'<img class="sm" src="img/rf5.webp" alt="">');
        [['0 0,55% 0,40% 45%,0 60%',-70,-70,-160],['55% 0,100% 0,100% 40%,40% 45%',80,-80,140],['0 60%,40% 45%,50% 100%,0 100%',-90,50,-120],['40% 45%,100% 40%,100% 100%,50% 100%',90,60,180]].forEach(([c,x,y,r])=>add($f,`<img class="pc" src="${ic}" alt="" style="clip-path:polygon(${c});--x:${x}px;--y:${y}px;--r:${r}deg">`));fxSpark($f('.st'),14,'50%','48%',120,['#8d93a8','#5b6078','#c9cede'])}
      else if(o.r==='dn'){it.classList.add('dn');add($f,'<img class="sm" src="img/rf5.webp" alt="">');it.style.zIndex=2}
      else{it.classList.add('sv');add($f,`<div class="sv5"><img src="${icoSrc(o.by)}" alt=""></div>`);fxSpark($f('.st'),16,'50%','22%',110,['#8fd2ff','#fff','#4aa8ff'])}}};
  const hit=$f=>{const a=$f('.an0');a.classList.remove('go');void a.offsetWidth;a.classList.add('go');fxSpark($f('.st'),7,'50%','46%',75,FXG)};
  fxShow({t:'rf',label:'精煉',html:h,steps:[[0,$f=>$f('.hm').classList.add('go')],[255,hit],[555,hit],[855,hit]],len:920,end,auto:o.stay?0:1900})}
const fxRefTxt={'rfp1':'防爆卷','rfp2':'防爆卷','rfp3':'防爆卷',i6635:'鐵匠的祝福'};
"""
R("function xmOpen(q){",FX+"function xmOpen(q){")
R("const got={};for(let i=0;i<q;i++){const j=wpick(XM.L.map((x,i)=>[i,x[2]])),[k,n]=XM.L[j];got[k]=(got[k]||0)+n}","const got={},rar={};for(let i=0;i<q;i++){const j=wpick(XM.L.map((x,i)=>[i,x[2]])),[k,n,p]=XM.L[j];got[k]=(got[k]||0)+n;rar[k]=Math.min(rar[k]||100,p)}")
R("toast(q>1?`打開 ${fmt(q)} 個聖誕禮盒`:`得到 ${txt}`);dirty=true;save()}","dirty=true;save();if(fxOn('box'))fxGift(q,Object.keys(got).map(k=>[k,got[k],rar[k]]));else toast(q>1?`打開 ${fmt(q)} 個聖誕禮盒`:`得到 ${txt}`)}")
R("""${bx?'':'disabled'}>全部打開</button></div>
""","""${bx?'':'disabled'}>全部打開</button></div>
   ${fxChk('box','播放開禮盒動畫')}
""")
R("  if(el.dataset.a2==='rfsp'){","  if(el.dataset.a2==='fxtog'){(ROOT.ui.noFx=ROOT.ui.noFx||{})[el.dataset.k]=el.checked?0:1;dirty=true;save();return}\n  if(el.dataset.a2==='rfsp'){")
R("return crmBox()+box('精煉師',rfMassUI()+`","return crmBox()+box('精煉師',fxChk('rf','播放精煉動畫')+rfMassUI()+`")
R("if(k==='xmasbox')return'img/xbox.webp';","if(k==='xmasbox')return'img/xbox.webp';if(k==='rfp1'||k==='rfp2'||k==='rfp3')return'img/rfsc.webp';")
# 單次精煉
R("toast(fo?`精煉失敗，退 ${fo} 級`:`精煉失敗，${sp?'防爆卷':'祝福'}保住了`);dirty=true;save();return}","dirty=true;save();const b=Math.max(0,r-fo),by=sp||'i6635';if(!fxOn('rf'))toast(fo?`精煉失敗，退 ${fo} 級`:`精煉失敗，${sp?'防爆卷':'祝福'}保住了`);else if(fo)fxRef({r:'dn',k,nm:it0,ttl:`精煉失敗，降為 +${b}`});else fxRef({r:'sv',k,nm:it0,by,ttl:`${fxRefTxt[by]}保護了裝備`,sub:`精煉失敗，${it0} 沒有損壞，也沒有降級`});return}")
R("log('lvl',`精煉成功！${ITEMS[nk].n}`);toast(`精煉成功 +${r+1}`)}","log('lvl',`精煉成功！${ITEMS[nk].n}`);if(fxOn('rf'))fxRef({r:'ok',k,nm:it0,b:r+1,ttl:`+${r} → +${r+1} 精煉成功！`,sub:ITEMS[nk].n});else toast(`精煉成功 +${r+1}`)}")
R("碎掉了。`);toast('精煉失敗，裝備碎掉了')}","碎掉了。`);if(fxOn('rf'))fxRef({r:'bk',k,nm:it0,ttl:'裝備損壞',sub:`精煉失敗，${it0} 碎掉了`});else toast('精煉失敗，裝備碎掉了')}")
# 連續精煉到目標、批量精煉：播一次，直接看總結
R("  log(okN?'lvl':'warn',msg);toast(msg);dirty=true;save()}\nfunction massRefine","  log(okN?'lvl':'warn',msg);dirty=true;save();if(fxOn('rf')&&(okN||brk))fxRef({r:okN?'ok':'bk',k:k0,b:okN&&!brk?to:null,ttl:okN?(units>1?`成功 ${okN} 件${brk?`、損壞 ${brk} 件`:''}`:`+${refineOf(k0)} → +${to} 精煉成功！`):units>1?`${brk} 件裝備損壞`:'裝備損壞',sub:msg,stay:1});else toast(msg)}\nfunction massRefine")
R("  log(q.ok?'lvl':'warn',msg);toast(msg);dirty=true;save()}","  log(q.ok?'lvl':'warn',msg);dirty=true;save();if(fxOn('rf')&&(q.ok||q.brk))fxRef({r:q.ok?'ok':'bk',k:sel[0].k,nm:`批量精煉 ${sel.length} 種裝備`,ttl:q.ok?`成功 ${q.ok} 件${q.brk?`、損壞 ${q.brk} 件`:''}`:`${q.brk} 件裝備損壞`,sub:msg,stay:1});else toast(msg)}")
R("精煉成功！`);toast('精煉 +1 成功');dirty=true;save()}","精煉成功！`);dirty=true;save();if(fxOn('rf')){const r=refineOf(k);fxRef({r:'ok',k,b:r+1,ttl:`+${r} → +${r+1} 精煉成功！`,sub:ITEMS[nk].n})}else toast('精煉 +1 成功')}")
open(P,'w',encoding='utf8').write(s)
