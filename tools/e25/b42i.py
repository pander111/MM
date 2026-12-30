# v622：粗暴者龍影鎧甲-LT 放進四轉裝備兌換員（只改 index.html，不能重跑兩次）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("if(GD.items.i490134&&!T4L.includes('i490134'))","""/* v622：和同系列、同改造材料的深淵湖水咆嘯鎧甲-LT 一致，也能用兌換券換；改造照舊 */
if(GD.items.i450357&&!T4L.includes('i450357')){const i=GD.items.i450357,n='四轉裝備兌換員（兌換券 200 張）、「附魔」分頁 → 裝備改造（+9 以上的粗暴者龍影鎧甲）';i.ser=GD.items.i450358.ser;i.d=String(i.d||'').replace(/來源：.*$/m,'來源：'+n);i.src=n;T4L.splice(T4L.indexOf('i450358')+1,0,'i450357')}
if(GD.items.i490134&&!T4L.includes('i490134'))""")
open(p,'w',encoding='utf8').write(s)
