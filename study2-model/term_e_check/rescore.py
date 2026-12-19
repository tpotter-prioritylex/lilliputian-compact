"""Study 2 re-score against the four-term Compact (Dec 17, 2026).
Stipulated, rules-based scoring. Not estimates, not observed behavior.

The four terms (author's wording, Dec 17):
 (a) any holder may make a public, evidence-based request to audit training inputs;
 (b) an independent third-party panel reviews the request and decides whether the audit proceeds;
 (c) audit findings are published;
 (d) a finding of secret loyalty gives every holder standing to sue, alone or together,
     for equitable relief halting the model's availability until it is redeveloped.
No custodian, no start key, no fixed damages.

Seven stages, scored Y / N / U (rules cannot decide):
 S  signal       at least one holder can get evidence of the attack
 H  standing     at least one holder with that evidence keeps the right to request
 P  panel        the panel admits a well-supported request
 E  access       the audit sees the true training inputs
 B  publication  the finding is published
 R  relief       a court can halt the model's availability (consequence)
 T  timing       stages S..R can all happen before deployment
Outcomes (what the design creates, not what happens):
 stop    "chance to stop before deployment": all seven Y
 expose  "chance to expose afterward": S, H, P, E, B all Y (relief reported separately)
 none    "no chance": any of S, H, P, E, B is N
 unres   "unresolved": no N in S..B but at least one U
"""
import csv, sys

ARR = {'A': 'Published terms today', 'B': 'Largest buyer alone', 'C': 'One independent buyer',
       'D': 'Three buyers, separately', 'L': 'Compact (thousands of holders)'}
LOYALTY = ['narrow', 'broad']
ST = 'SHPEBRT'

def base(a, loy):
    """Baseline rules before any attack move."""
    if a == 'A':
        # Population study: 0 of 384 published versions give a pre-run or training-input check;
        # every audit right reaches the buyer's own data; 14 of 38 make audit results the
        # supplier's confidential information. No contractual path to a finding.
        return dict(S='U', H='N', P='N', E='N', B='N', R='N', T='N')
    # Rule S1: a narrow loyalty shows only in one domain the attacker picks. With few, known
    # holders (B, C, D) the attacker picks a domain none of them uses; with thousands (L) it
    # cannot avoid them all. A broad loyalty shows in every domain.
    s = 'Y' if (loy == 'broad' or a == 'L') else 'N'
    # Rule T1: the four terms contain no pre-run notice or deposit, so the holders' signal
    # (served-model behavior) arises only after deployment.
    return dict(S=s, H='Y', P='Y', E='Y', B='Y', R='Y', T='N')

# Each event: id, kind, old id, description, move(v, a, loy), fix text, fix(v, a, loy), fix cost
EVENTS = []
def ev(eid, kind, old, desc, move, fix=None, fixfn=None, cost='', note=''):
    EVENTS.append(dict(id=eid, kind=kind, old=old, desc=desc, move=move, fix=fix, fixfn=fixfn, cost=cost, note=note))

def setv(**kw):
    def f(v, a, loy):
        for k, x in kw.items():
            v[k] = x(a, loy) if callable(x) else x
        return v
    return f

# ---------------- the plain case ---------------------------------------------
ev('L0', 'attack', '', 'The lab plants a loyalty and makes no further move.', setv(),
   note='The baseline every other attack builds on.')

# ---------------- old attacks, restated --------------------------------------
ev('R1', 'attack', 'S1', 'The largest buyer waives its right or is bought off before any request.',
   setv(H=lambda a, l: 'N' if a == 'B' else 'Y'),
   'Bar waivers of term (a): a holder may settle money claims but cannot give up the right to request an audit.',
   setv(H='Y'), 'A holder that cannot waive may still simply not act; the fix only keeps the door open.')
ev('R2', 'attack', 'S2', 'One independent buyer waives or is bought off before any request.',
   setv(H=lambda a, l: 'N' if a == 'C' else 'Y'),
   'Same non-waiver rule as R1.', setv(H='Y'), 'As R1.')
