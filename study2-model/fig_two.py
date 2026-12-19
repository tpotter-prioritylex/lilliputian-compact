import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=dict(g=0.9,r6=0.75,s_std=0.001,s_neg=0.01,a_std=0.5,a_neg=0.6,u_std=0.01,u_neg=0.5,b=0.7,b_big=0.8,K=10,c_state=0.03,d_conf=0.7)
def run(ht,n,d1):
    s=P['s_std'] if ht=='std' else P['s_neg']; a=P['a_std'] if ht=='std' else P['a_neg']; u=P['u_std'] if ht=='std' else P['u_neg']
    bq=P['b_big'] if ht=='big' else P['b']
    # A suit needs one holder who is both free (not bought off) and willing to sue.
    S5=(1-P['c_state'])*(1-(1-(1-bq)*u)**n); free=1; S1=1-(1-s)**n; S12=1-(1-s*a)**n
    F1=100*d1; sue1=F1*free*S5; H1=sue1*P['r6']
    pool=100-F1; find=pool*S1; req=pool*S12
    conf=req*P['g']*P['d_conf']; sue2=conf*free*S5; H2=sue2*P['r6']
    return [F1,sue1,H1,find,conf,sue2,H2],H1,H2
D=[('The Compact (10,000 buyers)','std',10000,'#1f4e9c'),('Three large buyers*','neg',3,'#e8a33d'),('Largest buyer only*','big',1,'#c62828')]
short=['Compact','Three buyers','Largest buyer']
heads=['Start','Panel audit\nfinds it','A holder\nsues','Court halts\nthe model','A buyer finds\na case the\naudit missed','Panel\nconfirms it','A holder\nsues','Court halts\nthe model']
def fmt(v): return '0' if v<0.05 else ('<1' if v<1 else f'{v:.0f}')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
fig,axes=plt.subplots(2,1,figsize=(11,13.2))
panels=[(0.7,'A. Loyalty planted in fine-tuning data: the panel audit finds 70%'),(0.1,'B. Loyalty planted through a few pretraining documents: the panel audit finds 10%')]
x=list(range(8))
for ax,(d1,ttl) in zip(axes,panels):
    ax.axvspan(0.5,3.5,color='#eef3fa',zorder=0); ax.axvspan(3.5,7.5,color='#f6f6f6',zorder=0)
    ax.text(1.7,106,'Stage 1: panel audit (term e)',ha='center',fontsize=9.5,color='#1f4e9c',fontweight='bold')
    ax.text(5.3,104,'Stage 2: buyers, on\ncases the audit missed',ha='center',fontsize=9.5,color='#1f4e9c',fontweight='bold')
    for xx in (3,7):
        ax.axvline(xx,color='#333',ls='--',lw=0.9,zorder=1)
        ax.text(xx+0.06,8,'Eliminated',ha='left',fontsize=9.5,color='#333',fontweight='bold',rotation=90,va='bottom')
    ax.plot(x,[100]*8,'o',ls='--',color='#8a8a8a',lw=2.5,ms=5,zorder=2)
    rows=[];ends=[]
    for lab,ht,n,c in D:
        caught,H1,H2=run(ht,n,d1); L1=100-H1; L2=L1-H2
        ax.plot(x,[100,100,100,L1,L1,L1,L1,L2],'o-',color=c,lw=3,ms=6,zorder=3)
        rows.append((c,caught)); ends.append([L2,lab,c])
        print(ttl[:2],lab,[round(v,1) for v in caught],round(L2,1))
    ax.text(7.15,103,'No Compact rights (today): 100',color='#6e6e6e',fontweight='bold',va='center')
    ys=sorted([e[0] for e in ends],reverse=True); pos=[]
    for e in sorted(ends,key=lambda e:-e[0]):
        y=min(e[0],(pos[-1]-6) if pos else 96); pos.append(y)
        ax.text(7.15,y,f"{e[1]}: {e[0]:.0f}",color=e[2],fontweight='bold',va='center')
    ax.set_xticks(x); ax.set_xticklabels(heads,fontsize=9.5)
    ax.set_xlim(-0.3,7.3); ax.set_ylim(0,114)
    ax.set_ylabel('Secret loyalty cases still at large (of 100)')
    for s_ in ['top','right']: ax.spines[s_].set_visible(False)
    ax.grid(axis='y',color='#e5e5e5',zorder=0)
    ax.set_title(ttl,loc='left',fontsize=11,fontweight='bold',pad=14)
    ax.text(-0.3,-31,'Cases caught\nat this step:',fontsize=9,color='#444',va='center',ha='left',clip_on=False)
    for r,(c,caught) in enumerate(rows):
        for i,v in enumerate(caught,1):
            ax.text(i,-24-7*r,fmt(v),ha='center',va='center',fontsize=9.5,color=c,fontweight='bold',clip_on=False)
        ax.text(7.3,-24-7*r,short[r],color=c,fontsize=9,va='center',clip_on=False)
fig.suptitle('Where each design catches secret loyalty cases, under stated assumptions',x=0.42,y=0.995,fontsize=12,fontweight='bold')
fig.text(0.06,0.035,'* If these buyers negotiated the same rights. None of the 384 contract versions studied gives any buyer these rights today.',fontsize=8.5,color='#444')
fig.text(0.06,0.018,'The panel audits every frontier-scale training run (term e). In both panels the panel confirms 70% of buyer reports. Middle values from Appendix C.',fontsize=8.5,color='#444')
fig.text(0.06,0.001,'Values are illustrations, not measured rates.',fontsize=8.5,color='#444')
plt.subplots_adjust(hspace=0.55,right=0.78,bottom=0.17,top=0.95)
plt.savefig('fig_two.png',dpi=150,bbox_inches='tight')
