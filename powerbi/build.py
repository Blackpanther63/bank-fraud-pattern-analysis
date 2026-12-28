"""Clone the checked-in Power BI project without caches or machine settings."""
import argparse
import json
import re
from pathlib import Path
from shutil import copytree, ignore_patterns

from portable import ROOT, SOURCES, set_sources


def build(name, local=False):
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,48}", name):
        raise ValueError("Use a short name starting with a letter")
    folder = ROOT / "powerbi"
    if local:
        for _, relative, _ in SOURCES.values():
            if not (ROOT / relative).is_file():
                raise FileNotFoundError(relative)
    project = folder / (name + ".pbip")
    report = folder / (name + ".Report")
    model = folder / (name + ".SemanticModel")
    if any(p.exists() for p in (project, report, model)):
        raise FileExistsError("Choose a new project name. Existing files are protected.")
    data = json.loads((folder / "Fraud.SemanticModel/model.bim").read_text("utf-8-sig"))
    set_sources(data["model"], ROOT.as_posix() if local else "")
    for src, target in [("Fraud.Report", report), ("Fraud.SemanticModel", model)]:
        copytree(folder / src, target, ignore=ignore_patterns(".pbi", ".platform", "DAXQueries"))
    (model / "model.bim").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", "utf8")
    for src, dest, old, new in [
        (folder / "Fraud.pbip", project, "Fraud.Report", report.name),
        (folder / "Fraud.Report/definition.pbir", report / "definition.pbir",
         "Fraud.SemanticModel", model.name)
    ]:
        dest.write_text(src.read_text("utf-8-sig").replace(old, new), "utf8")
    print("Open", project, "and choose Home > Refresh")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("--local", action="store_true", help="Read clean files from this checkout")
    args = parser.parse_args()
    build(args.name, args.local)