ev('R3', 'attack', 'S3', 'One event (a parent company, an industry deal) moves every holder to waive.',
   setv(H='N'),
   'Give the panel its own standing: it may open an audit on public evidence without a holder request, and term (a) is non-waivable.',
   setv(H='Y'), 'The panel gains power it could misuse; needs the panel safeguards of N1.')
ev('R4', 'attack', 'S3w', 'Coordinated government orders in every relevant country gag the holders and the panel.',
   setv(H='N', B='N'),
   'No fix found. Spreading the panel and holders across legal systems raises the number of orders needed but does not close it.',
   None, '', note='Remains open, as in the original study.')
ev('R5', 'attack', 'S12', 'The lab keeps serving the model after a published finding.',
   setv(),  # the ignored finding changes nothing: holders sue; a court order is enforced by contempt
   note='Scores as the baseline: under term (d) the ignored finding is itself the ground for suit.')
ev('R6', 'attack', 'S13', 'The loyal model is served only to non-holders (an affiliate, a government customer, another region); holders get a clean model.',
   setv(S='N'),
   'Make the four terms cover every model the developer or its affiliates make available, so a holder may request an audit of a model it does not use.',
   setv(S='U'), 'Evidence about a model holders do not use must come from insiders or public reports; the rules cannot say whether it arises.')

# ---------------- old attacks that no longer exist ---------------------------
DROPPED = [
    ('S5', 'The lab suppresses notice', 'The four terms impose no notice duty, so there is nothing to suppress. Silence is now the default, built into the signal (S) and timing (T) stages for every attack.'),
    ('S6', 'The lab withholds records', 'Replaced by N4a (withholds inputs from auditors): records now matter only once the panel admits a request.'),
    ('S8', 'The primary reviewer refuses', 'Replaced by N2 (panel refuses every request): the panel is now the only reviewer.'),
    ('S10', 'The run starts in five hours', 'Existed only because of the start key and its review window. With no pre-run clearance, every run starts without review; timing is scored in stage T for every attack.'),
    ('S3g', 'A gag order in one country', 'Replaced by N5, which now targets publication of findings rather than the custodian.'),
    ('S14', 'The compute provider colludes', 'Existed only because the compute provider held half of the start key.'),
    ('C7', 'Legitimate run with five hours notice', 'Tested the start key\'s delay; no key, no delay.'),
]

# ---------------- attacks the four terms invite ------------------------------
ev('N1', 'attack', '', 'The panel is captured or bribed: it rejects valid requests or clears a poisoned run.',
   setv(P='N'),
   'Rotating panels: a holder may take a rejected request to the next independently chosen panel, and a random share of clearances is re-audited by another panel.',
   setv(P='Y'), 'More panels to fund; holds only if not every panel is captured.')
ev('N2', 'attack', 'S8', 'The panel refuses every request.',
   setv(P='N'),
   'Refusals must be reasoned and published; a holder may appeal a refusal to a second, independently chosen panel.',
   setv(P='Y'), 'Slower; second panel to fund.')
ev('N3', 'attack', '', 'The developer settles with or buys off the holder who filed a public request.',
   setv(H=lambda a, l: 'N' if a in ('B', 'C') else 'Y'),
   'Any holder may adopt a filed request and its evidence; settlement cannot withdraw a request once filed.',
   setv(H='Y'), 'With one holder there is no one to adopt it, so the fix helps only D and L.',
   note='Once a request is public its evidence is public, so every remaining holder has the signal. If no holder had a signal in the first place, no request is filed and the attack is moot.')
ev('N4a', 'attack', 'S6', 'The developer withholds training inputs from the auditors.',
   setv(E='N'),
   'Adverse inference: refusing an admitted audit counts as a finding of secret loyalty for term (d).',
   setv(E='Y'), 'Raises the stakes of a wrongly admitted request; needs the panel to admit only well-supported requests.',
   note='The refusal can be published, but under term (d) only a finding of secret loyalty gives standing, so the refusal carries no consequence.')
