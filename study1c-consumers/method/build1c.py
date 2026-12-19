import sys, json, csv, glob, re, collections
sys.path.insert(0,'/home/user/scripts')
from norm import load, F
P='/home/user/work/fb/frontier-baseline/packets/'
d=load(sorted(glob.glob('/home/user/work/codes/p1/*.json')))
pop={r['record_id']:r for r in csv.DictReader(open('/mnt/project-files/compact/R8/data/population_codes.csv'))}
BUS=['an-service','an-bedrock24','an-vertex24','go-cloud-20241017','go-work-20250717','oa-service','xa-service-20241223']
CUR={'an-terms':'2025','go-terms':'2026-07-30','go-gen':'2023-08-09','ms-terms':'2026-09-30','ms-copilot':'2026-08-18','ms-index':'2026-09-30','oa-terms':'2026-01-01','oa-eu':'2026-01-16','xa-terms':'2026-10-27','supp-oa2023':'2023','xa-terms-2023':'2023-11-04'}
def ddate(r):
    if r in CUR: return CUR[r]
    m=re.search(r'-(\d{4})(\d{2})(\d{2})?$',r)
    if m: return m.group(1)+'-'+m.group(2)+('-'+m.group(3) if m.group(3) else '')
    return pop.get(r,{}).get('catalog_year','')
MS={'ms-terms-20220815':'2022-08-15','ms-terms-20230930':'2023-09-30','ms-terms-20240930':'2024-09-30','ms-terms-20250930':'2025-09-30','ms-terms':'2026-09-30'}
def msa_for(date):
    best=None
    for k,v in sorted(MS.items(),key=lambda x:x[1]):
        if v<=date[:10].ljust(10,'0'): best=k
    return best or 'ms-terms-20220815'
def adjudicate(r):
    fam=pop[r]['family'] if r in pop else r
    dt=ddate(r)
    eff='own text'
    if fam=='an-terms': hu,he='court-open','not-addressed'
    elif fam=='go-terms':
        hu='court-open'; he='home-courts-if-local-law-requires' if r=='go-terms-20200331' else 'not-addressed'
    elif fam=='go-gen': hu,he,eff='court-open','not-addressed','go-terms-20220105 (incorporated Google Terms of Service)'
    elif fam=='ms-terms': hu,he='court-for-public-injunction-only-if-waiver-void','not-addressed'
    elif fam=='ms-copilot':
        hu,he='court-for-public-injunction-only-if-waiver-void','not-addressed'; eff=msa_for(dt)+' (incorporated Microsoft Services Agreement)'
    elif fam=='ms-index': hu,he='not-a-contract','not-a-contract'
    elif fam=='oa-eu': hu,he='not-applicable','home-courts'
    elif fam in ('oa-terms','supp-oa2023'):
        if dt>='2024': hu,he='court-for-public-injunction-after-arbitration','home-courts (separate Europe terms)'
        else: hu,he='arbitration-unclear-scope','arbitration'
    elif fam=='xa-terms':
        if r=='xa-terms-2023': hu,he='arbitration-unclear-scope','arbitration'
        elif r=='xa-terms-20240916': hu,he='court-for-public-injunction-only-if-waiver-void','home-courts'
        elif r in ('xa-terms-20250214','xa-terms-20250407'): hu,he='arbitration-individual-relief-only','home-courts'
        elif dt<'2026-09-01': hu,he='court-open','home-courts'
        else: hu,he='court-open','provider-home-courts (Ireland)'
    else: hu,he=None,None
    return hu,he,eff
IND=[r for r in pop if 'Individual' in pop[r]['archive_audience']]
assert len(IND)==52 and all(r in d for r in IND), [r for r in IND if r not in d]
def us_arb(r,c,hu):
    return 'Y' if hu and ('arbitration' in hu or 'waiver-void' in hu or 'after-arbitration' in hu) else ('NA' if hu in ('not-applicable','not-a-contract') else 'N')
def yn(v):
    v=(v or '').strip()
    if v.upper().startswith('Y'): return 'Y'
    if v.upper().startswith('N') and not v.startswith('NA') and not v.lower().startswith('not'): return 'N'
    return 'no' if v in ('NA','not stated','none','') else v
rows=[]
for r in IND+BUS:
    c,e=d[r]
    hu,he,eff=adjudicate(r) if r in IND else (None,None,'own text')
    row={'record_id':r,'set':'individual' if r in IND else 'business comparison','family':pop[r]['family'] if r in pop else '','provider':pop[r]['provider'] if r in pop else '','audience':pop[r]['archive_audience'] if r in pop else '','catalog_year':pop[r]['catalog_year'] if r in pop else '','doc_date':ddate(r)}
    for f in F: row[f]=c.get(f,'')
    row['halt_us']=hu or ''; row['halt_europe']=he or ''; row['effective_source']=eff
    # effective (incorporated) flags for US individuals
    src=None
    if r.startswith('ms-copilot'): src=msa_for(row['doc_date'])
    if r.startswith('go-gen'): src='go-terms-20220105'
    cc=d[src][0] if src else c
    if r in IND:
        row['eff_us_arbitration']=us_arb(r,cc,hu)
        A=row['eff_us_arbitration']=='Y'
        row['eff_class_waiver']='Y' if yn(cc['class_waiver'])=='Y' else 'N'
        row['eff_relief_individual_only']='Y' if 'individual-only' in cc['injunctive_in_arbitration'] and A else 'N'
        row['eff_small_claims']='Y' if A and yn(cc['small_claims_carveout'])=='Y' else ('N' if A else 'NA')
        row['eff_provider_carveout_asym']='Y' if A and yn(cc['provider_carveout_asymmetric'])=='Y' else ('N' if A else 'NA')
        od=cc['optout_days']; row['eff_optout_days']=(re.match(r'\d+',od).group(0) if re.match(r'\d+',od) else 'none') if A else 'NA'
        row['eff_mass_arb_rules']='Y' if A and yn(cc['mass_arb_rules'])=='Y' else ('N' if A else 'NA')
    rows.append(row)
out='/mnt/project-files/compact/R8/study1c/'
import os; os.makedirs(out,exist_ok=True)
cols=list(rows[0].keys())
with open(out+'study1c_codes.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols+[k for k in rows[-1] if k not in rows[0]]); w.writeheader(); [w.writerow(x) for x in rows]
json.dump(rows,open('/home/user/work/codes/adjudicated.json','w'),indent=1)
print(len(rows),'rows written')
