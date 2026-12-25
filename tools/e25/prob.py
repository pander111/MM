# 官網機率公告：prob.py 名稱… → 找公告、抓能力池表格
import sys,json,subprocess,re,time
sys.path.insert(0,'/home/claude/mm/tools/e25')
from ns import q
def tab(sn,u='2'):
  r=subprocess.run(['curl','-s','-m','40','-X','POST','-H','Content-Type: application/json; charset=utf-8','--data-binary','@-','https://ro.gnjoy.com.tw/Notice/forAjax_ScrollSubInfo'+u],input=json.dumps({'SN':sn}),capture_output=True,text=True).stdout
  try:return json.loads(r)
  except Exception:return {'e':r[:300]}
def page(i):
  s=subprocess.run(['curl','-sL','-m','60',f'https://ro.gnjoy.com.tw/Notice/Notice_View?id={i}'],capture_output=True,text=True).stdout
  return re.findall(r'data-include-page="([^"]+)"',s)
if __name__=='__main__':
  out={}
  for w in sys.argv[1:]:
    for x in q(w).get('Table') or []:
      if x['news_catalog_id']!=8:continue
      for p in page(x['id']):
        m=re.search(r'Scroll(\d*)/index.html#(.+)',p)
        if not m:print(w,x['id'],p);continue
        t=tab(m[2],m[1]);out[x['subject'].strip()]=t
        print('##',w,x['id'],x['subject'],x['publish_date_'],p.split('/')[-1],[ (a.get('Name'),(a.get('Description') or '')[:80]) for a in t.get('Table',[])],len(t.get('Table1') or []),t.get('e'))
      time.sleep(.3)
  try:old=json.load(open('/home/claude/web/prob.json'))
  except Exception:old={}
  old.update(out);json.dump(old,open('/home/claude/web/prob.json','w'),ensure_ascii=False)
