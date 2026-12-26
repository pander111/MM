# v601：高階治癒術等所有回復技能都列在「回復技能」、各自開關和設 HP%；修正治癒術永遠先放、其他補血技能輪不到。只改 index.html，不能重跑兩次
import re
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def cut(a,b,new):  # 從 a 開始到 b 之前整段換掉
  global s
  assert s.count(a)==1,(s.count(a),a[:80]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# ---- 裝備「○○技能治癒量 +%」以前沒有接上
R("    case'bSkillUseSP':{","    case'bSkillHeal':{const o=sub('skHealA');o[a[0]]=(o[a[0]]||0)+v;return}\n    case'bSkillUseSP':{")
R("  else if(k==='spSkA')for(const c in v)","  else if(k==='skHealA')for(const c in v)o.push(`${GD.skn[c]||c} 治癒量 ${v[c]>=0?'+':''}${v[c]}%`);\n  else if(k==='spSkA')for(const c in v)")
R("const b=(d.E.healP||0)+(o.j!=null?","const b=(d.E.healP||0)+((d.E.skHealA||{})[o.sk||'AL_HEAL']||0)+(o.j!=null?")
# ---- 主程式
cut("/* 修復、點穴－快、單人時的高階治癒術／鮪魚肚肉 */","/* 惡魔火焰還在燒的時候",r"""/* v601 回復技能：每一招各自開關、各自的 HP%（cfg.healSk.m[代碼]；沒設過的照治癒術的設定，聖光治癒預設 50%）。
   順序：聖光治癒 → 兩人以上要補用全隊技能 → 單補（修復、高階治癒術、鮪魚肚肉、點穴－快）→ 治癒術 */
const HEALS=['CD_REPARATIO','AB_CHEAL','CD_DILECTIO_HEAL','SH_KI_SUL_WATER_SPRAYING','NC_REPAIR','AB_HIGHNESSHEAL','SU_TUNABELLY','SR_GENTLETOUCH_CURE'];
const HEALX=['CR_SLIMPITCHER','AM_POTIONPITCHER','NV_FIRSTAID'];
const HSP={AB_HIGHNESSHEAL:[70,100,130,160,190],AB_CHEAL:[200,220,240],SU_TUNABELLY:[20,30,40,50,60],SR_GENTLETOUCH_CURE:[40,50,60,70,80],NC_REPAIR:[25,30,35,40,45],CR_SLIMPITCHER:[30],AM_POTIONPITCHER:[1],NV_FIRSTAID:[3]};
const hsk=c=>{const id=(SKBY[c]||[]).find(i=>SL(i))||(SKBY[c]||[])[0];return SK[id]};
const hsO=c=>{const h=C().healSk,m=(h.m||{})[c]||{};return {on:m.on==null?!!h.on:!!m.on,pct:m.pct==null?(c==='CD_REPARATIO'?Math.min(50,h.pct):h.pct):m.pct}};
const hsOn=c=>SLC(c)>0&&hsO(c).on,hsP=c=>hsO(c).pct/100;
const hsCost=(c,L)=>{const a=HSP[c];return spc(a?{c,sp:()=>a[Math.min(L,a.length)-1]}:hsk(c),L)};
const hsCd=(c,L)=>{const k=hsk(c);return k&&k.cd?cdT(k,L):0};
/* cap：只補 HP 低於這個 % 的人；self：自己的 HP 低於設定時才放 */
function hiHeal(d,cap,self){if(hasS('silence')||incap())return false;const ks=HEALS.filter(hsOn);if(!ks.length)return false;const c=C();
  const js=partyOn()&&inParty(CUR)&&c.partySupport?P().members.filter(j=>j===CUR||(ROOT.chars[j]&&ROOT.chars[j].hp>0&&ROOT.chars[j].cfg.map===c.map)):[CUR];
  const rows=js.map(j=>{const o=j===CUR?S:ROOT.chars[j],m=j===CUR?d.maxHp:withChar(j,()=>D().maxHp);return [j,o,m,o.hp/m]}).filter(r=>r[1].hp>0).sort((a,b)=>a[3]-b[3]);
  const low=k=>{const p=Math.min(hsP(k),(cap||100)/100),L=rows.filter(r=>r[3]<p&&r[3]<1);return self?(L.some(r=>r[0]===CUR)?L:[]):L};
  const one=k=>{const L=low(k);return self?L.find(r=>r[0]===CUR):L[0]};
  const nm=j=>j===CUR?'自己':ROOT.chars[j].name,add=(r,v)=>{r[1].hp=Math.min(r[2],r[1].hp+Math.max(0,v))};
  const go=(k,fn)=>{if(!ks.includes(k)||(S.cdU&&S.cdU[k]>S.clock))return false;const sk=hsk(k),L=SLC(k),cost=hsCost(k,L);if(S.sp<cost)return false;
    if(sk.heal4){if(sk.ap&&(S.ap||0)<sk.ap(L))return false;const miss=skItemMiss(sk,L);if(miss){skItemWarn(sk,miss[0]);return false}skItemUse(sk,L)}
    if(fn(L,sk)===false)return false;S.sp-=cost;if(sk.heal4)apUse(sk,L);skAbon(k);const cd=hsCd(k,L);if(cd>0){S.cdU=S.cdU||{};S.cdU[k]=S.clock+cd}return true};
  const all=k=>go(k,(L,sk)=>{const v=heal4V(k,L,d);rows.forEach(r=>add(r,v));log('skill',`施放 ${sk.n}，${rows.length>1?'全隊':''}恢復 ${fmt(v)} HP。`)});
  let r;
  if((r=one('CD_REPARATIO'))&&go('CD_REPARATIO',(L,sk)=>{add(r,r[2]);log('skill',`對 ${nm(r[0])} 施放 ${sk.n}，HP 全部補滿。`)}))return true;
  /* 燦爛聖光：台版說明「根據治癒量和隊員數量而增加」；數字照 rAthena，每位隊員 +2.5% */
  if(low('AB_CHEAL').length>1&&go('AB_CHEAL',()=>{const L=Math.max(1,SL('heal')),n=rows.length;let t=0;rows.forEach(x=>{const v=healAmt(d,L,{j:x[0],sk:'AB_CHEAL',mul:1+n*.025});t+=v;add(x,v)});log('skill',`燦爛聖光！全隊每人恢復約 ${fmt(Math.round(t/n))} HP。`)}))return true;
  for(const k of ['CD_DILECTIO_HEAL','SH_KI_SUL_WATER_SPRAYING'])if(low(k).length>1&&all(k))return true;
  {const L=low('NC_REPAIR'),x=(self?L.filter(q=>q[0]===CUR):L).find(q=>q[0]===CUR?madoOn():withChar(q[0],()=>madoOn()));
    if(x&&go('NC_REPAIR',l=>{const it=l<=2?'i12392':l<=4?'i12393':'i12394';if(!(S.inv[it]>0)){skItemWarn({n:'修復'},it);return false}useI(it,1);if(!S.inv[it])delete S.inv[it];const v=Math.floor(x[2]*[4,7,13,17,23][l-1]/100);add(x,v);log('skill',`對 ${nm(x[0])} 施放 修復 Lv ${l}，恢復 ${fmt(v)} HP（消耗 ${ITEMS[it].n}）。`)}))return true}
  /* 高階治癒術：台版說明「根據治癒術等級、基本等級和 INT」，倍率 200%～320% */
  if((r=one('AB_HIGHNESSHEAL'))&&go('AB_HIGHNESSHEAL',L=>{const v=healAmt(d,Math.max(1,SL('heal')),{j:r[0],sk:'AB_HIGHNESSHEAL',mul:(17+3*L)/10});add(r,v);log('skill',`對 ${nm(r[0])} 施放 高階治癒術 Lv ${L}，恢復 ${fmt(v)} HP。`)}))return true;
  if((r=one('SU_TUNABELLY'))&&go('SU_TUNABELLY',L=>{const v=Math.floor(r[2]*(2*L-1)*10/100);add(r,v);log('skill',`對 ${nm(r[0])} 施放 鮪魚肚肉，恢復 ${fmt(v)} HP。`)}))return true;
  if((r=one('SR_GENTLETOUCH_CURE'))&&go('SR_GENTLETOUCH_CURE',L=>{const v=120*L+Math.floor(r[2]*L/100);add(r,v);log('skill',`對 ${nm(r[0])} 施放 點穴－快 Lv ${L}，恢復 ${fmt(v)} HP。`)}))return true;
  /* 只有一個人要補、又不能用治癒術時，才用全隊技能 */
  if(!(c.healSk.on&&SL('heal')&&S.sp>=spc(SK.heal,SL('heal'))))for(const k of ['CD_DILECTIO_HEAL','SH_KI_SUL_WATER_SPRAYING'])if(low(k).length&&all(k))return true;
  return false}
/* 掛機設定的「回復技能」清單 */
function healUI(){const c=C(),h=c.healSk,row=(p,n,note)=>`<div class="row">${cC(p+'.on',`<b>${n}</b>`)}<label class="chk">HP 低於 ${cN(p+'.pct',56)}% 時施放</label><span class="note">${note}</span></div>`;
  const NT={CD_REPARATIO:'一個人補滿',AB_CHEAL:'兩人以上要補時，全隊一起補',CD_DILECTIO_HEAL:'全隊一起補',SH_KI_SUL_WATER_SPRAYING:'全隊一起補',NC_REPAIR:'要騎魔導機甲，消耗補血丹',AB_HIGHNESSHEAL:'補 HP 最低的一個人',SU_TUNABELLY:'補 HP 最低的一個人',SR_GENTLETOUCH_CURE:'補 HP 最低的一個人',CR_SLIMPITCHER:'組隊時全隊一起補，消耗纖細藥水',AM_POTIONPITCHER:'組隊時才會丟，消耗藥水；會治癒術時不用',NV_FIRSTAID:'補 5 HP；會治癒術時不用'};
  const f=k=>{const m=h.m||(h.m={}),o=hsO(k);m[k]={on:o.on,pct:o.pct};const L=SLC(k),cd=hsCd(k,L);return row('healSk.m.'+k,`${hsk(k).n} Lv ${L}`,`SP ${hsCost(k,L)}${cd>=1000?`・冷卻 ${fmt1(cd/1000)} 秒`:''}・${NT[k]}`)};
  const A=HEALS.filter(k=>SLC(k)),X=HEALX.filter(k=>SLC(k)&&!(SL('heal')&&k!=='CR_SLIMPITCHER')),hL=SL('heal');
  if(!A.length&&!X.length&&!hL)return '<div class="note">沒有已學會的回復技能。</div>';
  return A.map(f).join('')+(hL?row('healSk',`治癒術 Lv ${hL}`,`SP ${spc(SK.heal,hL)}・${A.length?'上面的在冷卻、SP 不夠或沒勾時用':'補一個人'}`):'')+X.map(f).join('')+(A.length?'<div class="note">由上往下判斷，每次用第一個可以放的。想省 SP 就把貴的取消勾選，或把 HP% 調低，留到危急時才放。</div>':'')}
""")
# 舊的 heal4 由 hiHeal 取代
cut("function heal4(d,js){","/* ----- 召喚：ABR","")
# ---- 呼叫的地方
R("if(c.healSk.on&&!hasS('silence')&&j3Heal(d,[CUR])){","if(hiHeal(d,0,1)){")
cut("  if(!acted&&!sil&&c.healSk.on&&!SL('heal')&&SLC('NV_FIRSTAID')","  if(!acted&&!sil&&c.healSk.on&&SL('heal')&&","  if(!acted&&!sil&&hiHeal(d,0,1)){acted=true;el=1000}\n")
R("  if(!acted&&!sil&&c.healSk.on&&j3Heal(d,[CUR])){acted=true;el=1000}\n","  if(!acted&&!sil&&!SL('heal')&&hsOn('NV_FIRSTAID')&&S.sp>=3&&S.hp<d.maxHp*hsP('NV_FIRSTAID')){S.sp-=3;S.hp=Math.min(d.maxHp,S.hp+5);log('skill','緊急治療，恢復 5 HP。');acted=true;el=1000}\n")
R("function healMates(d,cap){const c=C();","function healMates(d,cap){const c=C();if(partyOn()&&inParty(CUR)&&c.partySupport&&hiHeal(d,cap))return true;")
cut("  if(c.healSk.on&&!hasS('silence')&&mates.length&&j3Heal(d,mates))return true;","  {const sL2=SLC('CR_SLIMPITCHER')","  if(hiHeal(d))return true;\n")
i=s.index("  {const sL2=SLC('CR_SLIMPITCHER')");j=s.index("  if(c.healSk.on&&SL('heal')){const L=SL('heal'),cost=spc(SK.heal,L);\n    if(S.sp>=cost)for(const j of mates)",i);b=s[i:j]
b=b.replace("if(sL2&&c.healSk.on)","if(sL2&&hsOn('CR_SLIMPITCHER'))").replace("c.healSk.pct/100","hsP('CR_SLIMPITCHER')",1).replace("if(c.healSk.on&&!SL('heal')&&SLC('AM_POTIONPITCHER'))","if(!SL('heal')&&hsOn('AM_POTIONPITCHER'))").replace("c.healSk.pct/100","hsP('AM_POTIONPITCHER')",1)
assert 'healSk' not in b,b
s=s[:i]+b+s[j:]
# ---- 畫面
cut("${SL('heal')?`<div class=\"row\">${cC('healSk.on','治癒術')}","\n    <div class=\"note\">判斷順序：逃生","${healUI()}")
# ---- 技能說明
cut(" AB_CHEAL:{k:'passive',cheal:1","\n"," AB_CHEAL:{k:'passive',cheal:1,fd:L=>`燦爛聖光：隊伍裡有兩人以上 HP 低於設定時，全隊一起補（治癒術的量，每位隊員再 +2.5%）；SP ${[200,220,240][L-1]}、冷卻 2 秒（在「掛機設定 → 技能 → 回復技能」開關）`},")
cut(" AB_HIGHNESSHEAL:{k:'passive',hheal:1","\n"," AB_HIGHNESSHEAL:{k:'passive',hheal:1,fd:L=>`高階治癒術：補一個人，治癒術的量（看你學的治癒術等級）× ${170+30*L}%；SP ${[70,100,130,160,190][L-1]}、冷卻 3 秒（在「掛機設定 → 技能 → 回復技能」開關）`},")
R("聖光治癒：隊伍裡有人 HP 低於 50% 時，把他的 HP 一次補滿（用「回復技能」的設定）","聖光治癒：有人 HP 低於設定（預設 50%）時，把他的 HP 一次補滿（在「回復技能」設定）")
assert 'j3Heal' not in s and 'heal4(' not in s
open(P,'w',encoding='utf8').write(s)
