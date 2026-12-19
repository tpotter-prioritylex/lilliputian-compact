import pandas as pd
m=pd.read_pickle('m.pkl')
F=['doc','cd_training','security','audit_reports','buyer_audit','audit_scope','eval_testing','ip_indemnity','output_indemnity','buyer_indemnifies','liability_cap','unilateral_change','compelled_disclosure','compelled_notice','model_change_notice','impartiality','training_integrity','safety_conduct','reach_beyond','pre_run_check','tpb_excluded','arbitration']
tot=0;ag=0;ks={}
def kappa(a,b):
    cats=sorted(set(a)|set(b)); po=(a==b).mean()
    pe=sum((a==c).mean()*(b==c).mean() for c in cats); return (po-pe)/(1-pe) if pe<1 else float('nan')
for f in F:
    a=m[f+'_m'].str.strip();b=m[f+'_c'].str.strip()
    if f=='cd_training': b=b.replace({'services_only':'silent'})
    ag+=(a==b).sum();tot+=len(a);ks[f]=kappa(a,b)
print(ag,tot,ag/tot)
s=pd.Series(ks).sort_values();print(s.round(2).to_string())
print('k>=.8',(s>=.8).sum(),'.6-.8',((s>=.6)&(s<.8)).sum(),'<.6',(s<.6).sum())
g=m.record_id.str.startswith('go-special');print('go-special share of disagreements')
dis=sum(((m[f+'_m']!=m[f+'_c'])&g).sum() for f in F if f!='cd_training'); alld=sum((m[f+'_m']!=m[f+'_c']).sum() for f in F if f!='cd_training'); print(dis,alld)
