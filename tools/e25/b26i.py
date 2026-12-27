# v606：忍者符咒的倍率加成寫清楚（傷害公式拆成「基本＋幾張符」，技能說明寫目前幾張符、加了多少）。只改 index.html 的顯示，傷害不變；不能重跑兩次
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
rep("m0=s.mul,d0=s.d;s.mul=function","m0=s.mul,d0=s.d;s.chm={e,v,h,m0:L=>m0.call(s,L)};s.mul=function")
rep("MATK +${v}%（最多 10 張）`}}","MATK +${v}%（最多 10 張）${chmTxt(s,a[0])}`}}\n"
"/* v606：目前幾張符、每下加多少。上面的倍率已經含符 */function chmTxt(s,L){const {e,v,h,m0}=s.chm,x=charmOf(),n=x&&x.ele===e?x.n:0,p=y=>fmt1(y*100)+'%',ph=(s.hits?s.hits(L,{}):1)>1?'每下':'';return n?`；目前 ${n} 張${e}符，上面的倍率已經加進去（${ph}基本 ${p(m0(L))}＋${e}符 ${p(v*n/100/h)}）`:`；目前身上沒有${e}符，沒有加成`}")
rep("× 技能倍率 ${fmt1(P1(mul))}%`;\n    x(`${el}屬性魔法傷害`","× 技能倍率 ${fmt1(P1(mul))}%`;\n    if(sk.chm){const c=sk.chm,o=charmOf(),n=o&&o.ele===c.e?o.n:0,b=c.m0(L);base+=n?`<br>　（基本 ${fmt1(P1(b))}% ＋ ${c.e}符 ${n} 張 ${fmt1(P1(mul-b))}%）`:`<br>　（身上沒有${c.e}符；10 張時是 ${fmt1(P1(b+c.v/10/c.h))}%）`}\n    x(`${el}屬性魔法傷害`")
open(p,'w',encoding='utf8').write(s)
