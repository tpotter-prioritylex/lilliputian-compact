import pandas as pd, json, textwrap
m=pd.read_pickle('m.pkl')
print(m.ev.iloc[0][:600])
print('----')
for rid in ['fed-direct1','gov-clause','gov-draft']:
    r=m[m.record_id==rid].iloc[0]
    print(rid, r.doc_c, r.provider, r.archive_category)
    print(textwrap.shorten(r.ev,3000))
    print(r.notes)
    print('=====')
