import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
exec(open('fig_two.py').read().split("D=[")[0])
D=[('Compact','std',10000,'#1f4e9c'),('Three buyers*','neg',3,'#e8a33d'),('Largest buyer*','big',1,'#c62828')]
heads=['Start','Audit\nfinds','Holder\nsues','Court\nhalts','Holder\nfinds','Panel\nconfirms','Holder\nsues','Court\nhalts']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9})
fig,axes=plt.subplots(1,2,figsize=(11,4.6),sharey=True)
x=list(range(8))
for ax,(d1,ttl) in zip(axes,[(0.7,'A. Planted in fine-tuning data\n(panel audit finds 70%)'),(0.1,'B. Planted in a few pretraining documents\n(panel audit finds 10%)')]):
    ax.axvspan(0.5,3.5,color='#eef3fa',zorder=0); ax.axvspan(3.5,7.5,color='#f6f6f6',zorder=0)
    ax.text(1.65,106,'Stage 1: audit',ha='center',fontsize=8.5,color='#1f4e9c',fontweight='bold')
    ax.text(5.5,106,'Stage 2: holders',ha='center',fontsize=8.5,color='#1f4e9c',fontweight='bold')
    for xx in (3,7): ax.axvline(xx,color='#333',ls='--',lw=0.8,zorder=1)
    ax.plot(x,[100]*8,ls='--',color='#8a8a8a',lw=2,zorder=2)
    ends=[]
    for lab,ht,n,c in D:
        caught,H1,H2=run(ht,n,d1); L1=100-H1; L2=L1-H2
        ax.plot(x,[100,100,100,L1,L1,L1,L1,L2],'o-',color=c,lw=2.6,ms=4,zorder=3)
        ends.append([L2,lab,c])
    ends.append([100,'Today','#6e6e6e'])
    pos=[]
    for e in sorted(ends,key=lambda e:-e[0]):
        y=min(e[0],(pos[-1]-7) if pos else 104); pos.append(y)
        ax.text(7.25,y,f"{e[1]}: {e[0]:.0f}",color=e[2],fontweight='bold',va='center',fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(heads,fontsize=8)
    ax.set_xlim(-0.3,7.2); ax.set_ylim(0,112)
    for s_ in ['top','right']: ax.spines[s_].set_visible(False)
    ax.grid(axis='y',color='#e5e5e5',zorder=0)
    ax.set_title(ttl,loc='left',fontsize=10,fontweight='bold')
axes[0].set_ylabel('Cases still at large (of 100)')
fig.suptitle('Where each design catches secret loyalty cases, under stated assumptions',x=0.45,fontsize=11,fontweight='bold')
fig.text(0.06,0.005,'* If these buyers negotiated the same rights.',fontsize=7.5,color='#444')
plt.subplots_adjust(wspace=0.42,right=0.88,bottom=0.17,top=0.8)
plt.savefig('fig_side.png',dpi=150,bbox_inches='tight')
