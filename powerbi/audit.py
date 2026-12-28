"""Compare one Power BI DAX result with SQLite. Default to public aggregates."""
import argparse
import csv
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
import hashlib
import re
import sqlite3
from contextlib import closing
from pathlib import Path

from portable import ROOT, snapshot

DEFAULT = ROOT / "powerbi/exports/default.tsv"
FIELDS = "Cases AmountCr MeanLakh CasesYoY StateCr RecoveredCr RecoveryPct ExtraCr Frauds PrecisionPct RecallPct".split()
QUERIES = (ROOT / "sql/04_dashboard.sql").read_text(encoding="utf-8-sig").strip().rstrip(";").split(";")
SUMMARY = """
SELECT MAX(caught+missed), ROUND(MAX(100.0*caught/NULLIF(alerts,0)),2),
       ROUND(MAX(100.0*caught/(caught+missed)),2)
FROM rules WHERE period='later'
HAVING COUNT(DISTINCT rule)=7 AND MIN(caught+missed)=MAX(caught+missed)
"""


def read_export(path):
    data = path.read_bytes()
    lines = data.decode("utf-8-sig").splitlines()
    header, values = csv.reader(lines, delimiter="\t" if "\t" in lines[0] else ",")
    names = [name.strip().strip("[]") for name in header]
    row = dict(zip(names, values, strict=True))
    if len(row) != len(names) or set(row) != set(FIELDS + ["FY", "PeerPct", "ExportUTC"]):
        raise ValueError("Expected the single row and headers from powerbi/export.dax")
    if row["FY"] != "2025":
        raise ValueError("Expected FY 2025-26")
    datetime.strptime(row["ExportUTC"], "%Y-%m-%d %H:%M:%S")
    print("DAX result", path.name, row["ExportUTC"], "UTC | SHA256", hashlib.sha256(data).hexdigest())
    return row


def load(db, table, count, header, rows):
    if not all(re.fullmatch("[a-z_0-9]+", c) for c in header):
        raise ValueError("Invalid CSV header")
    db.execute(f"CREATE TABLE {table} (" + ",".join(c+" NUMERIC" for c in header) + ")")
    db.executemany(f"INSERT INTO {table} VALUES (" + ",".join("?"*len(header)) + ")",
                   ([x or None for x in row] for row in rows))
    if db.execute(f"SELECT count(*) FROM {table}").fetchone()[0] != count:
        raise ValueError(f"Unexpected row count in {table}")
    if table not in ("rules", "europe_cards"):
        totals = f"SELECT count(*),sum(cases),round(sum(involved_cr),2) FROM {table}"
        joined = totals + " JOIN (SELECT DISTINCT report_fy FROM rbi_totals) USING(report_fy)"
        if db.execute(totals).fetchone() != db.execute(joined).fetchone():
            raise ValueError(f"Fiscal join changed {table}")


def calculate(db, full):
    for name, table, count in [("RBI","rbi_totals",3), ("Types","india_types",30),
                               ("States","india_states",108), ("Rules","rules",21)]:
        if full:
            if table == "rules":
                table, count = "europe_cards", 284807
            with (ROOT / "data/clean" / (table+".csv")).open(encoding="utf-8-sig") as f:
                reader = csv.reader(f)
                load(db, table, count, next(reader), reader)
        else:
            load(db, table, count, *snapshot(name))
    annual, states, cards = QUERIES
    a = db.execute(annual).fetchone()
    b = db.execute(states).fetchone()
    c = db.execute(cards if full else SUMMARY).fetchone()
    if not a or not b or not c:
        raise ValueError("Incomplete annual, state or later-rule results")
    return a + b[:4] + c + b[4:]


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path, default=DEFAULT)
    parser.add_argument("--full", action="store_true", help="Recompute using cleaned transactions")
    args = parser.parse_args()
    row = read_export(args.export)
    with closing(sqlite3.connect(":memory:")) as db:
        sql = calculate(db, args.full)
    fields = FIELDS + ["PeerPct"]
    observed = [row[k] for k in fields]
    for name, actual, value in zip(fields, sql, observed, strict=True):
        if Decimal(str(actual)) != Decimal(value).quantize(Decimal(".01"), rounding=ROUND_HALF_UP):
            raise ValueError(f"{name} mismatch | SQL {actual}, Power BI {value}")
    print("PASS | 11 KPIs and peer rate |", "clean transactions" if args.full else "bundled aggregates")
    return sql[:-1], observed[:-1]


if __name__ == "__main__":
    run()
