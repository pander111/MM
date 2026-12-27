/* 忍者符咒：0／1／10 張時，實際傷害、公式、說明是否一致；異屬性符沒有加成；怪物實打。gt.py tools/e25/chmt.js，每行最後要是 OK */
(()=>{const o=[];S.job='ninja';S.lv=150;S.trans=1;for(const k in S.st)S.st[k]=100;
for(const c in CHMAT){const id=SKBY[c][0],sk=SK[id],[e,v,h]=CHMAT[c];S.sk={[id]:sk.max};SKV++;const L=sk.max,r=[];let ok=1;
 for(const [x,n] of[[e,0],[e,1],[e,10],[e==='火'?'水':'火',10]]){S.charm=n?{ele:x,n}:null;EBV++;const d=D(),f=fxCalc(sk,L),want=sk.chm.m0(L)+(x===e?v*n/100/h:0);let s=0;for(let i=0;i<2000;i++)s+=magDmg(d,FXT(),sk.mul(L)*skaM(d,sk.c),sk.ele);s/=2000;
  if(Math.abs(f.mul-want)>1e-6||Math.abs(s-f.v)>Math.max(2,f.v*.02)||/undefined|NaN/.test(fxBody(id)+sk.d(L)))ok=0;r.push(x+n+'='+Math.round(s))}
 o.push(sk.n+' '+r.join(' ')+' '+(ok?'OK':'錯'))}
const id=SKBY.NJ_BAKUENRYU[0];for(const n of[10,0]){S.charm=n?{ele:'火',n}:null;S.sk={[id]:5};EBV++;SKV++;o.push(SK[id].d(5)+'\n'+fxBody(id))}
/* 真的走戰鬥流程 fight()，讀打掉的血量 */
{const c=C();halt();c.atk.rules=[{sk:id,lv:5,spPct:0}];c.healSk.on=false;for(const k in c.buffs)c.buffs[k].on=false;const M=Object.values(MON).find(m=>/^無/.test(m.ele)&&m.size==='中'&&!m.boss&&!m.mvp&&m.lv<60);const q=[];
for(const n of[0,5,10]){let s=0,k=0;for(let i=0;i<200;i++){engage({...M,hp:1e8});halt();target.dist=2;target.cur=1e8;S.charm=n?{ele:'火',n,q:Array(n).fill(S.clock+3e5)}:null;EBV++;const d=D();S.hp=d.maxHp;S.sp=d.maxSp;S.inv.i7521=99;S.cdU={};S.sts={};fight(d);halt();const x=target?1e8-target.cur:0;if(x>0){s+=x;k++}}q.push(n+' 張='+Math.round(s/k)+'（'+k+' 次）')}
o.push('實戰 '+M.n+' MDEF '+M.mdef+' '+q.join(' '))}
S.charm={ele:'火',n:10};EBV++;ui.fxO={[id]:1};
return o.join('\n')})()
