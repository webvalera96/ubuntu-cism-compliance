"""Unit tests for the single-page HTML report module."""

from __future__ import annotations

import importlib.util
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from yaml_support import load_yaml_file

ROOT = Path(__file__).resolve().parents[2]
MODULE_PATH = ROOT / "library" / "html_report.py"
SITE_PLAYBOOK = ROOT / "site.yml"
FIXTURE_PLAYBOOK = ROOT / "tests" / "fixtures" / "html_report_playbook.yml"
FIXTURE_REPORTS = ROOT / "tests" / "fixtures" / "html_report_reports"

spec = importlib.util.spec_from_file_location("html_report", MODULE_PATH)
html_report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(html_report)

FOUR_FENCE = "`" * 4


def make_sample_report():
    return "\n".join(
        [
            "# Отчёт проверки: 4 Firewall",
            "",
            "- **Таблица:** 4 — 4 Firewall",
            "- **Сформирован:** 2026-12-15 12:00:00 MSK",
            "- **Хост:** `host-a` (Linux)",
            "- **Проверок:** 3",
            "- **PASS:** 1 · **FAIL:** 1 · **REVIEW:** 1",
            "",
            "> [!info] Обозначения",
            "> **PASS** — ok, **FAIL** — bad, `review`.",
            "",
            "## Сводка",
            "",
            "| ID | Проверка | Статус | Код | Правило / причина |",
            "| --- | --- | --- | --- | --- |",
            "| 4.1.1 | ufw | PASS | 0 | ok |",
            "| 4.1.2 | service | FAIL | 1 | escaped \\| pipe |",
            "| 4.1.3 | manual | REVIEW | 0 | needs `review` |",
            "",
            "## 4.1.1 — ufw check",
            "",
            "- **Статус:** PASS",
            "- **Шаблоны:**",
            "  - `pattern`",
            "",
            "**Команда:**",
            "",
            "```bash",
            "ufw status",
            "```",
            "",
            "**Вывод (stdout + stderr):**",
            "",
            FOUR_FENCE + "text",
            "line with ``` backticks",
            "<script>alert(\"x\")</script> & 'quoted'",
            FOUR_FENCE,
            "",
            "## 4.1.2 — escaped pipe",
            "",
            "- **Статус:** FAIL",
        ]
    )


def write_report(directory: Path, name: str, title: str, rows) -> Path:
    path = directory / name
    lines = [
        "# Отчёт проверки: " + title,
        "",
        "- **Таблица:** 4 — " + title,
        "- **Хост:** `host-a` (Linux)",
        "- **Проверок:** " + str(len(rows)),
        "",
        "> [!info] Обозначения",
        "> **PASS** — ok. **FAIL** — bad. **REVIEW** — manual.",
        "",
        "## Сводка",
        "",
        "| ID | Проверка | Статус | Код | Правило / причина |",
        "| --- | --- | --- | --- | --- |",
    ]
    lines.extend(rows)
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


class ParserTests(unittest.TestCase):
    def test_renders_headings_callout_table_details_and_code(self):
        section_html, counts = html_report.render_report_section(make_sample_report(), 1)
        self.assertEqual(counts, {"PASS": 1, "FAIL": 1, "REVIEW": 1})
        self.assertIn('class="report-title"', section_html)
        self.assertIn('class="summary-heading"', section_html)
        self.assertIn('class="callout callout-info"', section_html)
        self.assertIn('<details class="check"', section_html)
        self.assertIn('<summary class="check-summary">', section_html)
        self.assertIn('class="code-block"', section_html)
        self.assertIn('class="language-bash"', section_html)
        self.assertIn("<strong>PASS</strong>", section_html)
        self.assertIn("<code>review</code>", section_html)
        self.assertIn("escaped | pipe", section_html)

    def test_dynamic_fence_and_html_escaping(self):
        section_html, _ = html_report.render_report_section(make_sample_report(), 1)
        self.assertIn("line with ``` backticks", section_html)
        self.assertNotIn("<script>", section_html)
        self.assertIn('&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt;', section_html)
        self.assertIn("&amp; &#x27;quoted&#x27;", section_html)

    def test_inline_bold_code_and_escaping(self):
        rendered = html_report.render_inline("**PASS** `manual` <x> & 'y'")
        self.assertEqual(
            rendered,
            "<strong>PASS</strong> <code>manual</code> &lt;x&gt; &amp; &#x27;y&#x27;",
        )

    def test_split_table_row_honors_escaped_pipes(self):
        cells = html_report.split_table_row("| a \\| b | c |")
        self.assertEqual(cells, ["a | b", "c"])
        cells = html_report.split_table_row("| a \\\\| b |")
        self.assertEqual(cells, ["a \\", "b"])


