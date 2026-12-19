import pandas as pd, numpy as np, sys
mine=pd.read_csv('../population/population_codes.csv',dtype=str).fillna('')
cx=pd.read_csv('../second-model/codex_codes.csv',dtype=str).fillna('')
excl={'go-special-20240409'}
m=mine.merge(cx,on='record_id',suffixes=('_m','_c'))
print('matched',len(m),'mine',len(mine),'cx',len(cx))
m=m[~m.record_id.isin(excl)]
print('after excl',len(m))
def kappa(a,b):
    cats=sorted(set(a)|set(b)); n=len(a)
    po=(a==b).mean()
    pe=sum((a==c).mean()*(b==c).mean() for c in cats)
    return po,(po-pe)/(1-pe) if pe<1 else float('nan')
yn=['security','audit_reports','buyer_audit','eval_testing','ip_indemnity','output_indemnity','buyer_indemnifies','unilateral_change','compelled_disclosure','compelled_notice','model_change_notice','impartiality','training_integrity','safety_conduct','reach_beyond','pre_run_check','tpb_excluded','arbitration']
cat=['doc','cd_training','audit_scope','liability_cap']
rows=[]
for f in yn+cat:
    a=m[f+'_m'].str.strip(); b=m[f+'_c'].str.strip()
    if f=='cd_training':
        b2=b.replace({'services_only':'silent'})
        po,k=kappa(a,b2)
        rows.append((f+' (services_only->silent)',len(a),round(po*100,1),round(k,3),'',''))
    po,k=kappa(a,b)
    ym=(a=='Y').sum(); yc=(b=='Y').sum()
    rows.append((f,len(a),round(po*100,1),round(k,3),ym,yc))
    # restricted binary
r=pd.DataFrame(rows,columns=['field','n','agree%','kappa','mineY','codexY'])
print(r.to_string(index=False))
# binary restricted
a=(m.cd_training_m=='restricted');b=(m.cd_training_c=='restricted')
print('restricted binary',kappa(a.astype(int),b.astype(int)),a.sum(),b.sum())
m.to_pickle('m.pkl')
