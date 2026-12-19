import sys, json, glob, csv, random, collections
sys.path.insert(0,'/home/user/scripts')
from norm import load
P='/home/user/work/fb/frontier-baseline/packets/'
d=load(sorted(glob.glob('/home/user/work/codes/p1/*.json')))
A={r['record_id']:r for r in json.load(open('/home/user/work/codes/adjudicated.json'))}
p3={x['record_id']:x for x in json.load(open('/home/user/work/codes/p3/halt_v2.json'))}
lines={}
def line(rid,n):
    if rid not in lines:
        lines[rid]={}
        for L in open(P+rid+'.txt',encoding='utf-8'):
            k,_,t=L.rstrip('\n').partition('|')
            if k.isdigit(): lines[rid][int(k)]=t
    return lines[rid].get(int(n),'')
INJ={'individual-only':'an arbitrator may grant injunctive relief only for the individual user','excluded-all':'all injunctive or equitable claims may go to court','excluded-ip-only':'only injunctions about IP or misuse of the service may go to court','public-injunctive-to-court':'requests for public injunctive relief go to a court','arbitrator-barred-from-injunctive':'in the fallback arbitration, the arbitrator may not grant any injunctive relief'}
HU={'court-open':'A US user can sue in court; no arbitration applies.','court-for-public-injunction-after-arbitration':'A US user must arbitrate, but a request for public injunctive relief goes to a court after arbitration.','court-for-public-injunction-only-if-waiver-void':'A US user must arbitrate; public injunctive relief is barred, and a court hears it only if a court first holds the bar unenforceable.','arbitration-individual-relief-only':'A US user must arbitrate, relief is limited to that user, and no route to public injunctive relief is stated.','arbitration-unclear-scope':'A US user must arbitrate, and the text does not say whether relief beyond the user is possible or who decides it.','not-applicable':'This version applies only to users in the EEA, UK and Switzerland.','not-a-contract':'This text summarizes changes to another agreement and does not itself bind anyone.'}
HE={'home-courts':'A consumer in the EEA, UK or Switzerland may sue in the courts where they live, with no arbitration.','home-courts (separate Europe terms)':'Consumers in the EEA, UK and Switzerland are sent to separate Europe terms, which use their home courts.','provider-home-courts (Ireland)':'Consumers in the EEA, UK and Switzerland must sue only in the courts of Ireland.','arbitration':'Consumers in Europe are bound by the same arbitration clause as everyone else.','not-addressed':'The text says nothing specific about consumers in Europe.','home-courts-if-local-law-requires':'Where local law requires it, a user may sue in local courts.','not-a-contract':HU['not-a-contract']}
def claim(f,c):
    v=c.get(f,'')
    if f=='arb_required': return 'This version has no arbitration clause for users.' if v=='N' else ('Arbitration is required for: '+c['arb_who']+'.' if v.startswith('Y') else None)
    if f=='arb_who': return 'The arbitration clause binds: '+v+'.'
    if f=='arb_forum_rules': return 'Arbitration is run by: '+v+'.'
    if f=='injunctive_in_arbitration': 
        parts=[INJ.get(p,p) for p in v.split('+') if p not in ('NA','not stated','')]
        return ('On injunctive relief: '+'; and '.join(parts)+'.') if parts else None
    if f=='small_claims_carveout': return {'Y':'Either side may use small claims court instead of arbitration.','N':'There is no small claims exception.'}.get(v)
    if f=='provider_court_carveout': return None if v in ('NA','not stated') else 'Claims that may go to court instead of arbitration: '+v+'.'
    if f=='provider_carveout_asymmetric': return {'Y':'The court exception is worded for the provider, or covers claims mainly the provider would bring.','N':'The court exception is equally useful to both sides.'}.get(v)
    if f=='optout_days': return 'A user may opt out of arbitration within '+v.split()[0]+' days.' if v[:1].isdigit() else ('The text offers no way to opt out of arbitration.' if v.startswith('none') else None)
    if f=='optout_method': return None if v in ('NA','not stated') else 'The opt-out is made by: '+v+'.'
    if f=='class_waiver': return {'Y':'The user gives up class, collective or representative actions.'}.get(v)
    if f=='jury_waiver': return {'Y':'The user gives up a jury trial.'}.get(v)
    if f in ('mass_arb_rules','mass_arb_detail'): return ('Special rules apply when many similar claims are filed: '+c['mass_arb_detail']+'.') if c['mass_arb_rules']=='Y' else None
    if f=='public_injunctive': return None if v=='not stated' else 'On public injunctive relief: '+v+'.'
    if f=='informal_period_days': return ('Before filing, the parties must try to settle informally for '+v+' days.') if v[:1].isdigit() else None
    if f=='governing_law': return 'Governing law: '+v+'.'
    if f=='forum': return 'Courts named for disputes not arbitrated: '+v+'.'
    if f=='regional_exceptions': return None if v in ('none','not stated') else 'Regional rule: '+v+'.'
    return None
rows=[]
for rid,(c,ev) in sorted(d.items()):
    if rid not in A: continue
    a=A[rid]
    for f,n,q in ev:
        if f in ('halt_by_individual','halt_note','notes'): continue
        cl=claim(f,c)
        if not cl: continue
        rows.append(dict(record_id=rid,provider=a['provider'],doc_date=a['doc_date'],field=f,claim=cl,text_record=rid,line=n,quote=q,full_line=line(rid,n)[:700]))
    # adjudicated halt claims
    if a['set']=='individual':
        if rid in p3:
            for e in p3[rid]['evidence']:
                tr=e.get('record_id_of_text',rid)
                for f,txt in (('halt_us',HU[a['halt_us']]),('halt_europe',HE[a['halt_europe']])):
                    pass
                rows.append(dict(record_id=rid,provider=a['provider'],doc_date=a['doc_date'],field='halt_us + halt_europe',claim=HU[a['halt_us']]+' '+HE[a['halt_europe']],text_record=tr,line=e['line'],quote=e['quote'],full_line=line(tr,e['line'])[:700]))
        else:
            for f,n,q in ev:
                if f in ('halt_by_individual','regional_exceptions','public_injunctive'):
                    rows.append(dict(record_id=rid,provider=a['provider'],doc_date=a['doc_date'],field='halt_us + halt_europe',claim=HU[a['halt_us']]+' '+HE[a['halt_europe']],text_record=rid,line=n,quote=q,full_line=line(rid,n)[:700]))
# dedupe
seen=set(); R=[]
for r in rows:
    k=(r['record_id'],r['field'],r['text_record'],r['line'],r['quote'])
    if k in seen: continue
    seen.add(k); R.append(r)
for i,r in enumerate(R,1): r['review_id']='S%04d'%i
# verify quotes
bad=[r for r in R if r['quote'] not in line(r['text_record'],r['line'])]
print('statements',len(R),'bad quotes',len(bad))
# spot-check sample: stratified, priority fields, every record family
random.seed(20261218)
PRI=['halt_us + halt_europe','injunctive_in_arbitration','class_waiver','optout_days','public_injunctive','provider_carveout_asymmetric','arb_required','regional_exceptions']
fam=collections.defaultdict(list)
for r in R:
    if r['field'] in PRI: fam[(A[r['record_id']]['family'] or r['record_id'], r['field'])].append(r)
S=[random.choice(v) for k,v in sorted(fam.items())]
random.shuffle(S)
print('spot sample',len(S))
json.dump({'all':R,'spot':[r['review_id'] for r in S]},open('/home/user/work/codes/review.json','w'))
