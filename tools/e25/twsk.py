# 讀仙境全書 sk_*.js：只當 JSON 解析，不執行
import json,sys
def load(f):
  s=open(f,encoding='utf8').read();i=s.index('class_skill');i=s.index('{',i);return json.JSONDecoder().raw_decode(s[i:])[0]
if __name__=='__main__':
  o=load(sys.argv[1])
  for k in sys.argv[2:]:
    s=o.get(k)
    print(k,json.dumps({a:s.get(a) for a in('nameZh','tag','desc','maxLv','detail','data')},ensure_ascii=False) if s else 'NONE')
