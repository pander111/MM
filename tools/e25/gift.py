# 發禮品碼：python3 tools/e25/gift.py add "碼" "活動名稱" 開始日 結束日(當天 24:00 止，台灣時間) 道具代碼:數量 …（coin:數量＝商城幣、zeny:數量）
#           python3 tools/e25/gift.py list
# 寫進 gift.json（GitHub 版）；Claude 版把印出來的 {"gifts":[…]} 用 db_write 寫到 meta/gift。專案是公開的，碼不要寫在任何檔案或 commit 說明裡。
import sys,json,hashlib,unicodedata,datetime as D,os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../gift.json')
J=json.load(open(P,encoding='utf8')) if os.path.exists(P) else {'gifts':[]}
norm=lambda s:''.join(c for c in unicodedata.normalize('NFKC',s).upper() if unicodedata.category(c)[0] in 'LN')
ms=lambda s,a=0:int((D.datetime.strptime(s,'%Y-%m-%d').replace(tzinfo=D.timezone(D.timedelta(hours=8)))+D.timedelta(days=a)).timestamp()*1000)
if sys.argv[1]=='add':
  c,n,a,b=sys.argv[2:6];assert norm(c);h=hashlib.sha256(('xhc-gift:'+norm(c)).encode()).hexdigest()[:32]
  assert not any(g['h']==h for g in J['gifts']),'這個碼用過了，換一個'
  r=[[x.split(':')[0],int(x.split(':')[1])] for x in sys.argv[6:]];assert r and all(q>0 for _,q in r)
  J['gifts'].append({'h':h,'n':n,'st':ms(a),'end':ms(b,1),'r':r});assert ms(a)<ms(b,1)
  json.dump(J,open(P,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(json.dumps(J,ensure_ascii=False))
