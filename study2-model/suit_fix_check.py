g,r6,d_conf=.9,.75,.7
b,bb,c=.7,.8,.03
designs={'Compact':('std',10000,b),'Three':('neg',3,b),'Largest':('neg',1,bb)}
P={'std':dict(s=.001,a=.5,u=.01),'neg':dict(s=.01,a=.6,u=.5)}
def run(name,d1=.7,fix=False,d2=None,nobuy=False,noc=False):
    ht,n,bb_=designs[name]; p=P[ht]; s,a,u=p['s'],p['a'],p['u']
    cc=0 if noc else c; bq=0 if nobuy else bb_
    if fix: sue=(1-cc)*(1-(1-(1-bq)*u)**n)
    else: sue=(1-cc)*(1-bq**n)*(1-(1-u)**n)
    F1=100*d1; H1=F1*sue*r6
    pool=100-F1; req=pool*(1-(1-s*a)**n)
    conf=req*g*(d_conf if d2 is None else d2); H2=conf*sue*r6
    return round(H1+H2,2)
for k in designs:
    print(k,'R9',run(k),'fixed',run(k,fix=True),'fixed,d2=0',run(k,fix=True,d2=0),'nobuy',run(k,nobuy=True),'nobuy+noc',run(k,nobuy=True,noc=True),'B fixed',run(k,d1=.1,fix=True))
