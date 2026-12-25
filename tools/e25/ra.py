import re,yaml,pickle,os
P='/home/claude/ra/db.pkl'
def load():
  if os.path.exists(P):return pickle.load(open(P,'rb'))
  L=getattr(yaml,'CSafeLoader',yaml.SafeLoader)
  r={f:yaml.load(open(f'/home/claude/ra/{f}.yml',encoding='utf8'),L)['Body'] for f in('item_db_equip','item_combos','item_enchant','item_db_etc','mob_db')}
  pickle.dump(r,open(P,'wb'));return r
