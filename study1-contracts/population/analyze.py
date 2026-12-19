import json,csv,re,collections
import pandas as pd
C=json.load(open('codes_first.json'))
cat=list(csv.DictReader(open('Archive_records_384.csv',encoding='utf-8-sig')))
rows=[]
for r in cat:
    aid=r['assessment_id'] or r['record_id']
    c=C.get(r['assessment_file'].replace('.txt',''))
    if not c: print('missing',r['record_id'],r['assessment_file']); continue
    d={k:r[k] for k in ['record_id','family','provider','document_kind','archive_category','archive_audience','agreement_group','catalog_year']}
    for k,v in c.items():
        if k not in ('id','ev','_b'): d[k]=v
    ev=c.get('ev',{}) or {}
    e=str(ev.get('cd_training',''))
    d['notrain_express']= c['cd_training']=='restricted' and bool(re.search(r'train|improv|develop|model',e,re.I))
    d['cd_limit']=c['cd_training']=='restricted'
    d['ev']=ev
    rows.append(d)
df=pd.DataFrame(rows); df.to_pickle('pop.pkl')
print(len(df))
Y=lambda s:(s=='Y')
ind={'Data kept out of training (express)':df.notrain_express,'Any limit on use of customer data':df.cd_limit,
 'Security duty':Y(df.security),'Audit reports':Y(df.audit_reports),'Buyer may audit/inspect':Y(df.buyer_audit),
 'Audit reaches models':df.audit_scope=='model','Buyer may test model':Y(df.eval_testing),'Supplier indemnifies buyer':Y(df.ip_indemnity),
 'Indemnity covers AI output':Y(df.output_indemnity),'Buyer indemnifies supplier':Y(df.buyer_indemnifies),'Liability capped':df.liability_cap=='cap',
 'Supplier can change terms alone':Y(df.unilateral_change),'Disclose when law requires':Y(df.compelled_disclosure),'Notice of legal demands':Y(df.compelled_notice),
 'Notice of model changes':Y(df.model_change_notice),'Impartiality promise':Y(df.impartiality),'Training-integrity promise':Y(df.training_integrity),
 'AI safety commitment':Y(df.safety_conduct),'Reach beyond service':Y(df.reach_beyond),'Pre-run check':Y(df.pre_run_check),'No third-party beneficiaries':Y(df.tpb_excluded),'Arbitration':Y(df.arbitration)}
for k,v in ind.items(): df['i_'+k]=v
df.to_pickle('pop.pkl')
print(pd.Series({k:f'{v.sum()} ({100*v.mean():.0f}%)' for k,v in ind.items()}))
print(df.cd_training.value_counts())
aud=df.archive_audience.replace({'Business|Developer':'Business','Individual|Developer':'Individual'})
df['aud']=aud
t=df.groupby('aud')[[c for c in df if c.startswith('i_')]].mean().mul(100).round(0).T
t.loc['N']=df.aud.value_counts()
print(t.to_string())
