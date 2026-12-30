# v619：掛機地圖清單不顯示沒有地圖的分類（副本 0）（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
a="i!==INSTMAP&&mapTier(i)===rbm);const RP=realPop()";assert s.count(a)==1
s=s.replace(a,"i!==INSTMAP&&mapTier(i)===rbm);if(!ms.length)return'';const RP=realPop()")
open(p,'w',encoding='utf8').write(s)
