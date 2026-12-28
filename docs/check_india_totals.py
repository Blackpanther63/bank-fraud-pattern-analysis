"""Reconcile the published tables without changing the raw files."""
from pathlib import Path
from decimal import Decimal
import pdfplumber
from bs4 import BeautifulSoup

raw = Path("data/raw")
# Boundaries seen on page 3 rendered at 100 dpi. Use character centres.
xs = [167,209,255,295,343,381,418,458,496,541,580,616,665,707,753,786,825,867,914,958,1005,1046,1087]
ys = [252,288,325,361,379,415,451,506,542,561]
with pdfplumber.open(raw / "AU2432_dgiqQb.pdf") as doc:
    page = doc.pages[2]
    assert round(page.width * 100 / 72) == 1169
    def cell(x1, x2, y1, y2):
        chars = [c for c in page.chars
                 if x1 <= (c["x0"] + c["x1"]) * 50 / 72 < x2
                 and y1 <= (c["top"] + c["bottom"]) * 50 / 72 < y2]
        return "".join(c["text"] for c in sorted(chars, key=lambda c: c["x0"])).strip()
    rows = [[cell(a,b,c,d) for a,b in zip(xs,xs[1:])] for c,d in zip(ys,ys[1:])]
    for row in rows:
        print(*[v or "_" for v in row])

def compare(label, rows):
    # Only check displayed figures. Dashes and unreported cells stay unmodified.
    print(label, "FY start, published cases, amount, detail minus published")
    for j in range(0,len(rows[-1]),2):
        delta = []
        for col in (j,j+1):
            total = sum(Decimal(r[col].replace(",","")) for r in rows[:-1] if r[col] not in ("","-"))
            delta.append(total - Decimal(rows[-1][col].replace(",","")))
        print(2026-len(rows[-1])//2+j//2, *rows[-1][j:j+2], *delta)

compare("Q2432", rows)
soup = BeautifulSoup((raw/"RBI-1466.html").read_text(encoding="utf8"),"html.parser")
for index, name, count in [(7,"VI.2",7),(8,"VI.3",10)]:
    table = soup.find_all("table")[index]
    assert name in table.get_text()
    values = []
    for tr in table.find_all("tr")[5::2]:
        fields = tr.get_text(" ",strip=True).split()
        values.append(fields[-6:])
        if fields[0] == "Total":
            break
    assert len(values) == count+1
    compare(name,values)
