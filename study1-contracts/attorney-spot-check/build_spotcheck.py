import csv, json, random, re, collections, sys
from openpyxl import Workbook
from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.cell.text import InlineFont
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
SEED = 20261218
rng = random.Random(SEED)
C = '/mnt/project-files/compact/'
PK = '/tmp/fb/frontier-baseline/packets/'
pop = {x['record_id']: x for x in csv.DictReader(open(C+'reproduce/population/population_codes.csv'))}
arch = {x['record_id']: x for x in csv.DictReader(open(C+'reproduce/population/Archive_records_384.csv', encoding='utf-8-sig'))}
cdx = {}
for x in csv.DictReader(open(C+'codex/returned/codex-population/codex_codes.csv')):
    try: x['ev'] = json.loads(x['ev']) if x['ev'] else {}
    except Exception: x['ev'] = {}
    cdx[x['record_id']] = x
rec = {}
for f in ('out_00.csv', 'out_01.csv'):
    for x in csv.DictReader(open(C+'R13/recode/'+f)): rec[x['record_id']] = x
def lines(rid):
    d = {}
    for l in open(PK+rid+'.txt', encoding='utf-8'):
        m = re.match(r'(\d+)\|(.*)', l.rstrip('\n'))
        if m:
            t = re.sub(r'\[Page \d+\]\s*', '', m.group(2))
            t = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', t)
            d[int(m.group(1))] = t.strip()
    return d
SENT = re.compile(r'(?<=[.;:])\s+(?=[A-Z(“"])')
def clause(rid, quote, lnums, maxw=80, minw=30):
    L = lines(rid)
    lnums = list(lnums)
    while len(' '.join(L.get(n, '') for n in lnums).split()) < minw and lnums[-1] + 1 in L and lnums[-1] - lnums[0] < 4:
        lnums.append(lnums[-1] + 1)
    def j(): return ' '.join(L.get(n, '') for n in lnums).strip()
    while not re.search(r'[.;:)]["”]?$', j()) and lnums[-1] + 1 in L and lnums[-1] - lnums[0] < 6:
        lnums.append(lnums[-1] + 1)
    while re.match(r'^[a-z(]', j()) and lnums[0] - 1 in L and lnums[-1] - lnums[0] < 8:
        lnums.insert(0, lnums[0] - 1)
    txt = j()
    sents = SENT.split(txt)
    q = re.sub(r'\s+', ' ', quote).strip()[:60]
    idx = 0
    for i, s in enumerate(sents):
        if q[:40] and q[:40] in s: idx = i; break
    else:
        for i, s in enumerate(sents):
            if q[:25] and q[:25] in s: idx = i; break
    out = [sents[idx]]; j = idx + 1; k = idx - 1
    while sum(len(s.split()) for s in out) < minw and (j < len(sents) or k >= 0):
        if j < len(sents): out.append(sents[j]); j += 1
        elif k >= 0: out.insert(0, sents[k]); k -= 1
    w = ' '.join(out).split()
    if len(w) > maxw:
        # keep window around the quote
        full = ' '.join(out); p = full.find(q[:40]) if q[:40] in full else 0
        before = len(full[:p].split())
        start = max(0, min(before - 10, len(w) - maxw))
        w = (['…'] if start > 0 else []) + w[start:start+maxw] + ['…']
    return ' '.join(w)
def lref(ev):
    m = re.search(r'\|\s*L(\d+)(?:\s*[-–]\s*L?(\d+))?', ev or '')
    if not m: return None, None
    a = int(m.group(1)); b = int(m.group(2) or a)
    return ev.split('|')[0].strip(), list(range(a, b+1))
def evclause(rid, field):
    q, ln = lref(cdx.get(rid, {}).get('ev', {}).get(field, ''))
    if not ln: return None
    return clause(rid, q, ln), 'L%d-L%d' % (ln[0], ln[-1]) if len(ln) > 1 else 'L%d' % ln[0]
