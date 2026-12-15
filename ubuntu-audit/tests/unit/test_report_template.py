"""Rendering tests for the shared Markdown report template."""

from __future__ import annotations

import unittest
from pathlib import Path

from report_render_support import render_report
from yaml_support import load_yaml_file

ROOT = Path(__file__).resolve().parents[2]
FIXTURE_VARS = ROOT / "tests" / "fixtures" / "report_vars.yml"

EXPECTED_FIXTURE = r"""# Отчёт проверки: 4 Host Based Firewall

- **Таблица:** 4 — 4 Host Based Firewall
- **Сформирован:** 2026-01-02 03:04:05 UTC
- **Хост:** `fixture-host` (Linux-fixture)
- **Проверок:** 3
- **PASS:** 1 · **FAIL:** 1 · **REVIEW:** 1

> [!info] Обозначения
> **PASS** — проверка выполнена и условия выполнены. **FAIL** — условие не выполнено или найден запрещающий шаблон. **REVIEW** — команда выполнена, но нужна ручная оценка (организационная политика, `manual`-правило, таймаут или неоднозначный вывод). В любом случае в отчёте сохранён сырой вывод команды.

## Сводка

| ID | Проверка | Статус | Код | Правило / причина |
| --- | --- | --- | --- | --- |
| 4.1.1 | Установлен ли пакет ufw | PASS | 0 | Шаблон найден: ufw is installed |
| 4.1.2 | Отключен ли сервис \| проверка | FAIL | 0 | Найден запрещающий шаблон `!disabled` \| нужна проверка |
| 4.1.10 | Ручная проверка | REVIEW | 0 | Требуется ручная оценка |

## 4.1.1 — Установлен ли пакет ufw

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** Шаблон найден: ufw is installed
- **Шаблоны:**
  - `ufw is installed`

**Команда:**

```bash
dpkg-query -s ufw &>/dev/null && echo "ufw is installed"
```

**Вывод (stdout + stderr):**

````text
ufw is installed
```nested```
````

## 4.1.2 — Отключен ли сервис | проверка

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** Найден запрещающий шаблон `!disabled` | нужна проверка
- **Шаблоны:**
  - `!disabled`
  - `enabled`

**Команда:**

```bash
printf 'disabled'; echo 'stderr line' >&2
```

**Вывод (stdout + stderr):**

```text
disabled
stderr line
```

## 4.1.10 — Ручная проверка

- **Статус:** REVIEW
- **Режим:** manual
- **Код возврата:** 0
- **Причина / правило:** Требуется ручная оценка

**Команда:**

```bash
echo manual
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```""" + "\n\n"


def make_result(cid, **overrides):
    result = {
        "id": cid,
        "title": f"Проверка {cid}",
        "table_id": "4",
        "status": "PASS",
        "reason": "ok",
        "mode": "match",
        "patterns": [],
        "command": "echo ok",
        "returncode": 0,
        "stdout": "ok\n",
        "stderr": "",
        "timed_out": False,
        "timestamp": "2026-01-02T03:04:05Z",
        "hostname": "host",
        "platform": "Linux",
    }
    result.update(overrides)
    return result


def render_results(results):
    return render_report(
        {
            "table_id": "4",
            "table_title": "4 Host Based Firewall",
            "report_time": "2026-01-02 03:04:05 UTC",
            "results": results,
        }
    )


def detail_block(output, cid):
    start = output.index(f"## {cid} — ")
    next_heading = output.find("\n## ", start + 1)
    if next_heading == -1:
        return output[start:]
    return output[start:next_heading]


class FixtureReportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fixture = load_yaml_file(FIXTURE_VARS)
        cls.output = render_report(
            {
                "table_id": fixture["table_id"],
                "table_title": fixture["table_title"],
                "report_time": fixture["report_time"],
                "results": fixture["fixture_results"],
            }
        )

    def test_fixture_render_matches_legacy_markdown(self):
        self.assertEqual(self.output, EXPECTED_FIXTURE)

    def test_header_counts_and_natural_ordering(self):
        self.assertIn("- **Проверок:** 3\n", self.output)
        self.assertIn("- **PASS:** 1 · **FAIL:** 1 · **REVIEW:** 1\n", self.output)
        self.assertLess(self.output.index("## 4.1.1 —"), self.output.index("## 4.1.2 —"))
        self.assertLess(self.output.index("## 4.1.2 —"), self.output.index("## 4.1.10 —"))

    def test_empty_output_placeholder(self):
        self.assertIn("```text\n(вывод пустой)\n```\n", detail_block(self.output, "4.1.10"))


class CombinedOutputTests(unittest.TestCase):
    def test_stdout_without_trailing_newline_gets_separator_before_stderr(self):
        output = render_results([make_result("C1", stdout="out", stderr="err\n")])
        self.assertIn("```text\nout\nerr\n```\n", detail_block(output, "C1"))

    def test_stdout_with_trailing_newline_does_not_add_extra_blank_line(self):
        output = render_results([make_result("C2", stdout="out\n", stderr="err\n")])
        self.assertIn("```text\nout\nerr\n```\n", detail_block(output, "C2"))
        self.assertNotIn("```text\nout\n\nerr\n```", detail_block(output, "C2"))

    def test_stderr_only_has_no_leading_blank_line(self):
        output = render_results([make_result("C3", stdout="", stderr="only stderr\n")])
        self.assertIn("```text\nonly stderr\n```\n", detail_block(output, "C3"))

    def test_whitespace_only_combined_output_uses_placeholder(self):
        output = render_results(
            [
                make_result("C4", stdout=" \n", stderr=""),
                make_result("C5", stdout="", stderr="  \n"),
            ]
        )
        self.assertIn("```text\n(вывод пустой)\n```\n", detail_block(output, "C4"))
        self.assertIn("```text\n(вывод пустой)\n```\n", detail_block(output, "C5"))


class MarkdownEscapingTests(unittest.TestCase):
    def test_triple_backticks_expand_command_and_output_fences(self):
        output = render_results(
            [make_result("T1", command="echo '```'", stdout="```\n````\n")]
        )
        block = detail_block(output, "T1")
        self.assertIn("````bash\necho '```'\n````\n", block)
        self.assertIn("`````text\n```\n````\n`````\n", block)

    def test_pipe_characters_escaped_only_in_summary_table(self):
        output = render_results(
            [make_result("P1", title="a | b", reason="r | s", status="FAIL")]
        )
        self.assertIn("| P1 | a \\| b | FAIL | 0 | r \\| s |\n", output)
        self.assertIn("## P1 — a | b\n", output)
        self.assertIn("- **Причина / правило:** r | s\n", output)


if __name__ == "__main__":
    unittest.main()
