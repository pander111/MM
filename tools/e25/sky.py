# v643：天帝（和其他四轉）清單裡的技能缺狀態時，自動先放開狀態的技能；提示寫出真正原因（只能跑一次；只改 index.html）
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
R("/* 死侍武器：召喚時 5 把，之後每隔","""/* v643：天帝的日、月、星技能要先有狀態。清單裡的招缺狀態時，skyPre 回傳要先放的技能代碼；
   「!」開頭＝現在沒辦法，後面是原因；null＝不用先放。hold4：日／月停在第 2 階（兩種招都能放），不要再推到第 3 階。掛機設定 atk.noPre＝關掉 */
const AP4SKY=['SKE_SKY_SUN','SKE_SKY_MOON','SKE_STAR_LIGHT_KICK'],SKN4=c=>{const id=(SKBY[c]||[])[0];return id?SK[id].n:c};
function skyPre(c){const has=x=>SLC(x)>0,any=A=>A.some(st4On);flush4();
  if(AP4SKY.includes(c)){if(buffOnC('SKE_ENCHANTING_SKY'))return null;return has('SKE_ENCHANTING_SKY')?'SKE_ENCHANTING_SKY':'!還沒學「天氣地神」'}
  if(!/^SKE_(NOON_BLAST|SUNSET_BLAST|MIDNIGHT_KICK|DAWN_BREAK|STAR_BURST|STAR_CANNON)$/.test(c)||need4Ok(c))return null;
  if(/STAR/.test(c))return has('SKE_TWINKLING_GALAXY')?'SKE_TWINKLING_GALAXY':'!還沒學「天地萬星」';
  const sun=/NOON|SUNSET/.test(c),A=sun?SUN4:MOON4,B=sun?MOON4:SUN4,me=sun?'SKE_RISING_SUN':'SKE_RISING_MOON',ot=sun?'SKE_RISING_MOON':'SKE_RISING_SUN';
  if(!st4On(A[2]))return has(me)?me:`!還沒學「${SKN4(me)}」`;
  /* 已經到第 3 階：要放另一邊的第 1 階才會結束；另一邊已經開著就只能等時間到 */
  return !any(B)&&has(ot)?ot:`!${sun?'日落':'月落'}狀態中，要等它結束`}
const hold4=c=>{const sun=c==='SKE_RISING_SUN';flush4();if(!sun&&c!=='SKE_RISING_MOON'||C().atk.noPre||buffOnC('SKE_ENCHANTING_SKY')||!st4On((sun?SUN4:MOON4)[1]))return false;
  const w=sun?'SKE_NOON_BLAST':'SKE_MIDNIGHT_KICK';return C().atk.rules.some(r=>SK[r.sk]&&SK[r.sk].c===w&&SL(r.sk)>0)};
/* 清單有天氣神陽／天氣神月／天星地行：不用另外勾「天氣地神」，AP 夠就自己放 */
const sky4Want=()=>!C().atk.noPre&&SLC('SKE_ENCHANTING_SKY')>0&&C().atk.rules.some(r=>SK[r.sk]&&AP4SKY.includes(SK[r.sk].c)&&SL(r.sk)>0);
/* 死侍武器：召喚時 5 把，之後每隔""")
R("""for(const r of c.atk.rules){
    const sk=SK[r.sk],L=Math.min(r.lv||1,SL(r.sk));const W=m=>{(S.why=S.why||{})[r.sk]=[m,S.clock]};""","""for(const r0 of c.atk.rules){let r=r0;
    /* v643：缺狀態就先放開狀態的技能（怪物、屬性、隻數、SP 條件照原本那一招） */
    if(!c.atk.noPre&&SK[r0.sk]&&SK[r0.sk].c&&SK[r0.sk].c.startsWith('SKE_')&&SL(r0.sk)>0&&!(r0.once&&t.used[r0.sk])){if(hold4(SK[r0.sk].c))continue;
      const p4=skyPre(SK[r0.sk].c);if(p4&&p4!=='SKE_ENCHANTING_SKY'){if(p4[0]==='!'){(S.why=S.why||{})[r0.sk]=[p4.slice(1),S.clock];continue}
        const id=(SKBY[p4]||[]).find(k=>SL(k)>0);if(id)r=Object.assign({},r0,{sk:id,lv:SL(id),once:false})}}
    const sk=SK[r.sk],L=Math.min(r.lv||1,SL(r.sk));const W=m=>{(S.why=S.why||{})[r0.sk]=[r===r0?m:`要先放「${SK[r.sk].n}」：${m}`,S.clock]};""")
