import json,sys
F=['arb_required','arb_who','arb_forum_rules','injunctive_in_arbitration','small_claims_carveout','provider_court_carveout','provider_carveout_asymmetric','optout_days','optout_method','class_waiver','jury_waiver','mass_arb_rules','mass_arb_detail','public_injunctive','informal_period_days','governing_law','forum','regional_exceptions','halt_by_individual','halt_note','notes']
def norm(o):
  codes={'record_id':o['record_id']}; ev=[]
  for f in F:
    v=o.get(f,'')
    if isinstance(v,dict):
      codes[f]=str(v.get('code','')); 
      for e in v.get('evidence',[]) or []: ev.append((f,e['line'],e['quote']))
    else: codes[f]='' if v is None else str(v)
  E=o.get('evidence')
  if isinstance(E,dict):
    for f,l in E.items():
      for e in (l if isinstance(l,list) else [l]):
        if isinstance(e,dict): ev.append((f,e['line'],e['quote']))
  elif isinstance(E,list):
    for e in E: ev.append((e.get('field','?'),e['line'],e['quote']))
  for k,v in o.items():
    if k.endswith('_evidence') and isinstance(v,list):
      for e in v: ev.append((k[:-9],e['line'],e['quote']))
  return codes,ev
def load(paths):
  out={}
  for p in paths:
    for o in json.load(open(p)): out[o['record_id']]=norm(o)
  return out
