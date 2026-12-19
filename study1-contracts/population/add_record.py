import json,sys
KEYS=["id","doc","cd_training","security","audit_reports","buyer_audit","audit_scope","eval_testing","ip_indemnity","output_indemnity","buyer_indemnifies","liability_cap","unilateral_change","compelled_disclosure","compelled_notice","model_change_notice","impartiality","training_integrity","safety_conduct","reach_beyond","pre_run_check","tpb_excluded","arbitration","ev"]
YN=["security","audit_reports","buyer_audit","eval_testing","ip_indemnity","output_indemnity","buyer_indemnifies","unilateral_change","compelled_disclosure","compelled_notice","model_change_notice","impartiality","training_integrity","safety_conduct","reach_beyond","pre_run_check","tpb_excluded","arbitration"]
# input: id doc cd liab audit_scope ; then "field=evidence" lines for Y fields; "field=U" for U
lines=sys.stdin.read().strip().split("\n")
id_,doc,cd,cap,scope=[x.strip() for x in lines[0].split("|")]
rec={k:"N" for k in YN}
ev={}
for l in lines[1:]:
    if not l.strip(): continue
    k,v=l.split("=",1); k=k.strip(); v=v.strip()
    if k in ("cd_training","liability_cap"):
        ev[k]=v; continue
    if v=="U": rec[k]="U"; continue
    rec[k]="Y"; ev[k]=v
assert all(k in YN or k in("cd_training","liability_cap") for k in ev)
rec.update(id=id_,doc=doc,cd_training=cd,liability_cap=cap,audit_scope=scope,ev=ev)
if rec["buyer_audit"]!="Y": assert scope==""
out={k:rec[k] for k in KEYS}
with open("/tmp/work/codes/b04.jsonl","a") as f: f.write(json.dumps(out)+"\n")
print("ok",id_)
