/* 逐招比對：傷害公式（fxCalc）和實際傷害（physDmg／magDmg）的平均。gt.py tools/e25/fxt.js */
(()=>{const bad=[],err=[],spec=[];let n=0;S.lv=200;S.trans=1;for(const k in S.st)S.st[k]=100;S.eq.weapon=mkKey(Object.keys(BASE).find(k=>BASE[k].t==='eq'&&BASE[k].slot==='weapon'&&BASE[k].wc==='sword'&&BASE[k].atk>150),[],9,[],0);
for(const id in SK){const sk=SK[id];if(!(sk.k==='atk'||sk.k==='magic')||sk.ni)continue;S.job=JOBS[sk.j]?String(sk.j).replace(/^t_/,''):S.job;if(!JOBS[S.job])continue;S.sk={[id]:sk.max};SKV++;EBV++;if(fxSpec(sk)){spec.push(sk.n);continue}
 try{const L=sk.max,d=D();Object.assign(d.E,{ncP:20,shortP:30,longP:10,atkP:5,race:{無形:7},size:{中:4},mEle:{火:20,水:20,風:20,地:20,聖:20,暗:20,無:20,幽靈:20,毒:20,不死:20},mRace:{無形:9},skAtk:{[sk.c]:15}});d.patk=12;d.smatk=9;
  const D9=D;let r;{const o=ui._;r=fxCalc(sk,L)}
  const N=600;let s=0;const hp=S.hp;for(let i=0;i<N;i++){const t=FXT();if(sk.k==='magic'){s+=magDmg(d,t,sk.mul(L)*(sk.mulT?sk.mulT(t,L):1)*skaM(d,sk.c),sk.ele)}else{const m=(sk.mulD?sk.mulD(L,d,t):sk.mul(L))*(sk.mulT?sk.mulT(t,L):1)*skMulX(sk);s+=(physDmg(d,t,m,sk.ele,sk.flat?sk.flat(L,d):0,{sure:1,nodef:sk.nodef,vitdef:sk.vitdef,pure:sk.pure,nocard:sk.nocard,base:sk.base?((a,b)=>sk.base(L,a,b)):null,noEdp:EDPX.has(sk.c),lng:skLong(sk,L),nc:sk.c}).dmg||0)*skaM(d,sk.c)}}S.hp=hp;
  const a=s/N;n++;if(Math.abs(a-r.v)>Math.max(3,a*.015))bad.push([sk.c,sk.n,Math.round(a),Math.round(r.v),r.T.join(' ')]);const h=fxBody(id);if(/undefined|NaN|object/.test(h))err.push([sk.n,h])}catch(e){err.push([sk.c,String(e)])}}
return JSON.stringify({n,bad,err,spec:spec.join('、')},null,1)})()
