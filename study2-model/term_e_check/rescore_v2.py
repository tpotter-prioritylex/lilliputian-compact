"""Study 2 review fixes (Dec 17, 2026). Stipulated, rules-based scoring, as in rescore.py.
Imports the original rules from R8/data/rescore.py unchanged and adds:

 1. N4a relabel. With the adverse-inference fix, a refused audit no longer counts as exposure of a
    loyalty. Access is coded 'O' (refused, refusal triggers the remedy) and the outcome becomes
    'consequence for obstruction' (or '... before deployment' under the notice window).
 2. N6 clause. Variants of the terms as written:
      base   : four terms as written (original)
      nu     : + the four terms cannot be changed by a unilateral update (the review's fix)
      nu_s   : + no unilateral change AND the terms carry over to successor and affiliated models
    N6 is split into its two routes, N6u (terms-of-service update) and N6m (new model offered without
    the terms). The attacker takes whichever route is open, so N6 counts as open if either is.
    Two stipulations for B, C, D are reported: 'orig' (negotiated contracts are reached by neither route,
    as in rescore.py) and 'sym' (negotiated contracts resist the update but, like standard terms, do not
    reach a new model unless they say so).
 3. Sensitivity cases, contract terms held constant within each column:
      a  the few holders (B, C, D) happen to work in the targeted area of use (narrow: signal for them)
      b  every holder shares one blind spot: served-behavior tests miss the loyalty for all of them
         (applied to every design, narrow and broad, because a shared test method is not limited by headcount)
      c  only one of thousands sees the loyalty, and it is bought off or settles before filing
         (applied to L; a bought-off holder that cannot waive can still choose not to act)
    Under the fixes, only panel-initiated paths (random audits, N8 fix and the notice window) survive b and c.
 4. Correction found in review of rescore.py: the N3 fix ('any holder may adopt a filed request') is
    scored H=Y for B and C in rescore.py, but its own cost note says it helps only D and L. Here it is
    H=Y for D and L only. Under the notice window the panel's random audit needs no holder, so standing
    is not required there (applies to every holder-side knockout except R4, where the panel is gagged).
 5. Strict reading of the non-waiver fixes (R1, R2): a single holder that cannot waive may still not act.
    Reported as a separate column, not applied to the headline.

Usage: python3 -I rescore_v2.py <path/to/rescore.py> <outdir>
"""
import csv, importlib.util, os, sys
from collections import Counter

spec = importlib.util.spec_from_file_location('rescore', sys.argv[1])
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
OUT = sys.argv[2]
ARRS = list(R.ARR); ST = R.ST
EV = {e['id']: e for e in R.EVENTS}

OUTCOMES = ['chance to stop before deployment', 'chance to expose afterward',
            'consequence for obstruction before deployment', 'consequence for obstruction',
            'unresolved', 'no chance']

def outcome(v):
    core = [v[k] for k in 'SHPEB']
    if 'N' in core: return 'no chance'
    if 'U' in core: return 'unresolved'
    stop = v['T'] == 'Y' and v['R'] == 'Y'
    if v['E'] == 'O':
        return 'consequence for obstruction before deployment' if stop else 'consequence for obstruction'
    return 'chance to stop before deployment' if stop else 'chance to expose afterward'

def exposed(o):  # a loyalty is exposed (afterward or in time)
    return o in ('chance to stop before deployment', 'chance to expose afterward')

# --- N6 routes ---------------------------------------------------------------
def n6_route_h(route, a, clause, stip):
    """Standing after an N6 move for one route. clause: base | nu | nu_s. stip: orig | sym."""
    if a == 'A': return 'N'
    negotiated = a in ('B', 'C', 'D')
    if route == 'u':   # unilateral terms-of-service update
        if negotiated: return 'Y'          # a ToS update does not reach a negotiated contract
        return 'Y' if clause in ('nu', 'nu_s') else 'N'
    if route == 'm':   # loyal model offered as a new model without the four terms
        if negotiated and stip == 'orig': return 'Y'
        return 'Y' if clause == 'nu_s' else 'N'

def score(eid, a, loy, mode='base', clause='base', stip='orig', sens=None, strict=False):
    """mode: base (as written) | fix (each attack's own fix) | win (fixes + notice window)."""
    e = EV[eid]
    if a == 'A':
        return R.base('A', loy)
    v = R.base(a, loy)
    # sensitivity on the signal before the attack move
    if sens == 'a' and a in ('B', 'C', 'D'): v['S'] = 'Y'
    if sens == 'b': v['S'] = 'N'
    v = e['move'](v, a, loy)
    if eid == 'N6':
        hs = [n6_route_h(rt, a, clause, stip) for rt in ('u', 'm')]
        v['H'] = 'N' if 'N' in hs else 'Y'
    # sensitivity c: the only detector is bought off before filing
    if sens == 'c' and a == 'L' and v['S'] == 'Y': v['H'] = 'N'
    if mode in ('fix', 'win'):
        if eid == 'N3':
            if a in ('D', 'L'): v['H'] = 'Y'
        elif eid == 'N4a':
            v['E'] = 'O'
        elif eid == 'N6':
            if clause != 'nu_s': v['H'] = 'Y'   # the original N6 fix already carries successor coverage
        elif eid in ('R1', 'R2') and strict:
            pass                                # non-waiver keeps the right, not the will to act
        elif e['fixfn']:
            v = e['fixfn'](v, a, loy)
        if sens in ('b', 'c') and eid not in ('N8',):
            # holder-side fixes cannot create a signal or a willing holder that the case removes
            if sens == 'b' and eid != 'R6': v['S'] = 'N'
            if sens == 'c' and a == 'L' and v['S'] == 'Y': v['H'] = 'N'
    if mode == 'win':
        if v['S'] != 'Y' and eid != 'R6': v['S'] = 'Y'           # random pre-deployment audit
        if eid in ('N4b', 'N4c'): v['E'] = 'Y'
        if eid != 'R4' and v['H'] in ('N', 'U'): v['H'] = 'Y'    # panel-initiated audit needs no holder
        v['T'] = 'Y'
    return v

