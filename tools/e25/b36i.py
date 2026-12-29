# v616：固定詠唱（十六夜、聖典、與狼共舞…）、四轉坐騎、博愛治癒、天龍氣息、爆氣散彈（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
FP="fp=1-Math.min(100,(E.fctP||0)+((E.fctSk||{})[s.c]||0))/100,fa=(E.fctA||0)+((E.fctSkA||{})[s.c]||0)"
rep(FP,"fz=fctZero(),fp=fz?0:fctR(s,E),fa=fz?0:(E.fctA||0)+((E.fctSkA||{})[s.c]||0)",2)
rep("const castT=(s,L,d)=>{","""/* v616：固定詠唱。十六夜＝全部歸零；技能給的「固定詠唱 -%」彼此不疊加，也不和裝備的疊加，取最高的 */
const fctZero=()=>buffOnC('KO_IZAYOI');
const fctBuf=s=>{let v=0,L;if(L=buffLvC('AB_SECRAMENT'))v=Math.max(v,10*L);if(L=buffLvC('WM_DANCE_WITH_WUG'))v=Math.max(v,20+10*L);if(L=buffLvC('WA_SWING_DANCE'))v=Math.max(v,6*L);
  const h=(SKBY.RL_HEAT_BARREL||[]).find(buffOn);if(h)v=Math.max(v,S.buffs[h].fct||0);if(String(s.c).startsWith('WL_')&&(L=SLC('WL_RADIUS')))v=Math.max(v,5+5*L);return v};
const fctR=(s,E)=>1-Math.min(100,Math.max((E.fctP||0)+((E.fctSk||{})[s.c]||0),fctBuf(s)))/100;
const castT=(s,L,d)=>{""")
rep("""${vr>0?`：變動 ${f(vr)}＋固定 ${f(fx)}`:'，只剩固定詠唱'}""","""${fx<=0?'：只有變動詠唱':vr>0?`：變動 ${f(vr)}＋固定 ${f(fx)}`:'，只剩固定詠唱'}""")
rep("eff:L=>({matk:25*L,castP:50}),fd:L=>`十六夜：MATK +${25*L}，詠唱時間 −50%；","eff:L=>({matk:Math.floor((S.jlv||1)/2)*L,castP:50}),fd:L=>`十六夜：固定詠唱消失、變動詠唱 −50%，MATK +${Math.floor((S.jlv||1)/2)*L}（Job Lv ÷ 2 × 技能等級）；")
rep("eff:L=>({castP:10*L}),fd:L=>`聖典：詠唱時間 −${10*L}%`","fd:L=>`聖典：固定詠唱 −${10*L}%（和其他固定詠唱 −% 取最高的）`")
rep("dur:()=>120,eff:L=>({aspdP:5*L}),fd:L=>`與狼共舞：全隊攻擊速度 +${5*L}%`","dur:L=>30*L,eff:L=>({longP:L}),fd:L=>`與狼共舞：全隊固定詠唱 −${20+10*L}%（和其他固定詠唱 −% 取最高的）、遠距離物理傷害 +${L}%`")
rep("eff:L=>({aspdP:5*L,fctP:6*L}),fd:L=>`搖擺舞：全隊攻擊速度 +${5*L}%、固定詠唱 −${6*L}%`","eff:L=>({aspdP:5*L}),fd:L=>`搖擺舞：全隊攻擊速度 +${5*L}%、固定詠唱 −${6*L}%（和其他固定詠唱 −% 取最高的）`")
rep("if(id)S.buffs[id].eff={atkP:(6+2*L)*n,aspdP:L,hit:-(25+5*L)}","if(id){S.buffs[id].eff={atkP:(6+2*L)*n,aspdA:L,hit:-(25+5*L)};S.buffs[id].fct=5*n}")
rep("ATK +(${6+2*L}×硬幣數)%、攻擊速度提升、HIT","ATK +(${6+2*L}×硬幣數)%、固定詠唱 −(5×硬幣數)%、ASPD +${L}、HIT")
rep("fd:L=>`半徑擴大：魔法射程 +${L}`","fd:L=>`半徑擴大：咒術士魔法射程 +${L}、固定詠唱 −${5+5*L}%`")
rep("dur:()=>60,fd:L=>`終極念力：60 秒內幽靈屬性魔法傷害 +${40*L}%`","dur:()=>60,eff:L=>({castP:10*L}),fd:L=>`終極念力：60 秒內幽靈屬性魔法傷害 +${40*L}%、所有技能變動詠唱 −${10*L}%，聖靈召喚、心靈爆破、念力連擊、靈魂爆炸、白色監獄、靈魂連擊 SP 消耗 −${10*L}%`")
rep("castP:L>=3?7:5}),fd:L=>`精靈靈魂：MATK +${10*L}、詠唱時間 −${L>=3?7:5}%","castP:[5,5,7,7,10][L-1]||10}),fd:L=>`精靈靈魂：MATK +${10*L}、變動詠唱 −${[5,5,7,7,10][L-1]||10}%")
rep("PR_SUFFRAGIUM:{k:'buff',sp:()=>8,dur:()=>10,","PR_SUFFRAGIUM:{k:'buff',sp:()=>8,dur:()=>60,")
rep("%；持續 10 秒；SP 8`","%；持續 60 秒；SP 8`")
rep("const spc=(sk,L)=>","const TKI6=new Set(['MG_SOULSTRIKE','MG_NAPALMBEAT','HW_NAPALMVULCAN','WL_SOULEXPANSION','WL_WHITEIMPRISON','AG_SOUL_VC_STRIKE']);/* v616：終極念力 SP -10%/級 */\nconst spc=(sk,L)=>")
rep("*(sk.c==='AL_HOLYLIGHT'&&buffOnC('SL_PRIEST')?5:1)*(sk.es&&","*(sk.c==='AL_HOLYLIGHT'&&buffOnC('SL_PRIEST')?5:1)*(sk.es&&".replace("*(sk.es&&","*(TKI6.has(sk.c)?1-.1*buffLvC('WL_TELEKINESIS_INTENSE'):1)*(sk.es&&"))
# 四轉坐騎
rep("const heroMount=()=>S.job==='rune_knight'&&SLC('RK_DRAGONTRAINING')?'dragon':S.job==='ranger'&&SLC('RA_WUGRIDER')?'warg':S.job==='mechanic'&&SLC('NC_MADOLICENCE')?'mado':","/* v616：四轉看它的三轉本職 */const job3=j=>JOBS[j]&&JOBS[j].four?PARENT[j]:j;\nconst heroMount=()=>job3(S.job)==='rune_knight'&&SLC('RK_DRAGONTRAINING')?'dragon':job3(S.job)==='ranger'&&SLC('RA_WUGRIDER')?'warg':job3(S.job)==='mechanic'&&madoOn()?'mado':")
# 天龍氣息：台版公告 217959：MHP 25%、MSP 50%
rep("r += (L * d.maxSp * 7) / 100;","r += (L * (d.maxSp * 50 / 100) * 7) / 100;")
rep("r += (L * d.maxSp * 5) / 100;","r += (L * (d.maxSp * 50 / 100) * 5) / 100;")
# 爆氣散彈：爆氣每級 +200%（地雷震標記 +300%）
rep("mul:L=>LVM(1000+350*L,150)*","mul:L=>LVM(200*SLC('MO_EXPLOSIONSPIRITS')+350*L,150)*")
rep("((1500+550*L)/120)/((1000+350*L)/150)","((300*SLC('MO_EXPLOSIONSPIRITS')+550*L)/120)/((200*SLC('MO_EXPLOSIONSPIRITS')+350*L)/150)")
rep("fd:L=>`爆氣散彈：周圍 ATK ${1000+350*L}% × Base Lv/150；地雷震之後 ${1500+550*L}% × Base Lv/120`","fd:L=>{const f=SLC('MO_EXPLOSIONSPIRITS');return `爆氣散彈：周圍 ATK (${350*L} + 爆氣等級 ${f}×200)% × Base Lv/150；地雷震之後 (${550*L} + 爆氣等級 ${f}×300)% × Base Lv/120`}")
# 博愛治癒：治癒術恢復量 +10/25/30/35/40%
rep("const all=k=>go(k,(L,sk)=>{const v=heal4V(k,L,d);rows.forEach(r=>add(r,v));log('skill',`施放 ${sk.n}，${rows.length>1?'全隊':''}恢復 ${fmt(v)} HP。`)});","const all=k=>go(k,(L,sk)=>{let t=0;rows.forEach(r=>{const v=k==='CD_DILECTIO_HEAL'?healAmt(d,Math.max(1,SL('heal')),{j:r[0],sk:k,mul:(1+DILP[L-1]/100)*(1+(d.hplus||0)/100)}):heal4V(k,L,d);t+=v;add(r,v)});log('skill',`施放 ${sk.n}，${rows.length>1?'全隊每人':''}恢復約 ${fmt(Math.round(t/rows.length))} HP。`)});")
rep("function hiHeal(d,cap,self){","/* v616：博愛治癒＝治癒術恢復量再 +%（台版說明） */const DILP=[10,25,30,35,40];\nfunction hiHeal(d,cap,self){")
rep("時，全隊恢復 [(Base Lv + INT)/5] × 30 HP'},\n CD_MEDIALE","時，全隊恢復「治癒術」恢復量的 '+(100+[10,25,30,35,40][L-1])+'%（H.PLUS 另外加）'},\n CD_MEDIALE")
open(p,'w',encoding='utf8').write(s)
