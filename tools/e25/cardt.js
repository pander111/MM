/* v624 測試：21 點結算與拿回率、大老二牌型／壓牌／整局模擬 */
(()=>{const out=[],ok=(n,c)=>out.push((c?'OK ':'NG ')+n);const sv0=bjSave;bjSave=()=>{};mjSnd.say=mjSnd.clack=mjSnd.win=mjSnd.unlock=()=>{};const F=fun();F.diceSkip=true;F.debt=0;
const P=t=>t.split(' ').map(x=>PK.R.indexOf(x.slice(1))*4+"CDHS".indexOf(x[0])),K=t=>B2.kind(P(t)),bt=(a,b)=>B2.beats(K(a),K(b));
ok('單張 黑桃2 最大',K('S2').v===51&&bt('S2','H2')&&bt('H2','SA')&&bt('D3','C3'));
ok('對子比花色',bt('S3 C3','H3 D3'));ok('不成對',!K('S3 S4')&&!K('S3 D3 H3'));
ok('順子順序',bt('C2 D3 C4 C5 C6','S10 SJ SQ SK DA')&&bt('C10 DJ CQ CK CA','S9 S10 SJ SQ DK')&&bt('C3 D4 C5 C6 C7','SA S2 S3 S4 D5'));
ok('不合法順子',!K('CJ DQ CK CA C2')&&!K('CQ DK CA C2 C3')&&!K('CK DA C2 C3 C4'));ok('沒有同花',!K('C3 C5 C7 C9 CJ'));
ok('A2345 比 5 的花色',bt('CA C2 C3 D4 S5','SA S2 S3 S4 H5'));
ok('葫蘆／順子不能互壓',!bt('C3 D3 H3 C4 D4','C4 D5 C6 C7 C8')&&!bt('C4 D5 C6 C7 C8','C3 D3 H3 C4 D4'));
ok('鐵支',bt('C3 D3 H3 S3 C4','S2')&&bt('C3 D3 H3 S3 C4','S2 H2')&&!bt('S2','C3 D3 H3 S3 C4')&&bt('C4 D4 H4 S4 C3','C3 D3 H3 S3 C4'));
ok('同花順',bt('CA C2 C3 C4 C5','C2 D2 H2 S2 C6')&&!bt('C2 D2 H2 S2 C6','CA C2 C3 C4 C5')&&bt('CA C2 C3 C4 C5','S2'));
/* 整局：四家都電腦 */
let bad=0,w=[0,0,0,0],mv=0,amt=0,ms=0,net=0;const N=1500,nm=['你','A','B','C'];const t0=performance.now();
for(let i=0;i<N;i++){const st=B2.newGame(0,nm,[null,0,1,2]);st.auto=true;if(!st.hands[st.turn].includes(0))bad++;let g=0;while(st.phase!=='end'&&g++<400){const l=st.last,b=st.hands.flat().length,s=st.turn;const q=performance.now();B2.step(st);ms=Math.max(ms,performance.now()-q);const a=st.hands.flat().length;if(st.phase!=='end'&&l&&st.last&&st.last!==l&&!B2.beats(st.last.k,l.k))bad++;if(a>b)bad++}
 if(st.phase!=='end'){bad++;continue}w[st.win]++;mv+=g;const T=st.pay.reduce((a,p)=>a+p.amt,0);amt+=T;net+=st.win===0?T:-st.pay.find(p=>p.p===0).amt}
ok('大老二 '+N+' 局都正常結束',!bad);out.push(`   勝場 ${w}，平均 ${(mv/N).toFixed(0)} 手，平均每局 ${(amt/N/1e4).toFixed(1)} 張，最慢一步 ${ms.toFixed(0)}ms，玩家淨 ${(net/N/1e4).toFixed(2)} 張／局`);
/* 結算：贏、輸、欠款 */
const go=(win,z)=>{const st=B2.newGame(1,nm,[null,0,1,2]);st.ci=CUR;st.hands=[[5],[5],[6],[7]].map((x,i)=>i===win?[0]:Array.from({length:11},(_,k)=>k+4));st.turn=win;F.b2=st;S.zeny=z;F.coin=0;F.debt=0;B2.play(st,win,[0]);b2Settle();b2Settle();return[S.zeny,F.coin,F.debt]};
ok('贏：3×11×2×10 幣＝660',String(go(0,5e6))==='5000000,660,0');ok('輸：扣 220 萬',String(go(2,5e6))==='2800000,0,0');ok('輸不夠：記欠款',String(go(1,1000000))==='0,0,120');F.debt=0;F.b2=null;
/* 21 點：亂數打 4 萬局，簡單打法（小於 17 要牌） */
const run=(n,f)=>{F.bet=1e6;F.coin=0;F.bj=null;S.zeny=1e13;for(let i=0;i<n;i++){bjStart();let g=0;while(F.bj.phase!=='end'&&g++<30)bjClick(f(F.bj))}return[(S.zeny-1e13+F.coin*1e4)/(n*1e6)+1,S.zeny]};
const c0=console.error;const a=run(40000,st=>bjSum(st.h[st.cur].c).t<17?'hit':'stand')[0];
const basic=st=>{const h=st.h[st.cur],t=bjSum(h.c),u=bjV(st.d[0]),o=bjOpts(st);if(o.split&&[1,8].includes(bjV(h.c[0])))return'split';if(o.dbl&&(t.t===11||t.t===10)&&u<8&&u>1)return'dbl';if(t.soft)return t.t<18?'hit':'stand';if(t.t<12)return'hit';if(t.t>=17)return'stand';return u>=2&&u<=6&&!(t.t===12&&u<4)?'stand':'hit'};
const b=run(40000,basic)[0];ok(`21 點拿回率 單純打法 ${(a*100).toFixed(1)}%、基本策略 ${(b*100).toFixed(1)}%`,a>.74&&a<.88&&b>.8&&b<.88);
const set=(p,d,dk,acts)=>{S.zeny=1e7;F.coin=0;F.bet=1e6;const st={v:1,ci:CUR,bet:1e6,h:[{c:P(p),b:1e6}],d:P(d),dk:P(dk),cur:0,phase:'play'};S.zeny-=1e6;F.bj=st;if(bjNat(st.d)||bjNat(st.h[0].c))bjEnd(st);for(const x of acts)bjClick(x);return[st.phase,S.zeny,F.coin].join()};
ok('前兩張 21',set('SA SK','S9 S8','C3',[])==='end,9000000,220');ok('都 21 平手退回',set('SA SK','DA DK','C3',[])==='end,10000000,0');ok('莊家 21',set('S10 SK','DA DK','C3',[])==='end,9000000,0');
ok('過五關',set('S2 D2','S10 S9','C2 C3 C4',['hit','hit','hit'])==='end,9000000,200');ok('加倍贏',set('S5 D6','S10 S7','CK',['dbl'])==='end,8000000,330');ok('爆牌',set('S10 D6','S10 S6','CK',['hit'])==='end,9000000,0');ok('一般平手',set('S10 D8','S10 S8','C3',['stand'])==='end,10000000,0');
ok('分牌',set('S8 D8','S10 S7','CK C10 C3',['split','stand','stand'])==='end,8000000,330');
F.bj=null;bjSave=sv0;return out.join('\n')})()
