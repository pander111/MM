# v607：四轉範圍技能真的打到旁邊的怪（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
# 1. 建立四轉技能時：範圍旗標照台版說明修正、條件式攻擊次數
rep("/* 地面持續型技能：照官方 Unit 的間隔和持續時間計算打擊次數 */\n","""/* v607：官方資料的範圍欄位和台版說明不同的：1＝台版寫範圍、0＝台版寫單一目標 */
const AOE4X={AG_RAIN_OF_CRYSTAL:1,EM_ELEMENTAL_BUSTER:1,SKE_STAR_BURST:1,SS_KUNAIKAITEN:1,SS_SHIMIRU:0};
/* v607：攻擊次數會變的範圍技（台版說明）。n＝這一下打到幾隻 */
const HITS4={IG_OVERSLASH:(L,n)=>n>=4?7:n>=2?5:3,HN_DOUBLEBOWLINGBASH:(L,n)=>Math.min(5,2+n),MT_AXE_STOMP:()=>{const w=W();return w&&w.two&&w.wc==='axe'?3:1},MT_MIGHTY_SMASH:()=>scV('SC_AXE_STOMP')?7:5};
const pileN4=t=>t&&t.id&&t.cur>0?Math.max(1,pileOf(t).length):1;
/* 地面持續型技能：照官方 Unit 的間隔和持續時間計算打擊次數 */
""")
rep("aoe=(dd.fl||[]).includes('Splash')||(db.fl||[]).includes('Splash')||d4a(dd.sa||db.sa,1)>0||db.tt==='Ground';","aoe=AOE4X[c]!=null?!!AOE4X[c]:(dd.fl||[]).includes('Splash')||(db.fl||[]).includes('Splash')||d4a(dd.sa||db.sa,1)>0||db.tt==='Ground';")
rep("const nh=L=>hAt(L)*(dot?ticks4(c,L):1);","const h4=HITS4[c],nh=(L,t)=>h4?h4(L,pileN4(t)):hAt(L)*(dot?ticks4(c,L):1);")
rep("hits:L=>c==='SHC_ETERNAL_SLASH'?Math.max(1,scV('SC_E_SLASH_COUNT')):nh(L),","hits:(L,t)=>c==='SHC_ETERNAL_SLASH'?Math.max(1,scV('SC_E_SLASH_COUNT')):nh(L,t),")
rep("if(aoe)o.aoe=1;","o.p4=1;if(h4)o.hitsN=h4;if(aoe)o.aoe=1;")
# 2. 追加攻擊抽成共用
a=s.index("    const fc=FOLLOW4[c];if(fc&&R4[fc]){const fdb");b=s.index("    if(c==='AG_DESTRUCTIVE_HURRICANE'&&buffLvC('AG_CLIMAX')===1",a)
s=s[:a]+"    {const tot=follow4(sk,L,t,d);if(tot>0){hitT(t,tot);const n=FOLLOW4[c]==='AG_ASTRAL_STRIKE_ATK'?ticks4(c,L):1;log('skill',`${sk.n} 追加攻擊${n>1?` ${n} 下`:''}，對 ${t.n} 造成 ${fmt(tot)} 點傷害。`)}}\n"+s[b:]
rep("function after4(sk,L,t,d){","""function follow4(sk,L,t,d){const c=sk.c,fc=FOLLOW4[c];if(!fc||!R4[fc])return 0;const fdb=DB4[fc]||DB4[c]||{};const n=fc==='AG_ASTRAL_STRIKE_ATK'?ticks4(c,L):1;const mag=(fdb.type||(DB4[c]||{}).type)==='Magic';let tot=0;
  for(let i=0;i<n&&t.cur-tot>0;i++){const m=r4f(fc,L,t,d)/100;if(mag)tot+=magDmg(d,t,m,fdb.ele||sk.ele||'無');else{const r=physDmg(d,t,m,fdb.ele||sk.ele);if(!r.miss)tot+=r.dmg}}
  return Math.round(tot*skaM(d,fc))}
/* v607：被波及的怪，追加攻擊、異常、烙印／噩夢等狀態都和主目標一樣算（狀態在傷害之後才給） */
function side4(sk,L,o,d){if(!(o.cur>0))return 0;mst4();const c=sk.c;scarAdd4(o);const hc=HC4[c];if(hc&&R()*100<hc[1](L))monSt(o,hc[0]);
  let v=follow4(sk,L,o,d);if(c==='AG_DESTRUCTIVE_HURRICANE'&&buffLvC('AG_CLIMAX')===1&&R4.AG_DESTRUCTIVE_HURRICANE_CLIMAX)v+=magDmg(d,o,r4f('AG_DESTRUCTIVE_HURRICANE_CLIMAX',L,o,d)/100,'風');
  if(v>0)hitT(o,v);if(o.cur>0)tst4(c,L,o);return v}
function after4(sk,L,t,d){""")
# 3. 目標狀態抽成共用
a=s.index("  if(t){const tt=ST4T[c];if(tt){if(Array.isArray(tt))tSet4");e="const te=ST4END[c];if(te&&t.sc4)delete t.sc4[te]}}\n";b=s.index(e,a)+len(e)
body=s[a:b]
s=s[:a]+"  if(t)tst4(c,L,t)}\n"+s[b:]
inner=body.strip();assert inner.startswith("if(t){") and inner.endswith("}}")
rep("/* 目標身上的四轉狀態讓受到的傷害增加（照 rAthena battle.cpp） */","function tst4(c,L,t){const db=DB4[c]||{},ms=Math.max(1000,d4a(db.d1,L)||d4a(db.d2,L)||10000),ms2=Math.max(1000,d4a(db.d2,L)||ms);\n  "+inner[len("if(t){"):-2]+"}\n/* 目標身上的四轉狀態讓受到的傷害增加（照 rAthena battle.cpp） */")
# 4. 波及
a=s.index("function aoeSplash(");b=s.index("    if(o.cur>0&&sk.freeze&&",a)
s=s[:a]+"""/* v607：技能是不是範圍技，實戰和說明的【範圍】標籤都看這裡（四轉以 sk.aoe 為準，不用再手動加進 AOE 名單） */
const isAoe=sk=>!!(sk.aoe||AOE.has(sk.c))&&!AOE_SINGLE.has(sk.c);
function aoeSplash(d,t,sk,L,kind,smul){if(!isAoe(sk)&&!(FOLLOW4[sk.c]&&sk.p4))return;let others=pileOf(t).filter(o=>o!==t);
  if(sk.p4&&sk.c!=='DK_SERVANT_W_PHANTOM'&&NEED4T[sk.c])others=others.filter(NEED4T[sk.c]);/* 烙印、鐵虎咆哮、死侍標記：只打得到有標記的 */
  if(!others.length)return;let tot=0,kill=0;const single=!isAoe(sk),n0=others.length+1;
  if(sk.c==='WH_GALESTORM'&&n0>=3)S.ap=Math.min(d.maxAp||0,(S.ap||0)+10);/* 台版：打到 3 個以上恢復 AP 10 */
  const opt={sure:sk.sure||buffOnC('SG_FUSION'),nodef:sk.nodef,vitdef:sk.vitdef,pure:sk.pure,nocard:sk.nocard,misc:sk.misc,def50:sk.def50,noEdp:EDPX.has(sk.c),lng:skLong(sk,L),hitP:HITP[sk.c]?HITP[sk.c](L):0,cc:sk.c,nc:sk.c,L,base:sk.base?((dd,tt)=>sk.base(L,dd,tt)):null};
  for(const o of others){let v=0;const sm=sk.p4?sk.mul(L)*sk.mulT(o,L):smul,hN=sk.hitsN?sk.hitsN(L,n0):0;if(single);else if(kind==='magic'){const h=sk.hitsAoe?sk.hitsAoe(L):hN||sk.hits(L,o);v=magHits(d,o,sk,L,sm,h)}else{const h=hN||(sk.hits?sk.hits(L,o):1);for(let i=0;i<h;i++){const r=physDmg(d,o,sk.mulAoe?sk.mulAoe(L):sm,sk.ele,sk.flat?sk.flat(L,d):0,opt);if(!r.miss)v+=r.dmg}}
    if(kind!=='magic')v=Math.round(v*skaM(d,sk.c));if(!single)hitT(o,v);tot+=v;if(sk.p4)tot+=side4(sk,L,o,d);
"""+s[b:]
rep("'TK_STORMKICK','SA_VOLCANO']);\nconst AOE_SINGLE","'TK_STORMKICK','SA_VOLCANO','AM_DEMONSTRATION','NJ_TATAMIGAESHI']);\nconst AOE_SINGLE")
# 5. 說明標籤：四轉也寫出範圍大小（照台版說明，沒寫的用官方資料）
rep("{const tag=(s,L)=>{const ao=(s.aoe||AOE.has(s.c))&&!AOE_SINGLE.has(s.c);if(!ao)return '　【單體】';","""const area4=(s,L)=>{const m=[...String(s.tw||'').matchAll(/(\\d+)\\s*[xX×]\\s*(\\d+)(?!\\d|%)/g)].map(x=>+x[1]===+x[2]?+x[1]:0).filter(Boolean),M=s.max||1,db=DB4[s.c]||{},i=Math.min(M,Math.max(1,L))-1;
 if(s.c==='NW_THE_VIGILANTE_AT_NIGHT'&&m.length===2*M)return m[2*i+(gunT()==='gatling'?0:1)];if(s.c==='SH_HOWLING_OF_CHUL_HO'&&m.length===2*M)return m[2*i+(SLC('SH_COMMUNE_WITH_CHUL_HO')?1:0)];
 if(m.length&&m.every(x=>x===m[0]))return m[0];if(M>1&&m.length>=M&&m.length<2*M)return m[m.length-M+i];const sa=Math.abs(d4a(db.sa,L)||0);return sa?2*sa+1:m.length?m[0]:0};
{const tag=(s,L)=>{const ao=isAoe(s)||s.gc;if(!ao)return '　【單體】';if(s.c==='AG_STORM_CANNON')return '　【範圍：前方直線】';if(s.p4){const n=area4(s,L),w={Self:'自身周圍',Ground:'指定地點'}[(DB4[s.c]||{}).tt]||'目標周圍';return n?`　【範圍：${w} ${n}×${n} 格】`:'　【範圍】'}""")
open(p,'w',encoding='utf8').write(s)
