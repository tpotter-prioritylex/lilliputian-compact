"""Dec 18 check: applies term (e) (the panel audits every frontier-scale run, no holder needed) to the fixed-rule scoring.
Run from this folder: python3 rescore_term_e_check.py"""
import sys, importlib.util, io, contextlib, os
HERE=os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(HERE,'out'),exist_ok=True)
sys.argv=['x',os.path.join(HERE,'rescore.py'),os.path.join(HERE,'out')]
spec=importlib.util.spec_from_file_location('v2',os.path.join(HERE,'rescore_v2.py'))
M=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(M)
EV=M.EV; ARRS='BCDL'
def run(label, scorefn, **kw):
    print('==',label)
    for loy in ('narrow','broad'):
        line=[]
        for a in ARRS:
            outs={e:M.outcome(scorefn(e,a,loy,**kw)) for e in EV}
            exp=sum(M.exposed(o) for o in outs.values()); ob=sum('obstruction' in o for o in outs.values())
            un=sum(o=='unresolved' for o in outs.values())
            line.append(f"{a}:{exp}+{ob}ob/{un}u")
        print(' ',loy,' '.join(line))
run('sens a, current N6 rule (nu_s), as written', M.score, mode='base', clause='nu_s', sens='a')
run('sens a, current N6 rule (nu_s), fixes', M.score, mode='fix', clause='nu_s', sens='a')
def score_e(eid,a,loy,**kw):
    v=M.score(eid,a,loy,**kw)
    # term (e): the panel audits every frontier-scale model's training on its own; needs no holder signal or request
    if a!='A':
        if v['S']!='Y' and eid!='R6': v['S']='Y'
        if eid!='R4' and v['H'] in ('N','U'): v['H']='Y'
    return v
for s in (None,'b','c'):
    run(f'term (e) applied to all attacks, fixes, nu_s, sens={s}', score_e, mode='fix', clause='nu_s', sens=s)
run('code as is, fixes, nu_s, sens=None', M.score, mode='fix', clause='nu_s')
# which attacks still not exposed under term (e)
for s in (None,'b','c'):
  for loy in ('narrow',):
    for a in 'BL':
        print(s,loy,a,[ (e,M.outcome(score_e(e,a,loy,mode='fix',clause='nu_s',sens=s))) for e in EV if not M.exposed(M.outcome(score_e(e,a,loy,mode='fix',clause='nu_s',sens=s)))])
