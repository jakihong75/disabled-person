"""Rebuild derived registry from original XLSX + evidence CSV + saved official web sample.
Python 3, openpyxl. No network, no personal contact fields in derived datasets.
"""
from pathlib import Path
from collections import Counter, defaultdict
import csv, re, openpyxl
P=Path(__file__).parent
D=P/'data'
def write(name, cols, rows):
    with (D/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(cols);w.writerows(rows)
def read(name):
    with (D/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def ds(x): return x.strftime('%Y-%m-%d') if hasattr(x,'strftime') else x or ''
def loc(a):
    t=str(a or '').split()
    return ((t+['',''])[0],(t+['',''])[1])
def medical(n,j):
    s=str(n)+' '+str(j)
    if '동물병원' in s or '동물의료센터' in s:return 'animal'
    if re.search(r'보건업|의료서비스|의료업|치과|의원|병원|마취통증|정형외과|피부과',s) and not re.search(r'세탁업|세탁물|병원복|봉제의류|의료기기|보조기',s):
        return 'human'
    return ''
def evidence(cols):
    e=defaultdict(list)
    for r in read('evidence_cases.csv'):
        if r['cert_id']:e[r['cert_id']].append(r)
    groups=[{'actual_job','job_and_training'},{'recruitment','training'},{'grant_paid_and_returned','grant_paid_reported'},{'tax_actual_application'}]
    return {k:[';'.join(x['evidence_id'] for x in v if x['evidence_type'] in g) for g in groups] for k,v in e.items()}
ev=evidence(None); empty=['']*4
w=openpyxl.load_workbook(P/'originals/KEAD_certified_workplaces.xlsx',read_only=True,data_only=True)
main=list(w.worksheets[0].values)[3:]
active=[]
for cert,name,office,rep,biz,addr,date,phone,industry,typ in main:
    active.append([cert,name,office,*loc(addr),ds(date),typ,industry,medical(name,industry),*ev.get(cert,empty)])
cols='cert_id name jurisdiction province municipality certified_date certification_type registered_business medical_class actual_job_evidence recruitment_training_evidence grant_receipt_evidence tax_actual_application_evidence'.split()
write('certified_headquarters_921.csv',cols,active)
write('medical_workplaces_52.csv',cols,[r for r in active if r[8]])
branches=[]
for office,cert,name,rep,biz,date,bname,brep,bbiz,addr,bdate,phone,industry,typ in list(w.worksheets[1].values)[3:]:
    branches.append([cert,name,office,bname,*loc(addr),ds(date),ds(bdate),typ,industry])
write('branch_offices_455.csv','parent_cert_id parent_name jurisdiction branch_name province municipality parent_certified_date branch_certified_date type registered_business'.split(),branches)
cancel=[]
for cert,name,biz,addr,date,industry,typ,cdate in list(w.worksheets[2].values)[3:]:
    cancel.append([cert,name,*loc(addr),ds(date),ds(cdate),typ,industry,*ev.get(cert,empty)])
write('cancelled_367.csv','cert_id name province municipality certified_date cancelled_date type registered_business actual_job_evidence recruitment_training_evidence grant_receipt_evidence tax_actual_application_evidence'.split(),cancel)
ids={r[0] for r in active}
recent=read('gachiilteo_web_observed.csv')
rcols=['source_page','display_number','cert_id','certified_date','name','province','municipality','registered_products','not_in_xlsx','medical_class','source_url']
recentrows=[[r[k] for k in rcols[:8]]+[str(r['cert_id'] not in ids).lower(),medical(r['name'],r['registered_products']),r['source_url']] for r in recent]
write('gachiilteo_recent_60.csv',rcols,recentrows)
extra=[r for r in recentrows if r[8]=='true']
write('supplementary_cert_ids_31.csv',rcols,extra)
write('summary.csv',['category','value','count'],[(a,b,c) for a,ctr in [('certification_type',Counter(r[6] for r in active)),('jurisdiction',Counter(r[2] for r in active)),('province',Counter(r[3] for r in active)),('cert_year',Counter(r[5][:4] for r in active)),('medical_class',Counter(r[8] or 'other' for r in active)),('supplementary_medical_class',Counter(r[9] or 'other' for r in extra))] for b,c in sorted(ctr.items())])
assert len(active)==len(ids)==921
assert len(branches)==455 and len({r[0] for r in branches})==187
assert len(cancel)==len({r[0] for r in cancel})==367
assert len(recentrows)==60 and len(extra)==31
assert sum(bool(r[8]) for r in active)==52
assert not (set(r[0] for r in cancel)&ids)
print('Active',len(active), Counter(r[6] for r in active),'medical',Counter(r[8] for r in active),'province',Counter(r[3] for r in active),'latest',max(r[5] for r in active))
print('Supplementary',len(extra),Counter(r[9] for r in extra),'branch',len(branches),'cancelled',len(cancel))