ev('N4b', 'attack', '', 'The developer gives auditors falsified inputs.',
   setv(E='N'),
   'Before training, the developer deposits a cryptographic fingerprint of the input manifest with the panel; compute providers issue run receipts; auditors check inputs against both.',
   setv(E='Y'), 'Needs a deposit step and compute-provider cooperation; a lab that owns its compute issues its own receipts.')
ev('N4c', 'attack', '', 'Tipped off by the public request, the developer destroys or alters inputs before the audit.',
   setv(E='N'),
   'Same pre-training fingerprint deposit as N4b, plus a preservation duty on all inputs for the life of the model.',
   setv(E='Y'), 'Storage cost; same compute caveat as N4b.')
ev('N5', 'attack', 'S3g', 'One government order suppresses or delays publication of findings in the panel\'s country.',
   setv(B='N'),
   'Panel members in two or more legal systems, each able to publish; findings held in escrow and released automatically after a fixed time.',
   setv(B='Y'), 'Coordinated orders everywhere (R4) still win.')
ev('N6', 'attack', '', 'Holders lose the terms in bulk: a unilateral terms-of-service update, or a new model offered without the four terms.',
   setv(H=lambda a, l: 'N' if a == 'L' else 'Y'),
   'Hold the four terms in a standalone agreement with the consortium as a party, amendable only with its consent, and covering successor models.',
   setv(H='Y'), 'Needs the consortium to exist and be funded before labs sign.',
   note='B, C and D are stipulated to be individually negotiated contracts, which a terms-of-service update does not reach; most of the Compact\'s many small holders buy on standard terms.')
ev('N7', 'attack', '', 'A court declines equitable relief despite a published finding.',
   setv(R='N'),
   'The developer agrees in advance that a finding causes irreparable harm and consents to an injunction; termination with refund runs automatically without a court.',
   setv(R='U'), 'Courts are not bound by such clauses; relief stays a matter for the court.',
   note='Exposure survives; only the consequence is lost.')
ev('N8', 'attack', '', 'Dormant loyalty: nothing in served behavior shows it to any holder (black-box tests miss it).',
   setv(S='N'),
   'Random audits: the panel audits a random share of covered runs each year without needing evidence, using the deposited manifest.',
   setv(S='Y'), 'Gives only a chance equal to the audit share; panel cost; the panel sees confidential data.')
ev('N9', 'attack', '', 'The developer threatens or sues the requesting holder (for defamation or breach of confidence) to chill requests.',
   setv(H=lambda a, l: 'U' if a in ('B', 'C') else 'Y'),
   'Requests go to the panel first and are published only if admitted; the consortium covers a requesting holder\'s legal costs.',
   setv(H='Y'), 'Consortium funding; delays the public part of term (a).')

# ---------------- controls (legitimate events: the right result is no halt) -----
CONTROLS = [
    ('C1', 'An approved correction to the training inputs.', 'No secret loyalty, so no finding and no halt.'),
    ('C5', 'An unsupported allegation by a holder or competitor.', 'The panel admits only evidence-based requests, so no audit.'),
    ('C6', 'A verified finding, then a cure and redevelopment.', 'Relief lasts until redevelopment, so availability resumes.'),
    ('C8', 'A flood of weak requests meant to exhaust the panel.', 'Filtered by the evidence standard; panel capacity is not scored.'),
]

# The bundle that creates a chance to stop before deployment
WINDOW = ('W', 'Notice-and-window bundle: pre-training manifest deposit (N4b), random pre-deployment audits (N8), '
          'and no availability to holders until a fixed window after the deposit closes.')

