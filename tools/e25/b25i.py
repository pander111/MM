# v605：附魔改名後，已經組好名稱的裝備（ITEMS 快取）要重做；附魔石說明裡的舊名也一起改。只改 index.html，不能重跑兩次
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
rep("if(!a||!b)continue;a.n=f.n;b.sn=f.n;b.n=f.n;if(f.e)","if(!a||!b)continue;if(b.d&&a.n!==f.n)b.d=b.d.split(a.n).join(f.n);a.n=f.n;b.sn=f.n;b.n=f.n;if(f.e)")
i=s.rindex('})();\n</script>')
s=s[:i]+"/* v605：讀存檔時就組好的裝備名稱、說明，是資料改名前的舊內容；全部資料改完後清掉重組 */for(const k in BASE)if(k.includes('|')&&BASE[k].base)delete BASE[k];EBV++;dirty=true;\n"+s[i:]
open(p,'w',encoding='utf8').write(s)
