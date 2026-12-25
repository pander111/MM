import sys,re
from html.parser import HTMLParser
B={'p','div','tr','li','h1','h2','h3','h4','table','section','article'}
class P(HTMLParser):
  def __init__(s):super().__init__();s.o=[];s.k=0
  def handle_starttag(s,t,a):
    if t in('script','style'):s.k+=1
    a=dict(a)
    if t in B or t=='br':s.o.append('\n')
    if t in('td','th'):s.o.append(' | ')
    if t=='img' and a.get('alt'):s.o.append('['+a['alt']+']')
  def handle_endtag(s,t):
    if t in('script','style'):s.k-=1
    if t in B:s.o.append('\n')
  def handle_data(s,d):
    if not s.k:s.o.append(re.sub(r'\s+',' ',d))
for f in sys.argv[1:]:
  p=P();p.feed(open(f,encoding='utf8',errors='replace').read());t=re.sub(r'[ \t]*\n[\s]*','\n',''.join(p.o));open(f[:-5]+'.txt','w').write(t);print(f,len(t))