class AggregationTests(unittest.TestCase):
    def test_natural_order_and_combined_totals(self):
        with tempfile.TemporaryDirectory() as tmp:
            reports = Path(tmp)
            write_report(
                reports,
                "10-last.md",
                "10 Last",
                ["| 10.1 | last | REVIEW | 0 | manual |"],
            )
            write_report(
                reports,
                "2-second.md",
                "2 Second",
                ["| 2.1 | second | FAIL | 1 | bad |"],
            )
            write_report(
                reports,
                "1-first.md",
                "1 First",
                ["| 1.1 | first | PASS | 0 | ok |"],
            )
            page, info = html_report.build_html_page(str(reports), "Audit")
            self.assertEqual(info["sections"], 3)
            self.assertEqual(info["counts"], {"PASS": 1, "FAIL": 1, "REVIEW": 1})
            self.assertLess(
                page.index('id="section-1-1-first"'),
                page.index('id="section-2-2-second"'),
            )
            self.assertLess(
                page.index('id="section-2-2-second"'),
                page.index('id="section-3-10-last"'),
            )
            self.assertIn("Проверок: 3", page)
            self.assertIn("PASS: 1", page)
            self.assertIn("FAIL: 1", page)
            self.assertIn("REVIEW: 1", page)

    def test_toc_anchor_summary_table_and_detail_block_per_section(self):
        with tempfile.TemporaryDirectory() as tmp:
            reports = Path(tmp)
            (reports / "1-initial-setup.md").write_text(
                make_sample_report().replace("4 Firewall", "1 Initial Setup"),
                encoding="utf-8",
            )
            (reports / "4-firewall.md").write_text(
                make_sample_report().replace("4.1.1 — ufw check", "4.1.1 — firewall"),
                encoding="utf-8",
            )
            page, info = html_report.build_html_page(str(reports), "Audit")
            self.assertEqual(info["sections"], 2)
            for anchor in ("section-1-1-initial-setup", "section-2-4-firewall"):
                self.assertIn('href="#' + anchor + '"', page)
                self.assertIn('id="' + anchor + '"', page)
            self.assertEqual(page.count('class="summary-table"'), 2)
            self.assertGreaterEqual(page.count('<details class="check"'), 4)

    def test_page_is_self_contained(self):
        with tempfile.TemporaryDirectory() as tmp:
            reports = Path(tmp)
            write_report(
                reports,
                "1-first.md",
                "1 First",
                ["| 1.1 | first | PASS | 0 | ok |"],
            )
            page, _ = html_report.build_html_page(str(reports), "Audit <title>")
            self.assertNotIn("<link", page)
            self.assertNotIn("<script", page)
            self.assertNotIn(" src=", page)
            self.assertNotIn("http://", page)
            self.assertNotIn("https://", page)
            self.assertIn("Audit &lt;title&gt;", page)