# --- sample
fams = collections.defaultdict(list)
for rid, x in pop.items():
    if x['buyer_audit'] == 'Y': fams[x['family']].append(rid)
audit_pick = {}
for f in sorted(fams):
    cands = [r for r in sorted(fams[f]) if r in cdx and cdx[r]['ev'].get('buyer_audit') and r in rec]
    audit_pick[f] = rng.choice(cands)
non = [r for r, x in pop.items() if x['buyer_audit'] == 'N' and x['doc'] != 'policy' and r in cdx]
def has_clause(r):
    return any(cdx[r]['ev'].get(k) for k in ('eval_testing', 'audit_reports', 'cd_training', 'security'))
non = sorted(r for r in non if has_clause(r))
cons = sorted(r for r in non if pop[r]['archive_audience'] == 'Individual' and not r.startswith('oa-eu'))
cons_pick = []
for prov in rng.sample(sorted({pop[r]['provider'] for r in cons}), 3):
    cons_pick.append(rng.choice([r for r in cons if pop[r]['provider'] == prov]))
quota = {'Google': 7, 'Microsoft': 3, 'xAI': 3, 'Anthropic': 2, 'OpenAI': 2, 'US federal': 1}
strat = []
for prov, n in quota.items():
    pool = [r for r in non if pop[r]['provider'] == prov and r not in cons_pick and pop[r]['archive_audience'] != 'Individual']
    if len(pool) < n: pool = [r for r in non if pop[r]['provider'] == prov and r not in cons_pick]
    strat += rng.sample(pool, min(n, len(pool)))
B = 'The audit right in this clause does not reach the provider\'s training inputs.'
rows = []
TI_NEG = "The audit right in this clause does not reach the provider's training inputs."
TI_POS = "The audit right in this clause reaches the provider's training inputs."
AU_POS = "This clause gives the buyer (or its auditor) a right to audit or inspect the provider."
AU_NEG = "This clause gives the buyer no right to audit or inspect the provider."
PU_NEG = "This clause does not let the buyer publish its audit findings."
PU_POS = "This clause lets the buyer publish its audit findings."
NT_NEG = "This clause gives the buyer no way to check the provider's training inputs."
NT_POS = "This clause lets the buyer check the provider's training inputs."
def meta(rid):
    a = arch[rid]; return dict(record=rid, provider=a['provider'], document='%s (%s)' % (a['title'], a['document_kind'].lower()), date=a['catalog_date'] or 'undated', audience=a['archive_audience'])
for f, rid in audit_pick.items():
    cl, ln = evclause(rid, 'buyer_audit')
    rq = rec[rid]
    pl = [int(x) for x in re.findall(r'L(\d+)', rq['lines'])]
    pcl = clause(rid, rq['quote'], list(range(pl[0], pl[-1]+1)))
    pln = rq['lines']
    model_pub = 'N'  # first codes: none expressly lets buyer publish (Appendix A)
    for q, code, pos, neg, c, l in (('training_inputs', 'N', TI_POS, TI_NEG, cl, ln), ('any_audit', pop[rid]['buyer_audit'], AU_POS, AU_NEG, cl, ln), ('publish', model_pub, PU_POS, PU_NEG, pcl, pln)):
        rows.append(dict(meta(rid), question=q, model_code=code, pos=pos, neg=neg, clause=c, lines=l))
for rid in cons_pick + strat:
    for fld in ('eval_testing', 'audit_reports', 'cd_training', 'security'):
        r = evclause(rid, fld)
        if r: break
    rows.append(dict(meta(rid), question='training_inputs', model_code=pop[rid]['pre_run_check'], pos=NT_POS, neg=NT_NEG, clause=r[0], lines=r[1], clause_field=fld, consumer=rid in cons_pick))
# polarity: claim states model code (agree->Yes) or its negation (agree->No)
for r in rows:
    flip = rng.random() < 0.35
    states_yes = (r['model_code'] == 'Y') != flip
    r['claim'] = r['pos'] if states_yes else r['neg']
    r['claim_matches_model'] = not flip
    r['answer_if_agree'] = 'Yes' if not flip else 'No'
    r['control'] = False
