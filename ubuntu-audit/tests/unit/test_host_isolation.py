"""Multi-host isolation test using two localhost inventory aliases."""

from __future__ import annotations

import os
import shutil
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE_PLAYBOOK = ROOT / "site.yml"
FIXTURE_INVENTORY = ROOT / "tests" / "fixtures" / "multi_host_inventory.ini"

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


class MultiHostIsolationTests(unittest.TestCase):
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

        sentinel = cls.audit_root / ".audit" / "host-b" / "sentinel.json"
        sentinel.parent.mkdir(parents=True)
        sentinel.write_text('{"sentinel": true}\n', encoding="utf-8")

        env = os.environ.copy()
        env["ANSIBLE_CONFIG"] = str(ROOT / "ansible.cfg")
        cls._proc = subprocess.run(
            [
                ansible_playbook,
                str(SITE_PLAYBOOK),
                "-i",
                str(FIXTURE_INVENTORY),
                "--tags",
                "check-4.1.1",
                "-e",
                f"audit_root={cls.audit_root}",
                "-e",
                f"ansible_become_exe={fake_sudo}",
                "-e",
                "audit_timeout=5",
            ],
            cwd=str(ROOT),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=180,
        )

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "_tmp"):
            cls._tmp.cleanup()

    def test_each_host_gets_isolated_results_and_reports(self):
        self.assertEqual(
            self._proc.returncode,
            0,
            self._proc.stdout + self._proc.stderr,
        )
        for host in ("host-a", "host-b"):
            result_path = self.audit_root / ".audit" / host / "4" / "4.1.1.json"
            report_path = self.audit_root / "reports" / host / "4-firewall.md"
            self.assertTrue(result_path.exists(), host)
            self.assertTrue(report_path.exists(), host)
            self.assertIn("| 4.1.1 |", report_path.read_text(encoding="utf-8"))

    def test_other_host_tree_is_not_overwritten(self):
        sentinel = self.audit_root / ".audit" / "host-b" / "sentinel.json"
        self.assertTrue(sentinel.exists())
        self.assertEqual(sentinel.read_text(encoding="utf-8"), '{"sentinel": true}\n')
        self.assertFalse((self.audit_root / ".audit" / "host-a" / "sentinel.json").exists())


if __name__ == "__main__":
    unittest.main()
