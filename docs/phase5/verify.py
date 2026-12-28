"""Recount the later sample directly from integer seconds and decimal amounts."""
from pathlib import Path
import csv
from decimal import Decimal as D

here = Path(__file__).resolve().parent
with (here/'rules.csv').open() as file:
    results = [r for r in csv.DictReader(file) if r['period']=='later']
assert len(results)==7
counts = [[0,0,D(0)] for _ in results]
n = flags = 0
value = D(0)
with (here.parents[1]/'data/clean/europe_cards.csv').open() as file:
    for row in csv.DictReader(file):
        sec = int(row['elapsed_seconds'])
        if sec < 86400:
            continue
        x,y = D(row['amount']),int(row['is_fraud'])
        n += 1
        flags += y
        value += x*y
        early = sec < 21600
        recurring = sec % 86400 < 21600
        for i,hit in enumerate([x<1,x==1,x>=500,early,early and x<=1,recurring,recurring and x<=1]):
            if hit:
                counts[i][0] += 1
                counts[i][1] += y
                counts[i][2] += x*y
assert (n,flags,value)==(140021,211,D('26888.86'))
for (alerts,hits,amount),row in zip(counts,results):
    assert (alerts,hits,amount)==(int(row['alerts']),int(row['caught']),D(row['flagged_amount_caught']))
    assert alerts-hits==int(row['false_alerts']) and flags-hits==int(row['missed'])
    print(row['rule'], alerts, hits, amount, 'value share %.3f%%' % (100*amount/value))
print('PASS | Later counts and amounts reconcile')
