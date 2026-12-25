import json,sys,re
T=json.load(open('/home/claude/web/tw.json'))
full='-f' in sys.argv
for w in [a for a in sys.argv[1:] if a!='-f']:
  R=[(k,v) for k,v in T.items() if (k==w if w.isdigit() else w in v[0])]
  if not R:print(w,'—');continue
  for k,v in R[:12]:print(k,v[0],v[1],len(v[2]),('\n'+v[2]) if full else '')
