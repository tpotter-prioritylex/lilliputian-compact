import json,glob,collections,csv
F=['cd_training','security','audit_reports','buyer_audit','audit_scope','eval_testing','ip_indemnity','output_indemnity','buyer_indemnifies','liability_cap','unilateral_change','compelled_disclosure','compelled_notice','model_change_notice','impartiality','training_integrity','safety_conduct','reach_beyond','pre_run_check','tpb_excluded','arbitration','doc']
codes=collections.defaultdict(list)
for f in sorted(glob.glob('codes/b*.jsonl')):
    for l in open(f):
        l=l.strip()
        if not l: continue
        d=json.loads(l); d['_b']=f; codes[d['id']].append(d)
print('records',len(codes), 'multi',sum(len(v)>1 for v in codes.values()))
dbl={k:v for k,v in codes.items() if len(v)>1}
agree=collections.Counter();tot=collections.Counter()
for k,v in dbl.items():
    a,b=v[0],v[1]
    for f in F:
        tot[f]+=1; agree[f]+= a.get(f)==b.get(f)
        if a.get(f)!=b.get(f): print(k,f,a.get(f),b.get(f))
print({f:f'{agree[f]}/{tot[f]}' for f in F})
print('overall',sum(agree.values()),sum(tot.values()))
json.dump({k:v[0] for k,v in codes.items()},open('codes_first.json','w'))
