# v615：可以雙手拿武器的職業統一用 dualJob()（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
rep("(job2(S.job)==='assassin'||S.job==='kagerou'||S.job==='oboro')","dualJob()",3)
rep("const job2=j=>JOBS[j]&&JOBS[j].tier===4?JOBS[j].p3:j;","const job2=j=>JOBS[j]&&JOBS[j].tier===4?JOBS[j].p3:j;\n/* v615：雙手拿武器：刺客系全部；忍者系三轉起（日影、月影、流浪、疾風） */const dualJob=()=>['assassin','t_assassin'].includes(job2(S.job))||S.job!=='ninja'&&job2(S.job)==='ninja';\nconst dualItem=it=>!!it&&it.t==='eq'&&it.slot==='weapon'&&!it.two&&['dagger','sword','axe'].includes(it.wc)&&canWield(it);\n")
rep("canWield(it)&&dualJob()&&it.slot==='weapon'&&!it.two&&['dagger','sword','axe'].includes(it.wc)?","dualJob()&&dualItem(it)?")
rep("if(!it||!(S.inv[k]>0)||!dualJob()||W()&&W().two)","if(!it||!(S.inv[k]>0)||!dualJob()||!dualItem(it)||W()&&W().two)")
rep("（日影忍者／月影忍者可以雙手拿短劍）","（日影／月影／流浪／疾風忍者可以雙手拿短劍）")
open(p,'w',encoding='utf8').write(s)
