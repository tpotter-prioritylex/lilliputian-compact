"""R11 items 26-27: equal reporting reach rows and panel B d2 sensitivity. Uses P and run() from fig_two.py."""
import os, copy
HERE=os.path.dirname(os.path.abspath(__file__))
G={}; exec(open(os.path.join(HERE,'fig_two.py')).read().split("plt.rcParams.update")[0],G)
P=G['P']; BASE=copy.deepcopy(P)
def run_eq(ht,n,d1,committed=False):
    P.clear(); P.update(BASE)
    if committed: P['b']=0.0; P['u_neg']=1.0
    # Compact's chance of an actionable report
    S12c=1-(1-BASE['s_std']*BASE['a_std'])**10000
    u=P['u_std'] if ht=='std' else P['u_neg']; bq=P['b_big'] if ht=='big' else P['b']
    S5=(1-P['c_state'])*(1-(1-(1-bq)*u)**n)
    F1=100*d1; H1=F1*S5*P['r6']; req=(100-F1)*S12c
    H2=req*P['g']*P['d_conf']*S5*P['r6']
    P.clear(); P.update(BASE); return H1+H2
def tot(ht,n,d1,**o):
    P.clear(); P.update(BASE); P.update(o); _,a,b=G['run'](ht,n,d1); P.clear(); P.update(BASE); return a+b
for d1,lab in [(0.7,'A'),(0.1,'B')]:
    print(lab,'Compact %.2f  three ordinary %.2f  three ordinary equal reach %.2f  three committed %.2f  three committed equal reach %.2f'%(
      tot('std',10000,d1),tot('neg',3,d1),run_eq('neg',3,d1),tot('neg',3,d1,b=0.0,u_neg=1.0),run_eq('neg',3,d1,committed=True)))
for d2 in (0,0.1,0.35,0.7):
    print('B d2=%.2f Compact %.2f  three %.2f  largest %.2f | A Compact %.2f'%(d2,tot('std',10000,0.1,d_conf=d2),tot('neg',3,0.1,d_conf=d2),tot('big',1,0.1,d_conf=d2),tot('std',10000,0.7,d_conf=d2)))
