"""Check saved Excel results and observed Power BI cards against Python and SQL."""
import csv, sys, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'powerbi'))
from audit import run
sql, desktop = run()
def rows(file):
    with (root/'docs'/file).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
trend=rows('phase5/rbi_trend.csv')[-1]
states=[r for r in rows('phase5/states.csv') if r['report_fy']=='2025-26' and r['involved_cr']]
a,b=[sum(D(r[k]) for r in states) for k in ('involved_cr','recovered_cr')]
rules=[r for r in rows('phase5/rules.csv') if r['period']=='later']
if len(states)!=35 or len(rules)!=7: raise ValueError('Incomplete state or rule summary')
python=[trend[k] for k in ('cases','involved_cr','avg_lakh','cases_change_pct')]+[a,b,100*b/a,rows('phase6/scenarios.csv')[1]['extra_cr'],int(rules[0]['caught'])+int(rules[0]['missed']),max(D(r['precision_pct']) for r in rules if r['precision_pct']),max(D(r['recall_pct']) for r in rules)]
with zipfile.ZipFile(root/'excel/Fraud_Management.xlsx') as z:
    def sheet(n):
        return {c.get('r'):c.findtext('{*}v') for c in ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%n)).findall('.//{*}c')}
    k,r=sheet(1),sheet(5)
excel=[D(k[c])*(100 if c in ('F7','E14') else 1) for c in 'E7 E8 E9 F7 C14 D14 E14 G14'.split()]+[D(r['D8'])]+[100*max(D(r[c+str(i)]) for i in [12,13,14,20,21]) for c in 'FG']
labels=['RBI cases','RBI involved (INR cr)','RBI mean (INR lakh)','RBI cases YoY (%)','States involved (INR cr)','States recovered (INR cr)','Weighted recovery (%)','50% scenario (INR cr)','Later frauds','Best precision (%)','Best recall (%)']
def normal(v):
    return D(str(v)).quantize(D('.01'),rounding=ROUND_HALF_UP)
output=[]
for label,*values in zip(labels,python,sql,excel,desktop,strict=True):
    values=list(map(normal,values))
    if len(set(values))!=1:raise ValueError((label,values))
    output.append([label,*values,'PASS'])
with Path(__file__).with_name('comparison.csv').open('w',newline='',encoding='utf8') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['Metric','Python','SQL','Excel','Power BI observed','Check'])
    w.writerows(output)
print('PASS | 11 metrics across four tools')
