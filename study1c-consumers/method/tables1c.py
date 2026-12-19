import json, csv, collections
R=json.load(open('/home/user/work/codes/adjudicated.json'))
I=[r for r in R if r['set']=='individual']
U=[r for r in I if r['halt_us'] not in ('not-a-contract','not-applicable')]
out='/mnt/project-files/compact/R8/study1c/'
def row(label,rs):
    A=[r for r in rs if r['eff_us_arbitration']=='Y']
    return [label,len(rs),len(A),sum(r['eff_class_waiver']=='Y' for r in rs),sum(r['eff_relief_individual_only']=='Y' for r in rs),
            sum(r['halt_us']=='court-open' and r['eff_class_waiver']=='N' for r in rs),
            sum(r['halt_us']=='court-for-public-injunction-after-arbitration' for r in rs),
            sum(r['halt_us']=='court-for-public-injunction-only-if-waiver-void' for r in rs),
            sum(r['eff_optout_days']=='30' for r in rs),sum(r['eff_provider_carveout_asym']=='Y' for r in rs),sum(r['eff_mass_arb_rules']=='Y' for r in rs)]
H=['group','US-facing versions','arbitration required','class or representative waiver','relief limited to the individual','court open with no class waiver','public injunction to court after arbitration','public injunction only if waiver void','30-day opt-out','one-sided court exception','mass-claim rules']
with open(out+'study1c_counts_versions.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(H); w.writerow(row('All US-facing consumer versions',U))
    for p in sorted(set(r['provider'] for r in U)): w.writerow(row('Provider: '+p,[r for r in U if r['provider']==p]))
    for y in sorted(set(r['catalog_year'] for r in U)): w.writerow(row('Year: '+y,[r for r in U if r['catalog_year']==y]))
fam=collections.defaultdict(list)
for r in I: fam[r['family']].append(r)
with open(out+'study1c_counts_documents.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['document','provider','versions','first version','current version','arbitration ever (US)','arbitration now (US)','class waiver now','halt route now (US)','halt route now (Europe)','effective source of current dispute terms'])
    for k,rs in sorted(fam.items()):
        rs=sorted(rs,key=lambda r:(r['record_id']==k,r['doc_date'])); cur=rs[-1]
        w.writerow([k,cur['provider'],len(rs),rs[0]['doc_date'],cur['doc_date'],'Y' if any(r['eff_us_arbitration']=='Y' for r in rs) else 'N',cur['eff_us_arbitration'],cur['eff_class_waiver'],cur['halt_us'],cur['halt_europe'],cur['effective_source']])
E=collections.Counter(r['halt_europe'] for r in I if r['halt_europe']!='not-a-contract')
with open(out+'study1c_counts_europe.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['halt route for consumers in the EEA, UK or Switzerland','versions'])
    for k,v in E.most_common(): w.writerow([k,v])
print(open(out+'study1c_counts_versions.csv').read()); print(open(out+'study1c_counts_documents.csv').read()); print(E)