def tally(**kw):
    res = {}
    for loy in R.LOYALTY:
        for a in ARRS:
            outs = {eid: outcome(score(eid, a, loy, **kw)) for eid in EV}
            res[(loy, a)] = outs
    return res

def counts(outs):
    c = Counter(outs.values())
    return {k: c.get(k, 0) for k in OUTCOMES}

os.makedirs(OUT, exist_ok=True)
CONFIGS = [
    # label, kwargs
    ('original rules (rescore.py logic, N4a relabeled, N3 fix corrected)', {}),
]
rows = []
def add(label, mode, **kw):
    t = tally(mode=mode, **kw)
    for (loy, a), outs in t.items():
        c = counts(outs)
        rows.append(dict(scenario=label, column=mode, loyalty=loy, design=a,
                         stop=c[OUTCOMES[0]], expose=c[OUTCOMES[1]],
                         obstruction_stop=c[OUTCOMES[2]], obstruction=c[OUTCOMES[3]],
                         unresolved=c['unresolved'], none=c['no chance'],
                         exposed_total=c[OUTCOMES[0]] + c[OUTCOMES[1]],
                         no_chance_events=' '.join(k for k, o in outs.items() if o == 'no chance'),
                         obstruction_events=' '.join(k for k, o in outs.items() if 'obstruction' in o)))
    return t

for mode in ('base', 'fix', 'win'):
    add('base', mode)
    add('N6 clause: no unilateral change', mode, clause='nu')
    add('N6 clause: no unilateral change + successor models', mode, clause='nu_s')
    add('N6 symmetric stipulation (negotiated contracts do not reach new models)', mode, stip='sym')
    add('N6 symmetric + no unilateral change + successor models', mode, clause='nu_s', stip='sym')
    add('sens a: few holders cover the targeted area', mode, sens='a')
    add('sens b: all holders share one blind spot', mode, sens='b')
    add('sens c: one of thousands sees it and is bought off', mode, sens='c')
    add('strict non-waiver (R1, R2)', mode, strict=True)

f = open(f'{OUT}/study2_sensitivity_summary.csv', 'w', newline='', encoding='utf-8')
w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows); f.close()

# per-event detail for the base and each case
det = []
for label, kw in [('base', {}), ('nu_s', dict(clause='nu_s')), ('sens_a', dict(sens='a')),
                  ('sens_b', dict(sens='b')), ('sens_c', dict(sens='c'))]:
    for mode in ('base', 'fix', 'win'):
        for loy in R.LOYALTY:
            for a in ARRS:
                for eid in EV:
                    v = score(eid, a, loy, mode=mode, **kw)
                    det.append(dict(scenario=label, column=mode, loyalty=loy, design=a, event=eid,
                                    stages=''.join(v[k] for k in ST), outcome=outcome(v)))
f = open(f'{OUT}/study2_sensitivity_detail.csv', 'w', newline='', encoding='utf-8')
w = csv.DictWriter(f, fieldnames=list(det[0])); w.writeheader(); w.writerows(det); f.close()

# check: base 'base' column reproduces rescore.csv outcomes exactly (no fixes touch it)
orig = {(r['event'], r['loyalty'], r['arrangement']): r for r in csv.DictReader(open(os.path.join(os.path.dirname(sys.argv[1]), 'rescore.csv'))) if r['loyalty']}
diff = []
for d in det:
    if d['scenario'] != 'base': continue
    o = orig[(d['event'], d['loyalty'], d['design'])]
    col = {'base': 'outcome', 'fix': 'outcome_with_fix', 'win': 'outcome_with_fix_and_window'}[d['column']]
    if o[col] != d['outcome']:
        diff.append((d['column'], d['loyalty'], d['design'], d['event'], o[col], '->', d['outcome']))
print('Differences from rescore.csv (expected only N4a relabel and the N3 correction):')
for x in diff: print('  ', *x)

def show(label, mode):
    print(f'\n== {label} | {mode} ==')
    for r in rows:
        if r['scenario'] == label and r['column'] == mode:
            print(f"{r['loyalty']:6s} {r['design']}  stop {r['stop']:2d}  expose {r['expose']:2d}  obstr {r['obstruction_stop']+r['obstruction']:d}  "
                  f"unres {r['unresolved']}  none {r['none']:2d}   none: {r['no_chance_events']}")
labels = sorted(set(r['scenario'] for r in rows), key=[r['scenario'] for r in rows].index)
for lab in labels:
    for mode in ('base', 'fix', 'win'):
        show(lab, mode)
