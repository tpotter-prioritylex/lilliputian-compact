import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'fig5.png'
# Study 2 layer 2, "fixes and window" middle values (study2_prob_params.csv) plus the
# neutralization step from v2_base/full.py (b, b_big, K, c_state). Broad loyalty (f=1).
MID=dict(r_aud=1.0,d=0.7,g=0.9,r6=0.75,s_std=0.001,s_neg=0.01,a_std=0.5,a_neg=0.6,
       u_std=0.01,u_neg=0.5,b=0.7,b_big=0.8,K=10,c_state=0.03)
LOW=dict(r_aud=0.05,d=0.4,g=0.7,r6=0.5,s_std=0.0001,s_neg=0.001,a_std=0.2,a_neg=0.3,
       u_std=0.002,u_neg=0.2,b=0.9,b_big=0.95,K=100,c_state=0.1)
HIGH=dict(r_aud=0.5,d=0.9,g=0.97,r6=0.9,s_std=0.01,s_neg=0.05,a_std=0.8,a_neg=0.9,
       u_std=0.05,u_neg=0.8,b=0.5,b_big=0.6,K=3,c_state=0.01)
P=MID
def line_for(ht,n,PP):
    global P; old=P; P=PP; c,H1,H2=run(ht,n); P=old
    L1=100-H1; return [100,100,100,L1,L1,L1,L1,L1-H2]
NARROW=False
def run(ht,n):
    s=P['s_std'] if ht=='std' else P['s_neg']
    if NARROW: s=s*0.001 if ht=='std' else 0.0
    a=P['a_std'] if ht=='std' else P['a_neg']; u=P['u_std'] if ht=='std' else P['u_neg']
    Pall=P['b_big'] if ht=='big' else (P['b']**n if n<=P['K'] else 0)
    free=(1-P['c_state'])*(1-Pall)
    S5=1-(1-u)**n; S1=1-(1-s)**n; S12=1-(1-s*a)**n
    F1=100*P['r_aud']*P['d']; sue1=F1*free*S5; H1=sue1*P['r6']
    pool=100-F1; find=pool*S1; req=pool*S12
    conf=req*P['g']*P['d']; sue2=conf*free*S5; H2=sue2*P['r6']
    caught=[F1,sue1,H1,find,conf,sue2,H2]
    return caught,H1,H2
D=[('The Compact (10,000 buyers)','std',10000,'#1f4e9c'),('Three large buyers*','neg',3,'#e8a33d'),('Largest buyer only*','big',1,'#c62828')]
heads=['Start','Panel audit\nfinds it','A holder\nsues','Court halts\nthe model','A buyer finds\na case the\naudit missed','Panel\nconfirms it','A holder\nsues','Court halts\nthe model']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
fig,ax=plt.subplots(figsize=(11,6.6)); x=list(range(8))
ax.axvspan(0.5,3.5,color='#eef3fa',zorder=0); ax.axvspan(3.5,7.5,color='#f6f6f6',zorder=0)
ax.text(2,106,'Stage 1: panel audit (term e)',ha='center',fontsize=9.5,color='#1f4e9c',fontweight='bold')
ax.text(5.3,104,'Stage 2: buyers, on\ncases the audit missed',ha='center',fontsize=9.5,color='#1f4e9c',fontweight='bold')
for xx in (3,7):
    ax.axvline(xx,color='#333',ls='--',lw=0.9,zorder=1)
    ax.text(xx+0.06,8,'Eliminated',ha='left',fontsize=9.5,color='#333',fontweight='bold',rotation=90,va='bottom')
ax.plot(x,[100]*8,'o',ls='--',color='#8a8a8a',lw=2.5,ms=5,zorder=2)
rows=[];ends=[]
for lab,ht,n,c in D:
    caught,H1,H2=run(ht,n); L1=100-H1; L2=L1-H2
    line=[100,100,100,L1,L1,L1,L1,L2]
    lo=line_for(ht,n,LOW); hi=line_for(ht,n,HIGH)
    off={'std':-0.18,'neg':-0.30,'big':-0.42}[ht]

    print('  band end',round(lo[-1],1),round(hi[-1],1))
    ax.plot(x,line,'o-',color=c,lw=3,ms=6,zorder=3)
    rows.append((c,caught)); ends.append((L2,lab,c,H1,H2))
    print(lab,[round(v,1) for v in caught],round(H1,1),round(H2,1),round(L2,1))
ax.text(7.15,103,'No Compact rights (today): 100',color='#6e6e6e',fontweight='bold',va='center')
ypos={'#c62828':94,'#e8a33d':ends[1][0],'#1f4e9c':ends[0][0]}
for L2,lab,c,H1,H2 in ends:
    ax.text(7.15,ypos[c],f"{lab}: {L2:.0f}",color=c,fontweight='bold',va='center')
ax.set_xticks(x); ax.set_xticklabels(heads,fontsize=9.5)
ax.set_xlim(-0.3,7.3); ax.set_ylim(0,114)
ax.set_ylabel('Secret loyalty cases still at large (of 100)')
for s_ in ['top','right']: ax.spines[s_].set_visible(False)
ax.grid(axis='y',color='#e5e5e5',zorder=0)
ax.text(-0.3,-31,'Cases caught\nat this step:',fontsize=9,color='#444',va='center',ha='left',clip_on=False)
def fmt(v): return '0' if v<0.05 else ('<1' if v<1 else f'{v:.0f}')
for r,(c,caught) in enumerate(rows):
    for i,v in enumerate(caught,1):
        ax.text(i,-24-7*r,fmt(v),ha='center',va='center',fontsize=9.5,color=c,fontweight='bold',clip_on=False)
for r,t in enumerate(['Compact','Three buyers','Largest buyer']):
    ax.text(7.3,-24-7*r,t,color=D[r][3],fontsize=9,va='center',clip_on=False)
fig.suptitle('Where each design catches secret loyalty cases, under stated assumptions',x=0.42,y=0.93,fontsize=12,fontweight='bold')
fig.text(0.06,-0.02,'The panel audits every frontier-scale training run (term e). Middle values from Appendix C. Values are illustrations, not measured rates.',fontsize=8.5,color='#444')
fig.text(0.06,0.005,'* If these buyers negotiated the same rights. None of the 384 contract versions studied gives any buyer these rights today.',fontsize=8.5,color='#444')
plt.subplots_adjust(bottom=0.3,right=0.78)
plt.savefig(OUT,dpi=150,bbox_inches='tight')
