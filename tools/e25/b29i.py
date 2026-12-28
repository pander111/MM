# v609：二道聖光→聖光打擊、萬丈深淵→深淵墳場（只改 index.html，不能重跑兩次）
import re
p='/home/claude/mm/index.html';s=open(p,encoding='utf8').read()
a="  if(buffOnC('DK_CHARGINGPIERCE')&&wcls()==='spear')S.cp4";assert s.count(a)==1
s=s.replace(a,"""  /* v609：普攻自詠（機率暫定，台版只寫「有機率」）。用學會的等級、不恢復 AP */
  if(t.cur>0&&(L=SLC('CD_PETITIO'))&&buffOnC('AB_DUPLELIGHT')&&!RANGED.has(wcls())&&['mace','book'].includes(wcls())&&R()*100<PETI_P(L))autoCast(d,t,'CD_PETITIO',L,'二道聖光：');
  if(t.cur>0&&(L=SLC('ABC_ABYSS_SQUARE'))&&buffOnC('ABC_FROM_THE_ABYSS')&&R()*100<SQUARE_P)autoCast(d,t,'ABC_ABYSS_SQUARE',L,'萬丈深淵：');
"""+a)
a="/* v608：普攻觸發的範圍追擊";assert s.count(a)==1
s=s.replace(a,"const PETI_P=L=>L,SQUARE_P=10;/* 暫定：聖光打擊等級×1%、深淵墳場 10%（台版玩家實測） */\n"+a)
a="× Base Lv/100）`}";i=s.index("來自深淵：召喚 5 顆深淵球");j=s.index(a,i);assert j-i<200
s=s[:j]+"× Base Lv/100，打 5 下、範圍 9×9）；學會深淵墳場時，普通攻擊 10% 機率自動施放（機率暫定）`}"+s[j+len(a):]
m=re.search(r"\n AB_DUPLELIGHT:\{.*",s);l=m[0];k=l.rindex("`}");l2=l[:k]+"；學會聖光打擊、拿鈍器或書時，近距離普攻有「聖光打擊等級×1%」機率自動施放（機率暫定）"+l[k:]
s=s.replace(l,l2);open(p,'w',encoding='utf8').write(s)
