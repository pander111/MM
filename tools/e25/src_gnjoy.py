import sys,json,os,subprocess,time;sys.path.insert(0,'/home/claude/mm/tools/e25')
from ns import q
W='''阿斯特莉亞 月全蝕魔力外袍 時光超越湧現鎧甲 時光超越者 深淵湖水咆嘯鎧甲 粗暴者龍影鎧甲 席琳的沾血黑禮服 礦山洞穴礦石 神龍戰靴 守護精靈祈禱 尼羅河貴族 審判決議 翡翠玉結晶 機械鋁合金 墮落羽翼 將領軍帽 波利墨鏡 深藍太陽眼鏡 勝利之耳 戰鬥核心處理器 賭俠 紅心Ace 黑桃Ace 月蝕守護之心 瘋兔家族氣球 墨蛇君護身符 恢復之戒 翡翠耳環 席琳的胸針 席琳基米造型 達納托斯吊墜 紅色陽剛 藍色心靈 懶洋洋達納托斯 思念體破壞因子 思念體忿恨因子 海獺微型電扇 海豹寶寶微型電扇 絕望的連通之環 毀滅科技 宇宙星團 時間裂縫 英雄武器 水晶之淚魔杖 棘刺劍 水精靈保庇長矛 古代英雄 神話英雄 納西斯弓 嚮往自由手杖 超幸運祝福短劍 希波克里希 蘇爾維亞 薩克萊 戰魂頭盔 競技研究師 奉承外袍 惡言外袍 議程外袍 喬事外袍 榮譽之證 塔諾斯近戰頭盔 霸肋門德靈魂 霸肋門德劇毒 週五副本 半月 中央實驗室 幻想叢書 邪心獵人 夢靨副本 夢魘副本 巨大蛋黃波利 守護精靈神盾 神木嫩葉 魔法省悟 邪靈手套 新鮮玫瑰 巨神蟒的氣息 封印 時空魔力符文 超時空寶石 灰暗劇毒石 魔凍石 貓咪鬍鬚 次元武器 龍巢穴'''.split()
idx={};H={}
for w in W:
  r=q(w).get('Table') or []
  for x in r:idx[x['id']]=(x['publish_date_'],x['subject'])
  H[w]=[x['id'] for x in r];time.sleep(.3)
json.dump({'i':idx,'h':H},open('idx.json','w'),ensure_ascii=False)
for w in W:print(w,len(H[w]),end=' | ')
print(len(idx))
for i in idx:
  f=f'nt/{i}.html'
  if not os.path.exists(f):subprocess.run(['curl','-sL','-m','60','-o',f,f'https://ro.gnjoy.com.tw/Notice/Notice_View?id={i}']);time.sleep(.25)
