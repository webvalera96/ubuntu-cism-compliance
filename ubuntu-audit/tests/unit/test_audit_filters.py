"""Unit tests for the audit report filter plugin."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN_PATH = ROOT / "filter_plugins" / "audit_filters.py"

spec = importlib.util.spec_from_file_location("audit_filters", PLUGIN_PATH)
audit_filters = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit_filters)


class MdEscapeTests(unittest.TestCase):
    def test_escapes_pipes_and_newlines(self):
        self.assertEqual(audit_filters.md_escape("a|b"), "a\\|b")
        self.assertEqual(audit_filters.md_escape("a\nb"), "a b")
        self.assertEqual(audit_filters.md_escape("a\rb"), "a b")
        self.assertEqual(audit_filters.md_escape("a\r\nb"), "a  b")
        self.assertEqual(audit_filters.md_escape("|"), "\\|")

    def test_escapes_non_strings_like_legacy(self):
        self.assertEqual(audit_filters.md_escape(0), "0")
        self.assertEqual(audit_filters.md_escape(None), "None")


class FenceForTests(unittest.TestCase):
    def test_empty_and_short_text_use_three_backticks(self):
        self.assertEqual(audit_filters.fence_for(""), "```")
        self.assertEqual(audit_filters.fence_for(None), "```")
        self.assertEqual(audit_filters.fence_for("plain text"), "```")
        self.assertEqual(audit_filters.fence_for("`one`"), "```")
        self.assertEqual(audit_filters.fence_for("``two``"), "```")

    def test_fence_outgrows_longest_backtick_run(self):
        self.assertEqual(audit_filters.fence_for("```"), "````")
        self.assertEqual(audit_filters.fence_for("````"), "`````")
        self.assertEqual(audit_filters.fence_for("x\n```bash\ncode\n```\ny"), "````")


class NaturalSortTests(unittest.TestCase):
    def test_natural_key_orders_dotted_ids_numerically(self):
        values = ["1.1.1.10", "1.1.1.2", "1.1.2.1", "1.1.1.1"]
        self.assertEqual(
            sorted(values, key=audit_filters.natural_key),
            ["1.1.1.1", "1.1.1.2", "1.1.1.10", "1.1.2.1"],
        )

    def test_natural_key_orders_general_ids(self):
        values = ["G14", "G2", "G10", "G1"]
        self.assertEqual(
            audit_filters.natural_sort(values),
            ["G1", "G2", "G10", "G14"],
        )

    def test_natural_sort_by_attribute(self):
        items = [
            {"id": "4.1.10", "status": "PASS"},
            {"id": "4.1.2", "status": "FAIL"},
            {"id": "4.1.1", "status": "REVIEW"},
        ]
        sorted_items = audit_filters.natural_sort(items, attribute="id")
        self.assertEqual([item["id"] for item in sorted_items], ["4.1.1", "4.1.2", "4.1.10"])
        self.assertEqual([item["id"] for item in items], ["4.1.10", "4.1.2", "4.1.1"])

    def test_filter_module_exposes_filters(self):
        filters = audit_filters.FilterModule().filters()
        for name in ("md_escape", "fence_for", "natural_key", "natural_sort"):
            self.assertIn(name, filters)
            self.assertTrue(callable(filters[name]))


if __name__ == "__main__":
    unittest.main()