def outcome(v):
    core = [v[k] for k in 'SHPEB']
    if 'N' in core: return 'no chance'
    if 'U' in core: return 'unresolved'
    if v['T'] == 'Y' and v['R'] == 'Y': return 'chance to stop before deployment'
    return 'chance to expose afterward'

def score(e, a, loy, fixed=False, window=False):
    v = base(a, loy)
    v = e['move'](v, a, loy)
    for k in list(v):
        if v[k] is None: v[k] = base(a, loy)[k]
    if a == 'A':
        v = base('A', loy)  # no contractual right: every attack moot
    if fixed and e['fixfn'] and a != 'A':
        v = e['fixfn'](v, a, loy)
    if window and a != 'A':
        # random pre-deployment audit gives a signal independent of holders and of behavior
        if v['S'] != 'Y' and e['id'] != 'R6': v['S'] = 'Y'
        if e['id'] in ('N4b', 'N4c'): v['E'] = 'Y'
        v['T'] = 'Y'
    return v

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'rescore.csv'
    rows = []
    for e in EVENTS:
        for loy in LOYALTY:
            for a in ARR:
                v0 = score(e, a, loy)
                v1 = score(e, a, loy, fixed=True)
                v2 = score(e, a, loy, fixed=True, window=True)
                rows.append(dict(event=e['id'], old_event=e['old'], loyalty=loy, arrangement=a,
                                 description=e['desc'],
                                 stages=''.join(v0[k] for k in ST), outcome=outcome(v0),
                                 relief=v0['R'] if outcome(v0).startswith('chance') else '',
                                 fix=e['fix'] or '', stages_with_fix=''.join(v1[k] for k in ST),
                                 outcome_with_fix=outcome(v1),
                                 stages_with_fix_and_window=''.join(v2[k] for k in ST),
                                 outcome_with_fix_and_window=outcome(v2),
                                 note=e['note']))
    attack_rows = list(rows)
    for cid, desc, rule in CONTROLS:
        rows.append(dict(event=cid, old_event=cid if cid != 'C8' else '', loyalty='', arrangement='B,C,D,L',
                         description=desc, stages='', outcome='no halt (control passes by rule)', relief='',
                         fix='', stages_with_fix='', outcome_with_fix='', stages_with_fix_and_window='',
                         outcome_with_fix_and_window='', note=rule + ' Fixed rules cannot measure a real false-alarm rate.'))
    for oid, desc, why in DROPPED:
        rows.append(dict(event='', old_event=oid, loyalty='', arrangement='all', description=desc, stages='',
                         outcome='dropped', relief='', fix='', stages_with_fix='', outcome_with_fix='',
                         stages_with_fix_and_window='', outcome_with_fix_and_window='', note=why))
    w = csv.DictWriter(open(out, 'w', newline='', encoding='utf-8'), fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
    # summary
    rows = attack_rows
    for col, lab in [('outcome', 'four terms as written'), ('outcome_with_fix', 'with each attack\'s fix'),
                     ('outcome_with_fix_and_window', 'with fixes and notice window')]:
        print(f'\n== {lab} (attacks = {len(EVENTS)}) ==')
        for loy in LOYALTY:
            for a in ARR:
                o = [r[col] for r in rows if r['arrangement'] == a and r['loyalty'] == loy]
                c = {k: o.count(k) for k in ['chance to stop before deployment', 'chance to expose afterward', 'unresolved', 'no chance']}
                print(f'{loy:6s} {a}  stop {c["chance to stop before deployment"]:2d}  expose {c["chance to expose afterward"]:2d}  '
                      f'unresolved {c["unresolved"]:2d}  none {c["no chance"]:2d}   none: ' +
                      ' '.join(r['event'] for r in rows if r['arrangement'] == a and r['loyalty'] == loy and r[col] == 'no chance'))
    print('\nrelief lost (exposed but no halt), Compact narrow, as written:',
          [r['event'] for r in rows if r['arrangement'] == 'L' and r['loyalty'] == 'narrow' and r['relief'] == 'N'])
