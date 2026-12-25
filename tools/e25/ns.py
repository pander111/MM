import sys,json,subprocess,time
def q(w,row=1):
  r=subprocess.run(['curl','-s','-m','40','-X','POST','-H','Content-Type: application/json; charset=utf-8','--data-binary','@-','https://ro.gnjoy.com.tw/Notice/forAjax_NoticeNews'],input=json.dumps({'news_catalog_id':'0','search_word':w,'row_start':str(row)}),capture_output=True,text=True).stdout
  try:return json.loads(r)
  except Exception:return {'e':r[:200]}
if __name__=='__main__':
  for w in sys.argv[1:]:
    r=q(w);print('##',w,json.dumps({k:(len(v) if isinstance(v,list) else v) for k,v in r.items()},ensure_ascii=False)[:200])
    for x in (r.get('Table') or []):print('  ',{k:x[k] for k in x if x[k] is not None and len(str(x[k]))<80})
    time.sleep(.4)
