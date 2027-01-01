# v642：副本挑怪不套用野外的逃走設定（只能跑一次；只改 index.html）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
R("/* 純輔助：不找怪，平常坐著","""/* v642：副本裡逃不掉（escape 只會重新找怪），所以「危險怪逃走、看到就逃、避開 MVP」在副本不套用；
   略過、等級範圍、只打清單、避開主動怪：這一段還有別的怪符合才照設定，全部不符合就照打，不然永遠打不到怪 */
const inInst=()=>C().map===INSTMAP;
function instPick(c,map){const L=map.mons.filter(m=>!['skip','flee'].includes(c.mc[m.n])&&(!c.lvMin||m.lv>=c.lvMin)&&(!c.lvMax||m.lv<=c.lvMax)&&(!c.white.length||c.white.includes(m.n))&&!(c.skipAggro&&m.beh==='主動'));return weighted(L.length?L:map.mons)}
/* 純輔助：不找怪，平常坐著""")
R("""  const map=MAPS[c.map];
  if(R()<.72){""","""  const map=MAPS[c.map];
  if(inInst()&&map.mons.length){if(R()>=.72)return schedule(step,1000);const m=instPick(c,map);noTarget=0;S.lastStep=['找到怪物：'+m.n,S.clock];return engage(m,false)}
  if(R()<.72){""")
R("if(c.mc[m.n]==='flee'){mode='search';log('warn',`休息時","if(!inInst()&&c.mc[m.n]==='flee'){mode='search';log('warn',`休息時")
R("all.filter(t=>isBig(t)&&!['flee','skip'].includes(c.mc[t.n]))","all.filter(t=>isBig(t)&&(inInst()||!['flee','skip'].includes(c.mc[t.n])))")
R("all.filter(t=>!['flee','skip'].includes(c.mc[t.n])):[]","all.filter(t=>inInst()||!['flee','skip'].includes(c.mc[t.n])):[]")
R("    if(act==='flee'||(c.esc.dangerLv>0&&m.lv>=S.lv+c.esc.dangerLv&&c.esc.dangerAct!=='none')){log('warn',`${m.n} Lv.${m.lv} 衝過來了，照設定逃走保護自己","    if(!inInst()&&(act==='flee'||(c.esc.dangerLv>0&&m.lv>=S.lv+c.esc.dangerLv&&c.esc.dangerAct!=='none'))){log('warn',`${m.n} Lv.${m.lv} 衝過來了，照設定逃走保護自己")
R("t.owner===CUR&&c.mc[t.n]==='flee'){","t.owner===CUR&&!inInst()&&c.mc[t.n]==='flee'){")
# 全隊都是純輔助／只協助：副本裡要有人開怪
R("if(c.supOnly&&partyOn()&&inParty(CUR)&&P().members.some(j=>j!==CUR&&ROOT.chars[j]&&ROOT.chars[j].cfg.map===c.map))","if(c.supOnly&&partyOn()&&inParty(CUR)&&P().members.some(j=>j!==CUR&&ROOT.chars[j]&&ROOT.chars[j].cfg.map===c.map&&!(inInst()&&ROOT.chars[j].cfg.supOnly)))")
R("ROOT.chars[j].cfg.map===c.map&&!ROOT.chars[j].cfg.assistOnly)","ROOT.chars[j].cfg.map===c.map&&!ROOT.chars[j].cfg.assistOnly&&!(inInst()&&ROOT.chars[j].cfg.supOnly))")
# 說明
R("BOSS、MVP 有機會掉影子裝備。</p>","BOSS、MVP 有機會掉影子裝備。</p>\n  <p><b>副本和選怪設定</b>：副本裡不會因為「危險怪」「看到就逃」「避開 MVP」逃走，怪比你高很多級也會打。略過、等級範圍、只打清單、避開主動怪：這一段還有別的怪符合才照設定，都不符合就照打。全隊都設成純輔助或只協助時，也會有人開怪。無限塔、批量攻略一樣。</p>")
open(p,'w',encoding='utf8').write(s)
