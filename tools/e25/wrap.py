import sys,hashlib
s=sys.stdin.read();a=s.index('<title>');b=s.rindex('</body>');body=s[a:b].replace('<title>放置小黑窗</title>','<title>放置小黑窗</title><meta name="claude:search" content="放置小黑窗：仙境傳說風格的文字放置掛機遊戲。建立角色、轉職、組隊掛機打怪、蒐集裝備與卡片，離線也會累積收益。畫面是小視窗介面加 Q 版角色。">',1)
sh='''<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n'''
if len(sys.argv)>1:open(sys.argv[1],'w',encoding='utf8').write(sh+body.rstrip('\n')+'\n</body></html>');sys.exit()
for e in ('</body></html>','\n</body></html>','</body></html>\n','\n</body></html>\n'):
  for q in (body,body.rstrip('\n')):
    o=(sh+q+e).encode();print(len(o),hashlib.sha256(o).hexdigest(),repr(e),q is body)