class GenerationTests(unittest.TestCase):
    def test_idempotent_generation_and_change_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            reports = Path(tmp) / "reports"
            reports.mkdir()
            write_report(
                reports,
                "4-firewall.md",
                "4 Firewall",
                ["| 4.1 | ufw | PASS | 0 | ok |"],
            )
            output = reports / "index.html"

            first = html_report.generate_html_report(str(reports), str(output), "Audit")
            self.assertTrue(first["changed"])
            self.assertEqual(first["sections"], 1)
            self.assertEqual(first["counts"]["PASS"], 1)
            self.assertTrue(output.exists())

            second = html_report.generate_html_report(str(reports), str(output), "Audit")
            self.assertFalse(second["changed"])

            write_report(
                reports,
                "4-firewall.md",
                "4 Firewall",
                [
                    "| 4.1 | ufw | PASS | 0 | ok |",
                    "| 4.2 | bad | FAIL | 1 | fail |",
                ],
            )
            third = html_report.generate_html_report(str(reports), str(output), "Audit")
            self.assertTrue(third["changed"])
            self.assertEqual(third["counts"], {"PASS": 1, "FAIL": 1, "REVIEW": 0})
            self.assertIn("4.2", output.read_text(encoding="utf-8"))

    def test_missing_or_empty_directory_skips_without_creating_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "missing"
            output = missing / "index.html"
            result = html_report.generate_html_report(str(missing), str(output), "Audit")
            self.assertFalse(result["changed"])
            self.assertEqual(result["sections"], 0)
            self.assertFalse(output.exists())

            empty = Path(tmp) / "empty"
            empty.mkdir()
            result = html_report.generate_html_report(
                str(empty), str(empty / "index.html"), "Audit"
            )
            self.assertFalse(result["changed"])
            self.assertFalse((empty / "index.html").exists())

    def test_check_mode_does_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            reports = Path(tmp)
            write_report(
                reports,
                "4-firewall.md",
                "4 Firewall",
                ["| 4.1 | ufw | PASS | 0 | ok |"],
            )
            output = reports / "index.html"
            result = html_report.generate_html_report(
                str(reports), str(output), "Audit", check_mode=True
            )
            self.assertTrue(result["changed"])
            self.assertFalse(output.exists())


class SiteWiringTests(unittest.TestCase):
    def test_site_yml_runs_html_report_as_controller_local_post_task(self):
        play = load_yaml_file(SITE_PLAYBOOK)[0]
        self.assertIn("post_tasks", play)
        tasks = [
            task for task in play["post_tasks"] if "html_report" in task
        ]
        self.assertEqual(len(tasks), 1)
        task = tasks[0]
        self.assertEqual(task["delegate_to"], "localhost")
        self.assertIs(task["become"], False)
        self.assertEqual(task["tags"], "always")
        args = task["html_report"]
        self.assertEqual(
            args["reports_dir"],
            "{{ audit_root }}/{{ audit_reports_dir }}/{{ inventory_hostname }}",
        )
        self.assertEqual(
            args["output"],
            "{{ audit_root }}/{{ audit_reports_dir }}/{{ inventory_hostname }}/index.html",
        )


class FixturePlaybookTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ansible_playbook = shutil.which("ansible-playbook")
        if not cls.ansible_playbook:
            raise unittest.SkipTest("ansible-playbook is not available")

        cls._tmp = tempfile.TemporaryDirectory()
        tmp_path = Path(cls._tmp.name)
        cls.reports_dir = tmp_path / "reports"
        shutil.copytree(FIXTURE_REPORTS, cls.reports_dir)
        cls.output = cls.reports_dir / "index.html"
        cls.env = os.environ.copy()
        cls.env["ANSIBLE_CONFIG"] = str(ROOT / "ansible.cfg")

        cls.first = cls._run_playbook()
        cls.second = cls._run_playbook()

    @classmethod
    def _run_playbook(cls):
        return subprocess.run(
            [
                cls.ansible_playbook,
                str(FIXTURE_PLAYBOOK),
                "-e",
                f"report_fixture_reports={cls.reports_dir}",
                "-e",
                f"report_fixture_output={cls.output}",
            ],
            cwd=str(ROOT),
            env=cls.env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=120,
        )

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "_tmp"):
            cls._tmp.cleanup()

    def test_fixture_playbook_creates_report_and_is_idempotent(self):
        self.assertEqual(
            self.first.returncode,
            0,
            self.first.stdout + self.first.stderr,
        )
        self.assertEqual(
            self.second.returncode,
            0,
            self.second.stdout + self.second.stderr,
        )
        self.assertTrue(self.output.exists())
        html = self.output.read_text(encoding="utf-8")
        self.assertIn("Fixture security audit", html)
        self.assertIn("Проверок: 3", html)
        self.assertIn('href="#section-1-1-initial-setup"', html)
        self.assertIn('href="#section-2-4-firewall"', html)
        self.assertNotIn("<script>", html)
        self.assertIn("changed=1", self.first.stdout)
        self.assertIn("changed=0", self.second.stdout)


if __name__ == "__main__":
    unittest.main()
