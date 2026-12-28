"""Create refreshable Power Query sources from the published aggregate outputs."""
from pathlib import Path
from decimal import Decimal
import base64
import csv
import io

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "RBI": ("rbi_trend", "data/clean/rbi_totals.csv", 5),
    "States": ("states", "data/clean/india_states.csv", 6),
    "Types": ("types", "data/clean/india_types.csv", 6),
    "Rules": ("rules", "docs/phase5/rules.csv", 10),
}


def snapshot(table):
    """Keep only the columns used by the model. Preserve missing amounts."""
    name, _, count = SOURCES[table]
    with (ROOT / "docs/phase5" / (name + ".csv")).open(encoding="utf-8-sig") as src:
        reader = csv.reader(src)
        header = next(reader)[:count]
        rows = []
        for record in reader:
            row = record[:count]
            if "cases" in header and row[2]:
                cases = Decimal(row[2])
                if cases != int(cases):
                    raise ValueError("Non-integral case count")
                row[2] = str(int(cases))
            rows.append(row)
    return header, rows


def binary_source(table):
    header, rows = snapshot(table)
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(header)
    writer.writerows(rows)
    data = base64.b64encode(buf.getvalue().encode()).decode("ascii")
    relative = SOURCES[table][1]
    return (f'if ProjectRoot = "" then Binary.FromText("{data}", BinaryEncoding.Base64) '
            f'else File.Contents(ProjectRoot & "/{relative}")')


def set_sources(model, folder=""):
    parameter = dict(name="ProjectRoot", kind="m",
                     expression='"' + folder.replace('"', '""') +
                     '" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=false]')
    model["expressions"] = [e for e in model.get("expressions", [])
                            if e["name"] != "ProjectRoot"] + [parameter]
    for table in model["tables"]:
        if table["name"] in SOURCES:
            steps = table["partitions"][0]["source"]["expression"]
            index = next(i for i, s in enumerate(steps) if "Rows = Csv.Document(" in s)
            steps[index] = ('    Rows = Csv.Document(' + binary_source(table["name"]) +
                            ', [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),')
