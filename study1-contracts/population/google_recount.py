"""Recount with one version per document (family), to test whether Google's many
dated versions drive the population findings. Reads pop.pkl (from analyze.py) and,
if present, the private recheck codes for the buyer-covers field."""
import sys, pandas as pd, numpy as np
pop = sys.argv[1]; cxp = sys.argv[2] if len(sys.argv) > 2 else None
df = pd.read_pickle(pop)
df['date'] = pd.to_datetime(df.record_id.str.extract(r'(\d{8})$')[0], format='%Y%m%d', errors='coerce')
df['cy'] = pd.to_numeric(df.catalog_year, errors='coerce')
if 'aud' not in df: df['aud'] = df.archive_audience.replace({'Business|Developer':'Business','Individual|Developer':'Individual'})
if cxp:
    cx = pd.read_csv(cxp, dtype=str).fillna('').set_index('record_id')
    df['bi_recheck'] = df.record_id.map(cx.buyer_indemnifies).eq('Y')
else:
    df['bi_recheck'] = np.nan
# latest version of each family: undated current form wins, else latest date
df['rank'] = df.date.fillna(pd.Timestamp('2100-01-01'))
one = df.sort_values('rank').groupby('family').tail(1)
print(f'records {len(df)}  documents {len(one)}  Google records {100*(df.provider=="Google").mean():.0f}%  Google documents {100*(one.provider=="Google").mean():.0f}%')
F = {'buyer audit':'i_Buyer may audit/inspect', 'audit reports':'i_Audit reports',
     'supplier covers buyer':'i_Supplier indemnifies buyer', 'buyer covers (direct)':'i_Buyer indemnifies supplier',
     'buyer covers (incl. carried over)':'bi_recheck', 'arbitration':'i_Arbitration',
     'supplier may rewrite alone':'i_Supplier can change terms alone', 'pre-run check':'i_Pre-run check',
     'audit reaches model':'i_Audit reaches models'}
def tab(d):
    out = {}
    for a in ['Business','Individual','Public sector']:
        s = d[d.aud == a]; out[a+f' (n={len(s)})'] = {k: round(100*s[c].astype(float).mean()) for k,c in F.items()}
    out[f'All (n={len(d)})'] = {k: round(100*d[c].astype(float).mean()) for k,c in F.items()}
    return pd.DataFrame(out)
print('\n== all versions =='); print(tab(df).to_string())
print('\n== one version per document (latest) =='); print(tab(one).to_string())
ro = one['i_Buyer may audit/inspect'].astype(bool); rr = one['i_Audit reports'].astype(bool)
print('one-per-doc: buyer audit', ro.sum(), 'of', len(one), '; reports only', (rr & ~ro).sum())
# trend: one version per family per year bin
if 'yb' in df:
    d = df[df.yb.notna()]
    order = ['2017-21','2022','2023','2024','2025','2026']
    a = 100*d.groupby('yb').ai_specific.mean().reindex(order)
    b = d.sort_values('rank').groupby(['family','yb']).tail(1)
    bb = 100*b.groupby('yb').ai_specific.mean().reindex(order)
    nb = b.groupby('yb').size().reindex(order)
    pe = 100*b.groupby(['yb','provider']).ai_specific.mean().groupby('yb').mean().reindex(order)
    au = 100*b.groupby('yb')['i_Buyer may audit/inspect'].mean().reindex(order)
    print('\n== AI-specific share by year ==')
    print(pd.DataFrame({'all versions':a.round(0),'one per document-year':bb.round(0),'n docs':nb,'provider-equal':pe.round(0),'buyer audit (one per doc-year)':au.round(0)}).to_string())
