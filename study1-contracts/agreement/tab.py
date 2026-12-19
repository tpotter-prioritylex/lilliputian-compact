import pandas as pd
A=pd.read_pickle('A.pkl');B=pd.read_pickle('B.pkl')
def k(a,b):
    a=a.astype(int);b=b.astype(int);po=(a==b).mean();pa=a.mean();pb=b.mean();pe=pa*pb+(1-pa)*(1-pb)
    return po,(po-pe)/(1-pe) if pe<1 else float('nan')
for c in ['notrain','security','audrep','buyaud','model','supind','outind','buyind','unil','arb','pre','ai','priv']:
    po,kk=k(A[c],B[c]); print(f"{c:8s} {A[c].sum():4d} {B[c].sum():4d} {po*100:5.1f} {kk:5.2f}")
m=pd.read_pickle('m.pkl')
for f,lab in [('liability_cap','cap'),('impartiality','Y'),('training_integrity','Y')]:
    a=m[f+'_m']==lab;b=m[f+'_c']==lab;po,kk=k(a,b);print(f,a.sum(),b.sum(),round(po*100,1),round(kk,2))
# adjudicated buyind: codex, but check mine-Y codex-N none; U 7
print((m.buyer_indemnifies_m=='U').sum())
# excluding google service-specific
g=m.record_id.str.startswith('go-special')
po,kk=k(A.buyind[~g.values],B.buyind[~g.values]);print('buyind excl go-special',po,kk,(~g).sum())
print('go-special n',g.sum())
