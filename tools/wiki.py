# 把遊戲實際資料同步到小百科 wiki/db.json（v577 起）。
# 用法：python3 tools/wiki.py　（需要 playwright 和 Chrome；會開本機網頁讀遊戲載入後的資料，不會動到存檔）
# 已有的道具只更新：名稱、洞數、說明、效果、掉落、商店、價錢、重量、賣價；新道具整筆新增。怪物、地圖、套裝、取得方式整份重做。
import json,os,sys,threading,http.server,functools
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
OUT=os.path.join(ROOT,'wiki','db.json')
JS=r'''(()=>{
S.job='novice';S.lv=1;S.trans=0;S.eq={};for(const k of STN)S.st[k]=1;EBV++;
const real=k=>!k.includes('|'),items={},DR={};
const inst=new Set();for(const id in DUN){let st=[];try{st=DUN[id].st}catch(e){}for(const s of st||[])for(const x of [].concat(Array.isArray(s.boss)?s.boss:[],Array.isArray(s.kill)?s.kill.map(q=>q[0]):[]))inst.add(String(x))}
const Z=t=>t.split('、').filter(x=>!/[+-]0(\.0+)?( ?%| 秒)?$/.test(x)).join('、'); /* 精煉 +0 時是 0 的不列 */
const E=k=>{const b=BASE[k];try{if(EN_ST[k]&&b.glw&&CARDJS[k]==null)return '';return CARDJS[k]!=null?Z(effText(cardEff(k,cardCtx(S,0,0)).e)):Z(effText(b.eff||{}))}catch(e){return ''}};
for(const id in MON)for(const d of MON[id].drops||[])(DR[d[0]]=DR[d[0]]||[]).push([+id,d[1]]);
const SHP={};for(const t of GD.towns)for(const c of ['tool','weapon','armor','j3'])for(const k of t.s[c]||[]){const a=SHP[k]=SHP[k]||[];if(!a.includes(t.n))a.push(t.n)}
for(const k in BASE){if(!real(k))continue;const b=BASE[k];
  items[k]=[b.n,b.t,b.slot||b.ctype||'',b.slots||0,b.lv||0,b.t==='eq'?eqJobTxt(b):'',b.d||'',E(k),(DR[k]||[]).slice().sort((x,y)=>y[1]-x[1]).slice(0,25),SHP[k]||[],b.buy||0,b.sh?1:0,b.wc||'',b.atk||0,b.matk||0,b.def||0,b.wl||0,b.w||0,b.heal||0,b.sell||0];if(b.nr)items[k].push(1)}
const mobs={};for(const id in MON){const m=MON[id];mobs[id]={n:m.n,lv:m.lv,hp:m.hp,atk:m.atk,matk:m.matk,def:m.def,mdef:m.mdef,ele:m.ele,race:m.race,size:m.size,beh:m.beh,rng:m.rng,flee:m.flee,hit:m.hit,exp:m.exp,jexp:m.jexp,b:m.mvp?2:m.boss?1:0,dr:(m.drops||[]).map(d=>[d[0],d[1]]),sk:(m.sk||[]).map(s=>[GD.skn[s[0]]||s[0],s[1],s[2]])};if(TOMB.mid.includes(+id))mobs[id].w=`戰死者之墓：每打倒 ${TOMB_N} 隻魔物出現 1 隻（13 種隨機）。`;if(TOMB.mvp.includes(+id))mobs[id].w=`戰死者之墓：打倒 ${TOMB_M} 隻三轉分身後出現（13 種 MVP 隨機一隻）。`}
const combos=COMBOS.filter(c=>c.i.every(x=>BASE[x])).map(c=>{let e='';try{e=effText(c.e)}catch(_){}return [c.i,(c.d||[]).map(zhT),e]});
const acq={},A=acqBuild().A,nm=k=>(ITEMS[k]||{n:k}).n;for(const k in A){if(!real(k)||!BASE[k])continue;const L=[];for(const e of A[k]){const t=e.w+(e.base?`：拿 ${nm(e.base)} 改造`:'')+(e.req.length?`（材料：${e.req.map(([x,n])=>nm(x)+'×'+fmt(n)).join('、')}${e.z?'、'+fmt(e.z)+'z':''}）`:e.z?`（${fmt(e.z)}z）`:'');if(!L.includes(t))L.push(t)}acq[k]=L}
return {items,mobs,combos,acq,maps:MAPS.slice(0,MAPNB).map((m,i)=>[i,{n:m.n,r:m.r,c:m.c,m:(m.mons||[]).map(x=>[x.id,x.count])}])}})()'''
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
def read():
  srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=ROOT));threading.Thread(target=srv.serve_forever,daemon=True).start()
  with sync_playwright() as p:
    exe=next((x for x in('/usr/bin/google-chrome','/usr/bin/chromium') if os.path.exists(x)),None)
    b=p.chromium.launch(executable_path=exe);pg=b.new_context(service_workers='block').new_page();er=[]
    def h(r):
      s=open(os.path.join(ROOT,'index.html'),encoding='utf8').read();i=s.rindex('})();\n</script>')
      r.fulfill(body=s[:i]+'window.__T=c=>eval(c);'+s[i:],content_type='text/html; charset=utf-8')
    pg.route('**/index.html*',h);pg.on('pageerror',lambda e:er.append(str(e)))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('!!window.__T',timeout=60000);pg.wait_for_timeout(1500)
    g=pg.evaluate('c=>window.__T(c)',JS);b.close()
  if er:sys.exit('遊戲載入有錯，沒有更新小百科：'+er[0])
  return g
if __name__=='__main__':
  g=read();old=json.load(open(OUT,encoding='utf8'));it={};n=[0,0,0]
  for k,v in g['items'].items():
    o=old['items'].get(k)
    if not o:it[k]=v;n[0]+=1;continue
    w=o[:];
    for i in(0,3,6,7,8,9,10,17,19):w[i]=v[i]
    w=w[:20]+v[20:]  # 第 20 格：1＝不能精煉
    if w!=o:n[1]+=1
    it[k]=w
  n[2]=len(set(old['items'])-set(g['items']))
  maps={str(i):m for i,m in g['maps']} or old['maps']
  new={'items':it,'mobs':g['mobs'],'maps':maps,'combos':g['combos'],'towns':old['towns'],'acq':g['acq']}
  if '--dry' in sys.argv:json.dump(new,open('/tmp/wiki_dry.json','w'),ensure_ascii=False)
  else:json.dump(new,open(OUT,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
  print(f'道具 {len(it)}（新增 {n[0]}、更新 {n[1]}、移除 {n[2]}）、怪物 {len(new["mobs"])}、地圖 {len(maps)}、套裝 {len(new["combos"])}、取得方式 {len(new["acq"])}')
