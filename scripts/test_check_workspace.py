"""Standard-library tests for the educational structural checker."""
import csv
import hashlib
import shutil
import tempfile
import unittest
from pathlib import Path

from check_workspace import scan

KIT = Path(__file__).resolve().parents[1]


class WorkspaceChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.workspace = Path(self.temp.name) / "atlas"
        shutil.copytree(KIT / "workshop" / "workspace", self.workspace)

    def tearDown(self):
        self.temp.cleanup()

    def test_baseline(self):
        errors, warnings, count = scan(self.workspace)
        self.assertEqual((errors, warnings, count), ([], [], 10))

    def test_minimal_demo(self):
        errors, warnings, count = scan(KIT / "example")
        self.assertFalse(errors)
        self.assertEqual(count, 2)
        self.assertTrue(any("registry.csv" in s for s in warnings))

    def test_detects_raw_drift(self):
        p = self.workspace / "raw/E102.md"
        p.write_text(p.read_text() + "\nUnreviewed change.\n")
        errors, _, _ = scan(self.workspace)
        self.assertTrue(any("E102: raw SHA-256 mismatch" in e for e in errors))

    def test_detects_missing_source_link(self):
        p = self.workspace / "wiki/release.md"
        p.write_text(p.read_text() + "\n[missing](../raw/E999.md)\n")
        errors, _, _ = scan(self.workspace)
        self.assertTrue(any("missing/out-of-scope link" in e for e in errors))

    def test_detects_duplicate_registry_id(self):
        p = self.workspace / "registry.csv"
        p.write_text(p.read_text() + p.read_text().splitlines()[1] + "\n")
        errors, _, _ = scan(self.workspace)
        self.assertTrue(any("duplicate E101" in e for e in errors))

    def test_ingest_integrity(self):
        # This simulates the mechanical registry append, not an LLM or human approval.
        for sid in ("E111", "E112"):
            p = self.workspace / "raw" / (sid + ".md")
            shutil.copyfile(KIT / "workshop/updates" / p.name, p)
            raw = p.read_bytes()
            fields = dict(line.split(": ", 1) for line in raw.decode().split("\n\n", 1)[0].splitlines()[1:] if ": " in line)
            with (self.workspace / "registry.csv").open("a", encoding="utf-8", newline="") as f:
                csv.writer(f).writerow([sid, p.relative_to(self.workspace).as_posix(), fields["Observed"], fields["Status"], fields["Effective"], hashlib.sha256(raw).hexdigest()])
        errors, warnings, count = scan(self.workspace)
        self.assertEqual((errors, warnings, count), ([], [], 12))

    def test_missing_registry_row(self):
        shutil.copyfile(KIT / "workshop/updates/E111.md", self.workspace / "raw/E111.md")
        errors, _, _ = scan(self.workspace)
        self.assertTrue(any("registry.csv: missing E111" in e for e in errors))

    def test_detects_out_of_scope_link(self):
        p = self.workspace / "wiki/release.md"
        p.write_text(p.read_text() + "\n[outside](../../outside.md)\n")
        errors, _, _ = scan(self.workspace)
        self.assertTrue(any("missing/out-of-scope link" in e for e in errors))

    def test_detects_invalid_approval_date(self):
        p = self.workspace / "raw/E102.md"
        p.write_text(p.read_text().replace("Effective: 2027-01-03", "Effective: N/A"))
        errors, _, _ = scan(self.workspace)
        self.assertTrue(any("approved/policy needs ISO effective date" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
