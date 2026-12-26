# v603：吸氣攻、全氣注入實作；自動施放的技能全部可以個別關閉（cfg.autoSk）。改 index.html、data/db3.js，不能重跑兩次
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def cut(a,b,new):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# ---- 資源技能
cut("function careRes(d){","const iaMate=",r"""/* v603 會自己施放的技能：每一招都能關（cfg.autoSk[代碼]={on,pct}）。吸氣、吸氣攻預設關閉。
   新增會自動施放的技能：加進 AUTOS，施放的地方用 SLA(代碼) 取等級（關掉時是 0），不要用 SLC */
const AUTOS=[['CH_SOULCOLLECT','氣彈少於 5 顆時，一次蓄滿'],['MO_CALLSPIRITS','氣彈沒滿時，一次蓄 1 顆'],['MO_ABSORBSPIRITS','用掉身上全部氣彈，每顆回 7 SP；至少隔 5 秒才放一次',20],['SR_ASSIMILATEPOWER','用掉身上全部氣彈，每顆回 1% Max SP；會狂蓄氣時先蓄滿再吸',50],['PF_HPCONVERSION','HP 高於 50% 時，把 10% Max HP 換成 SP',30],['GS_GLITTERING','硬幣少於 10 枚時'],
  ['MO_CHAINCOMBO','六合拳之後自動接'],['MO_COMBOFINISH','連環全身掌之後自動接'],['CH_TIGERFIST','猛龍誇強之後自動接'],['CH_CHAINCRUSH','猛龍誇強或伏虎拳之後自動接'],['CH_PALMSTRIKE','爆氣中，猛龍誇強之後自動接'],
  ['TK_READYSTORM','普通攻擊打中時自動接迴旋踢'],['TK_READYDOWN','普通攻擊打中時自動接砸踢'],['TK_READYTURN','普通攻擊打中時自動接轉身踢'],['TK_READYCOUNTER','普通攻擊打中時自動接還擊'],['TK_JUMPKICK','落法閃開攻擊後自動接'],
  ['MO_BODYRELOCATION','離怪物太遠時，瞬間移動過去'],['NJ_SHADOWJUMP','離怪物太遠時，瞬間移動過去'],['TF_BACKSLIDING','用遠距離武器被貼身時，往後拉開'],
  ['AL_RUWACH','怪物躲起來時揭穿'],['HT_DETECTING','怪物躲起來時揭穿'],['MG_SIGHT','怪物躲起來時揭穿'],
  ['NV_TRICKDEAD','HP 低於逃生設定時躲避'],['TF_HIDING','HP 低於逃生設定時躲避'],['AS_CLOAKING','HP 低於逃生設定時躲避'],['ST_CHASEWALK','HP 低於逃生設定時躲避'],
  ['ALL_RESURRECTION','隊友倒下時'],['PR_REDEMPTIO','2 位以上隊友倒下時；自己會剩 1 HP、SP 0']];
const AUTOD=Object.fromEntries(AUTOS.map(x=>[x[0],{on:x[0]!=='MO_ABSORBSPIRITS'&&x[0]!=='SR_ASSIMILATEPOWER',pct:x[2]}]));
const asO=c=>{const o=(C().autoSk||{})[c]||{},f=AUTOD[c]||{on:true};return {on:o.on==null?f.on:!!o.on,pct:o.pct==null?f.pct:o.pct}};
const SLA=c=>asO(c).on?SLC(c):0;
const sphCap=()=>5+buffLvC('SR_RAISINGDRAGON');/* 狂蓄氣、全氣注入的上限：5 顆，潛龍昇天每級 +1 */
function autoUI(){const c=C(),A=AUTOS.filter(x=>SLC(x[0]));if(!A.length)return '';const m=c.autoSk||(c.autoSk={});
  return `<b>自動施放的技能</b>${A.map(([k,t,p])=>{m[k]=asO(k);if(p==null)delete m[k].pct;return `<div class="row">${cC(`autoSk.${k}.on`,`<b>${hsk(k).n}</b>`)}${p==null?'':`<label class="chk">SP 低於 ${cN(`autoSk.${k}.pct`,56)}% 時施放</label>`}<span class="note">${t}</span></div>`}).join('')}<div class="note">這些技能學會後會自己施放，不想用就取消勾選。</div>`}
function careRes(d){const mute=hasS('silence'),cap=sphCap(),low=k=>S.sp<d.maxSp*asO(k).pct/100,cdOk=k=>!(S.cdU&&S.cdU[k]>S.clock),setCd=(k,ms)=>{S.cdU=S.cdU||{};S.cdU[k]=S.clock+ms};
  const zen=()=>{S.sp-=20;S.spheres=Math.max(S.spheres||0,cap);log('skill',`狂蓄氣，一次蓄滿 ${S.spheres} 顆氣彈。`);return true};
  /* 吸氣攻：每顆 1% Max SP（台版說明沒寫比例，照 rAthena，和玩家實測 15 顆 ≒ 15% 一致），冷卻 5 秒 */
  if(SLA('SR_ASSIMILATEPOWER')&&low('SR_ASSIMILATEPOWER')&&!mute&&cdOk('SR_ASSIMILATEPOWER')){const cost=spc({c:'SR_ASSIMILATEPOWER',sp:()=>10},1),n=S.spheres||0,g=x=>Math.floor(d.maxSp*x/100);
    if(SLA('CH_SOULCOLLECT')&&n<cap&&S.sp>=20+cost&&g(cap-n)>20&&g(cap)>cost)return zen();
    if(n>0&&S.sp>=cost&&g(n)>cost){const v=g(n);S.sp=Math.min(d.maxSp,S.sp-cost+v);S.spheres=0;skAbon('SR_ASSIMILATEPOWER');setCd('SR_ASSIMILATEPOWER',Math.max(0,5000+((d.E.cdSk||{}).SR_ASSIMILATEPOWER||0)));log('skill',`吸氣攻，吸收 ${n} 顆氣彈回復 ${v} SP。`);return true}}
  if(SLA('CH_SOULCOLLECT')&&(S.spheres||0)<5&&S.sp>=20&&!mute)return zen();
  {const hL=SLA('PF_HPCONVERSION');if(hL&&low('PF_HPCONVERSION')&&S.hp>d.maxHp*.5){const h=Math.floor(d.maxHp*.1);S.hp-=h;const g=Math.floor(h*hL/10);S.sp=Math.min(d.maxSp,S.sp+g);log('skill',`生命轉換：用 ${h} HP 換到 ${g} SP。`);return true}}
  const sL=SLA('MO_CALLSPIRITS');if(sL&&(S.spheres||0)<sL&&S.sp>=8&&!mute){S.sp-=8;S.spheres=(S.spheres||0)+1;log('skill',`蓄氣（氣彈 ${S.spheres} 顆）。`);return true}
  if(SLA('MO_ABSORBSPIRITS')&&(S.spheres||0)>0&&low('MO_ABSORBSPIRITS')&&!mute&&cdOk('MO_ABSORBSPIRITS')){const n=S.spheres,g=7*n,cost=spc({c:'MO_ABSORBSPIRITS',sp:()=>5},1);if(S.sp>=cost&&g>cost){S.sp=Math.min(d.maxSp,S.sp-cost+g);S.spheres=0;setCd('MO_ABSORBSPIRITS',5000);log('skill',`吸氣，吸收 ${n} 顆氣彈回復 ${g} SP。`);return true}}
  const gL=SLA('GS_GLITTERING');if(gL&&(S.coins||0)<10&&S.sp>=2){S.sp-=2;if(R()*100<50+5*gL){S.coins=(S.coins||0)+1;log('skill',`裝滿硬幣（硬幣 ${S.coins} 枚）。`)}return true}
  return false}
""")
# ---- 全氣注入：把自己的氣彈全部給一個隊友
cut("    if(sk.pvel){","    if(sk.kitrans){",r"""    /* 全氣注入：要有 5 顆以上才放；優先給武僧系。對方自己也開著全氣注入時不給，不然兩個人會互相灌個不停 */
    if(sk.pvel){const had=S.spheres||0;if(had<5)continue;const J=mates.filter(j=>{const o=ROOT.chars[j];return buffTo(b,o)&&(o.spheres||0)<5&&!(SKBY.SR_POWERVELOCITY||[]).some(i=>((o.cfg.buffs||{})[i]||{}).on)}),mk=j=>['monk','sura'].includes(bjobO(ROOT.chars[j]))?0:1;J.sort((x,y)=>mk(x)-mk(y));const j=J[0];if(j==null)continue;
      const o=ROOT.chars[j],n0=o.spheres||0,mx=withChar(j,sphCap);S.sp-=cost;S.spheres=0;o.spheres=Math.min(mx,n0+had);log('skill',`全氣注入：把自己的 ${had} 顆氣彈全部給 ${o.name}（他現在 ${o.spheres} 顆）。`);return true}
""")
# ---- 其他自動施放的地方改看開關
R("if(SLC('AL_RUWACH')&&S.sp>=10","if(SLA('AL_RUWACH')&&S.sp>=10")
R("if(SLC('HT_DETECTING')&&SLC('HT_FALCON')&&S.sp>=8)","if(SLA('HT_DETECTING')&&SLC('HT_FALCON')&&S.sp>=8)")
R("if(SLC('MG_SIGHT')&&S.sp>=10","if(SLA('MG_SIGHT')&&S.sp>=10")
R("S.job==='novice'&&SLC('NV_TRICKDEAD')?['裝死',0]:SLC('ST_CHASEWALK')&&S.sp>=10?['追蹤隱匿',10]:SLC('AS_CLOAKING')&&S.sp>=15?['偽裝',15]:SLC('TF_HIDING')","S.job==='novice'&&SLA('NV_TRICKDEAD')?['裝死',0]:SLA('ST_CHASEWALK')&&S.sp>=10?['追蹤隱匿',10]:SLA('AS_CLOAKING')&&S.sp>=15?['偽裝',15]:SLA('TF_HIDING')")
R("if(!acted&&SLC('TF_BACKSLIDING')&&goal>=4","if(!acted&&SLA('TF_BACKSLIDING')&&goal>=4")
R("const gc=SLC('MO_BODYRELOCATION')&&","const gc=SLA('MO_BODYRELOCATION')&&")
R(":SLC('NJ_SHADOWJUMP')&&S.sp>=10?['影子跳躍'",":SLA('NJ_SHADOWJUMP')&&S.sp>=10?['影子跳躍'")
R("const cL=SLC('MO_CHAINCOMBO')","const cL=SLA('MO_CHAINCOMBO')")
R("const fL=SLC('MO_COMBOFINISH');if(fL&&t.cur>0","const fL=SLA('MO_COMBOFINISH');if(fL&&t.cur>0")
R("const tL=SLC('CH_TIGERFIST'),cL2=SLC('CH_CHAINCRUSH'),pL=SLC('CH_PALMSTRIKE');\n","const tL=SLA('CH_TIGERFIST'),cL2=SLA('CH_CHAINCRUSH'),pL=SLA('CH_PALMSTRIKE');\n")
R("for(const [rd,kc,rate] of K){if(!SLC(rd))continue;","for(const [rd,kc,rate] of K){if(!SLA(rd))continue;")
R("const L=SLC('TK_JUMPKICK');const sp=L?[70","const L=SLA('TK_JUMPKICK');const sp=L?[70")
R("const rdL=SLC('PR_REDEMPTIO')","const rdL=SLA('PR_REDEMPTIO')")
R("const rL=SLC('ALL_RESURRECTION');if(rL&&S.sp>=60)for","const rL=SLA('ALL_RESURRECTION');if(rL&&S.sp>=60)for")
# ---- 設定畫面、同步
R("    <b>回復技能</b>${healUI()}\n","    <b>回復技能</b>${healUI()}\n    ${autoUI()}\n")
R("'掛機技能':['atk.rules','buffs','healSk']","'掛機技能':['atk.rules','buffs','healSk','autoSk']")
# ---- 說明
W='在「掛機設定 → 掛機技能 → 自動施放的技能」'
R("MO_ABSORBSPIRITS:{k:'passive',fd:()=>'SP 低於 20% 時，把身上的氣彈吸收回 SP（每顆 7 SP）'}","MO_ABSORBSPIRITS:{k:'passive',fd:()=>'吸氣：吸收身上全部氣彈，每顆回復 7 SP；SP 5。預設不會自動施放，要用請"+W+"打勾，並設定 SP 低於幾 % 時施放'}")
R("SR_ASSIMILATEPOWER:{k:'passive',fd:()=>'吸氣攻：吸收周圍的氣彈回復 SP（本遊戲用吸氣代替）'}","SR_ASSIMILATEPOWER:{k:'passive',fd:()=>'吸氣攻：吸收身上全部氣彈，每顆回復 1% Max SP（潛龍昇天 Lv10＋狂蓄氣 15 顆＝15%）；SP 10、冷卻 5 秒。不會拿走隊友的氣彈。預設不會自動施放，要用請"+W+"打勾，並設定 SP 低於幾 % 時施放'}")
R("fd:()=>'全氣注入：隊伍裡的武僧／修羅氣彈少於 5 顆時，把他補到 5 顆，自己的氣彈全部用掉（在「輔助技能」勾「也幫隊友放」）'","fd:()=>'全氣注入：把自己的氣彈全部給 1 位隊友。自己有 5 顆以上、隊友少於 5 顆時施放，優先給武僧系；對方最多 5 顆，有潛龍昇天時每級再 +1（在「輔助技能」勾「也幫隊友放」，可以選對象）'")
R("CH_SOULCOLLECT:{k:'passive',fd:()=>'氣彈不足 5 顆時，一次蓄滿 5 顆（SP 20）'}","CH_SOULCOLLECT:{k:'passive',fd:()=>'狂蓄氣：氣彈不足 5 顆時自動施放，一次蓄滿 5 顆；有潛龍昇天時每級再多 1 顆（Lv10 共 15 顆）；SP 20'}")
R("自動施放，不用設定：SP 低於 30%、HP 高於 50% 時","自動施放：SP 低於 30%（可以改）、HP 高於 50% 時")
R("可以多蓄 ${L} 顆氣彈、攻擊速度提升","狂蓄氣、點穴－球、全氣注入的氣彈上限多 ${L} 顆，攻擊速度提升")
open(P,'w',encoding='utf8').write(s)
# ---- 技能資料的台版說明
P='/home/claude/mm/data/db3.js';s=open(P,encoding='utf8').read()
R('"n":"吸氣攻","d":""','"n":"吸氣攻","d":"主動。消耗SP10，吸收自己和附近5x5格內的所有氣球體並恢復SP。"')
R('"n":"全氣注入","d":""','"n":"全氣注入","d":"主動。消耗SP50，把自己持有的氣球體全部都給1個目標。"')
open(P,'w',encoding='utf8').write(s)
