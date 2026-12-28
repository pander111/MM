# v608：條件式攻擊次數補齊、自動念咒／追擊的範圍（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
rep("MT_MIGHTY_SMASH:()=>scV('SC_AXE_STOMP')?7:5};","""MT_MIGHTY_SMASH:()=>scV('SC_AXE_STOMP')?7:5,
 /* v608：其他次數會變的招式（台版說明） */
 BO_EXPLOSIVE_POWDER:()=>scV('SC_RESEARCHREPORT')?5:3,BO_MAYHEMIC_THORNS:()=>scV('SC_RESEARCHREPORT')?4:3,ABC_CHASING_BREAK:()=>scV('SC_CHASING')?7:5,ABC_CHASING_SHOT:()=>scV('SC_CHASING')?3:2,ABC_FRENZY_SHOT:(L,n,t)=>t&&t.id&&R()*100<5*L?3:2,
 ABC_ABYSS_SQUARE:(L,n,t)=>ticks4('ABC_ABYSS_SQUARE',L)*(t&&t.id&&(t.dist||0)<=3?2:1),SHC_SAVAGE_IMPACT:(L,n,t)=>cloak4(t)?5:3,
 NW_THE_VIGILANTE_AT_NIGHT:()=>gunT()==='gatling'?7:4,NW_SPIRAL_SHOOTING:()=>gunT()==='grenade'?2:1,NW_MAGAZINE_FOR_ONE:()=>gunT()==='gatling'?10:6,
 SOA_TALISMAN_OF_FOUR_BEARING_GOD:()=>scV('SC_T_FIFTH_GOD')?7:scV('SC_T_FOURTH_GOD')?5:scV('SC_T_THIRD_GOD')?4:scV('SC_T_SECOND_GOD')?3:scV('SC_T_FIRST_GOD')?2:1,
 IQ_THIRD_FLAME_BOMB:()=>Math.min(3,Math.max(1,Math.ceil((S.spheres||0)/5))),SKE_ALL_IN_THE_SKY:(L,n,t)=>t&&(t.race==='人形'||t.race==='惡魔')?3:1,AG_CRYSTAL_IMPACT:()=>buffLvC('AG_CLIMAX')===2?2:1};
/* 偽裝強化：遊戲沒有隱身狀態，學了就當作每隻新的怪第一下是從隱身出手（官方：攻擊後隱身解除） */
const cloak4=t=>!!(t&&t.id&&SLC('GC_CLOAKINGEXCEED')>0&&!(t.dmgBy||{})[CUR]);""")
rep("nh=(L,t)=>h4?h4(L,pileN4(t)):","nh=(L,t)=>h4?(v=>{if(t&&t.id)t.h4=[c,v];return v})(h4(L,pileN4(t),t)):")
rep("hN=sk.hitsN?sk.hitsN(L,n0):0","hN=sk.hitsN?(t.h4&&t.h4[0]===sk.c?t.h4[1]:sk.hitsN(L,n0,t)):0")
rep("buffOnC('GC_CLOAKINGEXCEED')||scV('SC_CLOAKINGEXCEED')?650:550","cloak4(t)?650:550")
rep("const n=fc==='AG_ASTRAL_STRIKE_ATK'?ticks4(c,L):1;const mag","const n=fc==='AG_ASTRAL_STRIKE_ATK'?ticks4(c,L):fc==='AG_CRIMSON_ARROW_ATK'&&buffLvC('AG_CLIMAX')?2:1;const mag")
# 自動念咒
a=s.index("  if(s.k==='magic'){const n=s.hits(L);for(let i=0;i<n;i++)v+=magDmg(d,t,s.mul(L),s.ele)}");b=s.index("  else if(s.k==='heal'){const h=healAmt(d,L,{j:CUR})",a)
s=s[:a]+"""  /* v608：自動念咒也算對目標的倍率（四轉、對狀態加成）、技能傷害 +%，範圍技會波及旁邊的怪 */
  const m0=s.k==='magic'||s.k==='atk'?(s.mulD?s.mulD(L,d,t):s.mul(L))*(s.mulT?s.mulT(t,L):1):0;
  if(s.k==='magic'){const n=s.hits(L,t);for(let i=0;i<n;i++)v+=magDmg(d,t,m0*skaM(d,s.c),s.ele)}
  else if(s.k==='atk'){const n=s.hits?s.hits(L,t):1;for(let i=0;i<n;i++){const r=physDmg(d,t,m0,s.ele,s.flat?s.flat(L,d):0,{sure:s.sure,nodef:s.nodef,nc:s.c});if(!r.miss)v+=r.dmg}v=Math.round(v*skaM(d,s.c))}
"""+s[b:]
rep("log('skill',`${why}自動施放 ${s.n} Lv ${L}，對 ${t.n} 造成 ${v} 點傷害。`)}","log('skill',`${why}自動施放 ${s.n} Lv ${L}，對 ${t.n} 造成 ${v} 點傷害。`);aoeSplash(d,t,s,L,s.k,m0)}")
# 普攻追擊
a=s.index("  if((L=buffLvC('DK_SERVANTWEAPON'))&&(S.svb||0)>0");b=s.index("  if(buffOnC('DK_CHARGINGPIERCE')&&wcls()==='spear')S.cp4",a)
s=s[:a]+"""  if((L=buffLvC('DK_SERVANTWEAPON'))&&(S.svb||0)>0&&R()*100<5*L){S.svb--;procHit4(d,t,`死侍武器（剩 ${S.svb} 把）`,o=>{let v=0;const m=r4f('DK_SERVANTWEAPON_ATK',L,o,d)/100*skaM(d,'DK_SERVANTWEAPON');for(let i=0;i<3;i++){const r=physDmg(d,o,m,undefined,0,{lng:false,cc:'DK_SERVANTWEAPON_ATK',L});if(!r.miss)v+=r.dmg}return v})}
  if((L=buffLvC('ABC_FROM_THE_ABYSS'))&&(S.abb||0)>0&&t.cur>0&&R()<.25){S.abb--;procHit4(d,t,`來自深淵（剩 ${S.abb} 顆）`,o=>{let v=0;const m=r4f('ABC_FROM_THE_ABYSS_ATK',L,o,d)/100*skaM(d,'ABC_FROM_THE_ABYSS');for(let i=0;i<5;i++)v+=magDmg(d,o,m,(DB4.ABC_FROM_THE_ABYSS_ATK||{}).ele||'無');return v})}
"""+s[b:]
a=s.index("  if((L=buffLvC('NW_AUTO_FIRING_LAUNCHER'))");b=s.index("\n",a)
s=s[:a]+"  if(L=buffLvC('NW_AUTO_FIRING_LAUNCHER'))for(const [c,ch] of [['NW_BASIC_GRENADE',5+L],['NW_HASTY_FIRE_IN_THE_HOLE',[0,0,3,5,7][L-1]||0],['NW_GRENADES_DROPPING',L>=5?3:0]])if(t.cur>0&&SLC(c)&&R()*100<ch)autoCast(d,t,c,SLC(c),'自動射擊發射器：')}"+s[b:]
rep("/* 普通攻擊時的四轉觸發效果 */","""/* v608：普攻觸發的範圍追擊（台版：目標和附近 9×9 格） */
function procHit4(d,t,nm,f){const others=pileOf(t).filter(o=>o!==t);const v=f(t);if(v>0)hitT(t,v);let tot=0,kill=0;for(const o of others){const x=f(o);if(x>0)hitT(o,x);tot+=x;if(o.cur<=0){kill++;winExtra(d,o)}}
  log('skill',`${nm}追擊 ${t.n}，造成 ${fmt(v)} 點傷害${others.length?`；波及另外 ${others.length} 隻，共 ${fmt(tot)} 點${kill?`，擊倒 ${kill} 隻`:''}`:''}。`)}
/* 普通攻擊時的四轉觸發效果 */""")
rep("普通攻擊時 ${5+L}% 機率自動發射初階手榴彈`","普通攻擊時 ${5+L}% 機率自動發射初階手榴彈${L>=3?`、${[3,5,7][L-3]}% 洞中急火`:''}${L>=5?'、3% 落空手榴彈':''}（用學會的等級）`",s.count("普通攻擊時 ${5+L}% 機率自動發射初階手榴彈`"))
rep("['TR_MUSICAL_INTERLUDE','TR_JAWAII_SERENADE','TR_PRON_MARCH'].includes(s.c))s.pw=1","['TR_MUSICAL_INTERLUDE','TR_JAWAII_SERENADE','TR_PRON_MARCH','SOA_SOUL_OF_HEAVEN_AND_EARTH'].includes(s.c))s.pw=1")
# 依武器無視防禦（台版說明）
rep("const AREA=__RD.AREA;\n","""for(const [c,g] of [['NW_THE_VIGILANTE_AT_NIGHT','gatling'],['NW_ONLY_ONE_BULLET','revolver']])for(const id of SKBY[c]||[])if(SK[id])Object.defineProperty(SK[id],'nodef',{get:()=>gunT()===g?1:0,configurable:true});
const AREA=__RD.AREA;
""")
open(p,'w',encoding='utf8').write(s)
