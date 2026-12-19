import pandas as pd, json
m=pd.read_pickle('m.pkl')
d=m[(m.buyer_indemnifies_m=='N')&(m.buyer_indemnifies_c=='Y')]
print(d.provider.value_counts().head(15)); print(d.doc_c.value_counts())
import random
random.seed(1)
for i in random.sample(list(d.index),14):
    r=m.loc[i]
    try: e=json.loads(r.ev).get('buyer_indemnifies','')
    except Exception: e='?'
    print(r.record_id,'|',r.provider,'|',r.doc_c,'|',e[:260])
