import pandas as pd
m=pd.read_pickle('m.pkl')
print([c for c in m.columns if 'aud' in c.lower() or 'year' in c.lower()][:20])
