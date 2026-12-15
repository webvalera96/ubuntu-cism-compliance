"""Role-level tests for the CIS role using fixture catalogs and localhost."""

from __future__ import annotations

import json
import os
import shutil
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIXTURE_PLAYBOOK = ROOT / "tests" / "fixtures" / "cis_role_playbook.yml"
FIXTURE_INVENTORY = ROOT / "tests" / "fixtures" / "cis_role_inventory.ini"

FAKE_SUDO = """#!/bin/sh
while [ $# -gt 0 ]; do
  case "$1" in
    -u|-g|-p|-C|-h|-U|-r|-t|-T) shift 2 ;;
    --) shift; break ;;
    -*) shift ;;
    *) break ;;
  esac
done
exec "$@"
"""


def _write_fake_sudo(directory: Path) -> Path:
    path = directory / "fake-sudo"
    path.write_text(FAKE_SUDO, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return path


def _detail_block(report: str, cid: str) -> str:
    start = report.index(f"## {cid} — ")
    next_heading = report.find("\n## ", start + 1)
    if next_heading == -1:
        return report[start:]
    return report[start:next_heading]


class CisRoleFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        ansible_playbook = shutil.which("ansible-playbook")
        if not ansible_playbook:
            raise unittest.SkipTest("ansible-playbook is not available")

        cls._tmp = tempfile.TemporaryDirectory()
        tmp_path = Path(cls._tmp.name)
        cls.audit_root = tmp_path / "audit-root"
        cls.audit_root.mkdir()
        shutil.copytree(ROOT / "templates", cls.audit_root / "templates")
        fake_sudo = _write_fake_sudo(tmp_path)

        env = os.environ.copy()
        env["ANSIBLE_CONFIG"] = str(ROOT / "ansible.cfg")
        cls._proc = subprocess.run(
            [
                ansible_playbook,
                str(FIXTURE_PLAYBOOK),
                "-i",
                str(FIXTURE_INVENTORY),
                "-e",
                f"audit_root={cls.audit_root}",
                "-e",
                f"ansible_become_exe={fake_sudo}",
            ],
            cwd=str(ROOT),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=180,
        )

        cls.results_dir = cls.audit_root / ".audit" / "localhost" / "4"
        cls.report_path = cls.audit_root / "reports" / "localhost" / "4-firewall.md"
        cls.report = cls.report_path.read_text(encoding="utf-8") if cls.report_path.exists() else ""

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "_tmp"):
            cls._tmp.cleanup()

    def _result(self, cid: str) -> dict:
        path = self.results_dir / f"{cid}.json"
        return json.loads(path.read_text(encoding="utf-8"))

    def test_playbook_succeeds_and_writes_results_and_report(self):
        self.assertEqual(
            self._proc.returncode,
            0,
            self._proc.stdout + self._proc.stderr,
        )
        self.assertTrue(self.report_path.exists())
        self.assertEqual(
            {path.stem for path in self.results_dir.glob("*.json")},
            {"4.1.1", "4.1.2", "4.1.3", "4.1.4", "4.1.10"},
        )

    def test_status_propagation_to_results_and_report(self):
        expected = {
            "4.1.1": ("PASS", "все условия выполнены"),
            "4.1.2": ("FAIL", "сработал запрещающий шаблон: !disabled"),
            "4.1.3": ("FAIL", "вывод не пустой"),
            "4.1.4": ("PASS", "вывод пустой"),
            "4.1.10": ("REVIEW", "требуется ручная проверка по описанию/политике организации"),
        }
        for cid, (status, reason) in expected.items():
            result = self._result(cid)
            self.assertEqual(result["status"], status, cid)
            self.assertEqual(result["reason"], reason, cid)
            self.assertEqual(result["table_id"], "4", cid)

        self.assertIn("- **Проверок:** 5\n", self.report)
        self.assertIn("- **PASS:** 2 · **FAIL:** 2 · **REVIEW:** 1\n", self.report)

        for cid, (status, reason) in expected.items():
            block = _detail_block(self.report, cid)
            self.assertIn(f"- **Статус:** {status}\n", block, cid)
            self.assertIn(f"- **Причина / правило:** {reason}\n", block, cid)

    def test_report_order_and_summary_rows(self):
        ordered = ["4.1.1", "4.1.2", "4.1.3", "4.1.4", "4.1.10"]
        positions = [self.report.index(f"## {cid} — ") for cid in ordered]
        self.assertEqual(positions, sorted(positions))

        summary_rows = [
            "| 4.1.1 | Установлен ли пакет ufw | PASS | 0 | все условия выполнены |",
            "| 4.1.2 | Отключен ли сервис проверка | FAIL | 0 | сработал запрещающий шаблон: !disabled |",
            "| 4.1.3 | Пустой вывод при наличии данных | FAIL | 0 | вывод не пустой |",
            "| 4.1.4 | Пустой вывод успешен | PASS | 0 | вывод пустой |",
            "| 4.1.10 | Ручная проверка | REVIEW | 0 | требуется ручная проверка по описанию/политике организации |",
        ]
        row_positions = [self.report.index(row) for row in summary_rows]
        self.assertEqual(row_positions, sorted(row_positions))


if __name__ == "__main__":
    unittest.main()
