# v613：浸透勁類效果改成台版（復興後）公式（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
rep("  if(opt.nodef&&opt.vitdef)dmg-=","  const dp=opt.def50||d.E.defRatio;/* v613：浸透勁、絕對貫穿、魔劍士 達納托斯的記憶卡片、破甲短錐（台版）：無視全部 DEF，裝備 ATK + 目標裝備 DEF ÷ 2 */\n  if(dp){if(opt.def50||!nocard)dmg+=hDef(t)/2*mul*em}\n  else if(opt.nodef&&opt.vitdef)dmg-=")
rep("  if(opt.def50)dmg=dmg*(t.def+(buffOnC('BD_ETERNALCHAOS')?0:t.vdef))/50;/* 浸透勁（官方前期）：× (DEF + VIT DEF) ÷ 50 */\n  else if(!opt.nodef){if(d.E.defRatio)dmg=dmg*(t.def+t.vdef)/100;else{const ig=","  if(!dp&&!opt.nodef){{const ig=")
rep("function physDmg(d,t,mul,ele,flat,opt){opt=opt||{};","/* v613：目標的裝備 DEF 數值。沒被改過就用原始值；被挑釁、破甲改過的從減傷 % 反推（最多算到 85%） */\nconst hDef=t=>{if(t.rdef!=null&&t.def===RDEFP(t.rdef))return Math.max(0,t.rdef);const p=clamp((t.def||0)/100,0,.85);return 4000*p/(9-10*p)};\nfunction physDmg(d,t,mul,ele,flat,opt){opt=opt||{};")
rep("o.push('無視防禦，對方防禦越高傷害越高')","o.push('無視全部 DEF，裝備 ATK 增加目標 DEF 的一半')")
rep("目標 DEF 越高傷害越高（無視並轉換防禦）；","在武器上賦予浸透勁效果：無視目標全部 DEF，並增加目標 DEF 一半的裝備 ATK（插多張不會疊加）；")
rep("d:L=>`ATK ${100*L}%（看目標 DEF）`","d:L=>`ATK ${100*L}%，必中；無視全部 DEF，裝備 ATK 增加目標 DEF 的一半；消耗氣彈 1 顆`")
rep("× (怪物 DEF + VIT DEF) ÷ 50，必中，怪物防禦越高越痛；","，必中，無視全部 DEF，裝備 ATK 增加目標 DEF 的一半；")
rep("RL_MASS_SPIRAL:{k:'atk',need:['gun'],rng:()=>9,nodef:1,","RL_MASS_SPIRAL:{k:'atk',need:['gun'],rng:()=>9,nodef:1,def50:1,")
rep("`絕對貫穿：無視防禦 ATK ${200*L}%，","`絕對貫穿：ATK ${200*L}%，無視全部 DEF、裝備 ATK 增加目標 DEF 的一半，")
rep("||sk.misc||sk.def50||","||sk.misc||")
open(p,'w',encoding='utf8').write(s)
