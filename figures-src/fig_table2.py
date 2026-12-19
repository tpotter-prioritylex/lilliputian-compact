import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
import pandas as pd, numpy as np
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# pop.pkl is written by study1-contracts/population/analyze.py (run it first).
df=pd.read_pickle(os.path.join(ROOT,"study1-contracts","population","pop.pkl"))
# Buyer type, as in analyze.py and google_recount.py.
if "aud" not in df: df["aud"]=df.archive_audience.replace({"Business|Developer":"Business","Individual|Developer":"Individual"})
import json
cx=pd.read_csv(os.path.join(ROOT,"study1-contracts","second-model","codex_codes.csv"),dtype=str).fillna("").set_index("record_id")
cx=cx.drop(index="go-special-20240409")
# adopt independent reading for buyer covers supplier (Appendix A)
bi=df.record_id.map(cx.buyer_indemnifies)
df["i_Buyer indemnifies supplier"]=bi.where(bi.notna(),df.buyer_indemnifies).eq("Y")
# independent values for the dagger check
C=pd.DataFrame(index=df.index)
evtr=df.record_id.map(cx.ev).fillna("").apply(lambda e: json.loads(e).get("cd_training","") if e else "")
C["i_Data kept out of training (express)"]=df.record_id.map(cx.cd_training).eq("restricted")&evtr.str.contains("train|improv|develop|model",case=False,regex=True)
for col,f in [("i_Security duty","security"),("i_Audit reports","audit_reports"),("i_Buyer may audit/inspect","buyer_audit"),("i_Supplier indemnifies buyer","ip_indemnity"),("i_Indemnity covers AI output","output_indemnity"),("i_Supplier can change terms alone","unilateral_change"),("i_Pre-run check","pre_run_check")]:
    C[col]=df.record_id.map(cx[f]).eq("Y")
known=df.record_id.isin(cx.index)
RESOLVED={"i_Audit reaches models","i_Buyer indemnifies supplier"}
rows=[("Individuals","Individual"),("Developers","Developer"),("Schools","Education"),("Businesses","Business"),("Public sector","Public sector")]
cols=[ # label, column, good_if_high, group
 ("Check of\ntraining inputs","i_Pre-run check",True,"Training"),
 ("Audit reaches\nthe model","i_Audit reaches models",True,"Training"),
 ("Keeps data\nout of training","i_Data kept out of training (express)",True,"Your data"),
 ("Security\nduty","i_Security duty",True,"Your data"),
 ("Audit\nreports","i_Audit reports",True,"Oversight"),
 ("Buyer may\naudit","i_Buyer may audit/inspect",True,"Oversight"),
 ("Provider\nindemnifies","i_Supplier indemnifies buyer",True,"Who carries the risk"),
 ("Covers AI\noutput","i_Indemnity covers AI output",True,"Who carries the risk"),
 ("Buyer covers\nprovider losses*","i_Buyer indemnifies supplier",False,"Who carries the risk"),
 ("Provider may\nrewrite terms*","i_Supplier can change terms alone",False,"Who carries the risk"),
]
def pct(sub,c): return 100*sub[c].astype(float).mean()
def dag(mask,c):
    if c in RESOLVED or c not in C: return False
    if c=="i_Supplier indemnifies buyer" and (df.loc[mask,"aud"]=="Individual").all(): return False  # xAI app-store clause, Appendix A
    mm=mask&known
    return abs(100*df.loc[mm,c].astype(float).mean()-100*C.loc[mm,c].astype(float).mean())>=10
data=[]
for lab,a in rows:
    sub=df[df.aud==a]; data.append((f"{lab}",len(sub),[pct(sub,c) for _,c,_,_ in cols],[dag(df.aud==a,c) for _,c,_,_ in cols]))
data.append(("All terms",len(df),[pct(df,c) for _,c,_,_ in cols],[dag(df.aud.notna(),c) for _,c,_,_ in cols]))
nr=len(data); nc=len(cols)
fig=plt.figure(figsize=(10,4.6),dpi=200)
header(fig,"What AI buyers get in published terms, by type of buyer",
 "Share of 384 published AI terms, 2017 to 2026, with each clause. Model-coded. An attorney spot check agreed with 46 of 48 codes (Appendix O).",
 "None of 384 lets any buyer, the government included, check training inputs.")
x0,x1=0.17,0.985; y_top=0.645; rh=0.074
cw=(x1-x0)/nc
# group headers
groups=[]
for i,(_,_,_,g) in enumerate(cols):
    if not groups or groups[-1][0]!=g: groups.append([g,i,i])
    else: groups[-1][2]=i
for g,a,b in groups:
    xa=x0+a*cw+0.004; xb=x0+(b+1)*cw-0.004
    fig.text((xa+xb)/2,y_top+0.115,g,ha="center",weight="bold",size=9,color=INK)
    fig.add_artist(matplotlib.lines.Line2D([xa,xb],[y_top+0.098,y_top+0.098],color=INK,lw=1))
for i,(lab,_,_,_) in enumerate(cols):
    fig.text(x0+(i+0.5)*cw,y_top+0.045,lab,ha="center",va="center",size=7.3,color=INK,linespacing=1.05)
fig.text(0.02,y_top+0.012,"Buyer type (terms)",size=8,color=INK2,va="center")
for r,(lab,n,vals,dg) in enumerate(data):
    y=y_top-(r+1)*rh
    bold = lab=="All terms"
    if bold: fig.add_artist(matplotlib.lines.Line2D([0.02,x1],[y+rh+0.002,y+rh+0.002],color=INK,lw=0.8))
    fig.text(0.02,y+rh/2,f"{lab} ({n})",va="center",size=9,weight="bold" if bold else "normal",color=INK)
    for i,v in enumerate(vals):
        good=cols[i][2]; g=v/100 if good else 1-v/100
        fig.patches.append(matplotlib.patches.Rectangle((x0+i*cw+0.002,y+0.003),cw-0.004,rh-0.006,transform=fig.transFigure,color=cell(g)))
        fig.text(x0+(i+0.5)*cw,y+rh/2,f"{v:.0f}%"+("†" if dg[i] else ""),ha="center",va="center",size=9.5,weight="bold",color=INK)
yb=y_top-(nr)*rh-0.04
fig.text(0.02,yb,"Blue is good for the buyer, red is bad. * In these two columns a high share is bad for the buyer. Buyer type is the audience the terms name. Deal size is not recorded.",size=7.6,color=INK2)
fig.text(0.02,yb-0.07,"'Buyer covers provider' uses the recheck's coding. † The recheck differs by 10 points or more (developers' data kept out of training 0%, public-sector buyer audit 38%).",size=7.6,color=INK2)
fig.text(0.02,yb-0.035,"Excludes 18 terms with mixed or unclear audience and 2 reseller terms. 'Audit reaches the model' means an audit right that covers model development, not only data handling.",size=7.6,color=INK2)
fig.savefig(os.path.join(os.environ.get("FIG_OUT",os.path.join(ROOT,"paper","figures")),"table2_buyer_types.png"),bbox_inches="tight",pad_inches=0.04); print([ (d[0],d[1],[round(v) for v in d[2]],d[3]) for d in data])
