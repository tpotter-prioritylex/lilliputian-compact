import json, csv
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
J=json.load(open('/home/user/work/codes/review.json'))
R=J['all']; spot=set(J['spot']); order=J['spot']
byid={r['review_id']:r for r in R}
out='/mnt/project-files/compact/R8/study1c/'
H=['Review ID','Provider','Version date','Record','Field','What I coded','Text read','Line','Quoted words','Full line in the contract','Supported by the line? (Yes / Partly / No)','Comment']
def put(ws,rows):
    ws.append(H)
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E79'); c.alignment=Alignment(wrap_text=True,vertical='top')
    for r in rows:
        ws.append([r['review_id'],r['provider'],r['doc_date'],r['record_id'],r['field'],r['claim'],r['text_record'],int(r['line']),r['quote'],r['full_line'],'',''])
    W=[9,10,11,18,16,50,18,6,45,70,16,30]
    for i,w in enumerate(W): ws.column_dimensions[chr(65+i)].width=w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
    dv=DataValidation(type='list',formula1='"Yes,Partly,No"',allow_blank=True); ws.add_data_validation(dv); dv.add(f'K2:K{ws.max_row}')
    ws.freeze_panes='B2'
wb=Workbook(); ws=wb.active; ws.title='Read me'
for t in ['Study 1C review sheet: one coded statement per row, each paired with the contract line it rests on.',
 'For each row, read "What I coded" and then the "Full line in the contract". In column K pick Yes if the line supports the statement, Partly if it supports only part of it, and No if it does not. Use column L for anything else.',
 'The "Spot check" tab holds a sample of '+str(len(order))+' rows: one row per document and key field, drawn at random (seed 20261218). It covers the halt codes, injunction scope, class waivers, opt-out windows, public injunctive relief, one-sided court exceptions, whether arbitration applies, and regional rules.',
 'The "All statements" tab holds all '+str(len(R))+' statements if you want to check more.',
 'Each statement is judged only against its own quoted line. Some statements (such as the halt codes) rest on several lines; those appear as several rows with the same statement.',
 'Where a Microsoft Copilot or Google Generative AI version has no dispute terms of its own, the halt rows quote the incorporated agreement (shown in the "Text read" column).']:
    ws.append([t])
ws.column_dimensions['A'].width=140
for row in ws.iter_rows():
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
put(wb.create_sheet('Spot check'),[byid[i] for i in order])
put(wb.create_sheet('All statements'),R)
wb.save(out+'study1c_review_sheet.xlsx')
with open(out+'study1c_review_sheet.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['in_spot_check']+H)
    for r in R: w.writerow(['Y' if r['review_id'] in spot else 'N',r['review_id'],r['provider'],r['doc_date'],r['record_id'],r['field'],r['claim'],r['text_record'],r['line'],r['quote'],r['full_line'],'',''])
print('ok')
