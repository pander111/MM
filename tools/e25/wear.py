# wear.py job "k1,k2;k3"  : for each set, show stat totals at +0/7/9/11
import sys,subprocess,json
job,sets=sys.argv[1],[s.split(',') for s in sys.argv[2].split(';')]
open('/tmp/_w.js','w').write('''(()=>{const o=[];for(const [job,ks] of %s){S.job=job;S.lv=275;S.jlv=60;S.trans=1;for(const s of STN)S.st[s]=120;const row=[ks.map(k=>BASE[k].n).join('＋')];for(const r of [0,7,9,11]){S.eq={};let a=0;for(const k of ks){let s=BASE[k].slot;if(s==='acc')s=a++?'acc2':'acc1';S.eq[s in S.eq?s:s]=mkKey(k,[],BASE[k].slot==='acc'?0:r,[],0)}EBV++;const d=D();row.push('+'+r+' '+effText(d.E).slice(0,330))}o.push(row)}return o})()'''%json.dumps([[job,s] for s in sets]))
print(subprocess.run(['python3','/home/claude/mm/tools/e25/gt.py','/tmp/_w.js'],capture_output=True,text=True).stdout)
