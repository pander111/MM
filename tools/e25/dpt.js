/* v613：浸透勁類。gt.py tools/e25/dpt.js，每行最後要是 OK */
(()=>{const o=[];S.job='windhawk';S.lv=250;S.trans=1;for(const k in S.st)S.st[k]=100;S.buffs={};S.sk={};SKV++;
const bow='i700093',d0=c=>{S.eq={weapon:mkKey(bow,c,10,[],0)};EBV++;return D()};
const M=[];MAPS.forEach(m=>(m.mons||[]).forEach(x=>{if((x.n==='阿卡布'||x.n==='塔皮')&&!M.some(y=>y.n===x.n&&(y.reb||0)===(x.reb||0)))M.push(x)}));
const avg=(d,t,opt)=>{let s=0;for(let i=0;i<4000;i++)s+=physDmg(d,t,10,'無',0,{sure:1,lng:true,...opt}).dmg;return s/4000};
for(const x of M){const t=mkMob(x),d=d0(['card_4399']);t.ele='無1';const z={...t,def:0,vdef:0,rdef:0};
 const a=avg(d,t),b=avg(d,z),eff=physDmg.toString().length&&hDef(t)/2*10*(1+(d.E.atkP||0)/100)*(1+(d.E.longP||0)/100)*modMul(d,t)*(1+(d.patk||0)/100)*(1+(d.E.ncP||0)/100)*(1-resRed(tRes4(t)||0));
 const n=avg(d0([]),t);o.push([x.n,'難度'+(x.reb||0),'DEF '+hDef(t),'沒插卡 '+Math.round(n),'插卡 '+Math.round(a),'打 0 防 '+Math.round(b),Math.abs(a-b-eff)<b*.02?'OK':'錯 '+eff].join('｜'));
 const d5=D(),s5=avg(d5,t,{def50:1}),s0=avg(d5,z,{def50:1});o.push('　技能（浸透勁／絕對貫穿）差 '+Math.round(s5-s0)+(s5>s0?' OK':' 錯'))}
const t=mkMob(M[0]);const h=hDef(t);t.def=Math.floor(t.def*.5);o.push('破甲後 DEF '+h+' → '+Math.round(hDef(t))+(hDef(t)<h?' OK':' 錯'));
for(const c of ['card_4399','card_27210'])for(const n of [1,2])o.push(BASE[c].n+' ×'+n+' '+((()=>{const d=d0(Array(n).fill(c)),t=mkMob(M[0]),z={...t,def:0,vdef:0,rdef:0};const q=avg(d,t)/avg(d,z);return q>1&&q<1.08})()?'OK':'錯'));o.push(BASE.card_4399.d);return o.join('\n')})()
