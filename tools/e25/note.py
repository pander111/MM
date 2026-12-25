# 更新紀錄每一項一定是 [分類, 內容]，分類只有 新增／調整／修正。純文字會自動分類，不會再讓小百科只顯示前兩個字。
import re
def norm(x):
  if isinstance(x,list) and len(x)==2 and x[0] in('新增','調整','修正'):return [x[0],x[1].strip()]
  assert isinstance(x,str),x
  m=re.match(r'(新增|調整|修正)[：:]?\s*',x)
  if m and len(x)>m.end():return [m[1],x[m.end():]]
  if re.match(r'新(副本|裝備|地圖|卡片|道具)',x):return ['新增',x]
  if re.search(r'改成|改用|調整|改回',x):return ['調整',x]
  return ['新增',x]
