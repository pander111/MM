import hashlib,sys
HEAD='<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n'
s=open(sys.argv[1],encoding='utf8').read();b=s[s.index('<title>'):s.rindex('</body>')]
for t in ('</body></html>','\n</body></html>','</body></html>\n','\n</body></html>\n'):
  x=(HEAD+b+t).encode();h=hashlib.sha256(x).hexdigest();print(len(x),h[:16],repr(t))
  if len(sys.argv)>2:
    if t==sys.argv[3].encode().decode('unicode_escape'):open(sys.argv[2],'wb').write(x)
