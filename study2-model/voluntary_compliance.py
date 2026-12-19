# Halts if labs obey a published finding without a suit (term (d) kept voluntarily).
# confirmed = F1 + conf (findings the panel publishes in stage 1 or stage 2).
import importlib.util, os, sys
spec = importlib.util.spec_from_file_location('fig_two', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig_two.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for panel, d1 in (('A', 0.7), ('B', 0.1)):
    for name, (ht, n) in (('Compact', ('std', 10000)), ('Three buyers', ('neg', 3)), ('Largest buyer', ('big', 1))):
        s, H1, H2 = m.run(ht, n, d1)
        F1, sue1, _, find, conf, sue2, _ = s
        conf_tot = F1 + conf; court = H1 + H2
        print(f"{panel} {name:14s} court={court:6.2f} confirmed={conf_tot:6.2f}")
