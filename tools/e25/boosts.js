/* gt.py tools/e25/boosts.js（v620）：加成道具從倉庫拿。每行最後要是 OK */
(async()=>{const o=[],wait=ms=>new Promise(r=>setTimeout(r,ms));while(FF)await wait(100);halt();const T=(n,v,ok)=>o.push(n+'｜'+JSON.stringify(v)+'｜'+(ok?'OK':'✗✗✗'));const c=C(),Ks=Object.keys(BOOSTI);
 const go=(a,st,inv,stor)=>{S.boost={};for(const k of Ks){delete S.inv[k];delete ROOT.stor[k]}Object.assign(S.inv,inv);Object.assign(ROOT.stor,stor);c.boostAuto=Object.fromEntries(a.map(k=>[k,true]));c.boostStor=st;autoBoost();autoBoost();return Ks.map(k=>(S.inv[k]||0)+'/'+(ROOT.stor[k]||0)).join(' ')};
 let r=go(['i12208','i12210'],true,{},{i12208:5,i12210:5});T('倉庫各拿 1 個',r,r==='0/4 0/0 0/4 0/0');
 r=go(['i12208','i12210'],false,{},{i12208:5,i12210:5});T('沒勾不拿',r,r==='0/5 0/0 0/5 0/0');
 r=go(['i12208'],true,{i12208:2},{i12208:5});T('先用背包',r,r==='1/5 0/0 0/0 0/0');
 r=go(Ks,true,{},{i12208:5,iexp2:5,i12210:5,idrop2:5});T('都勾只用強化版',r,r==='0/5 0/4 0/5 0/4');
 r=go(Ks,true,{},{i12208:5,i12210:5});T('沒有強化版用普通版',r,r==='0/4 0/0 0/4 0/0');
 r=go(['i12208'],true,{},{i12208:1});T('用到最後 1 個',r,r==='0/0 0/0 0/0 0/0');
 for(const h of [5,24]){S.boost={};for(const k of Ks){delete S.inv[k];delete ROOT.stor[k]}ROOT.stor.i12208=500;ROOT.stor.i12210=500;c.boostAuto={i12208:true,i12210:true};c.boostStor=true;c.deathStop=0;c.autoRevive=true;c.stop90=false;S.lv=99;S.hp=D().maxHp;S.auto=true;c.map=0;offlineRun(h*3600000);while(FF)await wait(200);halt();const u=[500-(ROOT.stor.i12208||0),500-(ROOT.stor.i12210||0)];T('離線 '+h+' 小時用掉',u,u.every(x=>Math.abs(x-h*2)<=Math.max(2,h*.5)))}
 $('ovl').hidden=true;const h=autoView();T('設定畫面',[h.includes('data-c="boostStor"'),h.includes('data-c="boostAuto.i12208"')],h.includes('data-c="boostStor"')&&h.includes('data-c="boostAuto.i12208"'));
 delete c.boostAuto;sp_(C(),'boostAuto.i12210',true);T('設定存得進去',c.boostAuto,c.boostAuto&&c.boostAuto.i12210===true);
 tab='auto';renderTab();const el=document.querySelector('[data-c="boostStor"]');if(el){let d=el.closest('details');while(d){d.open=true;d=d.parentElement.closest('details')}el.scrollIntoView({block:'center'})}return o.join('\n')})()