R("if(sk.vs&&!sk.vs(t)){W('對這隻怪物不能用');continue}","""if(sk.vs&&!sk.vs(t)){W(AP4SKY.includes(sk.c)&&sky4Want()?`要先有天氣地神，AP 存到 ${SK[SKBY.SKE_ENCHANTING_SKY[0]].ap(SLC('SKE_ENCHANTING_SKY'))} 會自己放（目前 ${Math.floor(S.ap||0)}）`:sk.c&&NEED4TXT[sk.c]&&!need4Ok(sk.c,t)?NEED4TXT[sk.c]:'對這隻怪物不能用');continue}""")
R("t.used[r.sk]=1;if(S.why)delete S.why[r.sk];t.byMag","t.used[r.sk]=1;if(S.why){delete S.why[r.sk];delete S.why[r0.sk]}t.byMag")
R("""  for(const id in c.buffs){const b=c.buffs[id];if(!b||!b.on||!SL(id)||!SK[id]||typeof SK[id].sp""","""  const sky4=sky4Want();if(sky4)for(const id of SKBY.SKE_ENCHANTING_SKY||[])if(SL(id)&&!c.buffs[id])c.buffs[id]={on:false,lv:SL(id),early:0,spMin:0};
  for(const id in c.buffs){const b=c.buffs[id];if(!b||!(b.on||sky4&&SK[id]&&SK[id].c==='SKE_ENCHANTING_SKY')||!SL(id)||!SK[id]||typeof SK[id].sp""")
R("${itTag(r.sk)}${whyTag((S.why||{})[r.sk])}","${itTag(r.sk)}${skyTag(r.sk)}${whyTag((S.why||{})[r.sk])}")
R("  const rules=c.atk.rules.map((r,i)=>","""  const skyTag=id=>{const k=SK[id]&&SK[id].c,p=AP4SKY.includes(k)?'SKE_ENCHANTING_SKY':/^SKE_(NOON|SUNSET)_BLAST$/.test(k)?'SKE_RISING_SUN':/^SKE_(MIDNIGHT_KICK|DAWN_BREAK)$/.test(k)?'SKE_RISING_MOON':/^SKE_STAR_(BURST|CANNON)$/.test(k)?'SKE_TWINKLING_GALAXY':null;
    return !p||!SL(id)?'':c.atk.noPre?`<span class="note" style="font-size:12px">要先有「${SKN4(p)}」的狀態</span>`:SLC(p)?`<span class="good" style="font-size:12px">缺狀態時自動先放「${SKN4(p)}」${p==='SKE_ENCHANTING_SKY'?'（AP 150）':''}</span>`:`<span class="bad" style="font-size:12px">要先學「${SKN4(p)}」</span>`};
  const rules=c.atk.rules.map((r,i)=>""")
i=s.index("${cC('skNoAutoRs','不要自動把技能消耗品加進回城補給')}");j=s.index('</div>',i)+6
s=s[:j]+"""${SLC('SKE_SKY_MASTERY')?`<div class="row">${cC('atk.noPre','天帝：不要自動先放開狀態的技能')}<span class="note">預設會自動放：天陽、天晨一陽缺狀態時先放天地一陽；天月、天晨一月先放天地一月；天命落星、天星先放天地萬星；天氣神陽、天氣神月、天星地行等 AP 存到 150 放天氣地神。施放還是照清單順序，想在天氣地神期間優先打天氣神陽，把它按 ▲ 移到最上面（平常放不出來時會跳過，往下打）。</span></div>`:''}"""+s[j:]
R("'掛機技能':['atk.rules',","'掛機技能':['atk.rules','atk.noPre',")
open(p,'w',encoding='utf8').write(s)
