/* v615：雙手拿武器。gt.py tools/e25/dualt.js，最後一行要是全部 OK */
(async()=>{const o=[],bad=[];const dg=Object.keys(BASE).find(k=>BASE[k].n==='短劍'&&BASE[k].t==='eq')||Object.keys(BASE).find(k=>BASE[k].wc==='dagger'&&!BASE[k].jobs&&(BASE[k].lv||0)<2);
const yes=['assassin','t_assassin','guillotine','shadow_cross','kagerou','oboro','shinkiro','shiranui'];
const test=j=>{S.job=j;S.lv=JOBS[j].four?230:JOBS[j].tier===4?150:99;S.trans=1;EBV++;S.eq.weapon=null;S.eq.shield=null;
 const D2=Object.keys(BASE).find(k=>{const b=BASE[k];return b.t==='eq'&&b.wc==='dagger'&&b.slot==='weapon'&&(b.lv||0)<=99&&!k.includes('|')&&canWield(ITEMS[k])});if(!D2)return null;
 S.inv[D2]=2;const has=dualJob()&&dualItem(ITEMS[D2]);const c=a=>{const x=document.createElement('button');x.dataset.a=a;x.dataset.k=D2;panel.appendChild(x);x.click();x.remove()};c('equip');c('equipL');
 return [has,S.eq.weapon===D2,S.eq.shield===D2,ITEMS[D2].n]};
for(const j in JOBS){const r=test(j);if(!r)continue;const w=yes.includes(j);const ok=r[0]===w&&r[1]&&r[2]===w;if(w)o.push(JOBS[j].n+'｜按鈕 '+r[0]+'｜右手 '+r[1]+'｜左手 '+r[2]+'｜'+r[3]);if(!ok)bad.push(j+JSON.stringify(r))}
/* 真的背包畫面有沒有「裝左手」 */for(const j of ['shinkiro','shiranui','kagerou','night_watch']){test(j);S.inv={};S.eq.weapon=S.eq.shield=null;const D2=Object.keys(BASE).find(k=>BASE[k].t==='eq'&&BASE[k].wc==='dagger'&&BASE[k].n.startsWith('短劍'))||'i1201';S.inv[D2]=2;tab='bag';renderTab();const n=panel.querySelectorAll('[data-a=equipL]').length;o.push(JOBS[j].n+' 背包「裝左手」按鈕 '+n);if(j!=='night_watch'&&!n)bad.push('btn '+j);if(j==='night_watch'&&n)bad.push('btn nw')}
/* 雙手武器不能塞左手 */S.job='shinkiro';S.eq.weapon=null;const hs=Object.keys(BASE).find(k=>BASE[k].wc==='huuma'&&canWield(ITEMS[k]));o.push('風魔飛鏢左手 '+(hs?dualItem(ITEMS[hs]):'無'));if(hs&&dualItem(ITEMS[hs]))bad.push('huuma');
o.push(bad.length?'錯 '+bad.join():'全部 OK');return o.join('\n')})()
