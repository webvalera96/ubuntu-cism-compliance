"""Unit tests for shared tag/variable selection resolution."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN_PATH = ROOT / "filter_plugins" / "audit_filters.py"

spec = importlib.util.spec_from_file_location("audit_filters", PLUGIN_PATH)
audit_filters = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit_filters)

CIS_SECTIONS = [
    {
        "id": "1",
        "title": "1 Initial Setup",
        "report": "1-initial-setup.md",
        "vars_file": "sections/1-initial-setup.yml",
    },
    {
        "id": "2",
        "title": "2 Services",
        "report": "2-services.md",
        "vars_file": "sections/2-services.yml",
    },
    {
        "id": "4",
        "title": "4 Host Based Firewall",
        "report": "4-firewall.md",
        "vars_file": "sections/4-firewall.yml",
    },
]

GENERAL_SECTIONS = [
    {
        "id": "8",
        "title": "8 General Practices (закрытый контур)",
        "report": "8-general-practices.md",
        "vars_file": "sections/8-general-practices.yml",
    },
]


def resolve(role="cis", **kwargs):
    sections = CIS_SECTIONS if role == "cis" else GENERAL_SECTIONS
    return audit_filters.resolve_selection(sections, role, **kwargs)


def check_ids_by_section(result):
    return {section["id"]: section["check_ids"] for section in result["sections"]}


class DefaultSelectionTests(unittest.TestCase):
    def test_default_no_tags_selects_all_sections_and_checks(self):
        result = resolve(run_tags=None, skip_tags=[], audit_sections=[], audit_check_ids=[])
        self.assertTrue(result["active"])
        self.assertEqual(result["section_ids"], ["1", "2", "4"])
        self.assertEqual(check_ids_by_section(result), {"1": None, "2": None, "4": None})
        self.assertEqual(result["excluded_check_ids"], [])

    def test_all_run_tag_selects_everything(self):
        result = resolve(run_tags=["all"])
        self.assertEqual(result["section_ids"], ["1", "2", "4"])
        self.assertEqual([s["check_ids"] for s in result["sections"]], [None, None, None])

    def test_empty_run_tag_list_behaves_as_default_all(self):
        result = resolve(run_tags=[])
        self.assertEqual(result["section_ids"], ["1", "2", "4"])


class TagSelectionTests(unittest.TestCase):
    def test_role_tag_selects_all_role_sections(self):
        cis = resolve("cis", run_tags=["cis"])
        self.assertEqual(cis["section_ids"], ["1", "2", "4"])
        general = resolve("general", run_tags=["general"])
        self.assertEqual(general["section_ids"], ["8"])
        self.assertEqual(general["sections"][0]["check_ids"], None)

    def test_role_tag_of_other_module_selects_nothing(self):
        self.assertFalse(resolve("cis", run_tags=["general"])["active"])
        self.assertFalse(resolve("general", run_tags=["cis"])["active"])

    def test_section_tag_selects_one_section(self):
        result = resolve(run_tags=["section-2"])
        self.assertEqual(result["section_ids"], ["2"])
        self.assertEqual(result["sections"][0]["check_ids"], None)

    def test_general_section_tag_selects_general_section(self):
        result = resolve("general", run_tags=["section-8"])
        self.assertEqual(result["section_ids"], ["8"])
        self.assertFalse(resolve("cis", run_tags=["section-8"])["active"])

    def test_check_tag_selects_single_check(self):
        result = resolve(run_tags=["check-1.1.1.1"])
        self.assertEqual(result["section_ids"], ["1"])
        self.assertEqual(result["sections"][0]["check_ids"], ["1.1.1.1"])

    def test_multiple_check_tags_are_naturally_sorted(self):
        result = resolve(run_tags=["check-1.1.1.10", "check-1.1.1.2"])
        self.assertEqual(result["section_ids"], ["1"])
        self.assertEqual(result["sections"][0]["check_ids"], ["1.1.1.2", "1.1.1.10"])

    def test_general_check_tag_selects_general_check(self):
        result = resolve("general", run_tags=["check-G3"])
        self.assertEqual(result["section_ids"], ["8"])
        self.assertEqual(result["sections"][0]["check_ids"], ["G3"])
        self.assertFalse(resolve("cis", run_tags=["check-G3"])["active"])

    def test_foreign_check_tag_selects_nothing(self):
        self.assertFalse(resolve("general", run_tags=["check-1.1.1.1"])["active"])
        self.assertFalse(resolve("cis", run_tags=["check-G1"])["active"])

    def test_section_and_check_tags_union(self):
        result = resolve(run_tags=["section-2", "check-4.1.1"])
        self.assertEqual(result["section_ids"], ["2", "4"])
        self.assertEqual(check_ids_by_section(result), {"2": None, "4": ["4.1.1"]})

    def test_check_tag_within_selected_section_is_not_restrictive(self):
        result = resolve(run_tags=["section-2", "check-2.1.1"])
        self.assertEqual(result["section_ids"], ["2"])
        self.assertEqual(result["sections"][0]["check_ids"], None)

    def test_unrecognized_only_tags_select_nothing(self):
        self.assertFalse(resolve(run_tags=["foo", "bar"])["active"])
        self.assertFalse(resolve("general", run_tags=["section-99"])["active"])


class SkipTagTests(unittest.TestCase):
    def test_skip_role_tag_excludes_everything(self):
        self.assertFalse(resolve(run_tags=["cis"], skip_tags=["cis"])["active"])
        self.assertFalse(resolve(run_tags=["all"], skip_tags=["cis"])["active"])

    def test_skip_section_tag_removes_section(self):
        result = resolve(run_tags=["all"], skip_tags=["section-2"])
        self.assertEqual(result["section_ids"], ["1", "4"])

    def test_skip_section_tag_overrides_check_tag(self):
        result = resolve(run_tags=["check-4.1.1"], skip_tags=["section-4"])
        self.assertFalse(result["active"])

    def test_skip_check_tag_excludes_check_from_full_section(self):
        result = resolve(run_tags=["all"], skip_tags=["check-1.1.1.1"])
        self.assertEqual(result["section_ids"], ["1", "2", "4"])
        self.assertEqual(check_ids_by_section(result), {"1": None, "2": None, "4": None})
        self.assertEqual(result["excluded_check_ids"], ["1.1.1.1"])

    def test_skip_check_tag_removes_specific_check_selection(self):
        result = resolve(
            run_tags=["check-1.1.1.1", "check-1.1.1.2"],
            skip_tags=["check-1.1.1.1"],
        )
        self.assertEqual(result["sections"][0]["check_ids"], ["1.1.1.2"])
        self.assertEqual(result["excluded_check_ids"], ["1.1.1.1"])

    def test_skip_check_tag_can_empty_specific_selection(self):
        result = resolve(run_tags=["check-1.1.1.1"], skip_tags=["check-1.1.1.1"])
        self.assertFalse(result["active"])

    def test_skip_all_tags_selects_nothing(self):
        self.assertFalse(resolve(run_tags=["all"], skip_tags=["all"])["active"])

    def test_skip_foreign_check_tag_is_ignored(self):
        result = resolve(run_tags=["all"], skip_tags=["check-G1"])
        self.assertEqual(result["section_ids"], ["1", "2", "4"])
        self.assertEqual(result["excluded_check_ids"], [])


class SectionVariableTests(unittest.TestCase):
    def test_audit_sections_by_id(self):
        result = resolve(run_tags=["all"], audit_sections=["4"])
        self.assertEqual(result["section_ids"], ["4"])

    def test_audit_sections_accepts_integers_and_titles_and_reports(self):
        for value in (4, "4 Host Based Firewall", "4-firewall.md", "4-firewall", "section-4"):
            with self.subTest(value=value):
                result = resolve(run_tags=["all"], audit_sections=[value])
                self.assertEqual(result["section_ids"], ["4"])

    def test_audit_sections_bracketed_string_is_parsed(self):
        result = resolve(run_tags=["all"], audit_sections="[4]")
        self.assertEqual(result["section_ids"], ["4"])

    def test_audit_sections_unknown_gives_empty_selection(self):
        result = resolve(run_tags=["all"], audit_sections=["99"])
        self.assertFalse(result["active"])

    def test_audit_sections_intersects_with_tags(self):
        self.assertFalse(resolve(run_tags=["section-1"], audit_sections=["4"])["active"])
        result = resolve(run_tags=["section-1"], audit_sections=["1"])
        self.assertEqual(result["section_ids"], ["1"])

    def test_audit_sections_preserves_catalog_order(self):
        result = resolve(run_tags=["all"], audit_sections=["4", "1"])
        self.assertEqual(result["section_ids"], ["1", "4"])

    def test_general_section_variable_isolated_by_role(self):
        self.assertEqual(
            resolve("general", run_tags=["all"], audit_sections=["8"])["section_ids"], ["8"]
        )
        self.assertFalse(resolve("cis", run_tags=["all"], audit_sections=["8"])["active"])


class CheckVariableTests(unittest.TestCase):
    def test_audit_check_ids_selects_checks_in_their_sections(self):
        result = resolve(run_tags=["all"], audit_check_ids=["1.1.1.10", "1.1.1.2"])
        self.assertEqual(result["section_ids"], ["1"])
        self.assertEqual(result["sections"][0]["check_ids"], ["1.1.1.2", "1.1.1.10"])

    def test_audit_check_ids_intersects_with_section_tag(self):
        result = resolve(
            run_tags=["section-4"],
            audit_check_ids=["4.1.1", "4.1.2"],
        )
        self.assertEqual(result["section_ids"], ["4"])
        self.assertEqual(result["sections"][0]["check_ids"], ["4.1.1", "4.1.2"])

    def test_audit_check_ids_disjoint_from_tags_is_empty(self):
        self.assertFalse(resolve(run_tags=["section-1"], audit_check_ids=["4.1.1"])["active"])

    def test_audit_check_ids_bracketed_string_is_parsed(self):
        result = resolve(run_tags=["all"], audit_check_ids="[4.1.1]")
        self.assertEqual(result["section_ids"], ["4"])
        self.assertEqual(result["sections"][0]["check_ids"], ["4.1.1"])

    def test_audit_check_ids_intersects_with_check_tags(self):
        result = resolve(
            run_tags=["check-1.1.1.1", "check-1.1.1.2"],
            audit_check_ids=["1.1.1.2"],
        )
        self.assertEqual(result["sections"][0]["check_ids"], ["1.1.1.2"])

    def test_general_check_ids(self):
        result = resolve("general", run_tags=["all"], audit_check_ids=["G14", "G1"])
        self.assertEqual(result["section_ids"], ["8"])
        self.assertEqual(result["sections"][0]["check_ids"], ["G1", "G14"])

    def test_foreign_or_unknown_check_ids_are_empty(self):
        self.assertFalse(resolve("cis", run_tags=["all"], audit_check_ids=["G1"])["active"])
        self.assertFalse(resolve("cis", run_tags=["all"], audit_check_ids=["99.1"])["active"])

    def test_section_and_check_variables_intersect(self):
        result = resolve(
            run_tags=["all"],
            audit_sections=["4"],
            audit_check_ids=["4.1.1"],
        )
        self.assertEqual(result["section_ids"], ["4"])
        self.assertEqual(result["sections"][0]["check_ids"], ["4.1.1"])
        self.assertFalse(
            resolve(
                run_tags=["all"],
                audit_sections=["4"],
                audit_check_ids=["1.1.1.1"],
            )["active"]
        )


class ResultShapeTests(unittest.TestCase):
    def test_metadata_is_preserved(self):
        result = resolve(run_tags=["section-4"])
        section = result["sections"][0]
        self.assertEqual(section["id"], "4")
        self.assertEqual(section["title"], "4 Host Based Firewall")
        self.assertEqual(section["report"], "4-firewall.md")
        self.assertEqual(section["vars_file"], "sections/4-firewall.yml")

    def test_empty_selection_has_stable_shape(self):
        result = resolve(run_tags=["foo"])
        self.assertEqual(
            result,
            {
                "active": False,
                "sections": [],
                "section_ids": [],
                "excluded_check_ids": [],
            },
        )

    def test_filter_module_exposes_resolve_selection(self):
        filters = audit_filters.FilterModule().filters()
        self.assertIs(filters["resolve_selection"], audit_filters.resolve_selection)


if __name__ == "__main__":
    unittest.main()
