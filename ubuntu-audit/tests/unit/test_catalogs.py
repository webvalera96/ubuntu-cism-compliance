"""Schema and integrity tests for the YAML check catalogs."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

from yaml_support import load_yaml_file

ROOT = Path(__file__).resolve().parents[2]

VALID_MODES = {"match", "empty", "self", "manual"}

EXPECTED_SECTIONS = {
    "cis": {
        "1": ("1 Initial Setup", "1-initial-setup.md", 82),
        "2": ("2 Services", "2-services.md", 45),
        "3": ("3 Network", "3-network.md", 35),
        "4": ("4 Host Based Firewall", "4-firewall.md", 5),
        "5": ("5 Access Control", "5-access-control.md", 74),
        "6": ("6 Logging and Auditing", "6-logging-auditing.md", 69),
        "7": ("7 System Maintenance", "7-system-maintenance.md", 23),
    },
    "general": {
        "8": ("8 General Practices (закрытый контур)", "8-general-practices.md", 14),
    },
}


def natural_key(name: str):
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", name)]


def load_role_catalogs(role: str):
    meta_key = f"{role}_sections"
    meta = load_yaml_file(ROOT / f"roles/{role}/vars/sections.yml")
    sections = meta[meta_key]
    loaded = []
    for section_meta in sections:
        path = ROOT / f"roles/{role}/vars" / section_meta["vars_file"]
        loaded.append(
            {
                "meta": section_meta,
                "path": path,
                "raw": path.read_text(encoding="utf-8"),
                "data": load_yaml_file(path),
            }
        )
    return sections, loaded


class CatalogSchemaTests(unittest.TestCase):
    def test_section_metadata_and_counts(self):
        totals = {}
        for role, expected in EXPECTED_SECTIONS.items():
            sections, loaded = load_role_catalogs(role)
            self.assertEqual(
                [(s["id"], s["title"], s["report"]) for s in sections],
                [(sid, title, report) for sid, (title, report, _) in expected.items()],
            )
            self.assertEqual(len(loaded), len(expected))
            total = 0
            for entry in loaded:
                meta = entry["meta"]
                data = entry["data"]
                self.assertIsInstance(meta["id"], str)
                self.assertIsInstance(meta["vars_file"], str)
                self.assertTrue(entry["path"].is_file())
                self.assertEqual(data["section_id"], meta["id"])
                self.assertEqual(data["section_title"], meta["title"])
                self.assertEqual(data["report"], meta["report"])
                self.assertEqual(
                    len(data["checks"]), expected[meta["id"]][2], meta["id"]
                )
                total += len(data["checks"])
            totals[role] = total
        self.assertEqual(totals["cis"], 333)
        self.assertEqual(totals["general"], 14)

    def test_catalog_entry_schema(self):
        for role in EXPECTED_SECTIONS:
            _, loaded = load_role_catalogs(role)
            for entry in loaded:
                raw = entry["raw"]
                checks = entry["data"]["checks"]
                self.assertIsInstance(checks, list)
                ids = []
                for check in checks:
                    self.assertIsInstance(check, dict)
                    for field in ("id", "title", "mode", "command", "patterns"):
                        self.assertIn(field, check, f"{entry['path']}: {check}")
                    self.assertIs(type(check["id"]), str)
                    self.assertIs(type(check["title"]), str)
                    self.assertIs(type(check["mode"]), str)
                    self.assertIs(type(check["command"]), str)
                    self.assertIs(type(check["patterns"]), list)
                    for pattern in check["patterns"]:
                        self.assertIs(type(pattern), str)
                    self.assertIn(check["mode"], VALID_MODES)
                    self.assertTrue(check["id"])
                    self.assertTrue(check["title"])
                    ids.append(check["id"])
                    if role == "cis":
                        self.assertRegex(check["id"], r"^\d+(?:\.\d+)*$")
                    else:
                        self.assertRegex(check["id"], r"^G\d+$")
                    self.assertIn(f'  - id: "{check["id"]}"', raw)
                    for pattern in check["patterns"]:
                        quoted = json.dumps(pattern, ensure_ascii=False)
                        self.assertIn(f'- {quoted}', raw)
                self.assertEqual(len(ids), len(set(ids)), entry["path"])

    def test_ids_and_patterns_are_not_coerced(self):
        for role in EXPECTED_SECTIONS:
            sections, loaded = load_role_catalogs(role)
            meta_raw = (ROOT / f"roles/{role}/vars/sections.yml").read_text(encoding="utf-8")
            for section in sections:
                self.assertIs(type(section["id"]), str)
                self.assertIn(f'  - id: "{section["id"]}"', meta_raw)
            for entry in loaded:
                for check in entry["data"]["checks"]:
                    self.assertNotIsInstance(check["id"], float)
                    self.assertIs(type(check["id"]), str)
                    for pattern in check["patterns"]:
                        self.assertIs(type(pattern), str)

    def test_dotted_values_remain_strings(self):
        _, loaded = load_role_catalogs("cis")
        ids = {check["id"] for entry in loaded for check in entry["data"]["checks"]}
        for expected in ("1.1.1.1", "1.1.1.10", "4.1.2", "7.2.1"):
            self.assertIn(expected, ids)
        _, general = load_role_catalogs("general")
        general_ids = [check["id"] for entry in general for check in entry["data"]["checks"]]
        self.assertEqual(general_ids, [f"G{i}" for i in range(1, 15)])

    def test_natural_ordering_within_sections(self):
        for role in EXPECTED_SECTIONS:
            _, loaded = load_role_catalogs(role)
            for entry in loaded:
                ids = [check["id"] for check in entry["data"]["checks"]]
                self.assertEqual(ids, sorted(ids, key=natural_key), entry["path"])

    def test_natural_sort_handles_dotted_ids(self):
        values = ["1.1.1.10", "1.1.1.2", "1.1.2.1", "1.1.1.1", "G14", "G2"]
        self.assertEqual(
            sorted(values, key=natural_key),
            ["1.1.1.1", "1.1.1.2", "1.1.1.10", "1.1.2.1", "G2", "G14"],
        )

    def test_manual_checks_present(self):
        _, cis = load_role_catalogs("cis")
        cis_manual = [
            check["id"]
            for entry in cis
            for check in entry["data"]["checks"]
            if check["mode"] == "manual"
        ]
        self.assertEqual(
            sorted(cis_manual), ["1.1.1.11", "2.1.4", "5.1.5", "6.1.1.1.5", "6.1.2.7", "7.1.13"]
        )
        _, general = load_role_catalogs("general")
        general_manual = [
            check["id"]
            for entry in general
            for check in entry["data"]["checks"]
            if check["mode"] == "manual"
        ]
        self.assertEqual(general_manual, ["G3", "G14"])


if __name__ == "__main__":
    unittest.main()
