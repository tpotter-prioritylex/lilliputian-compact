import pandas as pd, json, re
m=pd.read_pickle("m.pkl"); p=pd.read_pickle("../population/pop.pkl").set_index("record_id")
m['yb']=m.record_id.map(p.yb)
Y=lambda s:(s=='Y')
def ind(m,s):
    g=lambda f: m[f+s]
    ev=m.ev if s=='_c' else m.record_id.map(p.ev)
    if s=='_c':
        evtr=m.ev.apply(lambda e: json.loads(e).get('cd_training','') if e else '')
    else:
        evtr=ev.apply(lambda e: str((e or {}).get('cd_training','')))
    out=pd.DataFrame({
     'notrain': (g('cd_training')=='restricted')&evtr.str.contains('train|improv|develop|model',case=False,regex=True),
     'security':Y(g('security')),'audrep':Y(g('audit_reports')),'buyaud':Y(g('buyer_audit')),'model':g('audit_scope')=='model',
     'supind':Y(g('ip_indemnity')),'outind':Y(g('output_indemnity')),'buyind':Y(g('buyer_indemnifies')),'unil':Y(g('unilateral_change')),
     'arb':Y(g('arbitration')),'pre':Y(g('pre_run_check'))})
    out['ai']=Y(g('output_indemnity'))|Y(g('safety_conduct'))|Y(g('impartiality'))|Y(g('training_integrity'))
    out['dp']=(g('cd_training')=='restricted')|Y(g('security'))
    out['priv']=out.dp&~out.ai
    out['aud']=m.aud.values; out['yb']=m.yb.values
    return out
A=ind(m,'_m');B=ind(m,'_c')
cols=['notrain','security','audrep','buyaud','model','supind','outind','buyind','unil','arb','pre']
for g in ['Individual','Developer','Education','Business','Public sector','ALL']:
    ma=A if g=='ALL' else A[A.aud==g]; mb=B if g=='ALL' else B[B.aud==g]
    print(f"{g:14s}", ' '.join(f"{c}:{100*ma[c].mean():.0f}/{100*mb[c].mean():.0f}" for c in cols))
order=["2017-21","2022","2023","2024","2025","2026"]
for name,X in [('mine',A),('codex',B)]:
    d=X[X.yb.notna()]; gg=d.groupby('yb')
    print(name,'ai',(100*gg.ai.mean()).reindex(order).round(0).tolist(),'priv',(100*gg.priv.mean()).reindex(order).round(0).tolist(),'audit',(100*gg.buyaud.mean()).reindex(order).round(0).tolist(), 'pre',gg.pre.sum().sum())
# provider-equal weighting codex ai
for name,X in [('mine',A),('codex',B)]:
    X=X.copy(); X['prov']=m.provider.values; d=X[X.yb.notna()]
    print(name,'eqw',d.groupby(['yb','prov']).ai.mean().groupby('yb').mean().mul(100).reindex(order).round(0).tolist())
A.to_pickle('A.pkl');B.to_pickle('B.pkl')
