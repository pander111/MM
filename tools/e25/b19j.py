# v599 之二（接在 b19i.py 後面）：符會持續消耗（約 120 張／小時），自動補給從 50 張改成 300 張（重量 0、每張 50z）
P='/home/claude/mm/index.html';s=open(P,encoding='utf8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
R("function skItemAutoRs(s,L){","const rsTo=(k,n)=>/^x[1-4]$/.test(k)?300:n*50;/* v599：四種符每 5 分鐘就到期，多帶一點 */\nfunction skItemAutoRs(s,L){")
R("n?{on:true,min:n*10,to:n*50}:{on:true,min:1,to:1};add.push(ITEMS[k].n)","n?{on:true,min:n*10,to:rsTo(k,n)}:{on:true,min:1,to:1};add.push(`${ITEMS[k].n}（買到 ${c.restock[k].to} 個）`)")
R("已自動加進回城補給（少於每次用量 ×10 就買到 ×50，","已自動加進回城補給（少於每次用量 ×10 就回城買，")
R("{on:true,min:m*10,to:m*50};","{on:true,min:m*10,to:rsTo(k,m)};");R("就買到 ${m*50} 個","就買到 ${rsTo(k,m)} 個")
R("r.min===10&&r.to===50){r.min=2;r.to=5}}","r.min===10&&r.to===50){r.min=2;r.to=5}if(/^x[1-4]$/.test(k)&&r.min===10&&r.to===50)r.to=300}")
open(P,'w',encoding='utf8').write(s)