ctrl = [
 dict(record='CONTROL-1', provider='Model terms', document='Enterprise AI procurement addendum', date='2026', audience='Business', question='training_inputs', model_code='Y', clause='Customer, or an independent auditor it designates, may audit the records of all data used to train, fine-tune or otherwise develop any Model supplied under this Agreement, including data sources, filtering steps and the personnel who approved each training stage. Provider will give the auditor access to those records before any new training run of the Model begins.', lines='drafted', claim=TI_POS),
 dict(record='CONTROL-2', provider='Model terms', document='Public-sector AI model license', date='2026', audience='Public sector', question='training_inputs', model_code='Y', clause='Before Provider trains or materially retrains a Model made available to the Agency, Provider shall submit the training dataset manifest and data provenance records to the Agency, and the Agency or its designated auditor may inspect the training data and approve or reject the training run.', lines='drafted', claim=NT_POS),
]
for c in ctrl: c.update(control=True, claim_matches_model=True, answer_if_agree='Yes')
rows += ctrl
rows.sort(key=lambda r: (r['provider'], r['document'], r['date'], ['training_inputs', 'any_audit', 'publish'].index(r['question'])))
# move controls into the middle so they are not obviously last (sort already places 'Model terms' between Microsoft and OpenAI)
for i, r in enumerate(rows, 1): r['row_no'] = i
# --- answer key
kf = C+'spotcheck/answer_key.csv'
with open(kf, 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['row_no', 'record', 'provider', 'question', 'model_code', 'claim', 'claim_matches_model', 'answer_if_agree', 'control', 'consumer', 'clause_source_lines', 'clause_field'])
    for r in rows: w.writerow([r['row_no'], r['record'], r['provider'], r['question'], r['model_code'], r['claim'], r['claim_matches_model'], r['answer_if_agree'], r['control'], r.get('consumer', False), r['lines'], r.get('clause_field', 'buyer_audit' if r['question'] != 'publish' else 'recode_quote')])
json.dump(dict(seed=SEED, audit_versions=audit_pick, consumer=cons_pick, stratified=strat, quota=quota, flip_rate=0.35), open(C+'spotcheck/sample_manifest.json', 'w'), indent=1)
# --- workbook
TERMS = r'(audit\w*|inspect\w*|test\w*|evaluat\w*|train\w*|model\w*|weights|publish\w*|confidential\w*|disclos\w*)'
def rich(s):
    parts = re.split(TERMS, s, flags=re.I); out = CellRichText()
    for p in parts:
        if not p: continue
        out.append(TextBlock(InlineFont(b=True, rFont='Arial', sz=10), p) if re.fullmatch(TERMS, p, flags=re.I) else TextBlock(InlineFont(rFont='Arial', sz=10), p))
    return out
wb = Workbook(); ws = wb.active; ws.title = 'Spot check'
ws['A1'] = 'Does the clause support the claim?  Pick Yes, No or Unclear in column H for each row. Judge only the clause shown. Notes are optional.'
ws['A1'].font = Font(name='Arial', bold=True, size=12)
ws['A2'] = 'Words searched and shown in bold: audit, inspect, test, evaluate, train, model, weights, publish, confidential, disclose. If you suspect the relevant clause is elsewhere in the document, mark Unclear and say so in the note.'
ws['A2'].font = Font(name='Arial', italic=True, size=10)
ws.merge_cells('A1:I1'); ws.merge_cells('A2:I2')
for c in ('A1', 'A2'): ws[c].alignment = Alignment(wrap_text=True, vertical='center')
ws.row_dimensions[1].height = 30; ws.row_dimensions[2].height = 30
hdr = ['#', 'Provider', 'Document', 'Version date', 'Claim', 'Clause (from the contract text)', 'Source lines', 'Does the clause support the claim?', 'Note (optional)']
thin = Side(style='thin', color='BFBFBF')
for i, h in enumerate(hdr, 1):
    c = ws.cell(3, i, h); c.font = Font(name='Arial', bold=True, color='FFFFFF', size=10)
    c.fill = PatternFill('solid', fgColor='404040'); c.alignment = Alignment(wrap_text=True, vertical='center')
