# v598：忍者四種符咒補齊——每張同屬性抗性 +2%、滿 10 張對被剋屬性敵人的物理傷害 +30%，技能說明寫出每張的數字。只改 index.html，不能重跑兩次
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
R("{const x=charmOf();if(x&&x.ele==='地')addEff(e,{atkP:15*x.n,defP:10*x.n})}","{const x=charmOf();if(x){if(x.ele==='地')addEff(e,{atkP:15*x.n,defP:10*x.n});/* v598 */addEff(e,{resEle:{[x.ele]:2*x.n}});if(x.n>=10)addEff(e,{ele:{[CHWIN[x.ele]]:30}})}}")
R("const CHARME={","/* 符滿 10 張時，物理傷害 +30% 的敵人屬性 */const CHWIN={火:'地',水:'火',風:'水',地:'風'};\nconst CHARME={")
T=lambda e,v:f"每張{e}屬性抗性 +2%；10 張時武器變成{e}屬性、對{v}屬性敵人的物理傷害 +30%；消耗"
R("每張強化火炎花、火炎陣、爆炎龍；10 張時武器變成火屬性；消耗","每張 MATK：火炎花每下 +10%、火炎陣每下 +20%、爆炎龍合計 +100%；"+T('火','地'))
R("每張強化冰閃槍、冰晶落；10 張時武器變成水屬性；消耗","每張 MATK：冰閃槍每下 +20%、冰晶落 +100%；"+T('水','火'))
R("每張強化風刃、雷擊碎、朔風；10 張時武器變成風屬性；消耗","每張 MATK：風刃每下 +10%、雷擊碎合計 +20%、朔風 +100%；"+T('風','水'))
R("每張物理傷害 +15%、裝備 DEF +10%；10 張時武器變成地屬性；消耗","每張物理傷害 +15%、裝備 DEF +10%；"+T('地','風'))
open(P,'w',encoding='utf8').write(s)
