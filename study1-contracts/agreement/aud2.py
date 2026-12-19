import pandas as pd
m=pd.read_pickle('m.pkl')
def kappa(a,b):
    cats=sorted(set(a)|set(b)); po=(a==b).mean()
    pe=sum((a==c).mean()*(b==c).mean() for c in cats)
    return po,((po-pe)/(1-pe) if pe<1 else float('nan'))
figf=['ip_indemnity','buyer_indemnifies','arbitration','unilateral_change','buyer_audit','audit_reports','cd_training']
print(m.aud.value_counts())
for g,d in m.groupby('aud'):
    print('==',g,len(d))
    for f in figf:
        a=d[f+'_m'];b=d[f+'_c']
        po,k=kappa(a,b)
        if f=='cd_training':
            ym=(a=='restricted').mean();yc=(b=='restricted').mean()
        else:
            ym=(a=='Y').mean();yc=(b=='Y').mean()
        print(f"  {f:20s} agree {po*100:5.1f} k {k:5.2f}  mine {ym*100:4.0f}%  codex {yc*100:4.0f}%")
# audit_scope model
print(m.loc[m.audit_scope_c=='model',['record_id','provider','audit_scope_m','buyer_audit_m','buyer_audit_c']].to_string())
# confusion buyer_indemnifies
print(pd.crosstab(m.buyer_indemnifies_m,m.buyer_indemnifies_c))
print(pd.crosstab(m.tpb_excluded_m,m.tpb_excluded_c))
print(pd.crosstab(m.training_integrity_m,m.training_integrity_c))
print(pd.crosstab(m.audit_reports_m,m.audit_reports_c))
print(pd.crosstab(m.cd_training_m,m.cd_training_c))
