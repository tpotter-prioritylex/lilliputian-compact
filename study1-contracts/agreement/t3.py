import pandas as pd, numpy as np
df=pd.read_pickle('../population/pop.pkl')
print([c for c in df.columns if not c.startswith('i_')])
m=pd.read_pickle('m.pkl')
# try reconstruct ai_specific
Y=lambda s:s=='Y'
ai=Y(df.output_indemnity)|Y(df.safety_conduct)|Y(df.impartiality)|Y(df.training_integrity)
print('ai match', (ai.astype(int)==df.ai_specific.astype(int)).mean())
for name,dp in [('cd|sec',(df.cd_training=='restricted')|Y(df.security)),('sec',Y(df.security)),('cd_limit|sec|audrep',(df.cd_training=='restricted')|Y(df.security)|Y(df.audit_reports))]:
    print(name,(dp.astype(int)==df.data_prot.astype(int)).mean())
print(df[['record_id','yb']].head())
