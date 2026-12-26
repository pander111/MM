# v599：忍者四種符咒照台版說明（仙境全書）逐項改正：風刃／火炎花每張 +20%、2 秒變動詠唱沒有固定、滿 10 張不再改武器屬性、每張 5 分鐘到期、地符只加武器＋裝備 ATK、勾多種符不互相洗掉。只改 index.html，不能重跑兩次
import re
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
R("NJ_KOUENKA:['火',10,1]","NJ_KOUENKA:['火',20,1]");R("NJ_HUUJIN:['風',10,1]","NJ_HUUJIN:['風',20,1]")
# 武器屬性：2019 年改版後官方拿掉了
R("if(S.charm&&S.charm.n>=10)return S.charm.ele;return ammoOk()","return ammoOk()")
# 到期：q＝每張的到期時間（小到大）；舊存檔沒有 q 的從現在算 5 分鐘
R("const charmOf=()=>S.charm&&S.charm.n>0?S.charm:null;","""const charmOf=()=>S.charm&&S.charm.n>0?S.charm:null;
/* v599：每張符 5 分鐘到期。q＝每張的到期時間，由早到晚 */const CHDUR=300000;
function charmTick(){const c=S.charm;if(!c||!(c.n>0))return;if(!Array.isArray(c.q)||c.q.length!==c.n)c.q=Array(c.n).fill(S.clock+CHDUR);if(c.q[0]>S.clock)return;c.q=c.q.filter(x=>x>S.clock);c.n=c.q.length;EBV++;if(!c.n){log('skill',`${c.ele}符全部到期了。`);S.charm=null}}
/* 地符：武器＋裝備 ATK 每張 +15% */const charmAtk=()=>{const c=charmOf();return c&&c.ele==='地'?1+.15*c.n:1};""")
R("function tick(ms){S.clock+=ms;","function tick(ms){S.clock+=ms;charmTick();")
R("if(!S.charm||S.charm.ele!==e)S.charm={ele:e,n:0};S.charm.n=Math.min(10,S.charm.n+1);","if(!S.charm||S.charm.ele!==e)S.charm={ele:e,n:0,q:[]};charmTick();if(!S.charm)S.charm={ele:e,n:0,q:[]};S.charm.q=[...(S.charm.q||[]),S.clock+CHDUR].slice(-10);S.charm.n=S.charm.q.length;")
R("${S.charm.n>=10?'（武器變成'+e+'屬性）':''}。`);if(S.charm.n<10)S.buffs[id].until=S.clock+1;","${S.charm.n>=10?'（對'+CHWIN[e]+'屬性敵人的物理傷害 +30%）':''}。`);S.buffs[id].until=S.charm.n<10?S.clock+1:S.charm.q[0];")
R("if(sk.charm&&S.charm&&S.charm.ele===CHARME[sk.c]&&S.charm.n>=10)continue;","if(sk.charm&&S.charm&&S.charm.n>0){if(S.charm.ele===CHARME[sk.c]){if(S.charm.n>=10)continue}else if(Object.keys(c.buffs).some(x=>x!==id&&c.buffs[x]&&c.buffs[x].on&&SL(x)&&SK[x]&&SK[x].charm&&CHARME[SK[x].c]===S.charm.ele)){W('不同屬性的符不能並存，目前維持'+S.charm.ele+'符');continue}}")
R("if(x.ele==='地')addEff(e,{atkP:15*x.n,defP:10*x.n});","if(x.ele==='地')addEff(e,{defP:10*x.n});")
R("const eK=opt.noEdp?1:edpK();","const eK=(opt.noEdp?1:edpK())*charmAtk();")
# 說明
def D(c,t):
  global s
  s,n=re.subn(r"( "+c+r":\{k:'buff',charm:1,.*?fd:\(\)=>)'[^']*'\}",lambda m:m[1]+"'"+t+"'}",s);assert n==1,(c,n)
T=lambda i,e,v,x:f"{i}：消耗{i} 1 張，召喚 1 個{e}之靈氣，最多 10 個，每個持續 5 分鐘；{x}；每個{e}屬性抗性 +2%；召喚 10 個時，對{v}屬性敵人的物理傷害 +30%；不同屬性的靈氣不能同時存在"
D('KO_KAHU_ENTEN',T('火符','火','地','每個火炎花、火炎陣 +20%，爆炎龍 +100%'))
D('KO_HYOUHU_HUBUKI',T('冰符','水','火','每個冰閃槍 +20%，冰晶落 +100%'))
D('KO_KAZEHU_SEIRAN',T('風符','風','水','每個風刃、雷擊碎 +20%，朔風 +100%'))
D('KO_DOHU_KOUKAI',T('地符','地','風','每個武器和裝備的物理攻擊力 +15%、裝備 DEF +10%'))
R("；地符每張物理傷害 +15%、裝備 DEF +10% */","；地符看 charmAtk */\nfor(const c in CHARME)for(const id of SKBY[c]||[]){SK[id].cast=()=>2000;SK[id].fct=()=>0}/* v599：2 秒變動詠唱，沒有固定詠唱 */")
open(P,'w',encoding='utf8').write(s)
