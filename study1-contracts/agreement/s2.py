import pandas as pd, json
m=pd.read_pickle("m.pkl"); p=pd.read_pickle("../population/pop.pkl").set_index("record_id"); m["ev_m"]=m.record_id.map(p.ev)
def evc(r,f):
    try: return json.loads(r.ev).get(f,'')[:220]
    except Exception: return '?'
def mev(r,f):
    e=r.ev_m if isinstance(r.ev_m,dict) else {}
    return str(e.get(f,''))[:220]
def show(mask,f,k=8):
    d=m[mask]; print('###',f,len(d),d.provider.value_counts().to_dict(), d.aud.value_counts().to_dict())
    for _,r in d.head(k).iterrows(): print(' ',r.record_id,'| CX:',evc(r,f),'| ME:',mev(r,f))
show((m.aud=='Individual')&(m.ip_indemnity_m!='Y')&(m.ip_indemnity_c=='Y'),'ip_indemnity',5)
show((m.audit_reports_m=='Y')&(m.audit_reports_c=='N'),'audit_reports',6)
show((m.arbitration_m=='N')&(m.arbitration_c=='Y'),'arbitration',6)
show((m.aud=='Developer')&(m.cd_training_m=='restricted'),'cd_training',4)
for _,r in m[(m.aud=='Developer')&(m.cd_training_m=='restricted')].iterrows(): print(r.record_id, r.cd_training_c)
