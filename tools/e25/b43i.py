# v623：離線讀取加速：能力值快取改成每個角色分開作廢（只改 index.html，不能重跑兩次）
import os
p=os.path.dirname(os.path.abspath(__file__))+'/../../index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("let EBV=0;document.addEventListener(","""/* v623：EBV＝全部角色一起作廢；evB(角色)＝只作廢那個角色。兩個都只會增加，所以相加（EVN）沒變＝都沒變。
   以前隊友放一次輔助，12 個人的能力值全部重算，組隊離線特別慢 */
const _ecv=new WeakMap();let _evS=null,_evC=0;const evB=o=>{if(!o)return;const n=(_ecv.get(o)||0)+1;_ecv.set(o,n);if(o===_evS)_evC=n},EVN=()=>{if(_evS!==S){_evS=S;_evC=_ecv.get(S)||0}return EBV+_evC};
let EBV=0;document.addEventListener(""")
# 快取比對改看 EVN()
rep("if(c&&c.clk===S.clock&&c.ev===EBV)return c.v;if(c&&ebSame(c)){c.clk=S.clock;c.ev=EBV;return c.v}","const ev=EVN();if(c&&c.clk===S.clock&&c.ev===ev)return c.v;if(c&&ebSame(c)){c.clk=S.clock;c.ev=ev;return c.v}")
rep("c.q=ebSnap();c.clk=S.clock;c.ev=EBV;return c.v}","c.q=ebSnap();c.clk=S.clock;c.ev=ev;return c.v}")
rep("q:ebSnap(),clk:S.clock,ev:EBV}","q:ebSnap(),clk:S.clock,ev}")
rep("if(!m||m.ev!==EBV||m.sv!==SKV){m={ev:EBV,sv:SKV,","const ev=EVN();if(!m||m.ev!==ev||m.sv!==SKV){m={ev,sv:SKV,")
rep("function D(){const eb=EB();{const c=_dc.get(S);if(c&&c.eb===eb&&c.ev===EBV&&","function D(){const eb=EB(),ev=EVN();{const c=_dc.get(S);if(c&&c.eb===eb&&c.ev===ev&&")
rep("const sig=EBV+'|'+_actB()","const sig=ev+'|'+_actB()")
rep("S.clock>=c.ck){c.ev=EBV;c.bh=_bsum()","S.clock>=c.ck){c.ev=ev;c.bh=_bsum()")
rep("nx:_nxE(),ck:S.clock,ev:EBV,","nx:_nxE(),ck:S.clock,ev,")
rep("c.ev!==EBV||c.cfg!==C()){c={v,ev:EBV,cfg:C()}","c.ev!==EVN()||c.cfg!==C()){c={v,ev:EVN(),cfg:C()}")
rep("if(c&&c.ev===EBV&&S.clock>=c.ck&&S.clock-c.ck<1000)return c.v;const v=wPct(d);_wt.set(S,{v,ev:EBV,ck:S.clock})","if(c&&c.ev===EVN()&&S.clock>=c.ck&&S.clock-c.ck<1000)return c.v;const v=wPct(d);_wt.set(S,{v,ev:EVN(),ck:S.clock})")
# 只影響一個人的動作
rep("for(const e of ST4CH[n]||[])delete S.st4[e];EBV++}","for(const e of ST4CH[n]||[])delete S.st4[e];evB(S)}")
rep("{delete S.st4[n];EBV++}","{delete S.st4[n];evB(S)}")
rep("eff:b.eff,ps:b.ps};g++}}\n  if(g)EBV++}","eff:b.eff,ps:b.ps};evB(o)}}}")
rep("let ms=null,g=0;\n  for(const id in S.buffs){const sk=SK[id],b=S.buffs[id];if(!sk||!(sk.song","let ms=null;\n  for(const id in S.buffs){const sk=SK[id],b=S.buffs[id];if(!sk||!(sk.song")
rep("o.buffs[id].eff=g}EBV++;if(sk.onCast)","o.buffs[id].eff=g}evB(o);evB(S);if(sk.onCast)")
# 四轉狀態、符文到期時也要重算（以前靠別人順便作廢）
rep("if(u>c&&u<n)n=u}return n}","if(u>c&&u<n)n=u}if(S.st4)for(const k in S.st4){const u=S.st4[k]&&S.st4[k].u;if(u>c&&u<n)n=u}if(S.rb)for(const k in S.rb){const u=S.rb[k];if(u>c&&u<n)n=u}return n}")
# 快速比對：有歌（b.ps）時以前回傳 NaN，永遠比對失敗，每次都走慢的路。改用物件編號，順便把 b.eff 換掉也算進去（全力衝刺 v622 以前會晚幾秒生效）
rep("let _bN=0;function _bsum(){","const _oid=new WeakMap();let _oin=0;const oid=x=>{let i=_oid.get(x);if(!i)_oid.set(x,i=++_oin);return i};\nlet _bN=0;function _bsum(){")
rep("function _bsum(){let n=0,s=0,p=0;","function _bsum(){let n=0,s=0;")
rep("if(b.ps)p=1}}","if(b.ps)s+=oid(b.ps)*611953;if(b.eff)s+=oid(b.eff)*15485863}}")
rep("_bN=n;return p?NaN:s}","_bN=n;return s}")
rep("(b.ps?'/'+JSON.stringify(b.ps):'')+','}a+='|';if(S.sts)for(const k in S.sts)if(S.sts[k]>c)a+=k+',';return a}","(b.ps?'/'+oid(b.ps):'')+(b.eff?'e'+oid(b.eff):'')+(RNGK.has(k)?'u'+b.until:'')+','}a+=';';if(S.sts)for(const k in S.sts)if(S.sts[k]>c)a+=k+',';a+=';';if(S.st4)for(const k in S.st4){const u=S.st4[k];if(u&&u.u>c)a+=k+u.lv+','}if(S.rb)for(const k in S.rb)if(S.rb[k]>c)a+=k+',';return a}")
rep("const _dc=new WeakMap();\nfunction _actB(){","const _dc=new WeakMap();const RNGK=new Set(SKBY.BD_RINGNIBELUNGEN||[]);/* 尼貝隆根之戒的加成看到期時間 */\nfunction _actB(){")
# 有效的狀態都沒變，只是記的到期時間過了（狀態被續上）：更新時間就好，不用重算
rep("if(c&&c.sig===sig&&c.eb===eb&&S.clock<c.nx&&S.clock>=c.ck){c.ev=ev;","if(c&&c.sig===sig&&c.eb===eb&&S.clock>=c.ck){c.nx=_nxE();c.ev=ev;")
open(p,'w',encoding='utf8').write(s)
