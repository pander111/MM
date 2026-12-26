# v600：技能說明加「傷害公式」（用角色現在的能力逐項列出）；物理命中傷害照台版公告 218126 排除 24 招、說明寫清楚。只改 index.html，不能重跑兩次
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
# ---- 物理命中傷害
R("function physDmg(d,t,mul,ele,flat,opt){","""/* v600：不吃「物理命中傷害 +%」的物理技能（台版公告 218126 的清單） */
const NCX=new Set(['HT_LANDMINE','HT_BLASTMINE','HT_CLAYMORETRAP','HT_BLITZBEAT','CR_GRANDCROSS','PA_SACRIFICE','SN_FALCONASSAULT','NJ_ZENYNAGE','NJ_ISSEN','RK_DEATHBOUND','RA_WUGDASH','RA_WUGSTRIKE','RA_WUGBITE','GN_THORNS_TRAP','KO_MUCHANAGE','SR_TIGERCANNON','RK_DRAGONBREATH','RK_DRAGONBREATH_WATER','SO_SPELLFIST','DK_DRAGONIC_BREATH','HW_MAGICCRASHER','AB_DUPLELIGHT','RL_B_TRAP','IQ_THIRD_FLAME_BOMB']);
function physDmg(d,t,mul,ele,flat,opt){""")
R("else if(d.E.ncP&&!nocard)dmg*=","else if(d.E.ncP&&!nocard&&!NCX.has(opt.nc))dmg*=")
R("hitP:HITP[sk.c]?HITP[sk.c](L):0,cc:sk.c,L}","hitP:HITP[sk.c]?HITP[sk.c](L):0,cc:sk.c,nc:sk.c,L}")
R("hitP:HITP[sk.c]?HITP[sk.c](L):0})","hitP:HITP[sk.c]?HITP[sk.c](L):0,nc:sk.c})")
R("base:sk.base?((dd,tt)=>sk.base(L,dd,tt)):null,def50:sk.def50})","base:sk.base?((dd,tt)=>sk.base(L,dd,tt)):null,def50:sk.def50,nc:sk.c})")
R("{sure:s.sure,nodef:s.nodef}","{sure:s.sure,nodef:s.nodef,nc:s.c}")
R("const r=physDmg(d,t,1.5+.15*L);","const r=physDmg(d,t,1.5+.15*L,undefined,0,{nc:'AB_DUPLELIGHT'});")
R("命中（沒有爆擊）物理傷害 +${v}%","物理命中傷害 +${v}%（普攻和物理技能都算，沒爆擊時才有）")
NOTE="${/物理命中傷害/.test(%s.map(([x])=>enEff(x)).join())?'<div class=\"note\">※「物理命中傷害」：普通攻擊和物理技能都有效，該下沒有爆擊才會加；魔法和少數技能（職業頁的傷害公式會註明）不算。</div>':''}"
R("（${w}%）：${esc(enEff(x))}`).join('<br>')}</div></details>`).join('')}`;else if(s.w.length)","（${w}%）：${esc(enEff(x))}`).join('<br>')}"+NOTE%'g.w'+"</div></details>`).join('')}`;else if(s.w.length)")
R("${s.w.map(([x,w])=>`・<b>${esc(enName(x))}</b>（${w}%）：${esc(enEff(x))}`).join('<br>')}</div></details>`}","${s.w.map(([x,w])=>`・<b>${esc(enName(x))}</b>（${w}%）：${esc(enEff(x))}`).join('<br>')}"+NOTE%'s.w'+"</div></details>`}")
# ---- 特定技能倍率抽出來共用
X="(sk.c==='AS_SONICBLOW'&&SLC('AS_SONICACCEL')?1.1:1)*((sk.c==='AS_SONICBLOW'&&buffOnC('SL_ASSASIN'))||(sk.c==='CR_SHIELDBOOMERANG'&&buffOnC('SL_CRUSADER'))?2:1)"
R("*"+X+";if(sk.charge)","*skMulX(sk);if(sk.charge)")
# ---- 傷害公式
FX=r"""/* ===== v600 技能的傷害公式：用現在的能力算給玩家看。順序和 physDmg／magDmg 一樣，改傷害算法時這裡要一起改（tools/e25/fxt.js 會逐招比對） ===== */
const skMulX=sk=>__X__;
const FXT=()=>({...T4D,id:0,n:'假人',ele:'無1',race:'無形',size:'中',boss:false,mvp:false,def:0,vdef:0,mdef:0,smdef:0,res:0,mres:0,flee:0,luk:0,lv:S.lv,hp:1e9,cur:1e9,deb:{},fld:{},used:{},dmgBy:{},tries:{}});
const fxSpec=sk=>!!(sk.custom||sk.hamm||sk.zg||sk.issen||sk.gc||sk.tu||sk.coin||sk.souls||sk.soulsL||sk.misc||sk.def50||sk.eb4||sk.ef4||SPHC.has(sk.c)||sk.c==='CR_GRANDCROSS');
function fxCalc(sk,L){const d=D(),t=FXT(),E=d.E,h=Math.max(1,sk.hits?sk.hits(L,t):1),sa=skaM(d,sk.c),T=[];let v,base;const P1=x=>Math.round(x*1000)/10,x=(n,m)=>{if(Math.abs(m-1)>1e-9){T.push(`× ${n} ${fmt1(P1(m))}%`);v*=m}};
  if(sk.k==='magic'){const mul=sk.mul(L)*(sk.mulT?sk.mulT(t,L):1),mk=(d.matkMin+d.matkMax)/2,el=sk.ele||'無',me=1+((E.mEle||{})[el]||0)/100;v=mk*mul;base=`MATK ${fmt(d.matkMin)}～${fmt(d.matkMax)} × 技能倍率 ${fmt1(P1(mul))}%`;
    x(`${el}屬性魔法傷害`,me);x('對無形、中型、一般怪的魔法傷害',mModMul(d,t,el)/me);x('領域',zoneMul(el));x('S.MATK',1+(d.smatk||0)/100);x('這招的技能傷害',sa);x(`${el}屬性打無屬性`,eMul(el,t.ele));return{v,h,T,base,mul}}
  const el=sk.ele||d.wele,em=eMul(el,t.ele),mul=(sk.mulD?sk.mulD(L,d,t):sk.mul(L))*(sk.mulT?sk.mulT(t,L):1)*skMulX(sk),pure=sk.pure,nc=pure||sk.nocard,eK=(EDPX.has(sk.c)?1:edpK())*charmAtk(),ma=d.mastA||0,eA=Math.max(0,d.atk-d.sAtk-d.wAtk-ma),sz=sizeMul(d,t);
  const ek=eK>1?` × 武器和裝備 ATK 倍率 ${fmt1(P1(eK))}%`:'';
  if(sk.base){const b0=sk.base(L,d,t),all=d.wAtk+eA+d.sAtk,k=eK>1&&all>0?(d.sAtk+(d.wAtk+eA)*eK)/all:1;v=b0*k*em*mul;base=`這招專用的攻擊力 ${fmt(b0)}${k>1?` × ${fmt1(P1(k))}%`:''} × 技能倍率 ${fmt1(P1(mul))}%`}
  else{const w=d.wAtk-(pure?d.refA||0:0);v=((w*sz+eA)*eK*em+d.sAtk+(pure?0:ma))*mul;base=`〔（武器 ATK ${fmt(w)}${sz!==1?` × 武器對中型 ${fmt1(P1(sz))}%`:''} + 裝備 ATK ${fmt(eA)}）${ek}${em!==1?` × ${el}屬性打無屬性 ${fmt1(P1(em))}%`:''} + 素質 ATK ${fmt(d.sAtk)}${!pure&&ma?` + 熟練 ${fmt(ma)}`:''}〕 × 技能倍率 ${fmt1(P1(mul))}%`}
  if(E.atkP)x('ATK 加成',1+E.atkP/100);const lg=skLong(sk,L)!=null?skLong(sk,L):RANGED.has(wcls());
  if(!nc)x(lg?'遠距離物理傷害':'近距離物理傷害',1+((lg?E.longP:E.shortP)||0)/100);if(SLC('SM_AUTOBERSERK')&&S.hp<d.maxHp*.25)x('狂暴狀態',1.32);
  const f=(sk.flat?sk.flat(L,d):0)+(d.oref&&!pure?d.oref/2:0)+(buffOnC('LK_AURABLADE')?20*buffLvC('LK_AURABLADE'):0);if(f>=1){T.push(`+ 固定加值約 ${fmt(f)}`);v+=f}
  if(!nc)x('對無形、中型、一般怪的物理傷害',modMul(d,t));x('領域',zoneMul(el));x('P.ATK',1+(d.patk||0)/100);const nv=1+(!nc&&!NCX.has(sk.c)?(E.ncP||0):0)/100;x('物理命中傷害',nv);x('這招的技能傷害',sa);
  const cr=skCritP(sk.c,L,d,t);return{v,h,T,base,mul,phys:1,cr,cv:v/nv*skCritMul(d),cm:skCritMul(d),ncx:NCX.has(sk.c),nc,lg}}
const fmt1=n=>{const r=Math.round(n*10)/10;return r%1?fmt(r)+'.'+Math.round(r*10)%10:fmt(r)};
function fxBody(id){const sk=SK[id],L=Math.max(1,SL(id));if(fxSpec(sk))return '這招用的是特殊公式，不照一般的算法，請看上面的說明。'+(NCX.has(sk.c)?'<br>※ 不吃「物理命中傷害」。':'');
  let r;try{r=fxCalc(sk,L)}catch(e){r=null}if(!r||!(r.mul>0))return '現在的狀態算不出來（可能要先換武器、開啟需要的狀態或累積次數）。';
  return `<b>Lv ${L}，用你現在的能力計算${SL(id)?'':'（還沒學，先用 Lv 1 算）'}</b><br>每下 = ${r.base}${r.T.length?'<br>'+r.T.join('<br>'):''}<br><b>≈ 每下 ${fmt(r.v)}${r.h>1?`，${fmt(r.h)} 下合計 ${fmt(r.v*r.h)}`:''}</b>${r.cr>0?`<br>爆擊率約 ${fmt1(Math.min(100,r.cr))}%，爆擊時改乘爆擊 ${fmt1(r.cm*100)}%（不加物理命中傷害）≈ 每下 ${fmt(r.cv)}`:''}<br>${r.phys?`※ 算${r.lg?'遠':'近'}距離物理傷害；${r.ncx?'<b>不吃</b>「物理命中傷害」':r.nc?'不吃 % 的裝備傷害加成':'吃「物理命中傷害」（該下沒有爆擊時）'}。`:'※ 魔法傷害，不吃「物理命中傷害」、不會爆擊。'}<br>這是打「無屬性、無形、中型、沒有防禦的一般怪」的平均值。實際會再依怪物的${r.phys?' DEF、RES':' MDEF、MRES'}、屬性、種族、體型增減，隊友和怪物身上的狀態也沒有算進來。`}
panel.addEventListener('toggle',e=>{const id=e.target.dataset&&e.target.dataset.fx;if(!id||!SK[id])return;const o=ui.fxO||(ui.fxO={});if(e.target.open){o[id]=1;const b=e.target.querySelector('.fxB');if(b&&!b.innerHTML)b.innerHTML=fxBody(id)}else delete o[id]},true);
const fxBox=id=>{const s=SK[id];if(!s||s.ni||!(s.k==='atk'||s.k==='magic'))return '';const o=(ui.fxO||{})[id];return `<details data-fx="${id}" ${o?'open':''}><summary class="note">🔢 傷害公式</summary><div class="note fxB">${o?fxBody(id):''}</div></details>`};
""".replace('__X__',X)
R("panel.addEventListener('toggle',e=>{const r=e.target.dataset?.reg;",FX+"panel.addEventListener('toggle',e=>{const r=e.target.dataset?.reg;")
R("（目前 ${S.job===s.j?S.jlv:'—'}），不花技能點`:''}</div></div>`}).join('');","（目前 ${S.job===s.j?S.jlv:'—'}），不花技能點`:''}${fxBox(id)}</div></div>`}).join('');")
open(P,'w',encoding='utf8').write(s)
