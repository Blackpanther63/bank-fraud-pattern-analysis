"""Regression checks for the public demo and default Power BI values."""
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "powerbi"))
import audit
import portable


class ReviewTests(unittest.TestCase):
    def test_embedded_sources(self):
        model = json.loads((ROOT / "powerbi/Fraud.SemanticModel/model.bim").read_text("utf-8-sig"))["model"]
        for name in portable.SOURCES:
            table = next(t for t in model["tables"] if t["name"] == name)
            query = "\n".join(table["partitions"][0]["source"]["expression"])
            self.assertIn(portable.binary_source(name), query)

    def test_peer_selection(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        audit.calculate(db, False)
        def rate():
            return db.execute(audit.QUERIES[1]).fetchone()[-1]
        original = rate()
        db.execute("UPDATE india_states SET recovered_cr=involved_cr, involved_cr=1000000 WHERE state_ut='NCT of Delhi'")
        db.execute("UPDATE india_states SET recovered_cr=involved_cr WHERE involved_cr<10")
        self.assertEqual(original, rate())
        db.execute("UPDATE india_states SET recovered_cr=involved_cr*0.8 WHERE state_ut='Maharashtra'")
        self.assertEqual(80, rate())

    def test_invalid_exports(self):
        raw = audit.DEFAULT.read_text()
        for old, new, error in [("10114", "10115", "Cases mismatch"), ("2025", "2024", "Expected FY"),
                                ("[Frauds]", "[Missing]", "headers"), ("13.2", "14.2", "PeerPct mismatch")]:
            with self.subTest(field=old), tempfile.TemporaryDirectory() as temp:
                path = Path(temp) / "invalid.tsv"
                path.write_text(raw.replace(old, new, 1))
                result = subprocess.run([sys.executable, "-O", "powerbi/audit.py", "--export", path],
                                        cwd=ROOT, capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(error, result.stderr)


if __name__ == "__main__":
    unittest.main()
