# v630：施放技能時的連動（bAutoSpellOnSkill）目標被打死時改打旁邊的怪；套裝「已生效」看精煉／階級／技能條件。只改 index.html，不能重跑兩次
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def r(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("if(d.E.asSk&&t&&t.cur>0&&!sil)for(const [a,b,l,r] of d.E.asSk)if(sk.c===a&&R()*1000<r)autoCast(d,t,b,l,'裝備效果：');",
"if(d.E.asSk&&t&&!sil)for(const [a,b,l,r] of d.E.asSk)if(sk.c===a&&R()*1000<r)asSkGo(d,t,b,l);")
r("function onHitEff(d,t){","""/* v630：「施放 A 時自動施放 B」：主要目標已經被 A 打死時，改打旁邊還活著的怪（以前直接不放）；補血、輔助類不用目標 */
function asSkGo(d,t,b,l){if(t.cur>0)return autoCast(d,t,b,l,'裝備效果：');
  const o=pileOf(t)[0];if(!o){const s=SK[(SKBY[b]||[]).find(i=>SK[i])];if(s&&(s.k==='buff'||s.k==='heal'))autoCast(d,t,b,l,'裝備效果：');return}
  const pk=o.pack;o.pack=t.pack;autoCast(d,o,b,l,'裝備效果：');o.pack=pk;if(o.cur<=0)winExtra(d,o)}
function onHitEff(d,t){""")
r("function eqSet(){","""/* v630：套裝標籤。裝備湊齊後，再看程式裡的 if（精煉合計、階級、技能等級…）有沒有達到，沒達到的列出目前的數字 */
function cbCond(js){let o='',i=0;for(;;){const m=/\\bif\\s*\\(/g;m.lastIndex=i;const x=m.exec(js);if(!x)return o+js.slice(i);let j=m.lastIndex,n=1;while(j<js.length&&n){if(js[j]==='(')n++;else if(js[j]===')')n--;j++}o+=js.slice(i,m.lastIndex)+'_c('+js.slice(m.lastIndex,j-1)+'))';i=j}}
function comboTag(i){const c=COMBOS[i],set=eqSet();if(!c.i.every(x=>set.has(x)))return '';const ok='<b class="good">（已生效）</b>',js=CARDJS['combo_'+i]||'';if(!/\\bif\\s*\\(/.test(js))return ok;
  let miss=0,eff=0;try{const w=S.eq.weapon,x=cardCtx(S,w?refineOf(w):0,w?gradeOf(w):0);new Function('_c','B','r','st','bc','bj','isEq','wv','gsl','jl','bl','up','wlv','grf','grd','ggr','cj','eid',rsJS(cbCond(js)))(v=>{if(!v)miss++;return v},()=>{eff++},x.r,x.st,x.bc,x.bj,x.isEq,x.wv,x.gsl,x.jl,x.bl,x.up,x.wlv,x.grf,x.grd,x.ggr,x.cj,x.eid);
    if(!miss)return ok;const u=re=>[...new Set([...js.matchAll(re)].map(m=>m[1]))],gs=u(/\\bggr\\("(\\w+)"\\)/g),q=[...new Set([...u(/\\bgrf\\("(\\w+)"\\)/g),...gs])].map(k=>`${SLOTS[k]||k} +${x.grf(k)}${gs.includes(k)?`（${['沒有階級','D 級','C 級','B 級','A 級'][x.ggr(k)]||''}）`:''}`).concat(u(/\\bgsl\\("(\\w+)"\\)/g).map(k=>`${GD.skn[k]||k} Lv ${x.gsl(k)}`));
    const now=q.length?`，目前：${q.join('、')}`:'';return eff?`<b class="good">（已生效</b><b class="bad">，但還有條件沒達到${now}）</b>`:`<b class="bad">（裝備齊了，但條件沒達到，沒有生效${now}）</b>`}catch(e){return ok}}
function eqSet(){""")
a=""".map(i=>COMBOS[i]).map(c=>`<br><span class="note">套裝：和"""
assert s.count(a)==2;s=s.replace(a,""".map(i=>[COMBOS[i],i]).map(([c,ci])=>`<br><span class="note">套裝：和""")
r("""${c.i.every(x=>eqSet().has(x))?'<b class="good">（已生效）</b>':''}""","${comboTag(ci)}",2)
r("湊齊時顯示「（已生效）」。","湊齊時顯示「（已生效）」；還要精煉、階級或技能等級的，沒達到會寫出目前的數字。")
open(p,'w',encoding='utf8').write(s)
# 裝備效果的快取要看技能等級、Base 等級、轉生（裝備後才學技能／升級，條件達到也不會更新，要重開遊戲才好）
s=open(p,encoding='utf8').read()
r("function ebSame(c){","""const _skh=new WeakMap();const skH=()=>{const m=_skh.get(S),ev=EVN();if(m&&m.ev===ev&&m.sv===SKV&&m.sk===S.sk&&m.lv===S.lv)return m.h;let h=0,n=0;for(const k in S.sk){h=(h*31+(S.sk[k]||0))|0;n++}h=n+':'+h+':'+S.lv+':'+(S.trans?1:0);_skh.set(S,{ev,sv:SKV,sk:S.sk,lv:S.lv,h});return h};/* v630：裝備條件會看技能等級、Base 等級 */
function ebSame(c){""")
r("&&amK()===q[i++]&&trK()===q[i]}","&&amK()===q[i++]&&trK()===q[i++]&&skH()===q[i]}")
r("q.push(S.job,S.jlv,amK(),trK());return q}","q.push(S.job,S.jlv,amK(),trK(),skH());return q}")
r("+'#'+amK()+'#'+trK();if(c&&c.sig===sig)","+'#'+amK()+'#'+trK()+'#'+skH();if(c&&c.sig===sig)")
open(p,'w',encoding='utf8').write(s)
