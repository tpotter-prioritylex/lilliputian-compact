import json, collections
R=json.load(open('/home/user/work/codes/adjudicated.json'))
I=[r for r in R if r['set']=='individual']
C=[r for r in I if r['halt_us']!='not-a-contract']
def cnt(rows,k): return collections.Counter(r[k] for r in rows)
print('N individual',len(I),'contracts',len(C))
for k in ['halt_us','halt_europe','eff_us_arbitration','eff_class_waiver','eff_relief_individual_only','eff_small_claims','eff_provider_carveout_asym','eff_optout_days','eff_mass_arb_rules']:
    print(k,dict(cnt(C,k)))
# US-applicable versions (exclude oa-eu)
U=[r for r in C if r['halt_us']!='not-applicable']
print('US-applicable versions',len(U))
for k in ['eff_us_arbitration','eff_class_waiver','eff_relief_individual_only','halt_us']: print(' ',k,dict(cnt(U,k)))
A=[r for r in U if r['eff_us_arbitration']=='Y']
print('arbitration versions',len(A))
for k in ['eff_small_claims','eff_provider_carveout_asym','eff_optout_days','eff_mass_arb_rules','eff_relief_individual_only']: print(' ',k,dict(cnt(A,k)))
# by provider
print('\nBY PROVIDER (US-applicable)')
for p in sorted(set(r['provider'] for r in U)):
    rs=[r for r in U if r['provider']==p]
    print(p,len(rs),'arb',sum(r['eff_us_arbitration']=='Y' for r in rs),'cw',sum(r['eff_class_waiver']=='Y' for r in rs),dict(cnt(rs,'halt_us')))
print('\nBY YEAR (US-applicable, catalog_year)')
for y in sorted(set(r['catalog_year'] for r in U)):
    rs=[r for r in U if r['catalog_year']==y]
    print(y,len(rs),'arb',sum(r['eff_us_arbitration']=='Y' for r in rs),'cw',sum(r['eff_class_waiver']=='Y' for r in rs),'court-open',sum(r['halt_us']=='court-open' for r in rs))
print('\nBY DOCUMENT')
fam=collections.defaultdict(list)
for r in I: fam[r['family']].append(r)
for f,rs in sorted(fam.items()):
    rs=sorted(rs,key=lambda r:(r['record_id']==f,r['doc_date']))
    print(f,len(rs),'| ever-arb',any(r['eff_us_arbitration']=='Y' for r in rs),'| ever-cw',any(r['eff_class_waiver']=='Y' for r in rs),'| current',rs[-1]['record_id'],rs[-1]['halt_us'],'/',rs[-1]['halt_europe'],'| arb now',rs[-1]['eff_us_arbitration'],'cw now',rs[-1]['eff_class_waiver'])
print('\nBUSINESS')
for r in R:
    if r['set']!='individual': print(r['record_id'],r['arb_required'],r['injunctive_in_arbitration'],r['class_waiver'],r['optout_days'],r['halt_by_individual'])
