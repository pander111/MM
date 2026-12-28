# v612：加成道具自動續用，純輔助／等隊友／休息中也會用（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
L="if(c.boostAuto)for(const k in c.boostAuto)if(c.boostAuto[k]&&BOOSTI[k]&&(S.inv[k]||0)>0&&!boostOn(BOOSTI[k].k))useBoost(k);\n"
rep("function usePotions(d){\n  const c=C();"+L,"/* v612：step 和 fight 都會叫（以前只有自己在打怪時才續用，純輔助、等隊友引怪的角色永遠不會用） */\nfunction autoBoost(){const c=C();"+L.rstrip()+"}\nfunction usePotions(d){\n  const c=C();autoBoost();\n")
rep("  if(mode==='town')return townStep();\n  if(mode==='rest'){","  if(mode==='town')return townStep();\n  autoBoost();\n  if(mode==='rest'){")
rep("再用一次會重新計時（不會疊加時間）。負重","再用一次會重新計時（不會疊加時間）。「自動續用」要在掛機中才會用，效果結束後才用下一個。負重")
open(p,'w',encoding='utf8').write(s)
