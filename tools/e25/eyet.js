(()=>{const out=[],ok=(n,c,x)=>out.push((c?'✓ ':'✗ ')+n+(x!=null?'：'+x:''));
for(const [k,n,s] of [['i2202','太陽眼鏡[1]',2500],['i2204','眼鏡[1]',2000]]){const b=BASE[k];ok(k,b&&b.n===n&&b.slots===1&&b.nr===1&&b.w===10&&b.sell===s&&!b.def&&b.slot==='head'&&hlOf(k)==='m'&&!refRow(k),JSON.stringify(b));
 ok(k+' 沒有能力',!effText(cardEff(k,cardCtx(S,0,0)).e),effText(cardEff(k,cardCtx(S,0,0)).e));
 ok(k+' 沒進箱子／商店／掉落',!Object.values(BOXP).some(L=>L.some(x=>x[0]===k))&&!Object.values(MON).some(m=>(m.drops||[]).some(d=>d[0]===k))&&!GD.towns.some(t=>Object.values(t.s).some(L=>L.includes&&L.includes(k))));
 ok(k+' 取得方式',1,(acqBuild().A[k]||[]).map(e=>e.w).join('；'));ok(k+' 圖示',!!HGIMG[k]&&!!icoSrc(k))}
/* 各期：總和 100%、舊的內容不變 */
const old=gaShuf(GA_ALL.filter(x=>!x[1]&&!GA_NEW.includes(x[0])).map(x=>x[0]),11);ok('GA_NORL',GA_NORL.length===205&&old.every((k,i)=>GA_NORL[i]===k),GA_NORL.length);
const has=[];for(let p=0;p<14;p++){const P=gaPool(p),t=GA_P4T+P.sh.length*GA_PSH+P.tops.length*GA_P_TOP+P.nor.length*GA_P_NOR+P.cons.reduce((a,x)=>a+x[2],0);if(Math.abs(t-100)>1e-6)ok('第'+(p+1)+'期總和',0,t);if(GA_NEW.every(k=>P.nor.includes(k)))has.push((p+1)+'期 '+new Date(GA_EPOCH+p*GA_DAYS*864e5+288e5).toISOString().slice(0,10));if(p<6)ok('第'+(p+1)+'期原本 30 件不變',old.slice(p*30,p*30+30).every(k=>P.nor.includes(k)))}ok('有洞版的期',has.length>0,has.join('、'));
const P=gaPool(3),c={};const N=400000;for(let i=0;i<N;i++){const o=gaRoll(P);c[o.k]=(c[o.k]||0)+1}for(const k of [...GA_NEW,'i12208','i6225'])ok('第4期抽 '+ITEMS[k].n,c[k]>0,(c[k]*100/N).toFixed(2)+'%');
/* 套裝：洞版＝無洞版；插卡 */
S.job='novice';S.lv=275;for(const k of STN)S.st[k]=100;const ev=(m,l)=>{S.eq={};if(m)S.eq.headm=m;if(l)S.eq.headl=l;EBV++;const v=EB();return [v.combos.length,effText(Object.fromEntries(Object.entries(v).filter(([k])=>k!=='combos')))]};
for(const l of ['i28502','i420425'])for(const [a,b] of [['i2201','i2202'],['i2203','i2204']]){const x=ev(a,l),y=ev(b,l);const f=s=>s.replace(/黑暗抵抗[^、]*、?|、?黑暗抵抗[^、]*/,'');ok(ITEMS[l].n+'＋'+ITEMS[b].n,y[0]===1&&f(x[1])===f(y[1]),y[0]+'｜'+y[1].slice(0,200)+(f(x[1])===f(y[1])?'':'\n   無洞版 '+x[1]))}
const cd=Object.keys(BASE).find(k=>!k.includes('|')&&BASE[k].t==='card'&&BASE[k].ctype==='head'&&effText(cardEff(k,cardCtx(S,0,0)).e));const kk=mkKey('i2202',[cd],0);ok('插卡',ev(kk)[1]!==''&&ITEMS[kk],ITEMS[kk].n+' → '+ev(kk)[1]);ok('插卡後套裝還在',ev(kk,'i420425')[0]===1);
return out.join('\n')})()
