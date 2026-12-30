# v621：星際專注徽章補進四轉裝備兌換員（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("const T4L=[...PICK.tk,","""/* v621：六種星際徽章只有「專注」是後來加製作時才補的道具，漏放進兌換清單 */
{const i=GD.items.i490134,n='四轉裝備兌換員（兌換券）、工匠 → 星座之塔兌換';if(i){i.ser='星際徽章';i.d=String(i.d||'').replace(/來源：.*$/m,'來源：'+n);i.src=n}}
const T4L=['i490134',...PICK.tk,""")
open(p,'w',encoding='utf8').write(s)
s=open(p,encoding='utf8').read()
rep("const T4L=['i490134',...PICK.tk,","const T4L=[...PICK.tk,")
rep("&&!ISG_GLW.includes(k)).filter((k,i,a)=>a.indexOf(k)===i);\n","&&!ISG_GLW.includes(k)).filter((k,i,a)=>a.indexOf(k)===i);\nif(GD.items.i490134&&!T4L.includes('i490134'))T4L.splice(T4L.indexOf('i490133')+1,0,'i490134');\n")
open(p,'w',encoding='utf8').write(s)
