"""Table C4: sensitivity of the Figure 5 step model. Uses run() and P from fig_two.py (fixed suit equation, Dec 18).
Run from this folder: python3 sensitivity_c4.py"""
import os, copy, matplotlib
matplotlib.use('Agg')
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'fig_two.py')).read().split("plt.rcParams.update")[0]
G = {}; exec(src, G)
BASE = copy.deepcopy(G['P'])

def total(ht, n, d1, narrow=False, committed=False, s_std=None, **over):
    P = G['P']; P.clear(); P.update(BASE); P.update(over)
    if narrow:
        P['s_std'] = BASE['s_std'] * 0.001 if s_std is None else s_std
        P['s_neg'] = 0.0
    if committed and ht == 'neg':
        P['b'] = 0.0; P['u_neg'] = 1.0
    _, h1, h2 = G['run'](ht, n, d1)
    P.clear(); P.update(BASE)
    return h1 + h2

DES = [('std', 10000), ('neg', 3), ('big', 1)]
ROWS = [
 ('Middle values, panel A (Figure 5A)', 0.7, {}),
 ('Panel B, few pretraining documents (d = 0.1)', 0.1, {}),
 ('Narrow loyalty, panel A', 0.7, dict(narrow=True)),
 ('Narrow loyalty, panel B', 0.1, dict(narrow=True)),
 ('No buy-off (b = b_big = 0), state order kept', 0.7, dict(b=0.0, b_big=0.0)),
 ('No buy-off and no state order', 0.7, dict(b=0.0, b_big=0.0, c_state=0.0)),
 ('Buy-off easier (b 0.9, b_big 0.95)', 0.7, dict(b=0.9, b_big=0.95)),
 ('Buy-off harder (b 0.5, b_big 0.6)', 0.7, dict(b=0.5, b_big=0.6)),
 ('State order stops all holders in 3 of 10 (c_state 0.3)', 0.7, dict(c_state=0.3)),
 ('Audit finds 4 in 10 (d and d2 = 0.4)', 0.4, dict(d_conf=0.4)),
 ('Panel confirms nothing its audit missed (d2 = 0)', 0.7, dict(d_conf=0.0)),
 ('Same, panel B', 0.1, dict(d_conf=0.0)),
 ('Three buyers pledged to sue every time (no buy-off, u = 1)', 0.7, dict(committed=True)),
 ('Same, narrow loyalty', 0.7, dict(committed=True, narrow=True)),
 ('Same, panel B', 0.1, dict(committed=True)),
 ('Narrow, 10 in 10,000 meet the area, each recognizes 5%', 0.7, dict(narrow=True, s_std=0.001*0.05)),
 ('Narrow, 10 in 10,000 meet the area, each recognizes 20%', 0.7, dict(narrow=True, s_std=0.001*0.2)),
 ('Same, panel B, recognizes 5%', 0.1, dict(narrow=True, s_std=0.001*0.05)),
 ('Same, panel B, recognizes 20%', 0.1, dict(narrow=True, s_std=0.001*0.2)),
]
def fmt(v): return '0' if v < 0.05 else ('<1' if v < 1 else f'{v:.0f}')
if __name__ == '__main__':
    with open(os.path.join(HERE, 'sensitivity_c4.csv'), 'w') as f:
        f.write('case,compact,three_buyers,largest_buyer\n')
        for lab, d1, kw in ROWS:
            v = [total(ht, n, d1, **kw) for ht, n in DES]
            print(f'{lab:62s}', ' '.join(f'{x:6.2f}' for x in v), ' | ', ' '.join(fmt(x) for x in v))
            f.write('"%s",%.2f,%.2f,%.2f\n' % (lab, *v))
