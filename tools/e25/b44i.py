# v624：娛樂加 21 點、大老二（b44.js、b44.css 放進 index.html，不能重跑兩次）
import os
d=os.path.dirname(os.path.abspath(__file__));p=d+'/../../index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rd=lambda f:open(d+'/'+f,encoding='utf8').read()
rep('.buffbar{display:flex;gap:5px;',rd('b44.css')+'.buffbar{display:flex;gap:5px;')
rep('麻將欠款','牌桌欠款',s.count('麻將欠款'))
rep('function funView(){const F=fun(),bet=F.bet,c=C();setTimeout(funMount,0);',rd('b44.js')+'function funView(){const F=fun(),bet=F.bet,c=C();setTimeout(funMount,0);setTimeout(b2Mount,0);')
rep("   card('台灣麻將（16 張）',","   bjCard(bets)+b2Card()+\n   card('台灣麻將（16 張）',")
rep("if(mb){mjClick(mb);return}const b=e.target","if(mb){mjClick(mb);return}const jb=e.target.closest('[data-bj]');if(jb){bjClick(jb.dataset.bj);return}const tb=e.target.closest('[data-b2]');if(tb){b2Click(tb);return}const b=e.target")
open(p,'w',encoding='utf8').write(s)
