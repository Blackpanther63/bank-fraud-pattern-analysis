"""Run the three trusted project notebooks from the repository root."""
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    os.chdir(ROOT)
    if not __debug__:
        raise SystemExit("Use standard Python to enable notebook validation.")
    for name in ("AU2460_EN.pdf", "AU2432_dgiqQb.pdf", "RBI-1466.html", "CreditCardFraudDetection.arff"):
        if not (ROOT / "data/raw" / name).is_file():
            raise SystemExit(f"Missing data/raw/{name}. See docs/SOURCE_LOG.md")
    for name in ("03_clean", "05_analysis", "06_impact"):
        path = ROOT / "notebooks" / (name + ".ipynb")
        namespace = {"__name__": "__main__"}
        print("Running", name, flush=True)
        for i, cell in enumerate(json.loads(path.read_text("utf-8-sig"))["cells"]):
            if cell["cell_type"] == "code":
                code = compile("".join(cell["source"]), f"{name} cell {i}", "exec")
                exec(code, namespace)
    for command in (["docs/phase5/verify.py"], ["docs/phase9/check.py", "--full"]):
        subprocess.run([sys.executable, *command], check=True)


if __name__ == "__main__":
    main()