ex = ['EXAMPLE (not scored)', 'Anthropic', 'Data Processing Addendum (data processing addendum)', '2025-02-24',
      'This clause gives the buyer (or its auditor) a right to audit or inspect the provider.',
      'Anthropic will permit Customer, at Customer’s expense, to audit Anthropic’s applicable controls and compliance with this DPA, conducted by Customer or a third-party auditor designated by Customer that has executed an appropriate confidentiality agreement with Anthropic.',
      'an-dpa L47-L49', '✅ Yes', 'Express right to audit controls and DPA compliance; scope is data handling, not models.']
for i, v in enumerate(ex, 1):
    c = ws.cell(4, i, rich(v) if i == 6 else v); 
    if i != 6: c.font = Font(name='Arial', size=10, italic=True, color='595959')
    c.fill = PatternFill('solid', fgColor='F2F2F2')
for r in rows:
    rr = 4 + r['row_no']
    vals = [r['row_no'], r['provider'], r['document'], r['date'], r['claim'], None, ('%s %s' % (r['record'], r['lines'])) if not r['control'] else '—', None, None]
    for i, v in enumerate(vals, 1):
        c = ws.cell(rr, i, v); c.font = Font(name='Arial', size=10)
    ws.cell(rr, 6).value = rich(r['clause'])
last = 4 + len(rows)
for row in ws.iter_rows(min_row=3, max_row=last, max_col=9):
    for c in row:
        c.border = Border(top=thin, bottom=thin, left=thin, right=thin)
        if c.row >= 4: c.alignment = Alignment(wrap_text=True, vertical='top')
widths = dict(A=6, B=12, C=26, D=11, E=34, F=62, G=16, H=18, I=30)
for k, v in widths.items(): ws.column_dimensions[k].width = v
for rr in range(4, last+1):
    words = len(str(ws.cell(rr, 6).value).split())
    ws.row_dimensions[rr].height = max(45, 15 * (words // 9 + 2))
dv = DataValidation(type='list', formula1='"✅ Yes,❌ No,❔ Unclear"', allow_blank=True, showDropDown=False)
ws.add_data_validation(dv); dv.add('H4:H%d' % last)
ws.freeze_panes = 'A4'
blue = PatternFill('solid', fgColor='CFE2F3', bgColor='CFE2F3'); red = PatternFill('solid', fgColor='F4CCCC', bgColor='F4CCCC'); gray = PatternFill('solid', fgColor='D9D9D9', bgColor='D9D9D9')
rng_s = 'H4:H%d' % last
ws.conditional_formatting.add(rng_s, FormulaRule(formula=['ISNUMBER(SEARCH("Yes",H4))'], fill=blue, font=Font(color='1F4E79', bold=True)))
ws.conditional_formatting.add(rng_s, FormulaRule(formula=['ISNUMBER(SEARCH("No",H4))'], fill=red, font=Font(color='990000', bold=True)))
ws.conditional_formatting.add(rng_s, FormulaRule(formula=['ISNUMBER(SEARCH("Unclear",H4))'], fill=gray, font=Font(color='404040', bold=True)))
wb.save('/home/user/sc/Lilliputian_Compact_attorney_spot_check.xlsx')
wl = [len(r['clause'].split()) for r in rows]
import statistics
print('rows', len(rows), 'scored incl controls; audit families', len(audit_pick), 'cons', cons_pick)
print('clause words median', statistics.median(wl), 'max', max(wl), 'min', min(wl))
print('flipped', sum(not r['claim_matches_model'] for r in rows))
for r in rows: print(r['row_no'], r['record'], r['question'], r['model_code'], r['answer_if_agree'], len(r['clause'].split()), '|', r['clause'][:110])
