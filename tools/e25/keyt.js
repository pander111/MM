/* v614：副本鑰匙。gt.py tools/e25/keyt.js，每行最後要是 OK */
(()=>{const o=[],K=DUN.advs2.key,im=instMembers;const base=JSON.parse(JSON.stringify(ROOT.chars[CUR]));while(ROOT.chars.length<3){const c=JSON.parse(JSON.stringify(base));c.name='隊員'+ROOT.chars.length;ROOT.chars.push(c)}
 S.lv=250;ROOT.chars.forEach(c=>{c.lv=250;c.inv=c.inv||{};delete c.inv[K]});const mem=[0,1,2];instMembers=()=>mem;S.trans=1;
 const day=todayTW(),set=(st,a,b,c)=>{ROOT.stor={};if(st)ROOT.stor[K]=st;delete S.inv[K];if(a)S.inv[K]=a;[b,c].forEach((n,i)=>{delete ROOT.chars[i+1].inv[K];if(n)ROOT.chars[i+1].inv[K]=n});ROOT.inst=null;ROOT.chars.forEach(c=>{c.dunDay={}});S.dunDay={}};
 const left=()=>[ROOT.stor[K]||0,S.inv[K]||0,ROOT.chars[1].inv[K]||0,ROOT.chars[2].inv[K]||0].join();
 const why=()=>ibWhy('dun:advs2',mem,day).filter(x=>x.includes('鑰匙'));
 for(const [n,a,ok,L] of [['只有倉庫',[3,0,0,0],1,'0,0,0,0'],['倉庫有多',[5,1,0,0],1,'2,1,0,0'],['倉庫＋隊員',[1,0,1,1],1,'0,0,0,0'],['全在隊員身上',[0,0,3,0],1,'0,0,0,0'],['不夠',[1,1,0,0],0,'1,1,0,0']]){set(...a);const w=why();let m='';const t=toast;toast=x=>m=x;try{dunStart('advs2',0)}catch(e){m='ERR '+e.message}finally{toast=t}
  const inn=!!ROOT.inst;o.push([n,w.join()||'可以進',inn?'進入':'沒進去：'+m,left(),(!w.length)===!!ok&&inn===!!ok&&left()===L?'OK':'錯'].join('｜'));ROOT.inst=null}
 instMembers=im;return o.join('\n')})()
