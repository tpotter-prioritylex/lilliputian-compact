"""Table C5: one-way sensitivity of the Figure 3 step model. Each input moves alone to a low and a high value,
the rest stay at the middle values in fig_two.py. Run from this folder: python3 -I sensitivity_oneway.py"""
import os, copy, csv, matplotlib
matplotlib.use('Agg')
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'fig_two.py')).read().split("plt.rcParams.update")[0]
G = {}; exec(src, G)
BASE = copy.deepcopy(G['P'])
DA, DB, N = 0.7, 0.1, 10000

def halts(ht, n, d1, over):
    P = G['P']; P.clear(); P.update(BASE); P.update(over)
    _, h1, h2 = G['run'](ht, n, d1)
    P.clear(); P.update(BASE)
    return h1 + h2

def three(panel, over={}, n=N, dA=DA, dB=DB):
    d1 = dA if panel == 'A' else dB
    return halts('std', n, d1, over), halts('neg', 3, d1, over), halts('big', 1, d1, over)

# (label, low setting, high setting); a setting is (overrides, n, dA, dB)
S = lambda **k: (k, N, DA, DB)
ROWS = [
 ('Ordinary buyer bought off, b (0.7)', S(b=0.5), S(b=0.9)),
 ('Largest buyer bought off, b_big (0.8)', S(b_big=0.6), S(b_big=0.95)),
 ('State order stops every suit, c (0.03)', S(c_state=0.01), S(c_state=0.1)),
 ('Holder sues, u_std (0.01)', S(u_std=0.002), S(u_std=0.05)),
 ('Negotiated buyer sues, u_neg (0.5)', S(u_neg=0.2), S(u_neg=0.8)),
 ('Holder notices, s_std (0.001)', S(s_std=0.0001), S(s_std=0.01)),
 ('Negotiated buyer notices, s_neg (0.01)', S(s_neg=0.001), S(s_neg=0.05)),
 ('Holder requests, a_std (0.5)', S(a_std=0.2), S(a_std=0.8)),
 ('Negotiated buyer requests, a_neg (0.6)', S(a_neg=0.3), S(a_neg=0.9)),
 ('Panel grants request, g (0.9)', S(g=0.7), S(g=0.97)),
 ('Court halts, r (0.75)', S(r6=0.5), S(r6=0.9)),
 ('Stage 1 audit finds it, d, panel A (0.7)', ({}, N, 0.4, DB), ({}, N, 0.9, DB)),
 ('Stage 1 audit finds it, d, panel B (0.1)', ({}, N, DA, 0.05), ({}, N, DA, 0.2)),
 ('Panel confirms what holders found, d2 (0.7)', S(d_conf=0.0), S(d_conf=0.9)),
 ('Holders under the Compact, n (10,000)', ({}, 1000, DA, DB), ({}, 100000, DA, DB)),
]
fmt = lambda x: '<1' if x < 1 else str(int(round(x)))
out = []; md = []
for lab, lo, hi in ROWS:
    rec = [lab]; flip = []
    for panel in 'AB':
        for tag, (ov, n, dA, dB) in (('low', lo), ('high', hi)):
            c, t, l = three(panel, ov, n, dA, dB)
            rec += [round(c, 2), round(t, 2), round(l, 2)]
            if not (c > t and c > l): flip.append(f'{panel} {tag}')
    rec.append('; '.join(flip) if flip else 'no')
    out.append(rec)
mid = {p: three(p) for p in 'AB'}
with open(os.path.join(HERE, 'sensitivity_oneway.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['input'] + [f'{p}_{t}_{d}' for p in 'AB' for t in ('low', 'high') for d in ('compact', 'three', 'largest')] + ['ranking_changes'])
    w.writerow(['middle values'] + [round(x, 2) for p in 'AB' for _ in (0, 1) for x in mid[p]] + ['no'])
    w.writerows(out)
print('mid', {p: [fmt(x) for x in mid[p]] for p in 'AB'})
for r in out:
    v = [fmt(x) for x in r[1:13]]
    print(f"{r[0]:48s} A low {'/'.join(v[0:3]):10s} A high {'/'.join(v[3:6]):10s} B low {'/'.join(v[6:9]):10s} B high {'/'.join(v[9:12]):10s} flip: {r[13]}")
