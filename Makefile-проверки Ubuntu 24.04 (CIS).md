---
title: "Makefile-проверки Ubuntu 24.04 (CIS)"
source: "[[Чек-лист аудита Ubuntu 24.04 (CIS)]]"
tags:
  - pentest
  - audit
  - ubuntu
  - makefile
  - cis-benchmark
aliases:
  - Makefile аудит Ubuntu 24.04
created: 2026-12-15
---

# Makefile-проверки Ubuntu 24.04 (CIS)

> [!tip] Готовый архив
> Комплект одним файлом: [[ubuntu-audit-makefiles.zip]] — распаковать и запустить `sudo make report`.

> [!info] Назначение
> Комплект Makefile-скриптов для автоматического выполнения всех проверок из [[Чек-лист аудита Ubuntu 24.04 (CIS)]]. Для каждой таблицы чек-листа — отдельный Makefile: 7 разделов CIS и 1 таблица общих практик безопасности для закрытого контура. Каждый Makefile запускает команды всех требований своей таблицы и формирует отдельный Markdown-отчёт.

> [!warning] Важно
> - Makefile-проверки **ничего не меняют** в системе: только запускают аудит-команды и собирают отчёт.
> - Запускать от `root` (`sudo make ...`): большинство команд читает `/etc/shadow`, `/etc/audit`, journald и требует привилегий.
> - Для проверок, зависящих от политики организации (открытые порты, баннер, эталон ПО, регламент резервного копирования), статус может быть `REVIEW` — это штатно; в отчёте сохраняется сырой вывод для решения аудитора.
> - Шаблоны оценки в Makefile — практическая автоматизация по формату вывода CIS-команд; перед использованием в конкретной организации проверьте исключения и доменные имена (особенно `G1`, `G4`, `G7`, `G8`, `G11`).

## Состав комплекта

Все файлы кладутся в один каталог на проверяемом Ubuntu-сервере, например `/opt/ubuntu-audit`:

| Файл | Назначение |
| --- | --- |
| `audit.py` | Движок: запускает команду проверки, оценивает PASS/FAIL/REVIEW, пишет результат и собирает Markdown-отчёт. |
| `audit.mk` | Общие цели Make: `report`, `list`, `clean`, таймаут, каталог результатов. |
| `Makefile.1-initial-setup` | Таблица раздела 1 CIS — Initial Setup. |
| `Makefile.2-services` | Таблица раздела 2 CIS — Services. |
| `Makefile.3-network` | Таблица раздела 3 CIS — Network. |
| `Makefile.4-firewall` | Таблица раздела 4 CIS — Host Based Firewall. |
| `Makefile.5-access-control` | Таблица раздела 5 CIS — Access Control. |
| `Makefile.6-logging-auditing` | Таблица раздела 6 CIS — Logging and Auditing. |
| `Makefile.7-system-maintenance` | Таблица раздела 7 CIS — System Maintenance. |
| `Makefile.8-general-practices` | Общие практики безопасности Ubuntu Server вне CIS (закрытый контур). |

## Быстрый старт

```bash
# 1. Скопировать файлы комплекта в /opt/ubuntu-audit и перейти туда
cd /opt/ubuntu-audit

# 2. Проверить список целей одной таблицы
make -f Makefile.1-initial-setup list

# 3. Запустить одну проверку (пример)
sudo make -f Makefile.1-initial-setup check-1.1.1.1

# 4. Запустить всю таблицу и получить Markdown-отчёт
sudo make -f Makefile.1-initial-setup report
# отчёт: reports/1-initial-setup.md

# 5. Все таблицы подряд
for mf in Makefile.*; do sudo make -f "$mf" report || echo "FAIL make $mf"; done

# Параметры: таймаут одной проверки (сек) и каталог результатов
sudo make -f Makefile.1-initial-setup report TIMEOUT=120 AUDIT_DIR=.audit
```

Отчёт каждого Makefile — отдельный Markdown-файл в `reports/`: сводка по статусам, таблица результатов, затем детали по каждому требованию с командой, правилом оценки и сырым выводом `stdout + stderr`. Статусы: **PASS** — условие выполнено, **FAIL** — не выполнено или сработал запрещающий шаблон, **REVIEW** — команда выполнена, но нужна ручная оценка (организационная политика или неоднозначный вывод).

## Общий движок `audit.py` и `audit.mk`

```python
#!/usr/bin/env python3
"""Движок проверок и генератор Markdown-отчёта для Makefile-аудита Ubuntu 24.04.

Использование:
  python3 audit.py run      # запускает одну проверку (env: TABLE_ID, ID, TITLE, MODE, CMD_VAR, PAT_VAR)
  python3 audit.py report   # собирает отчёт (env: TABLE_ID, TABLE_TITLE, REPORT, AUDIT_DIR)

Коды результата: PASS, FAIL, REVIEW (требуется ручная проверка).
"""

import json
import os
import platform
import re
import socket
import subprocess
import sys
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
AUDIT_DIR = Path(os.environ.get("AUDIT_DIR", ".audit"))
if not AUDIT_DIR.is_absolute():
    AUDIT_DIR = BASE / AUDIT_DIR

TIMEOUT = int(os.environ.get("TIMEOUT", "60"))


def table_id() -> str:
    return os.environ.get("TABLE_ID", "0")


def result_dir() -> Path:
    return AUDIT_DIR / table_id()


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def eval_match(patterns, combined: str):
    norm = normalize(combined)
    if not patterns:
        return "REVIEW", "для режима match не заданы шаблоны"
    for raw in patterns:
        raw = raw.strip()
        if not raw:
            continue
        negative = raw.startswith("!")
        rx = raw[1:] if negative else raw
        if not rx.strip():
            continue
        proc = subprocess.run(
            ["grep", "-Eiq", "--", rx],
            input=norm,
            text=True,
            capture_output=True,
        )
        if proc.returncode not in (0, 1):
            err = proc.stderr.strip().replace("\n", " ")
            return "REVIEW", f"ошибка ERE в шаблоне [{raw}]: {err}"
        matched = proc.returncode == 0
        if negative and matched:
            return "FAIL", f"сработал запрещающий шаблон: {raw}"
        if not negative and not matched:
            return "FAIL", f"не найден обязательный шаблон: {raw}"
    return "PASS", "все условия выполнены"


def evaluate(mode: str, patterns, combined: str):
    if mode == "empty":
        ok = combined.strip() == ""
        return ("PASS" if ok else "FAIL"), ("вывод пустой" if ok else "вывод не пустой")
    if mode == "self":
        has_pass = re.search(r"(?i)(^|[^A-Za-z])PASS([^A-Za-z]|$)", combined) is not None
        has_fail = re.search(r"(?i)(^|[^A-Za-z])FAIL([^A-Za-z]|$)", combined) is not None
        if has_fail:
            return "FAIL", "в выводе команды обнаружен FAIL"
        if has_pass:
            return "PASS", "в выводе команды обнаружен PASS"
        return "REVIEW", "в выводе нет однозначного PASS/FAIL"
    if mode == "match":
        return eval_match(patterns, combined)
    if mode == "manual":
        return "REVIEW", "требуется ручная проверка по описанию/политике организации"
    return "REVIEW", f"неизвестный режим оценки: {mode}"


def cmd_run():
    cid = os.environ.get("ID", "")
    title = os.environ.get("TITLE", "")
    mode = os.environ.get("MODE", "manual")
    cmd_var = os.environ.get("CMD_VAR", "")
    pat_var = os.environ.get("PAT_VAR", "")
    cmd_text = os.environ.get(cmd_var, "")
    pat_text = os.environ.get(pat_var, "")
    patterns = [line.strip() for line in pat_text.splitlines() if line.strip()]

    env = os.environ.copy()
    env["LC_ALL"] = "C"
    env["LANG"] = "C"
    started = datetime.now().astimezone()
    timed_out = False
    try:
        proc = subprocess.run(
            ["bash", "-c", cmd_text],
            cwd="/" if os.path.isdir("/") else str(BASE),
            env=env,
            text=True,
            errors="replace",
            capture_output=True,
            timeout=TIMEOUT,
        )
        rc = proc.returncode
        stdout = proc.stdout or ""
        stderr = proc.stderr or ""
    except subprocess.TimeoutExpired as exc:
        timed_out = True
        rc = -1
        stdout = exc.stdout.decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode("utf-8", "replace") if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        stderr += f"\n[audit.py] TIMEOUT после {TIMEOUT} с"

    combined = stdout + ("\n" if stdout and stderr else "") + stderr
    if timed_out:
        status, reason = "REVIEW", f"команда не завершилась за {TIMEOUT} с"
    else:
        status, reason = evaluate(mode, patterns, combined)

    out_dir = result_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    result = {
        "id": cid,
        "title": title,
        "table_id": table_id(),
        "status": status,
        "reason": reason,
        "mode": mode,
        "patterns": patterns,
        "command": cmd_text,
        "returncode": rc,
        "stdout": stdout,
        "stderr": stderr,
        "timed_out": timed_out,
        "timestamp": started.isoformat(timespec="seconds"),
        "hostname": socket.gethostname(),
        "platform": platform.platform(),
    }
    (out_dir / f"{cid}.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    print(f"[{status}] {cid} {title}")


def natural_key(name: str):
    return [int(p) if p.isdigit() else p.lower() for p in re.split(r"(\d+)", name)]


def md_escape(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def fence_for(text: str) -> str:
    longest = max([len(m.group(0)) for m in re.finditer(r"`+", text or "")] + [2])
    return "`" * max(3, longest + 1)


def cmd_report():
    tid = table_id()
    table_title = os.environ.get("TABLE_TITLE", f"Таблица {tid}")
    report_env = os.environ.get("REPORT", f"reports/{tid}-report.md")
    report_path = Path(report_env)
    if not report_path.is_absolute():
        report_path = BASE / report_path
    report_path.parent.mkdir(parents=True, exist_ok=True)

    rdir = result_dir()
    results = []
    if rdir.is_dir():
        for f in sorted(rdir.glob("*.json"), key=lambda p: natural_key(p.stem)):
            try:
                results.append(json.loads(f.read_text(encoding="utf-8")))
            except Exception as exc:
                print(f"[audit.py] не удалось прочитать {f}: {exc}", file=sys.stderr)

    counts = {"PASS": 0, "FAIL": 0, "REVIEW": 0}
    for r in results:
        counts[r.get("status", "REVIEW")] = counts.get(r.get("status", "REVIEW"), 0) + 1

    now = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    lines = []
    lines.append(f"# Отчёт проверки: {table_title}")
    lines.append("")
    lines.append(f"- **Таблица:** {tid} — {table_title}")
    lines.append(f"- **Сформирован:** {now}")
    lines.append(f"- **Хост:** `{socket.gethostname()}` ({platform.platform()})")
    lines.append(f"- **Проверок:** {len(results)}")
    lines.append(f"- **PASS:** {counts.get('PASS', 0)} · **FAIL:** {counts.get('FAIL', 0)} · **REVIEW:** {counts.get('REVIEW', 0)}")
    lines.append("")
    lines.append("> [!info] Обозначения")
    lines.append("> **PASS** — проверка выполнена и условия выполнены. **FAIL** — условие не выполнено или найден запрещающий шаблон. **REVIEW** — команда выполнена, но нужна ручная оценка (организационная политика, `manual`-правило, таймаут или неоднозначный вывод). В любом случае в отчёте сохранён сырой вывод команды.")
    lines.append("")
    lines.append("## Сводка")
    lines.append("")
    lines.append("| ID | Проверка | Статус | Код | Правило / причина |")
    lines.append("| --- | --- | --- | --- | --- |")
    for r in results:
        lines.append(
            "| "
            + " | ".join(
                [
                    md_escape(r.get("id", "")),
                    md_escape(r.get("title", "")),
                    md_escape(r.get("status", "REVIEW")),
                    md_escape(r.get("returncode", "")),
                    md_escape(r.get("reason", "")),
                ]
            )
            + " |"
        )
    lines.append("")

    for r in results:
        status = r.get("status", "REVIEW")
        lines.append(f"## {r.get('id', '')} — {r.get('title', '')}")
        lines.append("")
        lines.append(f"- **Статус:** {status}")
        lines.append(f"- **Режим:** {r.get('mode', '')}")
        lines.append(f"- **Код возврата:** {r.get('returncode', '')}")
        lines.append(f"- **Причина / правило:** {r.get('reason', '')}")
        if r.get("patterns"):
            lines.append("- **Шаблоны:**")
            for p in r.get("patterns", []):
                lines.append(f"  - `{p}`")
        lines.append("")
        lines.append("**Команда:**")
        lines.append("")
        cmd_txt = r.get("command", "")
        f1 = fence_for(cmd_txt)
        lines.append(f"{f1}bash")
        lines.append(cmd_txt.rstrip("\n"))
        lines.append(f"{f1}")
        lines.append("")
        lines.append("**Вывод (stdout + stderr):**")
        lines.append("")
        combined = ""
        if r.get("stdout"):
            combined += r.get("stdout", "")
        if r.get("stderr"):
            if combined and not combined.endswith("\n"):
                combined += "\n"
            combined += r.get("stderr", "")
        if not combined.strip():
            combined = "(вывод пустой)"
        f2 = fence_for(combined)
        lines.append(f"{f2}text")
        lines.append(combined.rstrip("\n"))
        lines.append(f"{f2}")
        lines.append("")

    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Отчёт: {report_path}")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("run", "report"):
        print("Usage: audit.py run|report", file=sys.stderr)
        return 2
    if sys.argv[1] == "run":
        cmd_run()
    else:
        cmd_report()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

```makefile
# audit.mk — общий движок для всех Makefile-аудитов Ubuntu 24.04
SHELL := /bin/bash
PYTHON ?= python3
KIT_DIR := $(dir $(lastword $(MAKEFILE_LIST)))

TABLE_ID ?= 0
TABLE_TITLE ?= Таблица проверок
REPORT ?= reports/$(TABLE_ID)-report.md
AUDIT_DIR ?= .audit
TIMEOUT ?= 60

export TABLE_ID TABLE_TITLE REPORT AUDIT_DIR TIMEOUT

.DEFAULT_GOAL := report
.PHONY: all report list clean
all: report

report: $(CHECKS)
	@$(PYTHON) "$(KIT_DIR)audit.py" report

list:
	@printf '%s\n' $(CHECKS)

clean:
	@rm -rf "$(AUDIT_DIR)/$(TABLE_ID)" "$(REPORT)"
```

## Раздел 1 CIS — Initial Setup

Файл: `Makefile.1-initial-setup` · отчёт: `reports/1-initial-setup.md`

```makefile
# Makefile.1-initial-setup
# Раздел 1 CIS — Initial Setup
# Сгенерировано из [[Чек-лист аудита Ubuntu 24.04 (CIS)]]
# Запуск: make -f Makefile.1-initial-setup report

include audit.mk

TABLE_ID := 1
TABLE_TITLE := 1 Initial Setup
REPORT := reports/1-initial-setup.md

CHECKS := \
  check-1.1.1.1 \
  check-1.1.1.2 \
  check-1.1.1.3 \
  check-1.1.1.4 \
  check-1.1.1.5 \
  check-1.1.1.6 \
  check-1.1.1.7 \
  check-1.1.1.8 \
  check-1.1.1.9 \
  check-1.1.1.10 \
  check-1.1.1.11 \
  check-1.1.2.1.1 \
  check-1.1.2.1.2 \
  check-1.1.2.1.3 \
  check-1.1.2.1.4 \
  check-1.1.2.2.1 \
  check-1.1.2.2.2 \
  check-1.1.2.2.3 \
  check-1.1.2.2.4 \
  check-1.1.2.3.1 \
  check-1.1.2.3.2 \
  check-1.1.2.3.3 \
  check-1.1.2.4.1 \
  check-1.1.2.4.2 \
  check-1.1.2.4.3 \
  check-1.1.2.5.1 \
  check-1.1.2.5.2 \
  check-1.1.2.5.3 \
  check-1.1.2.5.4 \
  check-1.1.2.6.1 \
  check-1.1.2.6.2 \
  check-1.1.2.6.3 \
  check-1.1.2.6.4 \
  check-1.1.2.7.1 \
  check-1.1.2.7.2 \
  check-1.1.2.7.3 \
  check-1.1.2.7.4 \
  check-1.2.1.1 \
  check-1.2.1.2 \
  check-1.2.1.3 \
  check-1.2.1.4 \
  check-1.2.1.5 \
  check-1.2.1.6 \
  check-1.2.1.7 \
  check-1.2.1.8 \
  check-1.2.1.9 \
  check-1.2.2.1 \
  check-1.3.1.1 \
  check-1.3.1.2 \
  check-1.3.1.3 \
  check-1.3.1.4 \
  check-1.4.1 \
  check-1.4.2 \
  check-1.5.1 \
  check-1.5.2 \
  check-1.5.3 \
  check-1.5.4 \
  check-1.5.5 \
  check-1.5.6 \
  check-1.5.7 \
  check-1.5.8 \
  check-1.5.9 \
  check-1.5.10 \
  check-1.5.11 \
  check-1.5.12 \
  check-1.6.1 \
  check-1.6.2 \
  check-1.6.3 \
  check-1.6.4 \
  check-1.6.5 \
  check-1.6.6 \
  check-1.6.7 \
  check-1.6.8 \
  check-1.6.9 \
  check-1.6.10 \
  check-1.7.1 \
  check-1.7.2 \
  check-1.7.3 \
  check-1.7.4 \
  check-1.7.5 \
  check-1.7.6 \
  check-1.7.7

# 1.1.1.1 — Модуль ядра cramfs отключён
define CMD_1_1_1_1
lsmod | grep 'cramfs'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+cramfs\b'
endef
export CMD_1_1_1_1

define PAT_1_1_1_1
blacklist cramfs
install cramfs /bin/(false|true)
!cramfs[[:space:]]+[0-9]+[[:space:]]+[0-9]+
endef
export PAT_1_1_1_1

check-1.1.1.1:
	@ID=1.1.1.1 TITLE='Модуль ядра cramfs отключён' MODE=match CMD_VAR=CMD_1_1_1_1 PAT_VAR=PAT_1_1_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.1.2 — Модуль ядра freevxfs отключён
define CMD_1_1_1_2
lsmod | grep 'freevxfs'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+freevxfs\b'
endef
export CMD_1_1_1_2

define PAT_1_1_1_2
blacklist freevxfs
install freevxfs /bin/(false|true)
!freevxfs[[:space:]]+[0-9]+[[:space:]]+[0-9]+
endef
export PAT_1_1_1_2

check-1.1.1.2:
	@ID=1.1.1.2 TITLE='Модуль ядра freevxfs отключён' MODE=match CMD_VAR=CMD_1_1_1_2 PAT_VAR=PAT_1_1_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.1.3 — Модуль ядра hfs отключён
define CMD_1_1_1_3
lsmod | grep 'hfs'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+hfs\b'
endef
export CMD_1_1_1_3

define PAT_1_1_1_3
blacklist hfs
install hfs /bin/(false|true)
!hfs[[:space:]]+[0-9]+[[:space:]]+[0-9]+
endef
export PAT_1_1_1_3

check-1.1.1.3:
	@ID=1.1.1.3 TITLE='Модуль ядра hfs отключён' MODE=match CMD_VAR=CMD_1_1_1_3 PAT_VAR=PAT_1_1_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.1.4 — Модуль ядра hfsplus отключён
define CMD_1_1_1_4
lsmod | grep 'hfsplus'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+hfsplus\b'
endef
export CMD_1_1_1_4

define PAT_1_1_1_4
blacklist hfsplus
install hfsplus /bin/(false|true)
!hfsplus[[:space:]]+[0-9]+[[:space:]]+[0-9]+
endef
export PAT_1_1_1_4

check-1.1.1.4:
	@ID=1.1.1.4 TITLE='Модуль ядра hfsplus отключён' MODE=match CMD_VAR=CMD_1_1_1_4 PAT_VAR=PAT_1_1_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.1.5 — Модуль ядра jffs2 отключён
define CMD_1_1_1_5
lsmod | grep 'jffs2'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+jffs2\b'
endef
export CMD_1_1_1_5

define PAT_1_1_1_5
blacklist jffs2
install jffs2 /bin/(false|true)
!jffs2[[:space:]]+[0-9]+[[:space:]]+[0-9]+
endef
export PAT_1_1_1_5

check-1.1.1.5:
	@ID=1.1.1.5 TITLE='Модуль ядра jffs2 отключён' MODE=match CMD_VAR=CMD_1_1_1_5 PAT_VAR=PAT_1_1_1_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.1.6 — Модуль ядра overlay отключён
define CMD_1_1_1_6
lsmod | grep 'overlay'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+overlay\b'
endef
export CMD_1_1_1_6

define PAT_1_1_1_6
blacklist overlay
install overlay /bin/(false|true)
!overlay[[:space:]]+[0-9]+[[:space:]]+[0-9]+
endef
export PAT_1_1_1_6

check-1.1.1.6:
	@ID=1.1.1.6 TITLE='Модуль ядра overlay отключён' MODE=match CMD_VAR=CMD_1_1_1_6 PAT_VAR=PAT_1_1_1_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.1.7 — Модуль ядра squashfs отключён
define CMD_1_1_1_7
lsmod | grep 'squashfs'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+squashfs\b'
endef
export CMD_1_1_1_7

define PAT_1_1_1_7
blacklist squashfs
install squashfs /bin/(false|true)
!squashfs[[:space:]]+[0-9]+[[:space:]]+[0-9]+
endef
export PAT_1_1_1_7

check-1.1.1.7:
	@ID=1.1.1.7 TITLE='Модуль ядра squashfs отключён' MODE=match CMD_VAR=CMD_1_1_1_7 PAT_VAR=PAT_1_1_1_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.1.8 — Модуль ядра udf отключён
define CMD_1_1_1_8
lsmod | grep 'udf'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+udf\b'
endef
export CMD_1_1_1_8

define PAT_1_1_1_8
blacklist udf
install udf /bin/(false|true)
!udf[[:space:]]+[0-9]+[[:space:]]+[0-9]+
endef
export PAT_1_1_1_8

check-1.1.1.8:
	@ID=1.1.1.8 TITLE='Модуль ядра udf отключён' MODE=match CMD_VAR=CMD_1_1_1_8 PAT_VAR=PAT_1_1_1_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.1.9 — Модуль ядра firewire-core отключён
define CMD_1_1_1_9
lsmod | grep -P -- 'firewire(_|-)core'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+firewire(_|-)core\b'
endef
export CMD_1_1_1_9

define PAT_1_1_1_9
blacklist firewire[_-]core
install firewire[_-]core /bin/(false|true)
!firewire[_-]core[[:space:]]+[0-9]+[[:space:]]+[0-9]+
endef
export PAT_1_1_1_9

check-1.1.1.9:
	@ID=1.1.1.9 TITLE='Модуль ядра firewire-core отключён' MODE=match CMD_VAR=CMD_1_1_1_9 PAT_VAR=PAT_1_1_1_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.1.10 — Модуль ядра usb-storage отключён
define CMD_1_1_1_10
lsmod | grep -P -- 'usb(_|-)storage'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+usb_storage\b'
endef
export CMD_1_1_1_10

define PAT_1_1_1_10
blacklist usb[_-]storage
install usb[_-]storage /bin/(false|true)
!usb[_-]storage[[:space:]]+[0-9]+[[:space:]]+[0-9]+
endef
export PAT_1_1_1_10

check-1.1.1.10:
	@ID=1.1.1.10 TITLE='Модуль ядра usb-storage отключён' MODE=match CMD_VAR=CMD_1_1_1_10 PAT_VAR=PAT_1_1_1_10 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.1.11 — Неиспользуемые модули файловых систем отключены
define CMD_1_1_1_11
findmnt -Dkerno fstype | sort -u
lsmod
endef
export CMD_1_1_1_11

check-1.1.1.11:
	@ID=1.1.1.11 TITLE='Неиспользуемые модули файловых систем отключены' MODE=manual CMD_VAR=CMD_1_1_1_11 PAT_VAR=PAT_1_1_1_11 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.1.1 — /tmp смонтирован отдельно
define CMD_1_1_2_1_1
findmnt -kn /tmp
systemctl is-enabled tmp.mount
endef
export CMD_1_1_2_1_1

define PAT_1_1_2_1_1
^/tmp[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+
(^|[[:space:]])(generated|enabled)([[:space:]]|$$)
!masked
!disabled
endef
export PAT_1_1_2_1_1

check-1.1.2.1.1:
	@ID=1.1.2.1.1 TITLE='/tmp смонтирован отдельно' MODE=match CMD_VAR=CMD_1_1_2_1_1 PAT_VAR=PAT_1_1_2_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.1.2 — Опция nodev для /tmp
define CMD_1_1_2_1_2
findmnt -kn /tmp | grep -v nodev
endef
export CMD_1_1_2_1_2

check-1.1.2.1.2:
	@ID=1.1.2.1.2 TITLE='Опция nodev для /tmp' MODE=empty CMD_VAR=CMD_1_1_2_1_2 PAT_VAR=PAT_1_1_2_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.1.3 — Опция nosuid для /tmp
define CMD_1_1_2_1_3
findmnt -kn /tmp | grep -v nosuid
endef
export CMD_1_1_2_1_3

check-1.1.2.1.3:
	@ID=1.1.2.1.3 TITLE='Опция nosuid для /tmp' MODE=empty CMD_VAR=CMD_1_1_2_1_3 PAT_VAR=PAT_1_1_2_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.1.4 — Опция noexec для /tmp
define CMD_1_1_2_1_4
findmnt -kn /tmp | grep -v noexec
endef
export CMD_1_1_2_1_4

check-1.1.2.1.4:
	@ID=1.1.2.1.4 TITLE='Опция noexec для /tmp' MODE=empty CMD_VAR=CMD_1_1_2_1_4 PAT_VAR=PAT_1_1_2_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.2.1 — /dev/shm смонтирован как tmpfs
define CMD_1_1_2_2_1
findmnt -kn /dev/shm
endef
export CMD_1_1_2_2_1

define PAT_1_1_2_2_1
^/dev/shm[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+
endef
export PAT_1_1_2_2_1

check-1.1.2.2.1:
	@ID=1.1.2.2.1 TITLE='/dev/shm смонтирован как tmpfs' MODE=match CMD_VAR=CMD_1_1_2_2_1 PAT_VAR=PAT_1_1_2_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.2.2 — Опция nodev для /dev/shm
define CMD_1_1_2_2_2
findmnt -kn /dev/shm | grep -v 'nodev'
endef
export CMD_1_1_2_2_2

check-1.1.2.2.2:
	@ID=1.1.2.2.2 TITLE='Опция nodev для /dev/shm' MODE=empty CMD_VAR=CMD_1_1_2_2_2 PAT_VAR=PAT_1_1_2_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.2.3 — Опция nosuid для /dev/shm
define CMD_1_1_2_2_3
findmnt -kn /dev/shm | grep -v 'nosuid'
endef
export CMD_1_1_2_2_3

check-1.1.2.2.3:
	@ID=1.1.2.2.3 TITLE='Опция nosuid для /dev/shm' MODE=empty CMD_VAR=CMD_1_1_2_2_3 PAT_VAR=PAT_1_1_2_2_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.2.4 — Опция noexec для /dev/shm
define CMD_1_1_2_2_4
findmnt -kn /dev/shm | grep -v 'noexec'
endef
export CMD_1_1_2_2_4

check-1.1.2.2.4:
	@ID=1.1.2.2.4 TITLE='Опция noexec для /dev/shm' MODE=empty CMD_VAR=CMD_1_1_2_2_4 PAT_VAR=PAT_1_1_2_2_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.3.1 — Отдельный раздел для /home
define CMD_1_1_2_3_1
findmnt -kn /home
endef
export CMD_1_1_2_3_1

define PAT_1_1_2_3_1
^/home[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+
endef
export PAT_1_1_2_3_1

check-1.1.2.3.1:
	@ID=1.1.2.3.1 TITLE='Отдельный раздел для /home' MODE=match CMD_VAR=CMD_1_1_2_3_1 PAT_VAR=PAT_1_1_2_3_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.3.2 — Опция nodev для /home
define CMD_1_1_2_3_2
findmnt -kn /home | grep -v nodev
endef
export CMD_1_1_2_3_2

check-1.1.2.3.2:
	@ID=1.1.2.3.2 TITLE='Опция nodev для /home' MODE=empty CMD_VAR=CMD_1_1_2_3_2 PAT_VAR=PAT_1_1_2_3_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.3.3 — Опция nosuid для /home
define CMD_1_1_2_3_3
findmnt -kn /home | grep -v nosuid
endef
export CMD_1_1_2_3_3

check-1.1.2.3.3:
	@ID=1.1.2.3.3 TITLE='Опция nosuid для /home' MODE=empty CMD_VAR=CMD_1_1_2_3_3 PAT_VAR=PAT_1_1_2_3_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.4.1 — Отдельный раздел для /var
define CMD_1_1_2_4_1
findmnt -kn /var
endef
export CMD_1_1_2_4_1

define PAT_1_1_2_4_1
^/var[[:space:]]+[^[:space:]]+[[:space:]]+
endef
export PAT_1_1_2_4_1

check-1.1.2.4.1:
	@ID=1.1.2.4.1 TITLE='Отдельный раздел для /var' MODE=match CMD_VAR=CMD_1_1_2_4_1 PAT_VAR=PAT_1_1_2_4_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.4.2 — Опция nodev на разделе /var
define CMD_1_1_2_4_2
findmnt -kn /var | grep -v nodev
endef
export CMD_1_1_2_4_2

check-1.1.2.4.2:
	@ID=1.1.2.4.2 TITLE='Опция nodev на разделе /var' MODE=empty CMD_VAR=CMD_1_1_2_4_2 PAT_VAR=PAT_1_1_2_4_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.4.3 — Опция nosuid на разделе /var
define CMD_1_1_2_4_3
findmnt -kn /var | grep -v nosuid
endef
export CMD_1_1_2_4_3

check-1.1.2.4.3:
	@ID=1.1.2.4.3 TITLE='Опция nosuid на разделе /var' MODE=empty CMD_VAR=CMD_1_1_2_4_3 PAT_VAR=PAT_1_1_2_4_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.5.1 — Отдельный раздел для /var/tmp
define CMD_1_1_2_5_1
findmnt -kn /var/tmp
endef
export CMD_1_1_2_5_1

define PAT_1_1_2_5_1
^/var/tmp[[:space:]]+[^[:space:]]+[[:space:]]+
endef
export PAT_1_1_2_5_1

check-1.1.2.5.1:
	@ID=1.1.2.5.1 TITLE='Отдельный раздел для /var/tmp' MODE=match CMD_VAR=CMD_1_1_2_5_1 PAT_VAR=PAT_1_1_2_5_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.5.2 — Опция nodev на разделе /var/tmp
define CMD_1_1_2_5_2
findmnt -kn /var/tmp | grep -v nodev
endef
export CMD_1_1_2_5_2

check-1.1.2.5.2:
	@ID=1.1.2.5.2 TITLE='Опция nodev на разделе /var/tmp' MODE=empty CMD_VAR=CMD_1_1_2_5_2 PAT_VAR=PAT_1_1_2_5_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.5.3 — Опция nosuid на разделе /var/tmp
define CMD_1_1_2_5_3
findmnt -kn /var/tmp | grep -v nosuid
endef
export CMD_1_1_2_5_3

check-1.1.2.5.3:
	@ID=1.1.2.5.3 TITLE='Опция nosuid на разделе /var/tmp' MODE=empty CMD_VAR=CMD_1_1_2_5_3 PAT_VAR=PAT_1_1_2_5_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.5.4 — Опция noexec на разделе /var/tmp
define CMD_1_1_2_5_4
findmnt -kn /var/tmp | grep -v noexec
endef
export CMD_1_1_2_5_4

check-1.1.2.5.4:
	@ID=1.1.2.5.4 TITLE='Опция noexec на разделе /var/tmp' MODE=empty CMD_VAR=CMD_1_1_2_5_4 PAT_VAR=PAT_1_1_2_5_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.6.1 — Отдельный раздел для /var/log
define CMD_1_1_2_6_1
findmnt -kn /var/log
endef
export CMD_1_1_2_6_1

define PAT_1_1_2_6_1
^/var/log[[:space:]]+[^[:space:]]+[[:space:]]+
endef
export PAT_1_1_2_6_1

check-1.1.2.6.1:
	@ID=1.1.2.6.1 TITLE='Отдельный раздел для /var/log' MODE=match CMD_VAR=CMD_1_1_2_6_1 PAT_VAR=PAT_1_1_2_6_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.6.2 — Опция nodev на разделе /var/log
define CMD_1_1_2_6_2
findmnt -kn /var/log | grep -v nodev
endef
export CMD_1_1_2_6_2

check-1.1.2.6.2:
	@ID=1.1.2.6.2 TITLE='Опция nodev на разделе /var/log' MODE=empty CMD_VAR=CMD_1_1_2_6_2 PAT_VAR=PAT_1_1_2_6_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.6.3 — Опция nosuid на разделе /var/log
define CMD_1_1_2_6_3
findmnt -kn /var/log | grep -v nosuid
endef
export CMD_1_1_2_6_3

check-1.1.2.6.3:
	@ID=1.1.2.6.3 TITLE='Опция nosuid на разделе /var/log' MODE=empty CMD_VAR=CMD_1_1_2_6_3 PAT_VAR=PAT_1_1_2_6_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.6.4 — Опция noexec на разделе /var/log
define CMD_1_1_2_6_4
findmnt -kn /var/log | grep -v noexec
endef
export CMD_1_1_2_6_4

check-1.1.2.6.4:
	@ID=1.1.2.6.4 TITLE='Опция noexec на разделе /var/log' MODE=empty CMD_VAR=CMD_1_1_2_6_4 PAT_VAR=PAT_1_1_2_6_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.7.1 — Отдельный раздел для /var/log/audit
define CMD_1_1_2_7_1
findmnt -kn /var/log/audit
endef
export CMD_1_1_2_7_1

define PAT_1_1_2_7_1
^/var/log/audit[[:space:]]+[^[:space:]]+[[:space:]]+
endef
export PAT_1_1_2_7_1

check-1.1.2.7.1:
	@ID=1.1.2.7.1 TITLE='Отдельный раздел для /var/log/audit' MODE=match CMD_VAR=CMD_1_1_2_7_1 PAT_VAR=PAT_1_1_2_7_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.7.2 — Опция nodev на разделе /var/log/audit
define CMD_1_1_2_7_2
findmnt -kn /var/log/audit | grep -v nodev
endef
export CMD_1_1_2_7_2

check-1.1.2.7.2:
	@ID=1.1.2.7.2 TITLE='Опция nodev на разделе /var/log/audit' MODE=empty CMD_VAR=CMD_1_1_2_7_2 PAT_VAR=PAT_1_1_2_7_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.7.3 — Опция nosuid на разделе /var/log/audit
define CMD_1_1_2_7_3
findmnt -kn /var/log/audit | grep -v nosuid
endef
export CMD_1_1_2_7_3

check-1.1.2.7.3:
	@ID=1.1.2.7.3 TITLE='Опция nosuid на разделе /var/log/audit' MODE=empty CMD_VAR=CMD_1_1_2_7_3 PAT_VAR=PAT_1_1_2_7_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.1.2.7.4 — Опция noexec на разделе /var/log/audit
define CMD_1_1_2_7_4
findmnt -kn /var/log/audit | grep -v noexec
endef
export CMD_1_1_2_7_4

check-1.1.2.7.4:
	@ID=1.1.2.7.4 TITLE='Опция noexec на разделе /var/log/audit' MODE=empty CMD_VAR=CMD_1_1_2_7_4 PAT_VAR=PAT_1_1_2_7_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.2.1.1 — Проверка Signed-By в источниках APT
define CMD_1_2_1_1
grep -PRiLs -- '^([^#\n\r]+)?\bSigned-By\b' /etc/apt/sources.list /etc/apt/sources.list.d/*.{list,sources}
endef
export CMD_1_2_1_1

check-1.2.1.1:
	@ID=1.2.1.1 TITLE='Проверка Signed-By в источниках APT' MODE=empty CMD_VAR=CMD_1_2_1_1 PAT_VAR=PAT_1_2_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.2.1.2 — Отключение слабых зависимостей APT
define CMD_1_2_1_2
/usr/bin/apt-config dump | /usr/bin/grep "APT::Install-"
endef
export CMD_1_2_1_2

define PAT_1_2_1_2
APT::Install-Recommends[[:space:]]+"0";
APT::Install-Suggests[[:space:]]+"0";
endef
export PAT_1_2_1_2

check-1.2.1.2:
	@ID=1.2.1.2 TITLE='Отключение слабых зависимостей APT' MODE=match CMD_VAR=CMD_1_2_1_2 PAT_VAR=PAT_1_2_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.2.1.3 — Права на GPG-ключи APT
define CMD_1_2_1_3
while IFS= read -r -d '' f; do stat -Lc 'File: %n Mode: (%#a) User: (%U) Group: (%G)' "$$f"; done < <(find -L /usr/share/keyrings/ /etc/apt/trusted.gpg.d/ -mount -xdev -type f \( ! -user root -o ! -group root -o -perm /133 \) -name '*gpg' -print0)
while IFS= read -r -d '' f; do grep -PRiLs -- '^([^#\n\r]+)?\bSigned-By\b' "$$f" && stat -Lc 'File: %n Mode: (%#a) User: (%U) Group: (%G)' "$$f"; done < <(find -L /etc/apt/sources.list.d/ -mount -xdev -type f \( ! -user root -o ! -group root -o -perm /133 \) \( -name '*.list' -o -name '*.sources' \) -print0)
endef
export CMD_1_2_1_3

check-1.2.1.3:
	@ID=1.2.1.3 TITLE='Права на GPG-ключи APT' MODE=empty CMD_VAR=CMD_1_2_1_3 PAT_VAR=PAT_1_2_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.2.1.4 — Права на каталог trusted.gpg.d
define CMD_1_2_1_4
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/apt/trusted.gpg.d
endef
export CMD_1_2_1_4

define PAT_1_2_1_4
Access:[[:space:]]+\(0?[0-7][0145][0145]/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
!Access:[[:space:]]+\(0?[0-7][2367][0-9]/
!Access:[[:space:]]+\(0?[0-7][0-9][2367]/
!Uid:[[:space:]]*\([[:space:]]*[1-9]
!Gid:[[:space:]]*\([[:space:]]*[1-9]
endef
export PAT_1_2_1_4

check-1.2.1.4:
	@ID=1.2.1.4 TITLE='Права на каталог trusted.gpg.d' MODE=match CMD_VAR=CMD_1_2_1_4 PAT_VAR=PAT_1_2_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.2.1.5 — Права на каталог auth.conf.d
define CMD_1_2_1_5
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/apt/auth.conf.d
endef
export CMD_1_2_1_5

define PAT_1_2_1_5
Access:[[:space:]]+\(0?[0-7][0145][0145]/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
!Access:[[:space:]]+\(0?[0-7][2367][0-9]/
!Access:[[:space:]]+\(0?[0-7][0-9][2367]/
!Uid:[[:space:]]*\([[:space:]]*[1-9]
!Gid:[[:space:]]*\([[:space:]]*[1-9]
endef
export PAT_1_2_1_5

check-1.2.1.5:
	@ID=1.2.1.5 TITLE='Права на каталог auth.conf.d' MODE=match CMD_VAR=CMD_1_2_1_5 PAT_VAR=PAT_1_2_1_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.2.1.6 — Права на файлы auth.conf.d
define CMD_1_2_1_6
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/apt/auth.conf.d/* 2>/dev/null
endef
export CMD_1_2_1_6

define PAT_1_2_1_6
Access:[[:space:]]+\(0?[0-7][04]0/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
!Access:[[:space:]]+\(0?[0-7][123567][0-9]/
!Access:[[:space:]]+\(0?[0-7][04][1-7]/
!Uid:[[:space:]]*\([[:space:]]*[1-9]
!Gid:[[:space:]]*\([[:space:]]*[1-9]
endef
export PAT_1_2_1_6

check-1.2.1.6:
	@ID=1.2.1.6 TITLE='Права на файлы auth.conf.d' MODE=match CMD_VAR=CMD_1_2_1_6 PAT_VAR=PAT_1_2_1_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.2.1.7 — Права на каталог keyrings
define CMD_1_2_1_7
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /usr/share/keyrings
endef
export CMD_1_2_1_7

define PAT_1_2_1_7
Access:[[:space:]]+\(0?[0-7][0145][0145]/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
!Access:[[:space:]]+\(0?[0-7][2367][0-9]/
!Access:[[:space:]]+\(0?[0-7][0-9][2367]/
!Uid:[[:space:]]*\([[:space:]]*[1-9]
!Gid:[[:space:]]*\([[:space:]]*[1-9]
endef
export PAT_1_2_1_7

check-1.2.1.7:
	@ID=1.2.1.7 TITLE='Права на каталог keyrings' MODE=match CMD_VAR=CMD_1_2_1_7 PAT_VAR=PAT_1_2_1_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.2.1.8 — Права на каталог sources.list.d
define CMD_1_2_1_8
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/apt/sources.list.d
endef
export CMD_1_2_1_8

define PAT_1_2_1_8
Access:[[:space:]]+\(0?[0-7][0145][0145]/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
!Access:[[:space:]]+\(0?[0-7][2367][0-9]/
!Access:[[:space:]]+\(0?[0-7][0-9][2367]/
!Uid:[[:space:]]*\([[:space:]]*[1-9]
!Gid:[[:space:]]*\([[:space:]]*[1-9]
endef
export PAT_1_2_1_8

check-1.2.1.8:
	@ID=1.2.1.8 TITLE='Права на каталог sources.list.d' MODE=match CMD_VAR=CMD_1_2_1_8 PAT_VAR=PAT_1_2_1_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.2.1.9 — Права на файлы sources.list.d
define CMD_1_2_1_9
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/apt/sources.list.d/* 2>/dev/null
endef
export CMD_1_2_1_9

define PAT_1_2_1_9
Access:[[:space:]]+\(0?[0-7][04][04]/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
!Access:[[:space:]]+\(0?[0-7][123567][0-9]/
!Access:[[:space:]]+\(0?[0-7][04][123567]/
!Uid:[[:space:]]*\([[:space:]]*[1-9]
!Gid:[[:space:]]*\([[:space:]]*[1-9]
endef
export PAT_1_2_1_9

check-1.2.1.9:
	@ID=1.2.1.9 TITLE='Права на файлы sources.list.d' MODE=match CMD_VAR=CMD_1_2_1_9 PAT_VAR=PAT_1_2_1_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.2.2.1 — Отсутствие доступных обновлений
define CMD_1_2_2_1
apt update
apt -s upgrade
if [ -f /var/run/reboot-required ]; then cat /var/run/reboot-required; fi
endef
export CMD_1_2_2_1

define PAT_1_2_2_1
0 upgraded, 0 newly installed, 0 to remove and 0 not upgraded
![1-9][0-9]* upgraded
!System restart required
!reboot-required
endef
export PAT_1_2_2_1

check-1.2.2.1:
	@ID=1.2.2.1 TITLE='Отсутствие доступных обновлений' MODE=match CMD_VAR=CMD_1_2_2_1 PAT_VAR=PAT_1_2_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.3.1.1 — Установка пакетов AppArmor
define CMD_1_3_1_1
dpkg-query -s apparmor &>/dev/null && echo "apparmor is installed"
dpkg-query -s apparmor-utils &>/dev/null && echo "apparmor-utils is installed"
endef
export CMD_1_3_1_1

define PAT_1_3_1_1
apparmor is installed
apparmor-utils is installed
!отсутствует
endef
export PAT_1_3_1_1

check-1.3.1.1:
	@ID=1.3.1.1 TITLE='Установка пакетов AppArmor' MODE=match CMD_VAR=CMD_1_3_1_1 PAT_VAR=PAT_1_3_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.3.1.2 — AppArmor не отключён в GRUB
define CMD_1_3_1_2
grep "^\s*linux" /boot/grub/grub.cfg | grep "apparmor=0"
endef
export CMD_1_3_1_2

check-1.3.1.2:
	@ID=1.3.1.2 TITLE='AppArmor не отключён в GRUB' MODE=empty CMD_VAR=CMD_1_3_1_2 PAT_VAR=PAT_1_3_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.3.1.3 — Профили AppArmor в режиме enforce
define CMD_1_3_1_3
apparmor_status | grep profiles
apparmor_status | grep processes
endef
export CMD_1_3_1_3

define PAT_1_3_1_3
[1-9][0-9]* profiles are loaded
[1-9][0-9]* profiles are in enforce mode
![1-9][0-9]* profiles are in complain mode
![1-9][0-9]* processes are unconfined
endef
export PAT_1_3_1_3

check-1.3.1.3:
	@ID=1.3.1.3 TITLE='Профили AppArmor в режиме enforce' MODE=match CMD_VAR=CMD_1_3_1_3 PAT_VAR=PAT_1_3_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.3.1.4 — Ограничение непривилегированных unconfined
define CMD_1_3_1_4
sysctl kernel.apparmor_restrict_unprivileged_unconfined
/usr/lib/systemd/systemd-sysctl --cat-config | grep -i 'apparmor_restrict_unprivileged_unconfined' | tail -n 1
endef
export CMD_1_3_1_4

define PAT_1_3_1_4
kernel\.apparmor_restrict_unprivileged_unconfined[[:space:]]*=[[:space:]]*1.*kernel\.apparmor_restrict_unprivileged_unconfined[[:space:]]*=[[:space:]]*1
endef
export PAT_1_3_1_4

check-1.3.1.4:
	@ID=1.3.1.4 TITLE='Ограничение непривилегированных unconfined' MODE=match CMD_VAR=CMD_1_3_1_4 PAT_VAR=PAT_1_3_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.4.1 — Пароль загрузчика GRUB
define CMD_1_4_1
grep "^set superusers" /boot/grub/grub.cfg
awk -F. '/^\s*password/ {print $$1"."$$2"."$$3}' /boot/grub/grub.cfg
endef
export CMD_1_4_1

define PAT_1_4_1
set superusers="[^"]+"
password_pbkdf2[[:space:]]+[^[:space:]]+[[:space:]]+grub\.pbkdf2\.sha512
endef
export PAT_1_4_1

check-1.4.1:
	@ID=1.4.1 TITLE='Пароль загрузчика GRUB' MODE=match CMD_VAR=CMD_1_4_1 PAT_VAR=PAT_1_4_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.4.2 — Права на файл grub.cfg
define CMD_1_4_2
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /boot/grub/grub.cfg
endef
export CMD_1_4_2

define PAT_1_4_2
Access:[[:space:]]+\(0?[0246]00/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
!Access:[[:space:]]+\(0?[0-7][1-7][0-9]/
!Access:[[:space:]]+\(0?[0-7][0-9][1-7]/
!Uid:[[:space:]]*\([[:space:]]*[1-9]
!Gid:[[:space:]]*\([[:space:]]*[1-9]
endef
export PAT_1_4_2

check-1.4.2:
	@ID=1.4.2 TITLE='Права на файл grub.cfg' MODE=match CMD_VAR=CMD_1_4_2 PAT_VAR=PAT_1_4_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.1 — Защита жёстких ссылок fs.protected_hardlinks
define CMD_1_5_1
sysctl fs.protected_hardlinks
grep -RE '^[[:space:]]*fs\.protected_hardlinks[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
endef
export CMD_1_5_1

define PAT_1_5_1
^fs\.protected_hardlinks[[:space:]]*=[[:space:]]*1([[:space:]]|$$)
:[[:space:]]*fs\.protected_hardlinks[[:space:]]*=[[:space:]]*1([[:space:]]|$$)
!fs\.protected_hardlinks[[:space:]]*=[[:space:]]*([02-9]|[0-9]{2,})
endef
export PAT_1_5_1

check-1.5.1:
	@ID=1.5.1 TITLE='Защита жёстких ссылок fs.protected_hardlinks' MODE=match CMD_VAR=CMD_1_5_1 PAT_VAR=PAT_1_5_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.2 — Защита символических ссылок fs.protected_symlinks
define CMD_1_5_2
sysctl fs.protected_symlinks
grep -RE '^[[:space:]]*fs\.protected_symlinks[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
endef
export CMD_1_5_2

define PAT_1_5_2
^fs\.protected_symlinks[[:space:]]*=[[:space:]]*1([[:space:]]|$$)
:[[:space:]]*fs\.protected_symlinks[[:space:]]*=[[:space:]]*1([[:space:]]|$$)
!fs\.protected_symlinks[[:space:]]*=[[:space:]]*([02-9]|[0-9]{2,})
endef
export PAT_1_5_2

check-1.5.2:
	@ID=1.5.2 TITLE='Защита символических ссылок fs.protected_symlinks' MODE=match CMD_VAR=CMD_1_5_2 PAT_VAR=PAT_1_5_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.3 — Ограничение ptrace kernel.yama.ptrace_scope
define CMD_1_5_3
sysctl kernel.yama.ptrace_scope
grep -RE '^[[:space:]]*kernel\.yama\.ptrace_scope[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
endef
export CMD_1_5_3

define PAT_1_5_3
^kernel\.yama\.ptrace_scope[[:space:]]*=[[:space:]]*[123]([[:space:]]|$$)
:[[:space:]]*kernel\.yama\.ptrace_scope[[:space:]]*=[[:space:]]*[123]([[:space:]]|$$)
!kernel\.yama\.ptrace_scope[[:space:]]*=[[:space:]]*([04-9]|[0-9]{2,})
endef
export PAT_1_5_3

check-1.5.3:
	@ID=1.5.3 TITLE='Ограничение ptrace kernel.yama.ptrace_scope' MODE=match CMD_VAR=CMD_1_5_3 PAT_VAR=PAT_1_5_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.4 — Запрет дампов suid-программ fs.suid_dumpable
define CMD_1_5_4
sysctl fs.suid_dumpable
grep -RE '^[[:space:]]*fs\.suid_dumpable[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
endef
export CMD_1_5_4

define PAT_1_5_4
^fs\.suid_dumpable[[:space:]]*=[[:space:]]*0([[:space:]]|$$)
:[[:space:]]*fs\.suid_dumpable[[:space:]]*=[[:space:]]*0([[:space:]]|$$)
!fs\.suid_dumpable[[:space:]]*=[[:space:]]*([1-9]|[0-9]{2,})
endef
export PAT_1_5_4

check-1.5.4:
	@ID=1.5.4 TITLE='Запрет дампов suid-программ fs.suid_dumpable' MODE=match CMD_VAR=CMD_1_5_4 PAT_VAR=PAT_1_5_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.5 — Ограничение доступа к журналу ядра dmesg_restrict
define CMD_1_5_5
sysctl kernel.dmesg_restrict
grep -RE '^[[:space:]]*kernel\.dmesg_restrict[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
endef
export CMD_1_5_5

define PAT_1_5_5
^kernel\.dmesg_restrict[[:space:]]*=[[:space:]]*1([[:space:]]|$$)
:[[:space:]]*kernel\.dmesg_restrict[[:space:]]*=[[:space:]]*1([[:space:]]|$$)
!kernel\.dmesg_restrict[[:space:]]*=[[:space:]]*([02-9]|[0-9]{2,})
endef
export PAT_1_5_5

check-1.5.5:
	@ID=1.5.5 TITLE='Ограничение доступа к журналу ядра dmesg_restrict' MODE=match CMD_VAR=CMD_1_5_5 PAT_VAR=PAT_1_5_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.6 — Отсутствие пакета prelink
define CMD_1_5_6
dpkg-query -s prelink &>/dev/null && echo "prelink is installed"
endef
export CMD_1_5_6

check-1.5.6:
	@ID=1.5.6 TITLE='Отсутствие пакета prelink' MODE=empty CMD_VAR=CMD_1_5_6 PAT_VAR=PAT_1_5_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.7 — Отключение службы отчётов об ошибках apport
define CMD_1_5_7
dpkg-query -s apport &> /dev/null && grep -Psi -- '^\h*enabled\h*=\h*[^0]\b' /etc/default/apport
systemctl is-active apport.service | grep '^active'
endef
export CMD_1_5_7

check-1.5.7:
	@ID=1.5.7 TITLE='Отключение службы отчётов об ошибках apport' MODE=empty CMD_VAR=CMD_1_5_7 PAT_VAR=PAT_1_5_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.8 — Сокрытие адресов ядра kernel.kptr_restrict
define CMD_1_5_8
sysctl kernel.kptr_restrict
grep -RE '^[[:space:]]*kernel\.kptr_restrict[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
endef
export CMD_1_5_8

define PAT_1_5_8
^kernel\.kptr_restrict[[:space:]]*=[[:space:]]*[12]([[:space:]]|$$)
:[[:space:]]*kernel\.kptr_restrict[[:space:]]*=[[:space:]]*[12]([[:space:]]|$$)
!kernel\.kptr_restrict[[:space:]]*=[[:space:]]*([03-9]|[0-9]{2,})
endef
export PAT_1_5_8

check-1.5.8:
	@ID=1.5.8 TITLE='Сокрытие адресов ядра kernel.kptr_restrict' MODE=match CMD_VAR=CMD_1_5_8 PAT_VAR=PAT_1_5_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.9 — Полная рандомизация адресного пространства ASLR
define CMD_1_5_9
sysctl kernel.randomize_va_space
grep -RE '^[[:space:]]*kernel\.randomize_va_space[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
endef
export CMD_1_5_9

define PAT_1_5_9
^kernel\.randomize_va_space[[:space:]]*=[[:space:]]*2([[:space:]]|$$)
:[[:space:]]*kernel\.randomize_va_space[[:space:]]*=[[:space:]]*2([[:space:]]|$$)
!kernel\.randomize_va_space[[:space:]]*=[[:space:]]*([013-9]|[0-9]{2,})
endef
export PAT_1_5_9

check-1.5.9:
	@ID=1.5.9 TITLE='Полная рандомизация адресного пространства ASLR' MODE=match CMD_VAR=CMD_1_5_9 PAT_VAR=PAT_1_5_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.10 — Ограничение размера core-файлов
define CMD_1_5_10
grep -RE '^[[:space:]]*\*[[:space:]]+hard[[:space:]]+core[[:space:]]+0' /etc/security/limits.conf /etc/security/limits.d/ 2>/dev/null
endef
export CMD_1_5_10

define PAT_1_5_10
:[[:space:]]*\*[[:space:]]+hard[[:space:]]+core[[:space:]]+0([[:space:]]|$$)
endef
export PAT_1_5_10

check-1.5.10:
	@ID=1.5.10 TITLE='Ограничение размера core-файлов' MODE=match CMD_VAR=CMD_1_5_10 PAT_VAR=PAT_1_5_10 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.11 — Отключение дампов systemd-coredump ProcessSizeMax
define CMD_1_5_11
systemd-analyze cat-config systemd/coredump.conf | awk '/^\[Coredump\]/{a=1;next}/^\[/{a=0}a' | grep -i '^\h*ProcessSizeMax\h*='
endef
export CMD_1_5_11

define PAT_1_5_11
!ProcessSizeMax[[:space:]]*=[[:space:]]*([^0]|0[^[:space:]])
endef
export PAT_1_5_11

check-1.5.11:
	@ID=1.5.11 TITLE='Отключение дампов systemd-coredump ProcessSizeMax' MODE=match CMD_VAR=CMD_1_5_11 PAT_VAR=PAT_1_5_11 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.5.12 — Отключение хранения дампов systemd-coredump Storage
define CMD_1_5_12
systemd-analyze cat-config systemd/coredump.conf | awk '/^\[Coredump\]/{a=1;next}/^\[/{a=0}a' | grep -i '^\h*Storage\h*='
endef
export CMD_1_5_12

define PAT_1_5_12
!Storage[[:space:]]*=[[:space:]]*[^n]
!Storage[[:space:]]*=[[:space:]]*n[^o]
!Storage[[:space:]]*=[[:space:]]*no[^n]
!Storage[[:space:]]*=[[:space:]]*non[^e]
!Storage[[:space:]]*=[[:space:]]*none[^[:space:]]
!Storage[[:space:]]*=[[:space:]]*[^[:space:]]{0,3}$$
endef
export PAT_1_5_12

check-1.5.12:
	@ID=1.5.12 TITLE='Отключение хранения дампов systemd-coredump Storage' MODE=match CMD_VAR=CMD_1_5_12 PAT_VAR=PAT_1_5_12 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.6.1 — Отсутствие сведений о системе в MOTD
define CMD_1_6_1
grep -Psi -- "(\v|\r|\m|\s|\b$$(grep ^ID= /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" /etc/motd /run/motd /usr/lib/motd /etc/motd.d/* /run/motd.d/* /usr/lib/motd.d/* /etc/update-motd.d/* 2>/dev/null
endef
export CMD_1_6_1

check-1.6.1:
	@ID=1.6.1 TITLE='Отсутствие сведений о системе в MOTD' MODE=empty CMD_VAR=CMD_1_6_1 PAT_VAR=PAT_1_6_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.6.2 — Отсутствие сведений о системе в /etc/issue
define CMD_1_6_2
grep -Psi "(\v|\r|\m|\s|\b$$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" /etc/issue /usr/lib/issue.d/* /etc/issue.d/* /run/issue.d/* 2>/dev/null
endef
export CMD_1_6_2

check-1.6.2:
	@ID=1.6.2 TITLE='Отсутствие сведений о системе в /etc/issue' MODE=empty CMD_VAR=CMD_1_6_2 PAT_VAR=PAT_1_6_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.6.3 — Настройка и содержимое /etc/issue.net
define CMD_1_6_3
cat /etc/issue.net
grep -Psi "(\v|\r|\m|\s|\b$$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" /etc/issue.net 2>/dev/null
endef
export CMD_1_6_3

define PAT_1_6_3
^[^[:space:]]
!No such file or directory
!ubuntu
![0-9]+\.[0-9]+\.[0-9]+
endef
export PAT_1_6_3

check-1.6.3:
	@ID=1.6.3 TITLE='Настройка и содержимое /etc/issue.net' MODE=match CMD_VAR=CMD_1_6_3 PAT_VAR=PAT_1_6_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.6.4 — Безопасное содержимое файлов pam_motd
define CMD_1_6_4
for svc in sshd login su gdm-password; do
  f="/etc/pam.d/$$svc"; [ -f "$$f" ] || f="/usr/lib/pam.d/$$svc"; [ -f "$$f" ] || continue
  while IFS= read -r line; do
    for p in $$(grep -oP '\bmotd=\K\S+' <<< "$$line" | tr -d "\"'"); do
      [ -r "$$p" ] && grep -Pi "(\v|\r|\m|\s|\b$$(grep ^ID= /etc/os-release | cut -d= -f2 | tr -d '"')\b)" "$$p" && echo "$$f: $$line motd=$$p"
    done
  done < <(grep -Pi '^\h*session\h+(required|optional)\h+pam_motd\.so\b.*\bmotd=' "$$f")
done
endef
export CMD_1_6_4

check-1.6.4:
	@ID=1.6.4 TITLE='Безопасное содержимое файлов pam_motd' MODE=empty CMD_VAR=CMD_1_6_4 PAT_VAR=PAT_1_6_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.6.5 — Настройка баннера SSH sshd Banner
define CMD_1_6_5
[ -e "$$(sshd -T | awk '$$1 == "banner" {print $$2}')" ] && cat "$$(sshd -T | awk '$$1 == "banner" {print $$2}')"
grep -Psi -- "(\v|\r|\m|\s|\b$$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" "$$(sshd -T | awk '$$1 == "banner" {print $$2}')" 2>/dev/null
endef
export CMD_1_6_5

define PAT_1_6_5
^[^[:space:]]
!No such file or directory
!ubuntu
![0-9]+\.[0-9]+\.[0-9]+
endef
export PAT_1_6_5

check-1.6.5:
	@ID=1.6.5 TITLE='Настройка баннера SSH sshd Banner' MODE=match CMD_VAR=CMD_1_6_5 PAT_VAR=PAT_1_6_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.6.6 — Права доступа к файлам MOTD
define CMD_1_6_6
stat -Lc 'File: %n  Access: (%a/%A)  Uid: ( %u/ %U)  Gid: ( %g/ %G)' /etc/motd /run/motd /usr/lib/motd /etc/motd.d/* /run/motd.d/* /usr/lib/motd.d/* /etc/update-motd.d/* 2>/dev/null
endef
export CMD_1_6_6

define PAT_1_6_6
!Access:[[:space:]]*\(0[0-7][5-7][0-7]
!Access:[[:space:]]*\(0[0-7][0-7][5-7]
!Uid:[[:space:]]*\([[:space:]]*[1-9][0-9]*/
!Gid:[[:space:]]*[({][[:space:]]*[1-9][0-9]*/
endef
export PAT_1_6_6

check-1.6.6:
	@ID=1.6.6 TITLE='Права доступа к файлам MOTD' MODE=match CMD_VAR=CMD_1_6_6 PAT_VAR=PAT_1_6_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.6.7 — Права доступа к /etc/issue
define CMD_1_6_7
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)' /etc/issue /usr/lib/issue.d/* /etc/issue.d/* /run/issue.d/* 2>/dev/null
endef
export CMD_1_6_7

define PAT_1_6_7
Access:[[:space:]]*\(0[0-7][0-4][0-4]/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
Gid:[[:space:]]*[{][[:space:]]*0/[[:space:]]*root\)
!Access:[[:space:]]*\(0[0-7][5-7][0-7]
!Access:[[:space:]]*\(0[0-7][0-7][5-7]
!Uid:[[:space:]]*\([[:space:]]*[1-9][0-9]*/
!Gid:[[:space:]]*[({][[:space:]]*[1-9][0-9]*/
endef
export PAT_1_6_7

check-1.6.7:
	@ID=1.6.7 TITLE='Права доступа к /etc/issue' MODE=match CMD_VAR=CMD_1_6_7 PAT_VAR=PAT_1_6_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.6.8 — Права доступа к /etc/issue.net
define CMD_1_6_8
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)' /etc/issue.net 2>/dev/null
endef
export CMD_1_6_8

define PAT_1_6_8
Access:[[:space:]]*\(0[0-7][0-4][0-4]/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)
Gid:[[:space:]]*[{][[:space:]]*0/[[:space:]]*root\)
!Access:[[:space:]]*\(0[0-7][5-7][0-7]
!Access:[[:space:]]*\(0[0-7][0-7][5-7]
!Uid:[[:space:]]*\([[:space:]]*[1-9][0-9]*/
!Gid:[[:space:]]*[({][[:space:]]*[1-9][0-9]*/
endef
export PAT_1_6_8

check-1.6.8:
	@ID=1.6.8 TITLE='Права доступа к /etc/issue.net' MODE=match CMD_VAR=CMD_1_6_8 PAT_VAR=PAT_1_6_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.6.9 — Права доступа к файлам pam_motd
define CMD_1_6_9
grep -hPo 'motd=\K\S+' /etc/pam.d/* 2>/dev/null | sort -u | xargs -r stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)'
endef
export CMD_1_6_9

define PAT_1_6_9
!Access:[[:space:]]*\(0[0-7][5-7][0-7]
!Access:[[:space:]]*\(0[0-7][0-7][5-7]
!Uid:[[:space:]]*\([[:space:]]*[1-9][0-9]*/
!Gid:[[:space:]]*[({][[:space:]]*[1-9][0-9]*/
endef
export PAT_1_6_9

check-1.6.9:
	@ID=1.6.9 TITLE='Права доступа к файлам pam_motd' MODE=match CMD_VAR=CMD_1_6_9 PAT_VAR=PAT_1_6_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.6.10 — Права доступа к баннеру SSH
define CMD_1_6_10
banner=$$(sshd -T | grep -Pi -- '^banner\h+\/\H+') && stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)' $$banner 2>/dev/null
endef
export CMD_1_6_10

define PAT_1_6_10
!Access:[[:space:]]*\(0[0-7][5-7][0-7]
!Access:[[:space:]]*\(0[0-7][0-7][5-7]
!Uid:[[:space:]]*\([[:space:]]*[1-9][0-9]*/
!Gid:[[:space:]]*[({][[:space:]]*[1-9][0-9]*/
endef
export PAT_1_6_10

check-1.6.10:
	@ID=1.6.10 TITLE='Права доступа к баннеру SSH' MODE=match CMD_VAR=CMD_1_6_10 PAT_VAR=PAT_1_6_10 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.7.1 — Баннер входа GDM
define CMD_1_7_1
gsettings writable org.gnome.login-screen banner-message-enable
gsettings writable org.gnome.login-screen banner-message-text
gsettings get org.gnome.login-screen banner-message-enable
gsettings get org.gnome.login-screen banner-message-text
endef
export CMD_1_7_1

define PAT_1_7_1
^false[[:space:]]+false[[:space:]]+true[[:space:]]+'[^']+'
endef
export PAT_1_7_1

check-1.7.1:
	@ID=1.7.1 TITLE='Баннер входа GDM' MODE=match CMD_VAR=CMD_1_7_1 PAT_VAR=PAT_1_7_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.7.2 — Скрытие списка пользователей в GDM
define CMD_1_7_2
gsettings writable org.gnome.login-screen disable-user-list
gsettings get org.gnome.login-screen disable-user-list
endef
export CMD_1_7_2

define PAT_1_7_2
^false[[:space:]]+true([[:space:]]|$$)
endef
export PAT_1_7_2

check-1.7.2:
	@ID=1.7.2 TITLE='Скрытие списка пользователей в GDM' MODE=match CMD_VAR=CMD_1_7_2 PAT_VAR=PAT_1_7_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.7.3 — Блокировка экрана GDM
define CMD_1_7_3
gsettings writable org.gnome.desktop.session idle-delay
gsettings writable org.gnome.desktop.screensaver lock-delay
gsettings get org.gnome.desktop.screensaver lock-delay
gsettings get org.gnome.desktop.session idle-delay
endef
export CMD_1_7_3

define PAT_1_7_3
^false[[:space:]]+false[[:space:]]+uint32[[:space:]]+[0-5][[:space:]]+uint32[[:space:]]+([1-9]|[1-9][0-9]|[1-8][0-9]{2}|900)([[:space:]]|$$)
endef
export PAT_1_7_3

check-1.7.3:
	@ID=1.7.3 TITLE='Блокировка экрана GDM' MODE=match CMD_VAR=CMD_1_7_3 PAT_VAR=PAT_1_7_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.7.4 — Отключение автомонтирования в GDM
define CMD_1_7_4
gsettings writable org.gnome.desktop.media-handling automount
gsettings writable org.gnome.desktop.media-handling automount-open
gsettings get org.gnome.desktop.media-handling automount
gsettings get org.gnome.desktop.media-handling automount-open
endef
export CMD_1_7_4

define PAT_1_7_4
^false[[:space:]]+false[[:space:]]+false[[:space:]]+false([[:space:]]|$$)
endef
export PAT_1_7_4

check-1.7.4:
	@ID=1.7.4 TITLE='Отключение автомонтирования в GDM' MODE=match CMD_VAR=CMD_1_7_4 PAT_VAR=PAT_1_7_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.7.5 — Запрет автозапуска в GDM
define CMD_1_7_5
gsettings writable org.gnome.desktop.media-handling autorun-never
gsettings get org.gnome.desktop.media-handling autorun-never
endef
export CMD_1_7_5

define PAT_1_7_5
^false[[:space:]]+true([[:space:]]|$$)
endef
export PAT_1_7_5

check-1.7.5:
	@ID=1.7.5 TITLE='Запрет автозапуска в GDM' MODE=match CMD_VAR=CMD_1_7_5 PAT_VAR=PAT_1_7_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.7.6 — Отключение XDMCP в GDM
define CMD_1_7_6
awk '/\[xdmcp\]/{f=1;next}/\[/{f=0}f&&/^\s*Enable\s*=\s*true/{print FILENAME": "$$0}' /etc/gdm3/custom.conf /etc/gdm3/daemon.conf /etc/gdm/custom.conf /etc/gdm/daemon.conf 2>/dev/null
endef
export CMD_1_7_6

check-1.7.6:
	@ID=1.7.6 TITLE='Отключение XDMCP в GDM' MODE=empty CMD_VAR=CMD_1_7_6 PAT_VAR=PAT_1_7_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 1.7.7 — Отключение Xwayland в GDM
define CMD_1_7_7
sed -n '/\[daemon\]/,/\[/p' /etc/gdm/custom.conf | grep -Psi '^\h*waylandenable\b'
endef
export CMD_1_7_7

define PAT_1_7_7
^WaylandEnable[[:space:]]*=[[:space:]]*false([[:space:]]|$$)
endef
export PAT_1_7_7

check-1.7.7:
	@ID=1.7.7 TITLE='Отключение Xwayland в GDM' MODE=match CMD_VAR=CMD_1_7_7 PAT_VAR=PAT_1_7_7 $(PYTHON) "$(KIT_DIR)audit.py" run
```

## Раздел 2 CIS — Services

Файл: `Makefile.2-services` · отчёт: `reports/2-services.md`

```makefile
# Makefile.2-services
# Раздел 2 CIS — Services
# Сгенерировано из [[Чек-лист аудита Ubuntu 24.04 (CIS)]]
# Запуск: make -f Makefile.2-services report

include audit.mk

TABLE_ID := 2
TABLE_TITLE := 2 Services
REPORT := reports/2-services.md

CHECKS := \
  check-2.1.1 \
  check-2.1.2 \
  check-2.1.3 \
  check-2.1.4 \
  check-2.1.5 \
  check-2.1.6 \
  check-2.1.7 \
  check-2.1.8 \
  check-2.1.9 \
  check-2.1.10 \
  check-2.1.11 \
  check-2.1.12 \
  check-2.1.13 \
  check-2.1.14 \
  check-2.1.15 \
  check-2.1.16 \
  check-2.1.17 \
  check-2.1.18 \
  check-2.1.19 \
  check-2.1.20 \
  check-2.1.21 \
  check-2.1.22 \
  check-2.1.23 \
  check-2.2.1 \
  check-2.2.2 \
  check-2.2.3 \
  check-2.2.4 \
  check-2.2.5 \
  check-2.2.6 \
  check-2.3.1.1 \
  check-2.3.2.1 \
  check-2.3.2.2 \
  check-2.3.3.1 \
  check-2.3.3.2 \
  check-2.3.3.3 \
  check-2.4.1.1 \
  check-2.4.1.2 \
  check-2.4.1.3 \
  check-2.4.1.4 \
  check-2.4.1.5 \
  check-2.4.1.6 \
  check-2.4.1.7 \
  check-2.4.1.8 \
  check-2.4.1.9 \
  check-2.4.2.1

# 2.1.1 — Проверить отсутствие autofs и его службы
define CMD_2_1_1
dpkg-query -s autofs &>/dev/null && echo "autofs is installed"
systemctl is-enabled autofs.service 2>/dev/null | grep 'enabled'
systemctl is-active autofs.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_1

check-2.1.1:
	@ID=2.1.1 TITLE='Проверить отсутствие autofs и его службы' MODE=empty CMD_VAR=CMD_2_1_1 PAT_VAR=PAT_2_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.2 — Проверить локальный режим почтового агента
define CMD_2_1_2
ss -plntu | grep -P ':(25|465|587)\b'
postconf -n inet_interfaces
exim -bP local_interfaces
grep -i "O DaemonPortOptions=" /etc/mail/sendmail.cf
endef
export CMD_2_1_2

check-2.1.2:
	@ID=2.1.2 TITLE='Проверить локальный режим почтового агента' MODE=self CMD_VAR=CMD_2_1_2 PAT_VAR=PAT_2_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.3 — Проверить отсутствие avahi-daemon и его служб
define CMD_2_1_3
dpkg-query -s avahi-daemon &>/dev/null && echo "avahi-daemon is installed"
systemctl is-enabled avahi-daemon.socket avahi-daemon.service 2>/dev/null | grep 'enabled'
systemctl is-active avahi-daemon.socket avahi-daemon.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_3

check-2.1.3:
	@ID=2.1.3 TITLE='Проверить отсутствие avahi-daemon и его служб' MODE=empty CMD_VAR=CMD_2_1_3 PAT_VAR=PAT_2_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.4 — Проверить состав прослушиваемых сетевых служб
define CMD_2_1_4
ss -plntu
endef
export CMD_2_1_4

check-2.1.4:
	@ID=2.1.4 TITLE='Проверить состав прослушиваемых сетевых служб' MODE=manual CMD_VAR=CMD_2_1_4 PAT_VAR=PAT_2_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.5 — Проверить отсутствие DHCP-сервера kea
define CMD_2_1_5
dpkg-query -l | awk '{print $$2}' | grep -Pio -- '^kea' &>/dev/null && echo "kea is installed"
systemctl show kea-dhcp-ddns-server.service kea-dhcp4-server.service kea-dhcp6-server.service -p UnitFileState,ActiveState | grep -Pi '=(enabled|active)'
endef
export CMD_2_1_5

check-2.1.5:
	@ID=2.1.5 TITLE='Проверить отсутствие DHCP-сервера kea' MODE=empty CMD_VAR=CMD_2_1_5 PAT_VAR=PAT_2_1_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.6 — Проверить отсутствие веб-серверов apache2 и nginx
define CMD_2_1_6
dpkg-query -s apache2 &>/dev/null && echo "apache2 is installed"
dpkg-query -s nginx &>/dev/null && echo "nginx is installed"
systemctl show apache2.socket apache2.service -p UnitFileState,ActiveState | grep -Pi '=(enabled|active)'
systemctl show nginx.service -p UnitFileState,ActiveState | grep -Pi '=(enabled|active)'
endef
export CMD_2_1_6

check-2.1.6:
	@ID=2.1.6 TITLE='Проверить отсутствие веб-серверов apache2 и nginx' MODE=empty CMD_VAR=CMD_2_1_6 PAT_VAR=PAT_2_1_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.7 — Проверить отсутствие DNS-сервера bind9
define CMD_2_1_7
dpkg-query -s bind9 &>/dev/null && echo "bind9 is installed"
systemctl is-enabled named.service 2>/dev/null | grep 'enabled'
systemctl is-active named.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_7

check-2.1.7:
	@ID=2.1.7 TITLE='Проверить отсутствие DNS-сервера bind9' MODE=empty CMD_VAR=CMD_2_1_7 PAT_VAR=PAT_2_1_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.8 — Проверить отсутствие FTP-сервера vsftpd
define CMD_2_1_8
dpkg-query -s vsftpd &>/dev/null && echo "vsftpd is installed"
systemctl is-enabled vsftpd.service 2>/dev/null | grep 'enabled'
systemctl is-active vsftpd.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_8

check-2.1.8:
	@ID=2.1.8 TITLE='Проверить отсутствие FTP-сервера vsftpd' MODE=empty CMD_VAR=CMD_2_1_8 PAT_VAR=PAT_2_1_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.9 — Проверить отсутствие dnsmasq и его службы
define CMD_2_1_9
dpkg-query -s dnsmasq &>/dev/null && echo "dnsmasq is installed"
systemctl is-enabled dnsmasq.service 2>/dev/null | grep 'enabled'
systemctl is-active dnsmasq.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_9

check-2.1.9:
	@ID=2.1.9 TITLE='Проверить отсутствие dnsmasq и его службы' MODE=empty CMD_VAR=CMD_2_1_9 PAT_VAR=PAT_2_1_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.10 — Проверить отсутствие LDAP-сервера slapd
define CMD_2_1_10
dpkg-query -s slapd &>/dev/null && echo "slapd is installed"
systemctl is-enabled slapd.service 2>/dev/null | grep 'enabled'
systemctl is-active slapd.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_10

check-2.1.10:
	@ID=2.1.10 TITLE='Проверить отсутствие LDAP-сервера slapd' MODE=empty CMD_VAR=CMD_2_1_10 PAT_VAR=PAT_2_1_10 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.11 — Проверить отсутствие серверов IMAP и POP3
define CMD_2_1_11
dpkg-query -s dovecot-imapd &>/dev/null && echo "dovecot-imapd is installed"
dpkg-query -s dovecot-pop3d &>/dev/null && echo "dovecot-pop3d is installed"
systemctl is-enabled dovecot.socket dovecot.service 2>/dev/null | grep 'enabled'
systemctl is-active dovecot.socket dovecot.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_11

check-2.1.11:
	@ID=2.1.11 TITLE='Проверить отсутствие серверов IMAP и POP3' MODE=empty CMD_VAR=CMD_2_1_11 PAT_VAR=PAT_2_1_11 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.12 — Проверить отсутствие NFS-сервера
define CMD_2_1_12
dpkg-query -s nfs-kernel-server &>/dev/null && echo "nfs-kernel-server is installed"
systemctl is-enabled nfs-server.service 2>/dev/null | grep 'enabled'
systemctl is-active nfs-server.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_12

check-2.1.12:
	@ID=2.1.12 TITLE='Проверить отсутствие NFS-сервера' MODE=empty CMD_VAR=CMD_2_1_12 PAT_VAR=PAT_2_1_12 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.13 — Проверить отсутствие NIS-сервера ypserv
define CMD_2_1_13
dpkg-query -s ypserv &>/dev/null && echo "ypserv is installed"
systemctl is-enabled ypserv.service 2>/dev/null | grep 'enabled'
systemctl is-active ypserv.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_13

check-2.1.13:
	@ID=2.1.13 TITLE='Проверить отсутствие NIS-сервера ypserv' MODE=empty CMD_VAR=CMD_2_1_13 PAT_VAR=PAT_2_1_13 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.14 — Проверить отсутствие сервера печати CUPS
define CMD_2_1_14
dpkg-query -s cups &>/dev/null && echo "cups is installed"
systemctl is-enabled cups.socket cups.service 2>/dev/null | grep 'enabled'
systemctl is-active cups.socket cups.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_14

check-2.1.14:
	@ID=2.1.14 TITLE='Проверить отсутствие сервера печати CUPS' MODE=empty CMD_VAR=CMD_2_1_14 PAT_VAR=PAT_2_1_14 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.15 — Проверить отсутствие rpcbind и его служб
define CMD_2_1_15
dpkg-query -s rpcbind &>/dev/null && echo "rpcbind is installed"
systemctl is-enabled rpcbind.socket rpcbind.service 2>/dev/null | grep 'enabled'
systemctl is-active rpcbind.socket rpcbind.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_15

check-2.1.15:
	@ID=2.1.15 TITLE='Проверить отсутствие rpcbind и его служб' MODE=empty CMD_VAR=CMD_2_1_15 PAT_VAR=PAT_2_1_15 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.16 — Проверить отсутствие rsync-сервера
define CMD_2_1_16
dpkg-query -s rsync &>/dev/null && echo "rsync is installed"
systemctl is-enabled rsync.service 2>/dev/null | grep 'enabled'
systemctl is-active rsync.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_16

check-2.1.16:
	@ID=2.1.16 TITLE='Проверить отсутствие rsync-сервера' MODE=empty CMD_VAR=CMD_2_1_16 PAT_VAR=PAT_2_1_16 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.17 — Проверить отсутствие файлового сервера Samba
define CMD_2_1_17
dpkg-query -s samba &>/dev/null && echo "samba is installed"
systemctl is-enabled smbd.service 2>/dev/null | grep 'enabled'
systemctl is-active smbd.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_17

check-2.1.17:
	@ID=2.1.17 TITLE='Проверить отсутствие файлового сервера Samba' MODE=empty CMD_VAR=CMD_2_1_17 PAT_VAR=PAT_2_1_17 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.18 — Проверить отсутствие SNMP-сервера snmpd
define CMD_2_1_18
dpkg-query -s snmpd &>/dev/null && echo "snmpd is installed"
systemctl is-enabled snmpd.service 2>/dev/null | grep 'enabled'
systemctl is-active snmpd.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_18

check-2.1.18:
	@ID=2.1.18 TITLE='Проверить отсутствие SNMP-сервера snmpd' MODE=empty CMD_VAR=CMD_2_1_18 PAT_VAR=PAT_2_1_18 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.19 — Проверить отсутствие telnet-сервера
define CMD_2_1_19
dpkg-query -l | awk '{print $$2}' | grep -Pio -- '^telnetd|^telnetd-ssl' &>/dev/null && echo "telnetd is installed"
systemctl is-enabled inetutils-inetd.service 2>/dev/null | grep 'enabled'
systemctl is-active inetutils-inetd.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_19

check-2.1.19:
	@ID=2.1.19 TITLE='Проверить отсутствие telnet-сервера' MODE=empty CMD_VAR=CMD_2_1_19 PAT_VAR=PAT_2_1_19 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.20 — Проверить отсутствие TFTP-сервера tftpd-hpa
define CMD_2_1_20
dpkg-query -s tftpd-hpa &>/dev/null && echo "tftpd-hpa is installed"
systemctl is-enabled tftpd-hpa.service 2>/dev/null | grep 'enabled'
systemctl is-active tftpd-hpa.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_20

check-2.1.20:
	@ID=2.1.20 TITLE='Проверить отсутствие TFTP-сервера tftpd-hpa' MODE=empty CMD_VAR=CMD_2_1_20 PAT_VAR=PAT_2_1_20 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.21 — Проверить отсутствие прокси-сервера squid
define CMD_2_1_21
dpkg-query -s squid &>/dev/null && echo "squid is installed"
systemctl is-enabled squid.service 2>/dev/null | grep 'enabled'
systemctl is-active squid.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_21

check-2.1.21:
	@ID=2.1.21 TITLE='Проверить отсутствие прокси-сервера squid' MODE=empty CMD_VAR=CMD_2_1_21 PAT_VAR=PAT_2_1_21 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.22 — Проверить отсутствие супердемона xinetd
define CMD_2_1_22
dpkg-query -s xinetd &>/dev/null && echo "xinetd is installed"
systemctl is-enabled xinetd.service 2>/dev/null | grep 'enabled'
systemctl is-active xinetd.service 2>/dev/null | grep '^active'
endef
export CMD_2_1_22

check-2.1.22:
	@ID=2.1.22 TITLE='Проверить отсутствие супердемона xinetd' MODE=empty CMD_VAR=CMD_2_1_22 PAT_VAR=PAT_2_1_22 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.1.23 — Проверить отсутствие X Window Server
define CMD_2_1_23
dpkg-query -s xserver-common &>/dev/null && echo "xserver-common is installed"
endef
export CMD_2_1_23

check-2.1.23:
	@ID=2.1.23 TITLE='Проверить отсутствие X Window Server' MODE=empty CMD_VAR=CMD_2_1_23 PAT_VAR=PAT_2_1_23 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.2.1 — Пакет nis не установлен
define CMD_2_2_1
dpkg-query -s nis &>/dev/null && echo "nis is installed"
endef
export CMD_2_2_1

check-2.2.1:
	@ID=2.2.1 TITLE='Пакет nis не установлен' MODE=empty CMD_VAR=CMD_2_2_1 PAT_VAR=PAT_2_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.2.2 — Пакет rsh-client не установлен
define CMD_2_2_2
dpkg-query -s rsh-client &>/dev/null && echo "rsh-client is installed"
endef
export CMD_2_2_2

check-2.2.2:
	@ID=2.2.2 TITLE='Пакет rsh-client не установлен' MODE=empty CMD_VAR=CMD_2_2_2 PAT_VAR=PAT_2_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.2.3 — Пакет talk не установлен
define CMD_2_2_3
dpkg-query -s talk &>/dev/null && echo "talk is installed"
endef
export CMD_2_2_3

check-2.2.3:
	@ID=2.2.3 TITLE='Пакет talk не установлен' MODE=empty CMD_VAR=CMD_2_2_3 PAT_VAR=PAT_2_2_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.2.4 — Пакеты telnet и inetutils-telnet не установлены
define CMD_2_2_4
dpkg-query -s telnet &>/dev/null && echo "telnet package is installed"
dpkg-query -s inetutils-telnet &>/dev/null && echo "inetutils-telnet package is installed"
endef
export CMD_2_2_4

check-2.2.4:
	@ID=2.2.4 TITLE='Пакеты telnet и inetutils-telnet не установлены' MODE=empty CMD_VAR=CMD_2_2_4 PAT_VAR=PAT_2_2_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.2.5 — Пакет ldap-utils не установлен
define CMD_2_2_5
dpkg-query -s ldap-utils &>/dev/null && echo "ldap-utils is installed"
endef
export CMD_2_2_5

check-2.2.5:
	@ID=2.2.5 TITLE='Пакет ldap-utils не установлен' MODE=empty CMD_VAR=CMD_2_2_5 PAT_VAR=PAT_2_2_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.2.6 — Пакеты ftp и tnftp не установлены
define CMD_2_2_6
dpkg-query -l | awk '{print $$2}' 2>&1 | grep -Pqs -- '^(ftp|tnftp)' && echo "ftp is installed"
endef
export CMD_2_2_6

check-2.2.6:
	@ID=2.2.6 TITLE='Пакеты ftp и tnftp не установлены' MODE=empty CMD_VAR=CMD_2_2_6 PAT_VAR=PAT_2_2_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.3.1.1 — Один демон синхронизации времени
define CMD_2_3_1_1
systemctl is-enabled systemd-timesyncd.service
systemctl is-active systemd-timesyncd.service
systemctl is-enabled chrony.service
systemctl is-active chrony.service
endef
export CMD_2_3_1_1

check-2.3.1.1:
	@ID=2.3.1.1 TITLE='Один демон синхронизации времени' MODE=self CMD_VAR=CMD_2_3_1_1 PAT_VAR=PAT_2_3_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.3.2.1 — Настроен авторизованный NTP-сервер timesyncd
define CMD_2_3_2_1
systemd-analyze cat-config /etc/systemd/timesyncd.conf | grep -E '^\s*(NTP|FallbackNTP)='
endef
export CMD_2_3_2_1

define PAT_2_3_2_1
(^|[[:space:]])(NTP|FallbackNTP)=[0-9A-Za-z]
!pool\.ntp\.org
endef
export PAT_2_3_2_1

check-2.3.2.1:
	@ID=2.3.2.1 TITLE='Настроен авторизованный NTP-сервер timesyncd' MODE=match CMD_VAR=CMD_2_3_2_1 PAT_VAR=PAT_2_3_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.3.2.2 — Служба systemd-timesyncd включена и активна
define CMD_2_3_2_2
systemctl is-enabled systemd-timesyncd.service
systemctl is-active systemd-timesyncd.service
endef
export CMD_2_3_2_2

define PAT_2_3_2_2
^enabled[[:space:]]+active$$
endef
export PAT_2_3_2_2

check-2.3.2.2:
	@ID=2.3.2.2 TITLE='Служба systemd-timesyncd включена и активна' MODE=match CMD_VAR=CMD_2_3_2_2 PAT_VAR=PAT_2_3_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.3.3.1 — Chrony настроен на авторизованный сервер времени
define CMD_2_3_3_1
grep -RE '^\s*(server|pool)\s+' /etc/chrony/chrony.conf /etc/chrony/conf.d /etc/chrony/sources.d 2>/dev/null
endef
export CMD_2_3_3_1

define PAT_2_3_3_1
(^|[[:space:]:])(server|pool)[[:space:]]+[0-9a-z]
endef
export PAT_2_3_3_1

check-2.3.3.1:
	@ID=2.3.3.1 TITLE='Chrony настроен на авторизованный сервер времени' MODE=match CMD_VAR=CMD_2_3_3_1 PAT_VAR=PAT_2_3_3_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.3.3.2 — Chronyd работает под пользователем _chrony
define CMD_2_3_3_2
ps -ef | awk '(/[c]hronyd/ && $$1!="_chrony") { print $$1 }'
endef
export CMD_2_3_3_2

check-2.3.3.2:
	@ID=2.3.3.2 TITLE='Chronyd работает под пользователем _chrony' MODE=empty CMD_VAR=CMD_2_3_3_2 PAT_VAR=PAT_2_3_3_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.3.3.3 — Служба chrony включена и активна
define CMD_2_3_3_3
systemctl is-enabled chrony.service
systemctl is-active chrony.service
endef
export CMD_2_3_3_3

define PAT_2_3_3_3
^enabled[[:space:]]+active$$
endef
export PAT_2_3_3_3

check-2.3.3.3:
	@ID=2.3.3.3 TITLE='Служба chrony включена и активна' MODE=match CMD_VAR=CMD_2_3_3_3 PAT_VAR=PAT_2_3_3_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.4.1.1 — Служба cron включена и активна
define CMD_2_4_1_1
systemctl list-unit-files | awk '$$1~/^crond?\.service/{print $$2}'
systemctl list-units | awk '$$1~/^crond?\.service/{print $$3}'
endef
export CMD_2_4_1_1

define PAT_2_4_1_1
^enabled[[:space:]]+active$$
endef
export PAT_2_4_1_1

check-2.4.1.1:
	@ID=2.4.1.1 TITLE='Служба cron включена и активна' MODE=match CMD_VAR=CMD_2_4_1_1 PAT_VAR=PAT_2_4_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.4.1.2 — Права доступа к /etc/crontab
define CMD_2_4_1_2
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/crontab
endef
export CMD_2_4_1_2

define PAT_2_4_1_2
Access:[[:space:]]*\(600/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
endef
export PAT_2_4_1_2

check-2.4.1.2:
	@ID=2.4.1.2 TITLE='Права доступа к /etc/crontab' MODE=match CMD_VAR=CMD_2_4_1_2 PAT_VAR=PAT_2_4_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.4.1.3 — Права доступа к /etc/cron.hourly
define CMD_2_4_1_3
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.hourly/
endef
export CMD_2_4_1_3

define PAT_2_4_1_3
Access:[[:space:]]*\(700/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
endef
export PAT_2_4_1_3

check-2.4.1.3:
	@ID=2.4.1.3 TITLE='Права доступа к /etc/cron.hourly' MODE=match CMD_VAR=CMD_2_4_1_3 PAT_VAR=PAT_2_4_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.4.1.4 — Права доступа к /etc/cron.daily
define CMD_2_4_1_4
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.daily/
endef
export CMD_2_4_1_4

define PAT_2_4_1_4
Access:[[:space:]]*\(700/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
endef
export PAT_2_4_1_4

check-2.4.1.4:
	@ID=2.4.1.4 TITLE='Права доступа к /etc/cron.daily' MODE=match CMD_VAR=CMD_2_4_1_4 PAT_VAR=PAT_2_4_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.4.1.5 — Права доступа к /etc/cron.weekly
define CMD_2_4_1_5
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.weekly/
endef
export CMD_2_4_1_5

define PAT_2_4_1_5
Access:[[:space:]]*\(700/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
endef
export PAT_2_4_1_5

check-2.4.1.5:
	@ID=2.4.1.5 TITLE='Права доступа к /etc/cron.weekly' MODE=match CMD_VAR=CMD_2_4_1_5 PAT_VAR=PAT_2_4_1_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.4.1.6 — Права доступа к /etc/cron.monthly
define CMD_2_4_1_6
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.monthly/
endef
export CMD_2_4_1_6

define PAT_2_4_1_6
Access:[[:space:]]*\(700/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
endef
export PAT_2_4_1_6

check-2.4.1.6:
	@ID=2.4.1.6 TITLE='Права доступа к /etc/cron.monthly' MODE=match CMD_VAR=CMD_2_4_1_6 PAT_VAR=PAT_2_4_1_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.4.1.7 — Права доступа к /etc/cron.yearly
define CMD_2_4_1_7
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.yearly/ 2>/dev/null
endef
export CMD_2_4_1_7

check-2.4.1.7:
	@ID=2.4.1.7 TITLE='Права доступа к /etc/cron.yearly' MODE=empty CMD_VAR=CMD_2_4_1_7 PAT_VAR=PAT_2_4_1_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.4.1.8 — Права доступа к /etc/cron.d
define CMD_2_4_1_8
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.d/
endef
export CMD_2_4_1_8

define PAT_2_4_1_8
Access:[[:space:]]*\(700/
Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)
endef
export PAT_2_4_1_8

check-2.4.1.8:
	@ID=2.4.1.8 TITLE='Права доступа к /etc/cron.d' MODE=match CMD_VAR=CMD_2_4_1_8 PAT_VAR=PAT_2_4_1_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.4.1.9 — Права доступа к cron.allow и cron.deny
define CMD_2_4_1_9
stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/cron.allow
[ -e "/etc/cron.deny" ] && stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/cron.deny
endef
export CMD_2_4_1_9

define PAT_2_4_1_9
^Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|crontab)\)([[:space:]]+Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|crontab)\))?$$
endef
export PAT_2_4_1_9

check-2.4.1.9:
	@ID=2.4.1.9 TITLE='Права доступа к cron.allow и cron.deny' MODE=match CMD_VAR=CMD_2_4_1_9 PAT_VAR=PAT_2_4_1_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 2.4.2.1 — Права доступа к at.allow и at.deny
define CMD_2_4_2_1
stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/at.allow
[ -e "/etc/at.deny" ] && stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/at.deny
endef
export CMD_2_4_2_1

define PAT_2_4_2_1
^Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|daemon)\)([[:space:]]+Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|daemon)\))?$$
endef
export PAT_2_4_2_1

check-2.4.2.1:
	@ID=2.4.2.1 TITLE='Права доступа к at.allow и at.deny' MODE=match CMD_VAR=CMD_2_4_2_1 PAT_VAR=PAT_2_4_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run
```

## Раздел 3 CIS — Network

Файл: `Makefile.3-network` · отчёт: `reports/3-network.md`

```makefile
# Makefile.3-network
# Раздел 3 CIS — Network
# Сгенерировано из [[Чек-лист аудита Ubuntu 24.04 (CIS)]]
# Запуск: make -f Makefile.3-network report

include audit.mk

TABLE_ID := 3
TABLE_TITLE := 3 Network
REPORT := reports/3-network.md

CHECKS := \
  check-3.1.1 \
  check-3.1.2 \
  check-3.1.3 \
  check-3.2.1 \
  check-3.2.2 \
  check-3.2.3 \
  check-3.2.4 \
  check-3.2.5 \
  check-3.2.6 \
  check-3.3.1.1 \
  check-3.3.1.2 \
  check-3.3.1.3 \
  check-3.3.1.4 \
  check-3.3.1.5 \
  check-3.3.1.6 \
  check-3.3.1.7 \
  check-3.3.1.8 \
  check-3.3.1.9 \
  check-3.3.1.10 \
  check-3.3.1.11 \
  check-3.3.1.12 \
  check-3.3.1.13 \
  check-3.3.1.14 \
  check-3.3.1.15 \
  check-3.3.1.16 \
  check-3.3.1.17 \
  check-3.3.1.18 \
  check-3.3.2.1 \
  check-3.3.2.2 \
  check-3.3.2.3 \
  check-3.3.2.4 \
  check-3.3.2.5 \
  check-3.3.2.6 \
  check-3.3.2.7 \
  check-3.3.2.8

# 3.1.1 — Определить статус IPv6 в системе
define CMD_3_1_1
grep -P '^\h*0\b' /sys/module/ipv6/parameters/disable
sysctl net.ipv6.conf.all.disable_ipv6 net.ipv6.conf.default.disable_ipv6
endef
export CMD_3_1_1

define PAT_3_1_1
net\.ipv6\.conf\.all\.disable_ipv6[[:space:]]*=[[:space:]]*0([[:space:]]|$$)
net\.ipv6\.conf\.default\.disable_ipv6[[:space:]]*=[[:space:]]*0([[:space:]]|$$)
endef
export PAT_3_1_1

check-3.1.1:
	@ID=3.1.1 TITLE='Определить статус IPv6 в системе' MODE=match CMD_VAR=CMD_3_1_1 PAT_VAR=PAT_3_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.1.2 — Отсутствие активных Wi-Fi интерфейсов
define CMD_3_1_2
find /sys/class/net/*/ -type d -name wireless
l_dname=$$(find /sys/class/net/*/ -type d -name wireless -exec dirname {} \; | xargs -r -I{} readlink -f {}/device/driver/module | xargs -r -n1 basename | sort -u)
for m in $$l_dname; do echo "module $$m"; lsmod | grep "$$m"; modprobe -n -v "$$m"; modprobe --showconfig | grep -P "^\h*blacklist\h+$$m\b"; done
endef
export CMD_3_1_2

check-3.1.2:
	@ID=3.1.2 TITLE='Отсутствие активных Wi-Fi интерфейсов' MODE=empty CMD_VAR=CMD_3_1_2 PAT_VAR=PAT_3_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.1.3 — Отключение Bluetooth и пакета bluez
define CMD_3_1_3
dpkg-query -s bluez &>/dev/null && echo "bluez is installed"
systemctl is-enabled bluetooth.service 2>/dev/null | grep 'enabled'
systemctl is-active bluetooth.service 2>/dev/null | grep '^active'
endef
export CMD_3_1_3

check-3.1.3:
	@ID=3.1.3 TITLE='Отключение Bluetooth и пакета bluez' MODE=empty CMD_VAR=CMD_3_1_3 PAT_VAR=PAT_3_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.2.1 — Запрет загрузки модуля atm
define CMD_3_2_1
ls -d /usr/lib/modules/*/kernel/net/atm /lib/modules/*/kernel/net/atm 2>/dev/null
lsmod | grep -w atm
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+atm\b'
endef
export CMD_3_2_1

define PAT_3_2_1
!atm[[:space:]]+[0-9]+[[:space:]]+[0-9]+
blacklist[[:space:]]+atm([[:space:]]|$$)
install[[:space:]]+atm[[:space:]]+/bin/(false|true)
endef
export PAT_3_2_1

check-3.2.1:
	@ID=3.2.1 TITLE='Запрет загрузки модуля atm' MODE=match CMD_VAR=CMD_3_2_1 PAT_VAR=PAT_3_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.2.2 — Запрет загрузки модуля can
define CMD_3_2_2
ls -d /usr/lib/modules/*/kernel/net/can /lib/modules/*/kernel/net/can 2>/dev/null
lsmod | grep -w can
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+can\b'
endef
export CMD_3_2_2

define PAT_3_2_2
!can[[:space:]]+[0-9]+[[:space:]]+[0-9]+
blacklist[[:space:]]+can([[:space:]]|$$)
install[[:space:]]+can[[:space:]]+/bin/(false|true)
endef
export PAT_3_2_2

check-3.2.2:
	@ID=3.2.2 TITLE='Запрет загрузки модуля can' MODE=match CMD_VAR=CMD_3_2_2 PAT_VAR=PAT_3_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.2.3 — Запрет загрузки модуля dccp
define CMD_3_2_3
ls -d /usr/lib/modules/*/kernel/net/dccp /lib/modules/*/kernel/net/dccp 2>/dev/null
lsmod | grep -w dccp
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+dccp\b'
endef
export CMD_3_2_3

define PAT_3_2_3
!dccp[[:space:]]+[0-9]+[[:space:]]+[0-9]+
blacklist[[:space:]]+dccp([[:space:]]|$$)
install[[:space:]]+dccp[[:space:]]+/bin/(false|true)
endef
export PAT_3_2_3

check-3.2.3:
	@ID=3.2.3 TITLE='Запрет загрузки модуля dccp' MODE=match CMD_VAR=CMD_3_2_3 PAT_VAR=PAT_3_2_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.2.4 — Запрет загрузки модуля rds
define CMD_3_2_4
ls -d /usr/lib/modules/*/kernel/net/rds /lib/modules/*/kernel/net/rds 2>/dev/null
lsmod | grep -w rds
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+rds\b'
endef
export CMD_3_2_4

define PAT_3_2_4
!rds[[:space:]]+[0-9]+[[:space:]]+[0-9]+
blacklist[[:space:]]+rds([[:space:]]|$$)
install[[:space:]]+rds[[:space:]]+/bin/(false|true)
endef
export PAT_3_2_4

check-3.2.4:
	@ID=3.2.4 TITLE='Запрет загрузки модуля rds' MODE=match CMD_VAR=CMD_3_2_4 PAT_VAR=PAT_3_2_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.2.5 — Запрет загрузки модуля sctp
define CMD_3_2_5
ls -d /usr/lib/modules/*/kernel/net/sctp /lib/modules/*/kernel/net/sctp 2>/dev/null
lsmod | grep -w sctp
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+sctp\b'
endef
export CMD_3_2_5

define PAT_3_2_5
!sctp[[:space:]]+[0-9]+[[:space:]]+[0-9]+
blacklist[[:space:]]+sctp([[:space:]]|$$)
install[[:space:]]+sctp[[:space:]]+/bin/(false|true)
endef
export PAT_3_2_5

check-3.2.5:
	@ID=3.2.5 TITLE='Запрет загрузки модуля sctp' MODE=match CMD_VAR=CMD_3_2_5 PAT_VAR=PAT_3_2_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.2.6 — Запрет загрузки модуля tipc
define CMD_3_2_6
ls -d /usr/lib/modules/*/kernel/net/tipc /lib/modules/*/kernel/net/tipc 2>/dev/null
lsmod | grep -w tipc
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+tipc\b'
endef
export CMD_3_2_6

define PAT_3_2_6
!tipc[[:space:]]+[0-9]+[[:space:]]+[0-9]+
blacklist[[:space:]]+tipc([[:space:]]|$$)
install[[:space:]]+tipc[[:space:]]+/bin/(false|true)
endef
export PAT_3_2_6

check-3.2.6:
	@ID=3.2.6 TITLE='Запрет загрузки модуля tipc' MODE=match CMD_VAR=CMD_3_2_6 PAT_VAR=PAT_3_2_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.1 — Запрет IPv4-маршрутизации между интерфейсами
define CMD_3_3_1_1
sysctl net.ipv4.ip_forward
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.ip_forward[[:space:]]*='
endef
export CMD_3_3_1_1

define PAT_3_3_1_1
^net\.ipv4\.ip_forward[[:space:]]*=[[:space:]]*0([^0-9]|$$).*net\.ipv4\.ip_forward[[:space:]]*=[[:space:]]*0([^0-9]|$$)
endef
export PAT_3_3_1_1

check-3.3.1.1:
	@ID=3.3.1.1 TITLE='Запрет IPv4-маршрутизации между интерфейсами' MODE=match CMD_VAR=CMD_3_3_1_1 PAT_VAR=PAT_3_3_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.2 — Запрет forwarding для всех IPv4-интерфейсов
define CMD_3_3_1_2
sysctl net.ipv4.conf.all.forwarding
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.forwarding[[:space:]]*='
endef
export CMD_3_3_1_2

define PAT_3_3_1_2
^net\.ipv4\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$$).*net\.ipv4\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$$)
endef
export PAT_3_3_1_2

check-3.3.1.2:
	@ID=3.3.1.2 TITLE='Запрет forwarding для всех IPv4-интерфейсов' MODE=match CMD_VAR=CMD_3_3_1_2 PAT_VAR=PAT_3_3_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.3 — Запрет forwarding для новых IPv4-интерфейсов
define CMD_3_3_1_3
sysctl net.ipv4.conf.default.forwarding
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.forwarding[[:space:]]*='
endef
export CMD_3_3_1_3

define PAT_3_3_1_3
^net\.ipv4\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$$).*net\.ipv4\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$$)
endef
export PAT_3_3_1_3

check-3.3.1.3:
	@ID=3.3.1.3 TITLE='Запрет forwarding для новых IPv4-интерфейсов' MODE=match CMD_VAR=CMD_3_3_1_3 PAT_VAR=PAT_3_3_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.4 — Запрет отправки ICMP redirect со всех интерфейсов
define CMD_3_3_1_4
sysctl net.ipv4.conf.all.send_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.send_redirects[[:space:]]*='
endef
export CMD_3_3_1_4

define PAT_3_3_1_4
^net\.ipv4\.conf\.all\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$).*net\.ipv4\.conf\.all\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$)
endef
export PAT_3_3_1_4

check-3.3.1.4:
	@ID=3.3.1.4 TITLE='Запрет отправки ICMP redirect со всех интерфейсов' MODE=match CMD_VAR=CMD_3_3_1_4 PAT_VAR=PAT_3_3_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.5 — Запрет отправки ICMP redirect с новых интерфейсов
define CMD_3_3_1_5
sysctl net.ipv4.conf.default.send_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.send_redirects[[:space:]]*='
endef
export CMD_3_3_1_5

define PAT_3_3_1_5
^net\.ipv4\.conf\.default\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$).*net\.ipv4\.conf\.default\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$)
endef
export PAT_3_3_1_5

check-3.3.1.5:
	@ID=3.3.1.5 TITLE='Запрет отправки ICMP redirect с новых интерфейсов' MODE=match CMD_VAR=CMD_3_3_1_5 PAT_VAR=PAT_3_3_1_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.6 — Игнорирование некорректных ICMP-ответов
define CMD_3_3_1_6
sysctl net.ipv4.icmp_ignore_bogus_error_responses
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.icmp_ignore_bogus_error_responses[[:space:]]*='
endef
export CMD_3_3_1_6

define PAT_3_3_1_6
^net\.ipv4\.icmp_ignore_bogus_error_responses[[:space:]]*=[[:space:]]*1([^0-9]|$$).*net\.ipv4\.icmp_ignore_bogus_error_responses[[:space:]]*=[[:space:]]*1([^0-9]|$$)
endef
export PAT_3_3_1_6

check-3.3.1.6:
	@ID=3.3.1.6 TITLE='Игнорирование некорректных ICMP-ответов' MODE=match CMD_VAR=CMD_3_3_1_6 PAT_VAR=PAT_3_3_1_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.7 — Игнорирование широковещательных ICMP echo-запросов
define CMD_3_3_1_7
sysctl net.ipv4.icmp_echo_ignore_broadcasts
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.icmp_echo_ignore_broadcasts[[:space:]]*='
endef
export CMD_3_3_1_7

define PAT_3_3_1_7
^net\.ipv4\.icmp_echo_ignore_broadcasts[[:space:]]*=[[:space:]]*1([^0-9]|$$).*net\.ipv4\.icmp_echo_ignore_broadcasts[[:space:]]*=[[:space:]]*1([^0-9]|$$)
endef
export PAT_3_3_1_7

check-3.3.1.7:
	@ID=3.3.1.7 TITLE='Игнорирование широковещательных ICMP echo-запросов' MODE=match CMD_VAR=CMD_3_3_1_7 PAT_VAR=PAT_3_3_1_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.8 — Запрет приёма ICMP redirect на всех интерфейсах
define CMD_3_3_1_8
sysctl net.ipv4.conf.all.accept_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.accept_redirects[[:space:]]*='
endef
export CMD_3_3_1_8

define PAT_3_3_1_8
^net\.ipv4\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$).*net\.ipv4\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$)
endef
export PAT_3_3_1_8

check-3.3.1.8:
	@ID=3.3.1.8 TITLE='Запрет приёма ICMP redirect на всех интерфейсах' MODE=match CMD_VAR=CMD_3_3_1_8 PAT_VAR=PAT_3_3_1_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.9 — Запрет приёма ICMP redirect на новых интерфейсах
define CMD_3_3_1_9
sysctl net.ipv4.conf.default.accept_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.accept_redirects[[:space:]]*='
endef
export CMD_3_3_1_9

define PAT_3_3_1_9
^net\.ipv4\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$).*net\.ipv4\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$)
endef
export PAT_3_3_1_9

check-3.3.1.9:
	@ID=3.3.1.9 TITLE='Запрет приёма ICMP redirect на новых интерфейсах' MODE=match CMD_VAR=CMD_3_3_1_9 PAT_VAR=PAT_3_3_1_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.10 — Запрет доверенных ICMP redirect на всех интерфейсах
define CMD_3_3_1_10
sysctl net.ipv4.conf.all.secure_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.secure_redirects[[:space:]]*='
endef
export CMD_3_3_1_10

define PAT_3_3_1_10
^net\.ipv4\.conf\.all\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$).*net\.ipv4\.conf\.all\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$)
endef
export PAT_3_3_1_10

check-3.3.1.10:
	@ID=3.3.1.10 TITLE='Запрет доверенных ICMP redirect на всех интерфейсах' MODE=match CMD_VAR=CMD_3_3_1_10 PAT_VAR=PAT_3_3_1_10 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.11 — Запрет доверенных ICMP redirect на новых интерфейсах
define CMD_3_3_1_11
sysctl net.ipv4.conf.default.secure_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.secure_redirects[[:space:]]*='
endef
export CMD_3_3_1_11

define PAT_3_3_1_11
^net\.ipv4\.conf\.default\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$).*net\.ipv4\.conf\.default\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$$)
endef
export PAT_3_3_1_11

check-3.3.1.11:
	@ID=3.3.1.11 TITLE='Запрет доверенных ICMP redirect на новых интерфейсах' MODE=match CMD_VAR=CMD_3_3_1_11 PAT_VAR=PAT_3_3_1_11 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.12 — Включение обратной фильтрации маршрута на всех интерфейсах
define CMD_3_3_1_12
sysctl net.ipv4.conf.all.rp_filter
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.rp_filter[[:space:]]*='
endef
export CMD_3_3_1_12

define PAT_3_3_1_12
^net\.ipv4\.conf\.all\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$$).*net\.ipv4\.conf\.all\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$$)
endef
export PAT_3_3_1_12

check-3.3.1.12:
	@ID=3.3.1.12 TITLE='Включение обратной фильтрации маршрута на всех интерфейсах' MODE=match CMD_VAR=CMD_3_3_1_12 PAT_VAR=PAT_3_3_1_12 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.13 — Включение обратной фильтрации маршрута для новых интерфейсов
define CMD_3_3_1_13
sysctl net.ipv4.conf.default.rp_filter
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.rp_filter[[:space:]]*='
endef
export CMD_3_3_1_13

define PAT_3_3_1_13
^net\.ipv4\.conf\.default\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$$).*net\.ipv4\.conf\.default\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$$)
endef
export PAT_3_3_1_13

check-3.3.1.13:
	@ID=3.3.1.13 TITLE='Включение обратной фильтрации маршрута для новых интерфейсов' MODE=match CMD_VAR=CMD_3_3_1_13 PAT_VAR=PAT_3_3_1_13 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.14 — Запрет маршрутизации от источника на всех интерфейсах
define CMD_3_3_1_14
sysctl net.ipv4.conf.all.accept_source_route
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.accept_source_route[[:space:]]*='
endef
export CMD_3_3_1_14

define PAT_3_3_1_14
^net\.ipv4\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]|$$).*net\.ipv4\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]|$$)
endef
export PAT_3_3_1_14

check-3.3.1.14:
	@ID=3.3.1.14 TITLE='Запрет маршрутизации от источника на всех интерфейсах' MODE=match CMD_VAR=CMD_3_3_1_14 PAT_VAR=PAT_3_3_1_14 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.15 — Запрет маршрутизации от источника для новых интерфейсов
define CMD_3_3_1_15
sysctl net.ipv4.conf.default.accept_source_route
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.accept_source_route[[:space:]]*='
endef
export CMD_3_3_1_15

define PAT_3_3_1_15
^net\.ipv4\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]|$$).*net\.ipv4\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]|$$)
endef
export PAT_3_3_1_15

check-3.3.1.15:
	@ID=3.3.1.15 TITLE='Запрет маршрутизации от источника для новых интерфейсов' MODE=match CMD_VAR=CMD_3_3_1_15 PAT_VAR=PAT_3_3_1_15 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.16 — Журналирование martian-пакетов на всех интерфейсах
define CMD_3_3_1_16
sysctl net.ipv4.conf.all.log_martians
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.log_martians[[:space:]]*='
endef
export CMD_3_3_1_16

define PAT_3_3_1_16
^net\.ipv4\.conf\.all\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$$).*net\.ipv4\.conf\.all\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$$)
endef
export PAT_3_3_1_16

check-3.3.1.16:
	@ID=3.3.1.16 TITLE='Журналирование martian-пакетов на всех интерфейсах' MODE=match CMD_VAR=CMD_3_3_1_16 PAT_VAR=PAT_3_3_1_16 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.17 — Журналирование martian-пакетов для новых интерфейсов
define CMD_3_3_1_17
sysctl net.ipv4.conf.default.log_martians
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.log_martians[[:space:]]*='
endef
export CMD_3_3_1_17

define PAT_3_3_1_17
^net\.ipv4\.conf\.default\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$$).*net\.ipv4\.conf\.default\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$$)
endef
export PAT_3_3_1_17

check-3.3.1.17:
	@ID=3.3.1.17 TITLE='Журналирование martian-пакетов для новых интерфейсов' MODE=match CMD_VAR=CMD_3_3_1_17 PAT_VAR=PAT_3_3_1_17 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.1.18 — Включение SYN cookies против SYN-флуда
define CMD_3_3_1_18
sysctl net.ipv4.tcp_syncookies
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.tcp_syncookies[[:space:]]*='
endef
export CMD_3_3_1_18

define PAT_3_3_1_18
^net\.ipv4\.tcp_syncookies[[:space:]]*=[[:space:]]*1([^0-9]|$$).*net\.ipv4\.tcp_syncookies[[:space:]]*=[[:space:]]*1([^0-9]|$$)
endef
export PAT_3_3_1_18

check-3.3.1.18:
	@ID=3.3.1.18 TITLE='Включение SYN cookies против SYN-флуда' MODE=match CMD_VAR=CMD_3_3_1_18 PAT_VAR=PAT_3_3_1_18 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.2.1 — Проверить IPv6 forwarding для всех интерфейсов
define CMD_3_3_2_1
sysctl net.ipv6.conf.all.forwarding
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.all\.forwarding[[:space:]]*='
endef
export CMD_3_3_2_1

define PAT_3_3_2_1
net\.ipv6\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0
!net\.ipv6\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*[1-9]
endef
export PAT_3_3_2_1

check-3.3.2.1:
	@ID=3.3.2.1 TITLE='Проверить IPv6 forwarding для всех интерфейсов' MODE=match CMD_VAR=CMD_3_3_2_1 PAT_VAR=PAT_3_3_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.2.2 — Проверить IPv6 forwarding по умолчанию
define CMD_3_3_2_2
sysctl net.ipv6.conf.default.forwarding
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.default\.forwarding[[:space:]]*='
endef
export CMD_3_3_2_2

define PAT_3_3_2_2
net\.ipv6\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0
!net\.ipv6\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*[1-9]
endef
export PAT_3_3_2_2

check-3.3.2.2:
	@ID=3.3.2.2 TITLE='Проверить IPv6 forwarding по умолчанию' MODE=match CMD_VAR=CMD_3_3_2_2 PAT_VAR=PAT_3_3_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.2.3 — Проверить приём IPv6 redirect-сообщений на всех интерфейсах
define CMD_3_3_2_3
sysctl net.ipv6.conf.all.accept_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*='
endef
export CMD_3_3_2_3

define PAT_3_3_2_3
net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0
!net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*[1-9]
endef
export PAT_3_3_2_3

check-3.3.2.3:
	@ID=3.3.2.3 TITLE='Проверить приём IPv6 redirect-сообщений на всех интерфейсах' MODE=match CMD_VAR=CMD_3_3_2_3 PAT_VAR=PAT_3_3_2_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.2.4 — Проверить приём IPv6 redirect-сообщений по умолчанию
define CMD_3_3_2_4
sysctl net.ipv6.conf.default.accept_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*='
endef
export CMD_3_3_2_4

define PAT_3_3_2_4
net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0
!net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*[1-9]
endef
export PAT_3_3_2_4

check-3.3.2.4:
	@ID=3.3.2.4 TITLE='Проверить приём IPv6 redirect-сообщений по умолчанию' MODE=match CMD_VAR=CMD_3_3_2_4 PAT_VAR=PAT_3_3_2_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.2.5 — Проверить source routing IPv6 на всех интерфейсах
define CMD_3_3_2_5
sysctl net.ipv6.conf.all.accept_source_route
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*='
endef
export CMD_3_3_2_5

define PAT_3_3_2_5
net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0
!net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*[1-9]
endef
export PAT_3_3_2_5

check-3.3.2.5:
	@ID=3.3.2.5 TITLE='Проверить source routing IPv6 на всех интерфейсах' MODE=match CMD_VAR=CMD_3_3_2_5 PAT_VAR=PAT_3_3_2_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.2.6 — Проверить source routing IPv6 по умолчанию
define CMD_3_3_2_6
sysctl net.ipv6.conf.default.accept_source_route
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*='
endef
export CMD_3_3_2_6

define PAT_3_3_2_6
net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0
!net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*[1-9]
endef
export PAT_3_3_2_6

check-3.3.2.6:
	@ID=3.3.2.6 TITLE='Проверить source routing IPv6 по умолчанию' MODE=match CMD_VAR=CMD_3_3_2_6 PAT_VAR=PAT_3_3_2_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.2.7 — Проверить приём IPv6 router advertisements на всех интерфейсах
define CMD_3_3_2_7
sysctl net.ipv6.conf.all.accept_ra
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.all\.accept_ra[[:space:]]*='
endef
export CMD_3_3_2_7

define PAT_3_3_2_7
net\.ipv6\.conf\.all\.accept_ra[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_ra[[:space:]]*=[[:space:]]*0
!net\.ipv6\.conf\.all\.accept_ra[[:space:]]*=[[:space:]]*[1-9]
endef
export PAT_3_3_2_7

check-3.3.2.7:
	@ID=3.3.2.7 TITLE='Проверить приём IPv6 router advertisements на всех интерфейсах' MODE=match CMD_VAR=CMD_3_3_2_7 PAT_VAR=PAT_3_3_2_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 3.3.2.8 — Проверить приём IPv6 router advertisements по умолчанию
define CMD_3_3_2_8
sysctl net.ipv6.conf.default.accept_ra
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.default\.accept_ra[[:space:]]*='
endef
export CMD_3_3_2_8

define PAT_3_3_2_8
net\.ipv6\.conf\.default\.accept_ra[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_ra[[:space:]]*=[[:space:]]*0
!net\.ipv6\.conf\.default\.accept_ra[[:space:]]*=[[:space:]]*[1-9]
endef
export PAT_3_3_2_8

check-3.3.2.8:
	@ID=3.3.2.8 TITLE='Проверить приём IPv6 router advertisements по умолчанию' MODE=match CMD_VAR=CMD_3_3_2_8 PAT_VAR=PAT_3_3_2_8 $(PYTHON) "$(KIT_DIR)audit.py" run
```

## Раздел 4 CIS — Host Based Firewall

Файл: `Makefile.4-firewall` · отчёт: `reports/4-firewall.md`

```makefile
# Makefile.4-firewall
# Раздел 4 CIS — Host Based Firewall
# Сгенерировано из [[Чек-лист аудита Ubuntu 24.04 (CIS)]]
# Запуск: make -f Makefile.4-firewall report

include audit.mk

TABLE_ID := 4
TABLE_TITLE := 4 Host Based Firewall
REPORT := reports/4-firewall.md

CHECKS := \
  check-4.1.1 \
  check-4.1.2 \
  check-4.1.3 \
  check-4.1.4 \
  check-4.1.5

# 4.1.1 — Установлен ли пакет ufw
define CMD_4_1_1
dpkg-query -s ufw &>/dev/null && echo "ufw is installed"
endef
export CMD_4_1_1

define PAT_4_1_1
ufw is installed
endef
export PAT_4_1_1

check-4.1.1:
	@ID=4.1.1 TITLE='Установлен ли пакет ufw' MODE=match CMD_VAR=CMD_4_1_1 PAT_VAR=PAT_4_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 4.1.2 — Служба ufw включена и работает
define CMD_4_1_2
systemctl is-enabled ufw.service
systemctl is-active ufw.service
ufw status
endef
export CMD_4_1_2

define PAT_4_1_2
(^|[[:space:]])enabled([[:space:]]|$$)
(^|[[:space:]])active([[:space:]]|$$)
Status:[[:space:]]+active([[:space:]]|$$)
endef
export PAT_4_1_2

check-4.1.2:
	@ID=4.1.2 TITLE='Служба ufw включена и работает' MODE=match CMD_VAR=CMD_4_1_2 PAT_VAR=PAT_4_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 4.1.3 — Политика UFW для входящего трафика
define CMD_4_1_3
ufw status verbose | awk -F',' '$$1~/Default/ {print $$1}'
endef
export CMD_4_1_3

define PAT_4_1_3
Default:[[:space:]]+(deny|reject)[[:space:]]+\(incoming\)
endef
export PAT_4_1_3

check-4.1.3:
	@ID=4.1.3 TITLE='Политика UFW для входящего трафика' MODE=match CMD_VAR=CMD_4_1_3 PAT_VAR=PAT_4_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 4.1.4 — Политика UFW для исходящего трафика
define CMD_4_1_4
ufw status verbose | awk -F',' '$$1~/Default/ {print $$2}'
endef
export CMD_4_1_4

define PAT_4_1_4
(^|[[:space:]])(deny|reject)[[:space:]]+\(outgoing\)
endef
export PAT_4_1_4

check-4.1.4:
	@ID=4.1.4 TITLE='Политика UFW для исходящего трафика' MODE=match CMD_VAR=CMD_4_1_4 PAT_VAR=PAT_4_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 4.1.5 — Политика UFW для транзитного трафика
define CMD_4_1_5
ufw status verbose | awk -F',' '$$1~/Default/ {print $$3}'
endef
export CMD_4_1_5

define PAT_4_1_5
(^|[[:space:]])(disabled|deny)[[:space:]]+\(routed\)
endef
export PAT_4_1_5

check-4.1.5:
	@ID=4.1.5 TITLE='Политика UFW для транзитного трафика' MODE=match CMD_VAR=CMD_4_1_5 PAT_VAR=PAT_4_1_5 $(PYTHON) "$(KIT_DIR)audit.py" run
```

## Раздел 5 CIS — Access Control

Файл: `Makefile.5-access-control` · отчёт: `reports/5-access-control.md`

```makefile
# Makefile.5-access-control
# Раздел 5 CIS — Access Control
# Сгенерировано из [[Чек-лист аудита Ubuntu 24.04 (CIS)]]
# Запуск: make -f Makefile.5-access-control report

include audit.mk

TABLE_ID := 5
TABLE_TITLE := 5 Access Control
REPORT := reports/5-access-control.md

CHECKS := \
  check-5.1.1 \
  check-5.1.2 \
  check-5.1.3 \
  check-5.1.4 \
  check-5.1.5 \
  check-5.1.6 \
  check-5.1.7 \
  check-5.1.8 \
  check-5.1.9 \
  check-5.1.10 \
  check-5.1.11 \
  check-5.1.12 \
  check-5.1.13 \
  check-5.1.14 \
  check-5.1.15 \
  check-5.1.16 \
  check-5.1.17 \
  check-5.1.18 \
  check-5.1.19 \
  check-5.1.20 \
  check-5.1.21 \
  check-5.1.22 \
  check-5.1.23 \
  check-5.1.24 \
  check-5.2.1 \
  check-5.2.2 \
  check-5.2.3 \
  check-5.2.4 \
  check-5.2.5 \
  check-5.2.6 \
  check-5.2.7 \
  check-5.3.1.1 \
  check-5.3.1.2 \
  check-5.3.1.3 \
  check-5.3.1.4 \
  check-5.3.2.1 \
  check-5.3.2.2 \
  check-5.3.2.3 \
  check-5.3.2.4 \
  check-5.3.3.1.1 \
  check-5.3.3.1.2 \
  check-5.3.3.1.3 \
  check-5.3.3.2.1 \
  check-5.3.3.2.2 \
  check-5.3.3.2.3 \
  check-5.3.3.2.4 \
  check-5.3.3.2.5 \
  check-5.3.3.2.6 \
  check-5.3.3.2.7 \
  check-5.3.3.2.8 \
  check-5.3.3.3.1 \
  check-5.3.3.3.2 \
  check-5.3.3.3.3 \
  check-5.3.3.4.1 \
  check-5.3.3.4.2 \
  check-5.3.3.4.3 \
  check-5.3.3.4.4 \
  check-5.4.1.1 \
  check-5.4.1.2 \
  check-5.4.1.3 \
  check-5.4.1.4 \
  check-5.4.1.5 \
  check-5.4.1.6 \
  check-5.4.2.1 \
  check-5.4.2.2 \
  check-5.4.2.3 \
  check-5.4.2.4 \
  check-5.4.2.5 \
  check-5.4.2.6 \
  check-5.4.2.7 \
  check-5.4.2.8 \
  check-5.4.3.1 \
  check-5.4.3.2 \
  check-5.4.3.3

# 5.1.1 — Права на конфиг SSH и drop-in файлы
define CMD_5_1_1
stat -Lc 'File: "%n" Mode: "%#a"  Owner: "%U" Group: "%G"' /etc/ssh/sshd_config
find /etc/ssh/sshd_config.d/ -xdev -mount -type f -name '*.conf' \( -perm /077 -o ! -user root -o ! -group root \) -exec stat -Lc 'File: "%n" Mode: "%#a"  Owner: "%U" Group: "%G"' {} +
endef
export CMD_5_1_1

define PAT_5_1_1
File:[[:space:]]+"/etc/ssh/sshd_config"[[:space:]]+Mode:[[:space:]]+"0[0-6]00"[[:space:]]+Owner:[[:space:]]+"root"[[:space:]]+Group:[[:space:]]+"root"
!Mode:[[:space:]]+"(0[0-7][1-7][0-7]|0[0-7][0-7][1-7]|[1-7][0-7]{3}|07[0-7]{2})"
!Owner:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])
!Group:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])
endef
export PAT_5_1_1

check-5.1.1:
	@ID=5.1.1 TITLE='Права на конфиг SSH и drop-in файлы' MODE=match CMD_VAR=CMD_5_1_1 PAT_VAR=PAT_5_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.2 — Права на приватные ключи хоста SSH
define CMD_5_1_2
l_sshd_cmd="$$(readlink -e /usr/sbin/sshd || readlink -e /sbin/sshd)"
l_keygen="$$(readlink -e /usr/bin/ssh-keygen || readlink -e /bin/ssh-keygen)"
l_sshd_config="$$(readlink -e /etc/ssh/sshd_config)"
l_sshd_args=(-T)
grep -qiE '^\s*Match\s+(User|Group|Host|LocalAddress|LocalPort|Address)' "$$l_sshd_config" 2>/dev/null && l_sshd_args+=(-C "user=root,host=localhost,addr=127.0.0.1")
mapfile -t l_hostkeys < <("$$l_sshd_cmd" "$${l_sshd_args[@]}" 2>/dev/null | awk '$$1=="hostkey"{print $$2}')
for l_file in "$${l_hostkeys[@]}"; do "$$l_keygen" -lf "$$l_file" &>/dev/null && stat -Lc 'File: "%n" Mode: "%#a" Owner: "%U" Group: "%G"' "$$l_file"; done
endef
export CMD_5_1_2

define PAT_5_1_2
File:[[:space:]]+"[^"]+"[[:space:]]+Mode:[[:space:]]+"0[0-6]00"[[:space:]]+Owner:[[:space:]]+"root"[[:space:]]+Group:[[:space:]]+"root"
!Mode:[[:space:]]+"(0[0-7][1-7][0-7]|0[0-7][0-7][1-7]|[1-7][0-7]{3}|07[0-7]{2})"
!Owner:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])
!Group:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])
endef
export PAT_5_1_2

check-5.1.2:
	@ID=5.1.2 TITLE='Права на приватные ключи хоста SSH' MODE=match CMD_VAR=CMD_5_1_2 PAT_VAR=PAT_5_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.3 — Права на публичные ключи хоста SSH
define CMD_5_1_3
l_sshd_cmd="$$(readlink -e /usr/sbin/sshd || readlink -e /sbin/sshd)"
l_keygen="$$(readlink -e /usr/bin/ssh-keygen || readlink -e /bin/ssh-keygen)"
l_sshd_config="$$(readlink -e /etc/ssh/sshd_config)"
l_sshd_args=(-T)
grep -qiE '^\s*Match\s+(User|Group|Host|LocalAddress|LocalPort|Address)' "$$l_sshd_config" 2>/dev/null && l_sshd_args+=(-C "user=root,host=localhost,addr=127.0.0.1")
mapfile -t l_hostkeys < <("$$l_sshd_cmd" "$${l_sshd_args[@]}" 2>/dev/null | awk '$$1=="hostkey" {print $$2".pub"}' 2>/dev/null)
for l_file in "$${l_hostkeys[@]}"; do "$$l_keygen" -lf "$$l_file" &>/dev/null && stat -Lc 'File: "%n" Mode: "%#a" Owner: "%U" Group: "%G"' "$$l_file"; done
endef
export CMD_5_1_3

define PAT_5_1_3
File:[[:space:]]+"[^"]+\.pub"[[:space:]]+Mode:[[:space:]]+"0[0-6][0-4][0-4]"[[:space:]]+Owner:[[:space:]]+"root"[[:space:]]+Group:[[:space:]]+"root"
!Mode:[[:space:]]+"(0[0-7][5-7][0-7]|0[0-7][0-7][5-7]|[1-7][0-7]{3}|07[0-7]{2})"
!Owner:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])
!Group:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])
endef
export PAT_5_1_3

check-5.1.3:
	@ID=5.1.3 TITLE='Права на публичные ключи хоста SSH' MODE=match CMD_VAR=CMD_5_1_3 PAT_VAR=PAT_5_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.4 — Ограничение доступа к SSH по пользователям
define CMD_5_1_4
sshd -T | grep -Pi -- '^\h*(allow|deny)(users|groups)\h+\H+'
endef
export CMD_5_1_4

define PAT_5_1_4
(allowusers|allowgroups|denyusers|denygroups)[[:space:]]+[^[:space:]]+
endef
export PAT_5_1_4

check-5.1.4:
	@ID=5.1.4 TITLE='Ограничение доступа к SSH по пользователям' MODE=match CMD_VAR=CMD_5_1_4 PAT_VAR=PAT_5_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.5 — Настройка баннера SSH и его содержимое
define CMD_5_1_5
sshd -T | grep -Pi -- '^banner\h+\/\H+'
[ -e "$$(sshd -T | awk '$$1 == "banner" {print $$2}')" ] && cat "$$(sshd -T | awk '$$1 == "banner" {print $$2}')"
endef
export CMD_5_1_5

check-5.1.5:
	@ID=5.1.5 TITLE='Настройка баннера SSH и его содержимое' MODE=manual CMD_VAR=CMD_5_1_5 PAT_VAR=PAT_5_1_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.6 — Отсутствие слабых шифров SSH
define CMD_5_1_6
sshd -T | grep -Pi -- '^ciphers\h+\"?([^#\n\r]+,)?((3des|blowfish|cast128|aes(128|192|256))-cbc|arcfour(128|256)?|rijndael-cbc@lysator\.liu\.se)\b'
sshd -T 2>&1 | awk '($$1=="ciphers" && $$2~/chacha20-poly1305@openssh\.com/){print}'
endef
export CMD_5_1_6

check-5.1.6:
	@ID=5.1.6 TITLE='Отсутствие слабых шифров SSH' MODE=empty CMD_VAR=CMD_5_1_6 PAT_VAR=PAT_5_1_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.7 — Таймауты неактивных SSH-соединений
define CMD_5_1_7
sshd -T | grep -Pi -- '(clientaliveinterval|clientalivecountmax)'
endef
export CMD_5_1_7

define PAT_5_1_7
clientaliveinterval[[:space:]]+[1-9][0-9]*([[:space:]]|$$)
clientalivecountmax[[:space:]]+[1-9][0-9]*([[:space:]]|$$)
endef
export PAT_5_1_7

check-5.1.7:
	@ID=5.1.7 TITLE='Таймауты неактивных SSH-соединений' MODE=match CMD_VAR=CMD_5_1_7 PAT_VAR=PAT_5_1_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.8 — Отключение SSH-форвардинга
define CMD_5_1_8
sshd -T | grep disableforwarding
endef
export CMD_5_1_8

define PAT_5_1_8
disableforwarding[[:space:]]+yes([[:space:]]|$$)
endef
export PAT_5_1_8

check-5.1.8:
	@ID=5.1.8 TITLE='Отключение SSH-форвардинга' MODE=match CMD_VAR=CMD_5_1_8 PAT_VAR=PAT_5_1_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.9 — Отключение GSSAPI-аутентификации SSH
define CMD_5_1_9
sshd -T | grep gssapiauthentication
endef
export CMD_5_1_9

define PAT_5_1_9
gssapiauthentication[[:space:]]+no([[:space:]]|$$)
endef
export PAT_5_1_9

check-5.1.9:
	@ID=5.1.9 TITLE='Отключение GSSAPI-аутентификации SSH' MODE=match CMD_VAR=CMD_5_1_9 PAT_VAR=PAT_5_1_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.10 — Отключение HostbasedAuthentication в SSH
define CMD_5_1_10
sshd -T | grep hostbasedauthentication
endef
export CMD_5_1_10

define PAT_5_1_10
hostbasedauthentication[[:space:]]+no([[:space:]]|$$)
endef
export PAT_5_1_10

check-5.1.10:
	@ID=5.1.10 TITLE='Отключение HostbasedAuthentication в SSH' MODE=match CMD_VAR=CMD_5_1_10 PAT_VAR=PAT_5_1_10 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.11 — Игнорирование .rhosts в SSH
define CMD_5_1_11
sshd -T | grep ignorerhosts
endef
export CMD_5_1_11

define PAT_5_1_11
ignorerhosts[[:space:]]+yes([[:space:]]|$$)
endef
export PAT_5_1_11

check-5.1.11:
	@ID=5.1.11 TITLE='Игнорирование .rhosts в SSH' MODE=match CMD_VAR=CMD_5_1_11 PAT_VAR=PAT_5_1_11 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.12 — Отсутствие слабых алгоритмов обмена ключами
define CMD_5_1_12
sshd -T | grep -Pi -- 'kexalgorithms\h+([^#\n\r]+,)?(diffie-hellman-group1-sha1|diffie-hellman-group14-sha1|diffie-hellman-group-exchange-sha1)\b'
endef
export CMD_5_1_12

check-5.1.12:
	@ID=5.1.12 TITLE='Отсутствие слабых алгоритмов обмена ключами' MODE=empty CMD_VAR=CMD_5_1_12 PAT_VAR=PAT_5_1_12 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.13 — Время ожидания входа LoginGraceTime
define CMD_5_1_13
sshd -T | grep logingracetime
endef
export CMD_5_1_13

define PAT_5_1_13
logingracetime[[:space:]]+([1-9]|[1-5][0-9]|60)([[:space:]]|$$)
endef
export PAT_5_1_13

check-5.1.13:
	@ID=5.1.13 TITLE='Время ожидания входа LoginGraceTime' MODE=match CMD_VAR=CMD_5_1_13 PAT_VAR=PAT_5_1_13 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.14 — Уровень логирования SSH LogLevel
define CMD_5_1_14
sshd -T | grep loglevel
endef
export CMD_5_1_14

define PAT_5_1_14
loglevel[[:space:]]+(verbose|info)([[:space:]]|$$)
endef
export PAT_5_1_14

check-5.1.14:
	@ID=5.1.14 TITLE='Уровень логирования SSH LogLevel' MODE=match CMD_VAR=CMD_5_1_14 PAT_VAR=PAT_5_1_14 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.15 — Отсутствие слабых MAC-алгоритмов SSH
define CMD_5_1_15
sshd -T | grep -Pi -- 'macs\h+([^#\n\r]+,)?(hmac-md5|hmac-md5-96|hmac-ripemd160|hmac-sha1-96|umac-64@openssh\.com|hmac-md5-etm@openssh\.com|hmac-md5-96-etm@openssh\.com|hmac-ripemd160-etm@openssh\.com|hmac-sha1-96-etm@openssh\.com|umac-64-etm@openssh\.com|umac-128-etm@openssh\.com)\b'
endef
export CMD_5_1_15

check-5.1.15:
	@ID=5.1.15 TITLE='Отсутствие слабых MAC-алгоритмов SSH' MODE=empty CMD_VAR=CMD_5_1_15 PAT_VAR=PAT_5_1_15 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.16 — Лимит попыток аутентификации MaxAuthTries
define CMD_5_1_16
sshd -T | grep maxauthtries
endef
export CMD_5_1_16

define PAT_5_1_16
maxauthtries[[:space:]]+[1-4]([[:space:]]|$$)
endef
export PAT_5_1_16

check-5.1.16:
	@ID=5.1.16 TITLE='Лимит попыток аутентификации MaxAuthTries' MODE=match CMD_VAR=CMD_5_1_16 PAT_VAR=PAT_5_1_16 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.17 — Лимит одновременных подключений MaxStartups
define CMD_5_1_17
sshd -T | awk '$$1 ~ /^\s*maxstartups/{split($$2, a, ":");{if(a[1] > 10 || a[2] > 30 || a[3] > 60) print $$0}}'
endef
export CMD_5_1_17

check-5.1.17:
	@ID=5.1.17 TITLE='Лимит одновременных подключений MaxStartups' MODE=empty CMD_VAR=CMD_5_1_17 PAT_VAR=PAT_5_1_17 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.18 — Лимит сессий на соединение MaxSessions
define CMD_5_1_18
sshd -T | grep maxsessions
grep -Psi -- '^\h*MaxSessions\h+\"?(1[1-9]|[2-9][0-9]|[1-9][0-9][0-9]+)\b' /etc/ssh/sshd_config /etc/ssh/sshd_config.d/*.conf
endef
export CMD_5_1_18

define PAT_5_1_18
maxsessions[[:space:]]+([1-9]|10)([[:space:]]|$$)
!maxsessions[[:space:]]+(1[1-9]|[2-9][0-9]|[1-9][0-9][0-9]+)
endef
export PAT_5_1_18

check-5.1.18:
	@ID=5.1.18 TITLE='Лимит сессий на соединение MaxSessions' MODE=match CMD_VAR=CMD_5_1_18 PAT_VAR=PAT_5_1_18 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.19 — Запрет входа с пустым паролем
define CMD_5_1_19
sshd -T | grep permitemptypasswords
endef
export CMD_5_1_19

define PAT_5_1_19
permitemptypasswords[[:space:]]+no([[:space:]]|$$)
endef
export PAT_5_1_19

check-5.1.19:
	@ID=5.1.19 TITLE='Запрет входа с пустым паролем' MODE=match CMD_VAR=CMD_5_1_19 PAT_VAR=PAT_5_1_19 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.20 — Запрет прямого входа root по SSH
define CMD_5_1_20
sshd -T | grep permitrootlogin
endef
export CMD_5_1_20

define PAT_5_1_20
permitrootlogin[[:space:]]+no([[:space:]]|$$)
endef
export PAT_5_1_20

check-5.1.20:
	@ID=5.1.20 TITLE='Запрет прямого входа root по SSH' MODE=match CMD_VAR=CMD_5_1_20 PAT_VAR=PAT_5_1_20 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.21 — Отключение PermitUserEnvironment в SSH
define CMD_5_1_21
sshd -T | grep permituserenvironment
endef
export CMD_5_1_21

define PAT_5_1_21
permituserenvironment[[:space:]]+no([[:space:]]|$$)
endef
export PAT_5_1_21

check-5.1.21:
	@ID=5.1.21 TITLE='Отключение PermitUserEnvironment в SSH' MODE=match CMD_VAR=CMD_5_1_21 PAT_VAR=PAT_5_1_21 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.22 — Включение UsePAM в SSH
define CMD_5_1_22
sshd -T | grep usepam
endef
export CMD_5_1_22

define PAT_5_1_22
usepam[[:space:]]+yes([[:space:]]|$$)
endef
export PAT_5_1_22

check-5.1.22:
	@ID=5.1.22 TITLE='Включение UsePAM в SSH' MODE=match CMD_VAR=CMD_5_1_22 PAT_VAR=PAT_5_1_22 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.23 — Постквантовые алгоритмы обмена ключами SSH
define CMD_5_1_23
"$$(readlink -e /usr/sbin/sshd || readlink -e /sbin/sshd)" -V 2>&1 | grep -Psio 'openssh_\d+\.\d+' | awk -F'_' '{print $$2}'
"$$(readlink -e /usr/sbin/sshd || readlink -e /sbin/sshd)" -T | awk '($$1=="kexalgorithms" && $$2~/sntrup761x25519-sha512/) {print $$2}'
"$$(readlink -e /usr/sbin/sshd || readlink -e /sbin/sshd)" -T | awk '($$1=="kexalgorithms" && $$2~/mlkem768x25519-sha256/) {print $$2}'
endef
export CMD_5_1_23

define PAT_5_1_23
sntrup761x25519-sha512
(mlkem768x25519-sha256|(^|[[:space:]])([1-8]\.[0-9]+|9\.[0-8])([[:space:]]|$$))
endef
export PAT_5_1_23

check-5.1.23:
	@ID=5.1.23 TITLE='Постквантовые алгоритмы обмена ключами SSH' MODE=match CMD_VAR=CMD_5_1_23 PAT_VAR=PAT_5_1_23 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.1.24 — Привязка ListenAddress к сетевым интерфейсам
define CMD_5_1_24
sshd -T | grep listenaddress
endef
export CMD_5_1_24

define PAT_5_1_24
listenaddress[[:space:]]+(10\.[0-9]+\.[0-9]+\.[0-9]+|192\.168\.[0-9]+\.[0-9]+|172\.(1[6-9]|2[0-9]|3[01])\.[0-9]+\.[0-9]+)
!listenaddress[[:space:]]+0\.0\.0\.0
!listenaddress[[:space:]]+\[::\]
endef
export PAT_5_1_24

check-5.1.24:
	@ID=5.1.24 TITLE='Привязка ListenAddress к сетевым интерфейсам' MODE=match CMD_VAR=CMD_5_1_24 PAT_VAR=PAT_5_1_24 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.2.1 — Установлен sudo или sudo-ldap
define CMD_5_2_1
dpkg-query -s sudo &>/dev/null && echo "sudo is installed"
dpkg-query -s sudo-ldap &>/dev/null && echo "sudo-ldap is installed"
endef
export CMD_5_2_1

define PAT_5_2_1
sudo(-ldap)? is installed
endef
export PAT_5_2_1

check-5.2.1:
	@ID=5.2.1 TITLE='Установлен sudo или sudo-ldap' MODE=match CMD_VAR=CMD_5_2_1 PAT_VAR=PAT_5_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.2.2 — sudo требует псевдотерминал (use_pty)
define CMD_5_2_2
grep -rPi -- '^\h*Defaults\h+([^#\n\r]+,\h*)?use_pty\b' /etc/sudoers*
grep -rPi -- '^\h*Defaults\h+([^#\n\r]+,\h*)?!use_pty\b' /etc/sudoers*
endef
export CMD_5_2_2

define PAT_5_2_2
Defaults[[:space:]]+([^[:space:]]+,[[:space:]]*)*use_pty([^[:alnum:]_]|$$)
!!use_pty
endef
export PAT_5_2_2

check-5.2.2:
	@ID=5.2.2 TITLE='sudo требует псевдотерминал (use_pty)' MODE=match CMD_VAR=CMD_5_2_2 PAT_VAR=PAT_5_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.2.3 — Настроен отдельный лог sudo
define CMD_5_2_3
grep -rPsi -- '^\h*Defaults\h+([^#]+,\h*)?logfile\h*=\h*(\"|\')?\H+(\"|\')?(,\h*\H+\h*)*\h*(#.*)?$$' /etc/sudoers*
endef
export CMD_5_2_3

define PAT_5_2_3
Defaults[[:space:]].*logfile[[:space:]]*=
endef
export PAT_5_2_3

check-5.2.3:
	@ID=5.2.3 TITLE='Настроен отдельный лог sudo' MODE=match CMD_VAR=CMD_5_2_3 PAT_VAR=PAT_5_2_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.2.4 — Пароль обязателен при повышении привилегий
define CMD_5_2_4
grep -r "^[^#].*NOPASSWD" /etc/sudoers*
endef
export CMD_5_2_4

check-5.2.4:
	@ID=5.2.4 TITLE='Пароль обязателен при повышении привилегий' MODE=empty CMD_VAR=CMD_5_2_4 PAT_VAR=PAT_5_2_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.2.5 — Повторная аутентификация не отключена глобально
define CMD_5_2_5
grep -r '^[^#].*\!authenticate' /etc/sudoers*
endef
export CMD_5_2_5

check-5.2.5:
	@ID=5.2.5 TITLE='Повторная аутентификация не отключена глобально' MODE=empty CMD_VAR=CMD_5_2_5 PAT_VAR=PAT_5_2_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.2.6 — Настроен тайм-аут sudo timestamp_timeout
define CMD_5_2_6
grep -roP "timestamp_timeout=\K[0-9]*" /etc/sudoers*
sudo -V | grep -Psi -- 'timestamp\h+timeout\b'
endef
export CMD_5_2_6

define PAT_5_2_6
Authentication timestamp timeout:[[:space:]]+(0|[1-9]|1[0-5])\.[0-9]+[[:space:]]+minutes
!Authentication timestamp timeout:[[:space:]]+-
endef
export PAT_5_2_6

check-5.2.6:
	@ID=5.2.6 TITLE='Настроен тайм-аут sudo timestamp_timeout' MODE=match CMD_VAR=CMD_5_2_6 PAT_VAR=PAT_5_2_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.2.7 — Доступ к команде su ограничен
define CMD_5_2_7
grep -Pi '^\h*auth\h+(?:required|requisite)\h+pam_wheel\.so\h+(?:[^#\n\r]+\h+)?((?!\2)(use_uid\b|group=\H+\b))\h+(?:[^#\n\r]+\h+)?((?!\1)(use_uid\b|group=\H+\b))(\h+.*)?$$' /etc/pam.d/su
grep <group_name> /etc/group
endef
export CMD_5_2_7

define PAT_5_2_7
pam_wheel\.so[[:space:]].*use_uid
group=[^[:space:]]+
[^[:space:]:]+:x:[0-9]+:([[:space:]]|$$)
![^[:space:]:]+:x:[0-9]+:[^[:space:]]
endef
export PAT_5_2_7

check-5.2.7:
	@ID=5.2.7 TITLE='Доступ к команде su ограничен' MODE=match CMD_VAR=CMD_5_2_7 PAT_VAR=PAT_5_2_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.1.1 — Установлена актуальная версия libpam-runtime
define CMD_5_3_1_1
dpkg-query -s libpam-runtime &>/dev/null && echo "libpam-runtime is installed"
apt list --upgradable 2>&1 | grep -P '^libpam-runtime\b'
endef
export CMD_5_3_1_1

define PAT_5_3_1_1
libpam-runtime is installed
!libpam-runtime/.*upgradable
endef
export PAT_5_3_1_1

check-5.3.1.1:
	@ID=5.3.1.1 TITLE='Установлена актуальная версия libpam-runtime' MODE=match CMD_VAR=CMD_5_3_1_1 PAT_VAR=PAT_5_3_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.1.2 — Установлена актуальная версия libpam-modules
define CMD_5_3_1_2
dpkg-query -s libpam-modules &>/dev/null && echo "libpam-modules is installed"
apt list --upgradable 2>&1 | grep -P '^libpam-modules\b'
endef
export CMD_5_3_1_2

define PAT_5_3_1_2
libpam-modules is installed
!libpam-modules/.*upgradable
endef
export PAT_5_3_1_2

check-5.3.1.2:
	@ID=5.3.1.2 TITLE='Установлена актуальная версия libpam-modules' MODE=match CMD_VAR=CMD_5_3_1_2 PAT_VAR=PAT_5_3_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.1.3 — Установлена актуальная версия libpam-pwquality
define CMD_5_3_1_3
dpkg-query -s libpam-pwquality &>/dev/null && echo "libpam-pwquality is installed"
apt list --upgradable 2>&1 | grep -P '^libpam-pwquality\b'
endef
export CMD_5_3_1_3

define PAT_5_3_1_3
libpam-pwquality is installed
!libpam-pwquality/.*upgradable
endef
export PAT_5_3_1_3

check-5.3.1.3:
	@ID=5.3.1.3 TITLE='Установлена актуальная версия libpam-pwquality' MODE=match CMD_VAR=CMD_5_3_1_3 PAT_VAR=PAT_5_3_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.1.4 — Установлена актуальная версия cracklib-runtime
define CMD_5_3_1_4
dpkg-query -s cracklib-runtime &>/dev/null && echo "cracklib-runtime is installed"
apt list --upgradable 2>&1 | grep -P '^cracklib-runtime\b'
endef
export CMD_5_3_1_4

define PAT_5_3_1_4
cracklib-runtime is installed
!cracklib-runtime/.*upgradable
endef
export PAT_5_3_1_4

check-5.3.1.4:
	@ID=5.3.1.4 TITLE='Установлена актуальная версия cracklib-runtime' MODE=match CMD_VAR=CMD_5_3_1_4 PAT_VAR=PAT_5_3_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.2.1 — Модуль pam_unix включён в стек PAM
define CMD_5_3_2_1
grep -PH -- '\bpam_unix\.so\b' /etc/pam.d/common-{account,auth,password,session,session-noninteractive}
endef
export CMD_5_3_2_1

define PAT_5_3_2_1
common-account:.*pam_unix\.so
common-auth:.*pam_unix\.so
common-password:.*pam_unix\.so
endef
export PAT_5_3_2_1

check-5.3.2.1:
	@ID=5.3.2.1 TITLE='Модуль pam_unix включён в стек PAM' MODE=match CMD_VAR=CMD_5_3_2_1 PAT_VAR=PAT_5_3_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.2.2 — Модуль pam_faillock включён
define CMD_5_3_2_2
grep -P -- '\bpam_faillock\.so\b' /etc/pam.d/common-{auth,account}
endef
export CMD_5_3_2_2

define PAT_5_3_2_2
common-auth:.*pam_faillock\.so
common-account:.*pam_faillock\.so
endef
export PAT_5_3_2_2

check-5.3.2.2:
	@ID=5.3.2.2 TITLE='Модуль pam_faillock включён' MODE=match CMD_VAR=CMD_5_3_2_2 PAT_VAR=PAT_5_3_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.2.3 — Модуль pam_pwquality включён
define CMD_5_3_2_3
grep -P -- '\bpam_pwquality\.so\b' /etc/pam.d/common-password
endef
export CMD_5_3_2_3

define PAT_5_3_2_3
common-password:.*pam_pwquality\.so
endef
export PAT_5_3_2_3

check-5.3.2.3:
	@ID=5.3.2.3 TITLE='Модуль pam_pwquality включён' MODE=match CMD_VAR=CMD_5_3_2_3 PAT_VAR=PAT_5_3_2_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.2.4 — Модуль pam_pwhistory включён
define CMD_5_3_2_4
grep -P -- '\bpam_pwhistory\.so\b' /etc/pam.d/common-password
endef
export CMD_5_3_2_4

define PAT_5_3_2_4
common-password:.*pam_pwhistory\.so
endef
export PAT_5_3_2_4

check-5.3.2.4:
	@ID=5.3.2.4 TITLE='Модуль pam_pwhistory включён' MODE=match CMD_VAR=CMD_5_3_2_4 PAT_VAR=PAT_5_3_2_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.1.1 — Настроено число попыток до блокировки
define CMD_5_3_3_1_1
grep -Pi -- '^\h*deny\h*=\h*[1-5]\b' /etc/security/faillock.conf
grep -Pi -- '^\h*auth\h+(requisite|required|sufficient)\h+pam_faillock\.so\h+([^#\n\r]+\h+)?deny\h*=\h*(0|[6-9]|[1-9][0-9]+)\b' /etc/pam.d/common-auth
endef
export CMD_5_3_3_1_1

define PAT_5_3_3_1_1
deny[[:space:]]*=[[:space:]]*[1-5]([^0-9]|$$)
!common-auth:.*deny[[:space:]]*=[[:space:]]*(0|[6-9]|[1-9][0-9]+)([^0-9]|$$)
endef
export PAT_5_3_3_1_1

check-5.3.3.1.1:
	@ID=5.3.3.1.1 TITLE='Настроено число попыток до блокировки' MODE=match CMD_VAR=CMD_5_3_3_1_1 PAT_VAR=PAT_5_3_3_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.1.2 — Настроено время разблокировки после блокировки
define CMD_5_3_3_1_2
grep -Pi -- '^\h*unlock_time\h*=\h*(0|9[0-9][0-9]|[1-9][0-9]{3,})\b' /etc/security/faillock.conf
grep -Pi -- '^\h*auth\h+(requisite|required|sufficient)\h+pam_faillock\.so\h+([^#\n\r]+\h+)?unlock_time\h*=\h*([1-9]|[1-9][0-9]|[1-8][0-9][0-9])\b' /etc/pam.d/common-auth
endef
export CMD_5_3_3_1_2

define PAT_5_3_3_1_2
unlock_time[[:space:]]*=[[:space:]]*(0|9[0-9][0-9]|[1-9][0-9]{3,})([^0-9]|$$)
!common-auth:.*unlock_time[[:space:]]*=[[:space:]]*([1-9]|[1-9][0-9]|[1-8][0-9][0-9])([^0-9]|$$)
endef
export PAT_5_3_3_1_2

check-5.3.3.1.2:
	@ID=5.3.3.1.2 TITLE='Настроено время разблокировки после блокировки' MODE=match CMD_VAR=CMD_5_3_3_1_2 PAT_VAR=PAT_5_3_3_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.1.3 — Блокировка по неудачным попыткам включает root
define CMD_5_3_3_1_3
grep -Pi -- '^\h*(even_deny_root|root_unlock_time\h*=\h*\d+)\b' /etc/security/faillock.conf
grep -Pi -- '^\h*root_unlock_time\h*=\h*([1-9]|[1-5][0-9])\b' /etc/security/faillock.conf
grep -Pi -- '^\h*auth\h+([^#\n\r]+\h+)pam_faillock\.so\h+([^#\n\r]+\h+)?root_unlock_time\h*=\h*([1-9]|[1-5][0-9])\b' /etc/pam.d/common-auth
endef
export CMD_5_3_3_1_3

define PAT_5_3_3_1_3
(even_deny_root|root_unlock_time[[:space:]]*=[[:space:]]*([6-9][0-9]|[1-9][0-9]{2,})([^0-9]|$$))
!root_unlock_time[[:space:]]*=[[:space:]]*([1-9]|[1-5][0-9])([^0-9]|$$)
endef
export PAT_5_3_3_1_3

check-5.3.3.1.3:
	@ID=5.3.3.1.3 TITLE='Блокировка по неудачным попыткам включает root' MODE=match CMD_VAR=CMD_5_3_3_1_3 PAT_VAR=PAT_5_3_3_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.2.1 — Настроено число изменённых символов difok
define CMD_5_3_3_2_1
grep -Psi -- '^\h*difok\h*=\h*([2-9]|[1-9][0-9]+)\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?difok\h*=\h*([0-1])\b' /etc/pam.d/common-password
endef
export CMD_5_3_3_2_1

define PAT_5_3_3_2_1
difok[[:space:]]*=[[:space:]]*([2-9]|[1-9][0-9]+)([^0-9]|$$)
!common-password:.*difok[[:space:]]*=[[:space:]]*[0-1]([^0-9]|$$)
endef
export PAT_5_3_3_2_1

check-5.3.3.2.1:
	@ID=5.3.3.2.1 TITLE='Настроено число изменённых символов difok' MODE=match CMD_VAR=CMD_5_3_3_2_1 PAT_VAR=PAT_5_3_3_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.2.2 — Настроена минимальная длина пароля minlen
define CMD_5_3_3_2_2
grep -Psi -- '^\h*minlen\h*=\h*(1[4-9]|[2-9][0-9]|[1-9][0-9]{2,})\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?minlen\h*=\h*([0-9]|1[0-3])\b' /etc/pam.d/common-password
endef
export CMD_5_3_3_2_2

define PAT_5_3_3_2_2
minlen[[:space:]]*=[[:space:]]*(1[4-9]|[2-9][0-9]|[1-9][0-9]{2,})([^0-9]|$$)
!common-password:.*minlen[[:space:]]*=[[:space:]]*([0-9]|1[0-3])([^0-9]|$$)
endef
export PAT_5_3_3_2_2

check-5.3.3.2.2:
	@ID=5.3.3.2.2 TITLE='Настроена минимальная длина пароля minlen' MODE=match CMD_VAR=CMD_5_3_3_2_2 PAT_VAR=PAT_5_3_3_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.2.3 — Настроена сложность пароля
define CMD_5_3_3_2_3
grep -Psi -- '^\h*(minclass|[dulo]credit)\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?(minclass=\d*|[dulo]credit=-?\d*)\b' /etc/pam.d/common-password
endef
export CMD_5_3_3_2_3

define PAT_5_3_3_2_3
(minclass|[dulo]credit)[[:space:]]*=
!common-password:.*(minclass|[dulo]credit)[[:space:]]*=
endef
export PAT_5_3_3_2_3

check-5.3.3.2.3:
	@ID=5.3.3.2.3 TITLE='Настроена сложность пароля' MODE=match CMD_VAR=CMD_5_3_3_2_3 PAT_VAR=PAT_5_3_3_2_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.2.4 — Ограничен повтор одинаковых символов maxrepeat
define CMD_5_3_3_2_4
grep -Psi -- '^\h*maxrepeat\h*=\h*[1-3]\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?maxrepeat\h*=\h*(0|[4-9]|[1-9][0-9]+)\b' /etc/pam.d/common-password
endef
export CMD_5_3_3_2_4

define PAT_5_3_3_2_4
maxrepeat[[:space:]]*=[[:space:]]*[1-3]([^0-9]|$$)
!common-password:.*maxrepeat[[:space:]]*=[[:space:]]*(0|[4-9]|[1-9][0-9]+)([^0-9]|$$)
endef
export PAT_5_3_3_2_4

check-5.3.3.2.4:
	@ID=5.3.3.2.4 TITLE='Ограничен повтор одинаковых символов maxrepeat' MODE=match CMD_VAR=CMD_5_3_3_2_4 PAT_VAR=PAT_5_3_3_2_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.2.5 — Ограничены последовательные символы maxsequence
define CMD_5_3_3_2_5
grep -Psi -- '^\h*maxsequence\h*=\h*[1-3]\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?maxsequence\h*=\h*(0|[4-9]|[1-9][0-9]+)\b' /etc/pam.d/common-password
endef
export CMD_5_3_3_2_5

define PAT_5_3_3_2_5
maxsequence[[:space:]]*=[[:space:]]*[1-3]([^0-9]|$$)
!common-password:.*maxsequence[[:space:]]*=[[:space:]]*(0|[4-9]|[1-9][0-9]+)([^0-9]|$$)
endef
export PAT_5_3_3_2_5

check-5.3.3.2.5:
	@ID=5.3.3.2.5 TITLE='Ограничены последовательные символы maxsequence' MODE=match CMD_VAR=CMD_5_3_3_2_5 PAT_VAR=PAT_5_3_3_2_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.2.6 — Включена проверка пароля по словарю
define CMD_5_3_3_2_6
grep -Psi -- '^\h*dictcheck\h*=\h*0\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?dictcheck\h*=\h*0\b' /etc/pam.d/common-password
endef
export CMD_5_3_3_2_6

check-5.3.3.2.6:
	@ID=5.3.3.2.6 TITLE='Включена проверка пароля по словарю' MODE=empty CMD_VAR=CMD_5_3_3_2_6 PAT_VAR=PAT_5_3_3_2_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.2.7 — Проверка качества паролей применяется принудительно
define CMD_5_3_3_2_7
grep -PHsi -- '^\h*enforcing\h*=\h*0\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -PHsi -- '^\h*password\h+[^#\n\r]+\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?enforcing=0\b' /etc/pam.d/common-password
endef
export CMD_5_3_3_2_7

check-5.3.3.2.7:
	@ID=5.3.3.2.7 TITLE='Проверка качества паролей применяется принудительно' MODE=empty CMD_VAR=CMD_5_3_3_2_7 PAT_VAR=PAT_5_3_3_2_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.2.8 — Качество пароля проверяется и для root
define CMD_5_3_3_2_8
grep -Psi -- '^\h*enforce_for_root\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
endef
export CMD_5_3_3_2_8

define PAT_5_3_3_2_8
enforce_for_root
endef
export PAT_5_3_3_2_8

check-5.3.3.2.8:
	@ID=5.3.3.2.8 TITLE='Качество пароля проверяется и для root' MODE=match CMD_VAR=CMD_5_3_3_2_8 PAT_VAR=PAT_5_3_3_2_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.3.1 — Настроен размер истории паролей remember
define CMD_5_3_3_3_1
grep -Psi -- '^\h*password\h+[^#\n\r]+\h+pam_pwhistory\.so\h+([^#\n\r]+\h+)?remember=\d+\b' /etc/pam.d/common-password
grep -Pi -- '^\h*remember\h*=\h*(2[4-9]|[3-9][0-9]|[1-9][0-9]{2,})\b' /etc/security/pwhistory.conf
endef
export CMD_5_3_3_3_1

define PAT_5_3_3_3_1
remember[[:space:]]*=[[:space:]]*(2[4-9]|[3-9][0-9]|[1-9][0-9]{2,})([^0-9]|$$)
endef
export PAT_5_3_3_3_1

check-5.3.3.3.1:
	@ID=5.3.3.3.1 TITLE='Настроен размер истории паролей remember' MODE=match CMD_VAR=CMD_5_3_3_3_1 PAT_VAR=PAT_5_3_3_3_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.3.2 — История паролей применяется и к root
define CMD_5_3_3_3_2
grep -Psi -- '^\h*password\h+[^#\n\r]+\h+pam_pwhistory\.so\h+([^#\n\r]+\h+)?enforce_for_root\b' /etc/pam.d/common-password
grep -Pi -- '^\h*enforce_for_root\b' /etc/security/pwhistory.conf
endef
export CMD_5_3_3_3_2

define PAT_5_3_3_3_2
enforce_for_root
endef
export PAT_5_3_3_3_2

check-5.3.3.3.2:
	@ID=5.3.3.3.2 TITLE='История паролей применяется и к root' MODE=match CMD_VAR=CMD_5_3_3_3_2 PAT_VAR=PAT_5_3_3_3_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.3.3 — pam_pwhistory использует use_authtok
define CMD_5_3_3_3_3
grep -Psi -- '^\h*password\h+[^#\n\r]+\h+pam_pwhistory\.so\h+([^#\n\r]+\h+)?use_authtok\b' /etc/pam.d/common-password
grep -Pi -- '^\h*use_authtok\b' /etc/security/pwhistory.conf
endef
export CMD_5_3_3_3_3

define PAT_5_3_3_3_3
use_authtok
endef
export PAT_5_3_3_3_3

check-5.3.3.3.3:
	@ID=5.3.3.3.3 TITLE='pam_pwhistory использует use_authtok' MODE=match CMD_VAR=CMD_5_3_3_3_3 PAT_VAR=PAT_5_3_3_3_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.4.1 — pam_unix не разрешает пустой пароль (nullok)
define CMD_5_3_3_4_1
grep -PHs -- '^\h*[^#\n\r]+\h+pam_unix\.so\h+([^#\n\r]+\h+)?nullok\b' /etc/pam.d/common-{password,auth,account,session,session-noninteractive}
endef
export CMD_5_3_3_4_1

check-5.3.3.4.1:
	@ID=5.3.3.4.1 TITLE='pam_unix не разрешает пустой пароль (nullok)' MODE=empty CMD_VAR=CMD_5_3_3_4_1 PAT_VAR=PAT_5_3_3_4_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.4.2 — pam_unix не использует remember
define CMD_5_3_3_4_2
grep -PHs -- '^\h*[^#\n\r]+\h+pam_unix\.so\h+([^#\n\r]+\h+)?remember=\d+\b' /etc/pam.d/common-{password,auth,account,session,session-noninteractive}
endef
export CMD_5_3_3_4_2

check-5.3.3.4.2:
	@ID=5.3.3.4.2 TITLE='pam_unix не использует remember' MODE=empty CMD_VAR=CMD_5_3_3_4_2 PAT_VAR=PAT_5_3_3_4_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.4.3 — pam_unix использует сильный алгоритм хеширования
define CMD_5_3_3_4_3
grep -PH -- '^\h*password\h+([^#\n\r]+)\h+pam_unix\.so\h+([^#\n\r]+\h+)?(sha512|yescrypt)\b' /etc/pam.d/common-password
endef
export CMD_5_3_3_4_3

define PAT_5_3_3_4_3
common-password:.*pam_unix\.so.*(sha512|yescrypt)
endef
export PAT_5_3_3_4_3

check-5.3.3.4.3:
	@ID=5.3.3.4.3 TITLE='pam_unix использует сильный алгоритм хеширования' MODE=match CMD_VAR=CMD_5_3_3_4_3 PAT_VAR=PAT_5_3_3_4_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.3.3.4.4 — pam_unix использует use_authtok
define CMD_5_3_3_4_4
grep -PH -- '^\h*password\h+([^#\n\r]+)\h+pam_unix\.so\h+([^#\n\r]+\h+)?use_authtok\b' /etc/pam.d/common-password
endef
export CMD_5_3_3_4_4

define PAT_5_3_3_4_4
pam_unix\.so.*use_authtok
endef
export PAT_5_3_3_4_4

check-5.3.3.4.4:
	@ID=5.3.3.4.4 TITLE='pam_unix использует use_authtok' MODE=match CMD_VAR=CMD_5_3_3_4_4 PAT_VAR=PAT_5_3_3_4_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.1.1 — Максимальный срок действия пароля
define CMD_5_4_1_1
grep -Pi -- '^\h*PASS_MAX_DAYS\h+\d+\b' /etc/login.defs
awk -F: '($$2~/^\$$.+\$$/) {if($$5 > 365 || $$5 < 1)print "User: " $$1 " PASS_MAX_DAYS: " $$5}' /etc/shadow
endef
export CMD_5_4_1_1

define PAT_5_4_1_1
PASS_MAX_DAYS[[:space:]]+([1-9][0-9]?|[1-2][0-9]{2}|3[0-5][0-9]|36[0-5])([^0-9]|$$)
!User:
endef
export PAT_5_4_1_1

check-5.4.1.1:
	@ID=5.4.1.1 TITLE='Максимальный срок действия пароля' MODE=match CMD_VAR=CMD_5_4_1_1 PAT_VAR=PAT_5_4_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.1.2 — Минимальный срок между сменой пароля
define CMD_5_4_1_2
grep -Pi -- '^\h*PASS_MIN_DAYS\h+\d+\b' /etc/login.defs
awk -F: '($$2~/^\$$.+\$$/) {if($$4 < 1)print "User: " $$1 " PASS_MIN_DAYS: " $$4}' /etc/shadow
endef
export CMD_5_4_1_2

define PAT_5_4_1_2
PASS_MIN_DAYS[[:space:]]+[1-9][0-9]*([^0-9]|$$)
!User:
endef
export PAT_5_4_1_2

check-5.4.1.2:
	@ID=5.4.1.2 TITLE='Минимальный срок между сменой пароля' MODE=match CMD_VAR=CMD_5_4_1_2 PAT_VAR=PAT_5_4_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.1.3 — Срок предупреждения об истечении пароля
define CMD_5_4_1_3
grep -Pi -- '^\h*PASS_WARN_AGE\h+\d+\b' /etc/login.defs
awk -F: '($$2~/^\$$.+\$$/) {if($$6 < 7)print "User: " $$1 " PASS_WARN_AGE: " $$6}' /etc/shadow
endef
export CMD_5_4_1_3

define PAT_5_4_1_3
PASS_WARN_AGE[[:space:]]+([7-9]|[1-9][0-9]+)([^0-9]|$$)
!User:
endef
export PAT_5_4_1_3

check-5.4.1.3:
	@ID=5.4.1.3 TITLE='Срок предупреждения об истечении пароля' MODE=match CMD_VAR=CMD_5_4_1_3 PAT_VAR=PAT_5_4_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.1.4 — Алгоритм хеширования паролей
define CMD_5_4_1_4
grep -Pi -- '^\h*ENCRYPT_METHOD\h+(SHA512|YESCRYPT)\b' /etc/login.defs
endef
export CMD_5_4_1_4

define PAT_5_4_1_4
ENCRYPT_METHOD[[:space:]]+(SHA512|YESCRYPT)([^A-Za-z0-9]|$$)
endef
export PAT_5_4_1_4

check-5.4.1.4:
	@ID=5.4.1.4 TITLE='Алгоритм хеширования паролей' MODE=match CMD_VAR=CMD_5_4_1_4 PAT_VAR=PAT_5_4_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.1.5 — Блокировка неактивных учётных записей
define CMD_5_4_1_5
useradd -D | grep INACTIVE
awk -F: '($$2~/^\$$.+\$$/) {if($$7 > 45 || $$7 < 0)print "User: " $$1 " INACTIVE: " $$7 "Days"}' /etc/shadow
endef
export CMD_5_4_1_5

define PAT_5_4_1_5
INACTIVE=([0-9]|[1-3][0-9]|4[0-5])([^0-9]|$$)
!User:
endef
export PAT_5_4_1_5

check-5.4.1.5:
	@ID=5.4.1.5 TITLE='Блокировка неактивных учётных записей' MODE=match CMD_VAR=CMD_5_4_1_5 PAT_VAR=PAT_5_4_1_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.1.6 — Дата последней смены пароля в прошлом
define CMD_5_4_1_6
while IFS= read -r l_user; do l_change=$$(date -u -d "$$(chage --list $$l_user | grep '^Last password change' | cut -d: -f2 | grep -v 'never$$')" +%s); if [[ "$$l_change" -gt "$$(date +%s)" ]]; then echo "User: \"$$l_user\" last password change was \"$$(chage --list $$l_user | grep '^Last password change' | cut -d: -f2)\""; fi; done < <(awk -F: '$$2~/^\$$.+\$$/{print $$1}' /etc/shadow)
endef
export CMD_5_4_1_6

check-5.4.1.6:
	@ID=5.4.1.6 TITLE='Дата последней смены пароля в прошлом' MODE=empty CMD_VAR=CMD_5_4_1_6 PAT_VAR=PAT_5_4_1_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.2.1 — Только root имеет UID 0
define CMD_5_4_2_1
awk -F: '($$3 == 0) { print $$1 }' /etc/passwd
endef
export CMD_5_4_2_1

define PAT_5_4_2_1
^root$$
endef
export PAT_5_4_2_1

check-5.4.2.1:
	@ID=5.4.2.1 TITLE='Только root имеет UID 0' MODE=match CMD_VAR=CMD_5_4_2_1 PAT_VAR=PAT_5_4_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.2.2 — Только root имеет первичный GID 0
define CMD_5_4_2_2
awk -F: '($$1 !~ /^(sync|shutdown|halt|operator)/ && $$4=="0") {print $$1":"$$4}' /etc/passwd
endef
export CMD_5_4_2_2

define PAT_5_4_2_2
^root:0$$
endef
export PAT_5_4_2_2

check-5.4.2.2:
	@ID=5.4.2.2 TITLE='Только root имеет первичный GID 0' MODE=match CMD_VAR=CMD_5_4_2_2 PAT_VAR=PAT_5_4_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.2.3 — Только группа root имеет GID 0
define CMD_5_4_2_3
awk -F: '$$3=="0"{print $$1":"$$3}' /etc/group
endef
export CMD_5_4_2_3

define PAT_5_4_2_3
^root:0$$
endef
export PAT_5_4_2_3

check-5.4.2.3:
	@ID=5.4.2.3 TITLE='Только группа root имеет GID 0' MODE=match CMD_VAR=CMD_5_4_2_3 PAT_VAR=PAT_5_4_2_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.2.4 — Пароль или блокировка root
define CMD_5_4_2_4
passwd -S root | awk '$$2 ~ /^(P|L)/ {print "User: \"" $$1 "\" Password is status: " $$2}'
endef
export CMD_5_4_2_4

define PAT_5_4_2_4
User:[[:space:]]*"root"[[:space:]]+Password[[:space:]]+is[[:space:]]+status:[[:space:]]+[PL]([^A-Za-z0-9]|$$)
endef
export PAT_5_4_2_4

check-5.4.2.4:
	@ID=5.4.2.4 TITLE='Пароль или блокировка root' MODE=match CMD_VAR=CMD_5_4_2_4 PAT_VAR=PAT_5_4_2_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.2.5 — Целостность PATH пользователя root
define CMD_5_4_2_5
a_output2=(); l_pmask="0022"; l_maxperm="$$(printf '%o' $$((0777 & ~$$l_pmask)))"
l_root_path="$$(sudo su - root -c env | awk -F= '$$1=="PATH"{print $$2}')"
IFS=":" read -ra a_path_loc <<< "$$l_root_path"
grep -q -- "::" <<< "$$l_root_path" && a_output2+=("empty directory in path (::)")
grep -Pq -- ':\h*$$' <<< "$$l_root_path" && a_output2+=("trailing colon in path")
grep -Pq -- '(^\h*|:)\.(:|\h*$$)' <<< "$$l_root_path" && a_output2+=("current working directory in path (.)")
for l_path in "$${a_path_loc[@]}"; do
if [ -d "$$l_path" ]; then
while IFS=: read -r l_fmode l_fown; do
[ "$$l_fown" != "root" ] && a_output2+=("$$l_path owned by $$l_fown, should be root")
[ $$(( $$l_fmode & $$l_pmask )) -gt 0 ] && a_output2+=("$$l_path mode $$l_fmode, should be $$l_maxperm or more restrictive")
done <<< "$$(stat -Lc '%#a:%U' "$$l_path")"
else
a_output2+=("$$l_path is not a directory")
fi
done
if [ "$${#a_output2[@]}" -le 0 ]; then echo "PASS - Root's path is correctly configured"; else echo "FAIL"; printf '%s\n' "$${a_output2[@]}"; fi
endef
export CMD_5_4_2_5

check-5.4.2.5:
	@ID=5.4.2.5 TITLE='Целостность PATH пользователя root' MODE=self CMD_VAR=CMD_5_4_2_5 PAT_VAR=PAT_5_4_2_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.2.6 — Umask пользователя root
define CMD_5_4_2_6
grep -Psi -- '^\h*umask\h+((\d{1,2}(\d[^7]|[^2-7]\d)\b)|(u=[rwx]{1,3},)?(((g=[rx]?[rx]?w[rx]?[rx]?\b)(,o=[rwx]{1,3})?)|((g=[wrx]{1,3},)?o=[wrx]{1,3}\b)))' /root/.profile /root/.bashrc
endef
export CMD_5_4_2_6

check-5.4.2.6:
	@ID=5.4.2.6 TITLE='Umask пользователя root' MODE=empty CMD_VAR=CMD_5_4_2_6 PAT_VAR=PAT_5_4_2_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.2.7 — Системные учётные записи без оболочки входа
define CMD_5_4_2_7
l_valid_shells="^($$(awk -F/ '$$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\/,g;p}' | paste -s -d '|' - ))$$"
awk -v pat="$$l_valid_shells" -F: '($$1!~/^(root|halt|sync|shutdown|nfsnobody)$$/ && ($$3<'"$$(awk '/^\s*UID_MIN/{print $$2}' /etc/login.defs)"' || $$3 == 65534) && $$(NF) ~ pat) {print "Service account: \"" $$1 "\" has a valid shell: " $$7}' /etc/passwd
endef
export CMD_5_4_2_7

check-5.4.2.7:
	@ID=5.4.2.7 TITLE='Системные учётные записи без оболочки входа' MODE=empty CMD_VAR=CMD_5_4_2_7 PAT_VAR=PAT_5_4_2_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.2.8 — Блокировка учётных записей без оболочки
define CMD_5_4_2_8
l_valid_shells="^($$(awk -F/ '$$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\/,g;p}' | paste -s -d '|' - ))$$"
while IFS= read -r l_user; do passwd -S "$$l_user" | awk '$$2 !~ /^L/ {print "Account: \"" $$1 "\" does not have a valid login shell and is not locked"}'; done < <(awk -v pat="$$l_valid_shells" -F: '($$1 != "root" && $$(NF) !~ pat) {print $$1}' /etc/passwd)
endef
export CMD_5_4_2_8

check-5.4.2.8:
	@ID=5.4.2.8 TITLE='Блокировка учётных записей без оболочки' MODE=empty CMD_VAR=CMD_5_4_2_8 PAT_VAR=PAT_5_4_2_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.3.1 — Отсутствие nologin в списке оболочек
define CMD_5_4_3_1
grep -Ps '^\h*([^#\n\r]+)?\/nologin\b' /etc/shells
endef
export CMD_5_4_3_1

check-5.4.3.1:
	@ID=5.4.3.1 TITLE='Отсутствие nologin в списке оболочек' MODE=empty CMD_VAR=CMD_5_4_3_1 PAT_VAR=PAT_5_4_3_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.3.2 — Тайм-аут бездействия оболочки TMOUT
define CMD_5_4_3_2
a_output=(); a_output2=()
while IFS= read -r l_file; do
l_tmout_value="$$(grep -Po -- '^([^#\n\r]+)?\bTMOUT=\d+\b' "$$l_file" | awk -F= '{print $$2}' | head -n1)"
l_ro="$$(grep -P -- '^\h*(typeset\h\-xr\hTMOUT=\d+|([^#\n\r]+)?\breadonly\h+TMOUT\b)' "$$l_file")"
l_exp="$$(grep -P -- '^\h*(typeset\h\-xr\hTMOUT=\d+|([^#\n\r]+)?\bexport\b([^#\n\r]+\b)?TMOUT\b)' "$$l_file")"
if [ -n "$$l_tmout_value" ] && [ "$$l_tmout_value" -gt 0 ] && [ "$$l_tmout_value" -le 900 ] && [ -n "$$l_ro" ] && [ -n "$$l_exp" ]; then a_output+=("TMOUT=$$l_tmout_value readonly and exported in $$l_file"); else a_output2+=("TMOUT missing, incorrect, not readonly or not exported in $$l_file"); fi
done < <(grep -Pls -- '^([^#\n\r]+)?\bTMOUT\b' /etc/*bashrc /etc/profile /etc/profile.d/*.sh)
if [ "$${#a_output[@]}" -gt 0 ] && [ "$${#a_output2[@]}" -eq 0 ]; then echo "PASS"; else echo "FAIL"; printf '%s\n' "$${a_output2[@]}"; fi
endef
export CMD_5_4_3_2

check-5.4.3.2:
	@ID=5.4.3.2 TITLE='Тайм-аут бездействия оболочки TMOUT' MODE=self CMD_VAR=CMD_5_4_3_2 PAT_VAR=PAT_5_4_3_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 5.4.3.3 — Системный umask по умолчанию
define CMD_5_4_3_3
grep -Psi -- '^\h*umask\b' /etc/profile.d/*.sh
grep -Psi -- '^\h*UMASK\b' /etc/login.defs
endef
export CMD_5_4_3_3

define PAT_5_4_3_3
/etc/profile\.d/[^[:space:]]+:umask[[:space:]]+([0-7]?[2367]7)([^0-9]|$$)
/etc/login\.defs:UMASK[[:space:]]+([0-7]?[2367]7)([^0-9]|$$)
endef
export PAT_5_4_3_3

check-5.4.3.3:
	@ID=5.4.3.3 TITLE='Системный umask по умолчанию' MODE=match CMD_VAR=CMD_5_4_3_3 PAT_VAR=PAT_5_4_3_3 $(PYTHON) "$(KIT_DIR)audit.py" run
```

## Раздел 6 CIS — Logging and Auditing

Файл: `Makefile.6-logging-auditing` · отчёт: `reports/6-logging-auditing.md`

```makefile
# Makefile.6-logging-auditing
# Раздел 6 CIS — Logging and Auditing
# Сгенерировано из [[Чек-лист аудита Ubuntu 24.04 (CIS)]]
# Запуск: make -f Makefile.6-logging-auditing report

include audit.mk

TABLE_ID := 6
TABLE_TITLE := 6 Logging and Auditing
REPORT := reports/6-logging-auditing.md

CHECKS := \
  check-6.1.1.1.1 \
  check-6.1.1.1.2 \
  check-6.1.1.1.3 \
  check-6.1.1.1.4 \
  check-6.1.1.1.5 \
  check-6.1.1.1.6 \
  check-6.1.1.1.7 \
  check-6.1.2.1 \
  check-6.1.2.2 \
  check-6.1.2.3 \
  check-6.1.2.4 \
  check-6.1.2.5 \
  check-6.1.2.6 \
  check-6.1.2.7 \
  check-6.1.2.8 \
  check-6.1.2.9 \
  check-6.1.2.10 \
  check-6.1.3.1 \
  check-6.2.1.1 \
  check-6.2.1.2 \
  check-6.2.1.3 \
  check-6.2.1.4 \
  check-6.2.2.1 \
  check-6.2.2.2 \
  check-6.2.2.3 \
  check-6.2.2.4 \
  check-6.2.3.1 \
  check-6.2.3.2 \
  check-6.2.3.3 \
  check-6.2.3.4 \
  check-6.2.3.5 \
  check-6.2.3.6 \
  check-6.2.3.7 \
  check-6.2.3.8 \
  check-6.2.3.9 \
  check-6.2.3.10 \
  check-6.2.3.11 \
  check-6.2.3.12 \
  check-6.2.3.13 \
  check-6.2.3.14 \
  check-6.2.3.15 \
  check-6.2.3.16 \
  check-6.2.3.17 \
  check-6.2.3.18 \
  check-6.2.3.19 \
  check-6.2.3.20 \
  check-6.2.3.21 \
  check-6.2.3.22 \
  check-6.2.3.23 \
  check-6.2.3.24 \
  check-6.2.3.25 \
  check-6.2.3.26 \
  check-6.2.3.27 \
  check-6.2.3.28 \
  check-6.2.3.29 \
  check-6.2.3.30 \
  check-6.2.4.1 \
  check-6.2.4.2 \
  check-6.2.4.3 \
  check-6.2.4.4 \
  check-6.2.4.5 \
  check-6.2.4.6 \
  check-6.2.4.7 \
  check-6.2.4.8 \
  check-6.2.4.9 \
  check-6.2.4.10 \
  check-6.3.1 \
  check-6.3.2 \
  check-6.3.3

# 6.1.1.1.1 — Активен ли сервис systemd-journald
define CMD_6_1_1_1_1
systemctl is-active systemd-journald.service
endef
export CMD_6_1_1_1_1

define PAT_6_1_1_1_1
^active$$
endef
export PAT_6_1_1_1_1

check-6.1.1.1.1:
	@ID=6.1.1.1.1 TITLE='Активен ли сервис systemd-journald' MODE=match CMD_VAR=CMD_6_1_1_1_1 PAT_VAR=PAT_6_1_1_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.1.1.2 — Отключён ли приём логов journald-remote
define CMD_6_1_1_1_2
systemctl is-enabled systemd-journal-remote.socket systemd-journal-remote.service | grep -P -- '^enabled'
systemctl is-active systemd-journal-remote.socket systemd-journal-remote.service | grep -P -- '^active'
endef
export CMD_6_1_1_1_2

check-6.1.1.1.2:
	@ID=6.1.1.1.2 TITLE='Отключён ли приём логов journald-remote' MODE=empty CMD_VAR=CMD_6_1_1_1_2 PAT_VAR=PAT_6_1_1_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.1.1.3 — Пересылка логов journald в rsyslog
define CMD_6_1_1_1_3
systemd-analyze cat-config systemd/journald.conf | grep -i 'ForwardToSyslog'
systemctl list-units --type service | grep -P -- '(journald|rsyslog)'
endef
export CMD_6_1_1_1_3

define PAT_6_1_1_1_3
ForwardToSyslog=yes
rsyslog\.service[[:space:]]+loaded[[:space:]]+active[[:space:]]+running
systemd-journald\.service[[:space:]]+loaded[[:space:]]+active[[:space:]]+running
endef
export PAT_6_1_1_1_3

check-6.1.1.1.3:
	@ID=6.1.1.1.3 TITLE='Пересылка логов journald в rsyslog' MODE=match CMD_VAR=CMD_6_1_1_1_3 PAT_VAR=PAT_6_1_1_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.1.1.4 — Права на файлы журналов journald
define CMD_6_1_1_1_4
for f in /etc/tmpfiles.d/systemd.conf /usr/lib/tmpfiles.d/systemd.conf; do [ -f "$$f" ] && grep -E '^\s*f\s' "$$f"; done
endef
export CMD_6_1_1_1_4

define PAT_6_1_1_1_4
f[[:space:]]+[^[:space:]]*journal[[:space:]]+0[0-7][0-4]0\b
!f[[:space:]]+[^[:space:]]*journal[[:space:]]+0[0-7][0-4][1-7]\b
endef
export PAT_6_1_1_1_4

check-6.1.1.1.4:
	@ID=6.1.1.1.4 TITLE='Права на файлы журналов journald' MODE=match CMD_VAR=CMD_6_1_1_1_4 PAT_VAR=PAT_6_1_1_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.1.1.5 — Ротация файлов журналов journald
define CMD_6_1_1_1_5
systemd-analyze cat-config systemd/journald.conf | tac | grep -Psi -- '\b(SystemMaxUse|SystemKeepFree|RuntimeMaxUse|RuntimeKeepFree|MaxFileSec)='
ls -l /etc/systemd/journald.conf /etc/systemd/journald.conf.d/*.conf 2>/dev/null
endef
export CMD_6_1_1_1_5

check-6.1.1.1.5:
	@ID=6.1.1.1.5 TITLE='Ротация файлов журналов journald' MODE=manual CMD_VAR=CMD_6_1_1_1_5 PAT_VAR=PAT_6_1_1_1_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.1.1.6 — Постоянное хранение журналов journald
define CMD_6_1_1_1_6
systemd-analyze cat-config systemd/journald.conf | grep -P '^\s*Storage\s*='
endef
export CMD_6_1_1_1_6

define PAT_6_1_1_1_6
Storage[[:space:]]*=[[:space:]]*persistent\b
endef
export PAT_6_1_1_1_6

check-6.1.1.1.6:
	@ID=6.1.1.1.6 TITLE='Постоянное хранение журналов journald' MODE=match CMD_VAR=CMD_6_1_1_1_6 PAT_VAR=PAT_6_1_1_1_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.1.1.7 — Сжатие журналов journald
define CMD_6_1_1_1_7
systemd-analyze cat-config systemd/journald.conf | grep -P '^\s*Compress\s*='
endef
export CMD_6_1_1_1_7

define PAT_6_1_1_1_7
Compress[[:space:]]*=[[:space:]]*yes\b
endef
export PAT_6_1_1_1_7

check-6.1.1.1.7:
	@ID=6.1.1.1.7 TITLE='Сжатие журналов journald' MODE=match CMD_VAR=CMD_6_1_1_1_7 PAT_VAR=PAT_6_1_1_1_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.2.1 — Установлен ли пакет rsyslog
define CMD_6_1_2_1
dpkg-query -s rsyslog &>/dev/null && echo "rsyslog is installed"
endef
export CMD_6_1_2_1

define PAT_6_1_2_1
rsyslog is installed
endef
export PAT_6_1_2_1

check-6.1.2.1:
	@ID=6.1.2.1 TITLE='Установлен ли пакет rsyslog' MODE=match CMD_VAR=CMD_6_1_2_1 PAT_VAR=PAT_6_1_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.2.2 — Сервис rsyslog включён и активен
define CMD_6_1_2_2
systemctl is-enabled rsyslog
systemctl is-active rsyslog.service
endef
export CMD_6_1_2_2

define PAT_6_1_2_2
(^|[[:space:]])enabled([[:space:]]|$$)
(^|[[:space:]])active([[:space:]]|$$)
endef
export PAT_6_1_2_2

check-6.1.2.2:
	@ID=6.1.2.2 TITLE='Сервис rsyslog включён и активен' MODE=match CMD_VAR=CMD_6_1_2_2 PAT_VAR=PAT_6_1_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.2.3 — Режим создания лог-файлов rsyslog
define CMD_6_1_2_3
grep -Ps '^\h*\$$FileCreateMode\h+0[0,2,4,6][0,2,4]0\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
endef
export CMD_6_1_2_3

define PAT_6_1_2_3
\$$FileCreateMode[[:space:]]+0[0-7][0-4]0\b
endef
export PAT_6_1_2_3

check-6.1.2.3:
	@ID=6.1.2.3 TITLE='Режим создания лог-файлов rsyslog' MODE=match CMD_VAR=CMD_6_1_2_3 PAT_VAR=PAT_6_1_2_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.2.4 — Настроено ли логирование rsyslog
define CMD_6_1_2_4
ls -l /var/log/
grep -v '^\s*#' /etc/rsyslog.conf
endef
export CMD_6_1_2_4

define PAT_6_1_2_4
[a-z*]+\.[a-z*]+[^[:space:]]*[[:space:]]+/var/log/syslog\b
[a-z*]+\.[a-z*]+[^[:space:]]*[[:space:]]+/var/log/auth\.log\b
endef
export PAT_6_1_2_4

check-6.1.2.4:
	@ID=6.1.2.4 TITLE='Настроено ли логирование rsyslog' MODE=match CMD_VAR=CMD_6_1_2_4 PAT_VAR=PAT_6_1_2_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.2.5 — Отправка логов rsyslog на удалённый хост
define CMD_6_1_2_5
grep "^*.*[^I][^I]*@" /etc/rsyslog.conf /etc/rsyslog.d/*.conf
grep -Psi -- '^\s*([^#]+\s+)?action\(([^#]+\s+)?\btarget=\"?[^#\"]+\"?\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
endef
export CMD_6_1_2_5

define PAT_6_1_2_5
(@@[^[:space:]]+|target=[^[:space:]]+)
endef
export PAT_6_1_2_5

check-6.1.2.5:
	@ID=6.1.2.5 TITLE='Отправка логов rsyslog на удалённый хост' MODE=match CMD_VAR=CMD_6_1_2_5 PAT_VAR=PAT_6_1_2_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.2.6 — Запрет приёма логов от клиентов rsyslog
define CMD_6_1_2_6
grep -Psi -- '^\h*module\(load=\"?imtcp\"?\)' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
grep -Psi -- '^\h*input\(type=\"?imtcp\"?\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
grep -Psi -- '^\h*\$$ModLoad\h+imtcp\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
grep -Psi -- '^\h*\$$InputTCPServerRun\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
endef
export CMD_6_1_2_6

check-6.1.2.6:
	@ID=6.1.2.6 TITLE='Запрет приёма логов от клиентов rsyslog' MODE=empty CMD_VAR=CMD_6_1_2_6 PAT_VAR=PAT_6_1_2_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.2.7 — Настроена ли ротация журналов logrotate
define CMD_6_1_2_7
cat /etc/logrotate.conf
ls -l /etc/logrotate.d/
endef
export CMD_6_1_2_7

check-6.1.2.7:
	@ID=6.1.2.7 TITLE='Настроена ли ротация журналов logrotate' MODE=manual CMD_VAR=CMD_6_1_2_7 PAT_VAR=PAT_6_1_2_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.2.8 — Установлен ли пакет rsyslog-gnutls
define CMD_6_1_2_8
dpkg-query -s rsyslog-gnutls &>/dev/null && echo "rsyslog-gnutls is installed"
endef
export CMD_6_1_2_8

define PAT_6_1_2_8
rsyslog-gnutls is installed
endef
export PAT_6_1_2_8

check-6.1.2.8:
	@ID=6.1.2.8 TITLE='Установлен ли пакет rsyslog-gnutls' MODE=match CMD_VAR=CMD_6_1_2_8 PAT_VAR=PAT_6_1_2_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.2.9 — Пересылка rsyslog использует TLS gtls
define CMD_6_1_2_9
grep -Psi -- '^\h*StreamDriver=\"gtls\"' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
endef
export CMD_6_1_2_9

define PAT_6_1_2_9
StreamDriver[[:space:]]*=[[:space:]]*"?gtls"?
endef
export PAT_6_1_2_9

check-6.1.2.9:
	@ID=6.1.2.9 TITLE='Пересылка rsyslog использует TLS gtls' MODE=match CMD_VAR=CMD_6_1_2_9 PAT_VAR=PAT_6_1_2_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.2.10 — Настройка CA-сертификата rsyslog
define CMD_6_1_2_10
grep -Psi -- 'DefaultNetstreamDriver' /etc/rsyslog.conf /etc/rsyslog.d/*
openssl verify "$$(grep -Pso '(?<=DefaultNetstreamDriverCAFile=\")[^\"]+' /etc/rsyslog.conf /etc/rsyslog.d/* 2>/dev/null | head -1)"
endef
export CMD_6_1_2_10

define PAT_6_1_2_10
DefaultNetstreamDriverCAFile[[:space:]]*=[[:space:]]*"[^"]+"
[^[:space:]]+:[[:space:]]*OK\b
endef
export PAT_6_1_2_10

check-6.1.2.10:
	@ID=6.1.2.10 TITLE='Настройка CA-сертификата rsyslog' MODE=match CMD_VAR=CMD_6_1_2_10 PAT_VAR=PAT_6_1_2_10 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.1.3.1 — Права и владельцы файлов в /var/log
define CMD_6_1_3_1
find -L /var/log -type f \( -perm /0137 -o ! -user root -o ! -group root \) -print0 | xargs -0 -r stat -Lc '%n:%#a:%U:%G'
endef
export CMD_6_1_3_1

check-6.1.3.1:
	@ID=6.1.3.1 TITLE='Права и владельцы файлов в /var/log' MODE=empty CMD_VAR=CMD_6_1_3_1 PAT_VAR=PAT_6_1_3_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.1.1 — Пакеты аудита установлены
define CMD_6_2_1_1
dpkg-query -s auditd &>/dev/null && echo "auditd is installed"
dpkg-query -s audispd-plugins &>/dev/null && echo "audispd-plugins is installed"
endef
export CMD_6_2_1_1

define PAT_6_2_1_1
auditd is installed
audispd-plugins is installed
endef
export PAT_6_2_1_1

check-6.2.1.1:
	@ID=6.2.1.1 TITLE='Пакеты аудита установлены' MODE=match CMD_VAR=CMD_6_2_1_1 PAT_VAR=PAT_6_2_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.1.2 — Служба auditd включена и активна
define CMD_6_2_1_2
systemctl is-enabled auditd | grep '^enabled'
systemctl is-active auditd | grep '^active'
endef
export CMD_6_2_1_2

define PAT_6_2_1_2
(^|[[:space:]])enabled([[:space:]]|$$)
(^|[[:space:]])active([[:space:]]|$$)
endef
export PAT_6_2_1_2

check-6.2.1.2:
	@ID=6.2.1.2 TITLE='Служба auditd включена и активна' MODE=match CMD_VAR=CMD_6_2_1_2 PAT_VAR=PAT_6_2_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.1.3 — Аудит процессов до запуска auditd
define CMD_6_2_1_3
find /boot -type f -name 'grub.cfg' -exec grep -Ph -- '^\h*linux' {} + | grep -v 'audit=1'
endef
export CMD_6_2_1_3

check-6.2.1.3:
	@ID=6.2.1.3 TITLE='Аудит процессов до запуска auditd' MODE=empty CMD_VAR=CMD_6_2_1_3 PAT_VAR=PAT_6_2_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.1.4 — Задан лимит очереди audit_backlog_limit
define CMD_6_2_1_4
find /boot -type f -name 'grub.cfg' -exec grep -Ph -- '^\h*linux' {} + | grep -Pv 'audit_backlog_limit=\d+\b'
endef
export CMD_6_2_1_4

check-6.2.1.4:
	@ID=6.2.1.4 TITLE='Задан лимит очереди audit_backlog_limit' MODE=empty CMD_VAR=CMD_6_2_1_4 PAT_VAR=PAT_6_2_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.2.1 — Размер хранилища журналов аудита
define CMD_6_2_2_1
grep -Po -- '^\h*max_log_file\h*=\h*\d+\b' /etc/audit/auditd.conf
endef
export CMD_6_2_2_1

define PAT_6_2_2_1
max_log_file[[:space:]]*=[[:space:]]*[0-9]+
endef
export PAT_6_2_2_1

check-6.2.2.1:
	@ID=6.2.2.1 TITLE='Размер хранилища журналов аудита' MODE=match CMD_VAR=CMD_6_2_2_1 PAT_VAR=PAT_6_2_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.2.2 — Автоудаление старых журналов аудита отключено
define CMD_6_2_2_2
grep max_log_file_action /etc/audit/auditd.conf
endef
export CMD_6_2_2_2

define PAT_6_2_2_2
max_log_file_action[[:space:]]*=[[:space:]]*keep_logs
endef
export PAT_6_2_2_2

check-6.2.2.2:
	@ID=6.2.2.2 TITLE='Автоудаление старых журналов аудита отключено' MODE=match CMD_VAR=CMD_6_2_2_2 PAT_VAR=PAT_6_2_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.2.3 — Реакция системы на переполнение журналов
define CMD_6_2_2_3
grep -Pi -- '^\h*disk_full_action\h*=\h*(halt|single)\b' /etc/audit/auditd.conf
grep -Pi -- '^\h*disk_error_action\h*=\h*(syslog|single|halt)\b' /etc/audit/auditd.conf
endef
export CMD_6_2_2_3

define PAT_6_2_2_3
disk_full_action[[:space:]]*=[[:space:]]*(halt|single)
disk_error_action[[:space:]]*=[[:space:]]*(syslog|single|halt)
endef
export PAT_6_2_2_3

check-6.2.2.3:
	@ID=6.2.2.3 TITLE='Реакция системы на переполнение журналов' MODE=match CMD_VAR=CMD_6_2_2_3 PAT_VAR=PAT_6_2_2_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.2.4 — Предупреждение при нехватке места под аудит
define CMD_6_2_2_4
grep -Pi -- '^\h*space_left_action\h*=\h*(email|exec|single|halt)\b' /etc/audit/auditd.conf
grep -Pi -- '^\h*admin_space_left_action\h*=\h*(single|halt)\b' /etc/audit/auditd.conf
endef
export CMD_6_2_2_4

define PAT_6_2_2_4
space_left_action[[:space:]]*=[[:space:]]*(email|exec|single|halt)
admin_space_left_action[[:space:]]*=[[:space:]]*(single|halt)
endef
export PAT_6_2_2_4

check-6.2.2.4:
	@ID=6.2.2.4 TITLE='Предупреждение при нехватке места под аудит' MODE=match CMD_VAR=CMD_6_2_2_4 PAT_VAR=PAT_6_2_2_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.1 — Аудит изменений sudoers
define CMD_6_2_3_1
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/sudo'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/sudo' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_1

define PAT_6_2_3_1
-w[[:space:]]+/etc/sudoers[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+scope
-w[[:space:]]+/etc/sudoers\.d[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+scope
endef
export PAT_6_2_3_1

check-6.2.3.1:
	@ID=6.2.3.1 TITLE='Аудит изменений sudoers' MODE=match CMD_VAR=CMD_6_2_3_1 PAT_VAR=PAT_6_2_3_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.2 — Аудит действий от другого пользователя
define CMD_6_2_3_2
auditctl -l | grep execve
grep -Ps -- 'execve' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_2

define PAT_6_2_3_2
arch=b64.*euid!=uid.*execve.*user_emulation
arch=b32.*euid!=uid.*execve.*user_emulation
endef
export PAT_6_2_3_2

check-6.2.3.2:
	@ID=6.2.3.2 TITLE='Аудит действий от другого пользователя' MODE=match CMD_VAR=CMD_6_2_3_2 PAT_VAR=PAT_6_2_3_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.3 — Аудит изменений файла журнала sudo
define CMD_6_2_3_3
grep -rPi '^\h*Defaults\h+.*logfile\h*=' /etc/sudoers*
auditctl -l | grep -Ps -- 'sudo.log'
grep -Ps -- 'sudo.log' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_3

define PAT_6_2_3_3
Defaults[[:space:]]+.*logfile[[:space:]]*=
sudo\.log.*-k[[:space:]]+sudo_log_file
endef
export PAT_6_2_3_3

check-6.2.3.3:
	@ID=6.2.3.3 TITLE='Аудит изменений файла журнала sudo' MODE=match CMD_VAR=CMD_6_2_3_3 PAT_VAR=PAT_6_2_3_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.4 — Аудит изменения даты и времени
define CMD_6_2_3_4
auditctl -l | grep -Ps -- '(adjtimex|settimeofday|clock_settime)'
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/localtime'
grep -Ps -- '(adjtimex|settimeofday|clock_settime)' /etc/audit/rules.d/*.rules
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/localtime' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_4

define PAT_6_2_3_4
(adjtimex|settimeofday).*time-change
clock_settime.*time-change
/etc/localtime.*time-change
endef
export PAT_6_2_3_4

check-6.2.3.4:
	@ID=6.2.3.4 TITLE='Аудит изменения даты и времени' MODE=match CMD_VAR=CMD_6_2_3_4 PAT_VAR=PAT_6_2_3_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.5 — Аудит изменения имени хоста и домена
define CMD_6_2_3_5
auditctl -l | grep -Ps -- 'sethostname|setdomainname'
grep -Ps -- 'sethostname|setdomainname' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_5

define PAT_6_2_3_5
arch=b32.*sethostname.*setdomainname.*system-locale
arch=b64.*sethostname.*setdomainname.*system-locale
endef
export PAT_6_2_3_5

check-6.2.3.5:
	@ID=6.2.3.5 TITLE='Аудит изменения имени хоста и домена' MODE=match CMD_VAR=CMD_6_2_3_5 PAT_VAR=PAT_6_2_3_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.6 — Аудит изменений /etc/issue и /etc/issue.net
define CMD_6_2_3_6
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/issue'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/issue' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_6

define PAT_6_2_3_6
-w[[:space:]]+/etc/issue[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale
-w[[:space:]]+/etc/issue\.net[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale
endef
export PAT_6_2_3_6

check-6.2.3.6:
	@ID=6.2.3.6 TITLE='Аудит изменений /etc/issue и /etc/issue.net' MODE=match CMD_VAR=CMD_6_2_3_6 PAT_VAR=PAT_6_2_3_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.7 — Аудит изменений /etc/hosts и /etc/hostname
define CMD_6_2_3_7
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/host'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/host' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_7

define PAT_6_2_3_7
-w[[:space:]]+/etc/hosts[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale
-w[[:space:]]+/etc/hostname[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale
endef
export PAT_6_2_3_7

check-6.2.3.7:
	@ID=6.2.3.7 TITLE='Аудит изменений /etc/hosts и /etc/hostname' MODE=match CMD_VAR=CMD_6_2_3_7 PAT_VAR=PAT_6_2_3_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.8 — Аудит изменений /etc/network и /etc/networks
define CMD_6_2_3_8
auditctl -l | grep -Ps -- '\/etc\/net'
grep -Ps -- '\/etc\/net' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_8

define PAT_6_2_3_8
-w[[:space:]]+/etc/network[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale
-w[[:space:]]+/etc/networks[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale
endef
export PAT_6_2_3_8

check-6.2.3.8:
	@ID=6.2.3.8 TITLE='Аудит изменений /etc/network и /etc/networks' MODE=match CMD_VAR=CMD_6_2_3_8 PAT_VAR=PAT_6_2_3_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.9 — Аудит изменений конфигурации netplan
define CMD_6_2_3_9
auditctl -l | grep -Ps -- '\/etc\/netplan'
grep -Ps -- '\/etc\/netplan' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_9

define PAT_6_2_3_9
-w[[:space:]]+/etc/netplan[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale
endef
export PAT_6_2_3_9

check-6.2.3.9:
	@ID=6.2.3.9 TITLE='Аудит изменений конфигурации netplan' MODE=match CMD_VAR=CMD_6_2_3_9 PAT_VAR=PAT_6_2_3_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.10 — Аудит запуска привилегированных команд
define CMD_6_2_3_10
for P in $$(findmnt -n -l -k -it $$(awk '/nodev/ { print $$2 }' /proc/filesystems | paste -sd,) | grep -Pv 'noexec|nosuid' | awk '{print $$1}'); do find "$$P" -xdev -perm /6000 -type f; done | while read -r f; do grep -q "$$f" /etc/audit/rules.d/*.rules && echo "OK: $$f" || echo "Warning: $$f not found"; done
for P in $$(findmnt -n -l -k -it $$(awk '/nodev/ { print $$2 }' /proc/filesystems | paste -sd,) | grep -Pv 'noexec|nosuid' | awk '{print $$1}'); do find "$$P" -xdev -perm /6000 -type f; done | while read -r f; do auditctl -l | grep -q "$$f" && echo "OK: $$f" || echo "Warning: $$f not found in running"; done
endef
export CMD_6_2_3_10

define PAT_6_2_3_10
OK:
!Warning:
endef
export PAT_6_2_3_10

check-6.2.3.10:
	@ID=6.2.3.10 TITLE='Аудит запуска привилегированных команд' MODE=match CMD_VAR=CMD_6_2_3_10 PAT_VAR=PAT_6_2_3_10 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.11 — Аудит изменений группы /etc/group
define CMD_6_2_3_11
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/group'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/group' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_11

define PAT_6_2_3_11
-w[[:space:]]+/etc/group[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity
endef
export PAT_6_2_3_11

check-6.2.3.11:
	@ID=6.2.3.11 TITLE='Аудит изменений группы /etc/group' MODE=match CMD_VAR=CMD_6_2_3_11 PAT_VAR=PAT_6_2_3_11 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.12 — Аудит изменений /etc/passwd
define CMD_6_2_3_12
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/passwd'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/passwd' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_12

define PAT_6_2_3_12
-w[[:space:]]+/etc/passwd[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity
endef
export PAT_6_2_3_12

check-6.2.3.12:
	@ID=6.2.3.12 TITLE='Аудит изменений /etc/passwd' MODE=match CMD_VAR=CMD_6_2_3_12 PAT_VAR=PAT_6_2_3_12 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.13 — Аудит изменений /etc/shadow и /etc/gshadow
define CMD_6_2_3_13
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*shadow'
grep -Ps -- 'shadow' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_13

define PAT_6_2_3_13
-w[[:space:]]+/etc/shadow[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity
-w[[:space:]]+/etc/gshadow[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity
endef
export PAT_6_2_3_13

check-6.2.3.13:
	@ID=6.2.3.13 TITLE='Аудит изменений /etc/shadow и /etc/gshadow' MODE=match CMD_VAR=CMD_6_2_3_13 PAT_VAR=PAT_6_2_3_13 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.14 — Аудит изменений /etc/security/opasswd
define CMD_6_2_3_14
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/security\/opasswd'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/security\/opasswd' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_14

define PAT_6_2_3_14
-w[[:space:]]+/etc/security/opasswd[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity
endef
export PAT_6_2_3_14

check-6.2.3.14:
	@ID=6.2.3.14 TITLE='Аудит изменений /etc/security/opasswd' MODE=match CMD_VAR=CMD_6_2_3_14 PAT_VAR=PAT_6_2_3_14 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.15 — Аудит изменений nsswitch.conf
define CMD_6_2_3_15
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/nsswitch.conf'
grep -Ps -- 'nsswitch.conf' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_15

define PAT_6_2_3_15
-w /etc/nsswitch\.conf[[:space:]]+-p wa[[:space:]]+-k identity[[:space:]]+/etc/audit/rules\.d/
audit/rules\.d/[^[:space:]]*:.*-w /etc/nsswitch\.conf[[:space:]]+-p wa[[:space:]]+-k identity
endef
export PAT_6_2_3_15

check-6.2.3.15:
	@ID=6.2.3.15 TITLE='Аудит изменений nsswitch.conf' MODE=match CMD_VAR=CMD_6_2_3_15 PAT_VAR=PAT_6_2_3_15 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.16 — Аудит изменений pam.conf и pam.d
define CMD_6_2_3_16
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/pam'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/pam' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_16

define PAT_6_2_3_16
-w /etc/pam\.conf[[:space:]]+-p wa[[:space:]]+-k identity
-w /etc/pam\.d[[:space:]]+-p wa[[:space:]]+-k identity
endef
export PAT_6_2_3_16

check-6.2.3.16:
	@ID=6.2.3.16 TITLE='Аудит изменений pam.conf и pam.d' MODE=match CMD_VAR=CMD_6_2_3_16 PAT_VAR=PAT_6_2_3_16 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.17 — Аудит неудачных попыток доступа к файлам
define CMD_6_2_3_17
grep -Ps -- '^ *-a *always,exit.*-S.*(creat|open).*(exit=-EACCES|exit=-EPERM).*key= *access' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- '^ *-a *always,exit.*-S.*(creat|open).*(exit=-EACCES|exit=-EPERM).*key=access'
endef
export CMD_6_2_3_17

define PAT_6_2_3_17
always,exit.*creat.*exit=-EACCES.*(key=access|-k[[:space:]]+access)
always,exit.*creat.*exit=-EPERM.*(key=access|-k[[:space:]]+access)
endef
export PAT_6_2_3_17

check-6.2.3.17:
	@ID=6.2.3.17 TITLE='Аудит неудачных попыток доступа к файлам' MODE=match CMD_VAR=CMD_6_2_3_17 PAT_VAR=PAT_6_2_3_17 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.18 — Аудит изменения прав и атрибутов файлов
define CMD_6_2_3_18
grep -Ps -- '^ *-a *always,exit.*(chmod|chown|setxattr|removexattr).*auid>=.*key= *perm_mod' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- '^ *-a *always,exit.*(chmod|chown|setxattr|removexattr).*auid>=.*key=perm_mod'
endef
export CMD_6_2_3_18

define PAT_6_2_3_18
arch=b64.*(chmod|chown|setxattr|removexattr).*auid>=.*perm_mod
arch=b32.*(chmod|chown|setxattr|removexattr).*auid>=.*perm_mod
endef
export PAT_6_2_3_18

check-6.2.3.18:
	@ID=6.2.3.18 TITLE='Аудит изменения прав и атрибутов файлов' MODE=match CMD_VAR=CMD_6_2_3_18 PAT_VAR=PAT_6_2_3_18 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.19 — Аудит монтирования файловых систем
define CMD_6_2_3_19
grep -Ps -- '^ *-a *always,exit.*-S *mount.*auid>=.*key= *mounts' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- '^ *-a *always,exit.*-S *mount.*auid>=.*key=mounts'
endef
export CMD_6_2_3_19

define PAT_6_2_3_19
arch=b64.*-S[[:space:]]+mount.*auid>=.*(key=mounts|-k[[:space:]]+mounts)
arch=b32.*-S[[:space:]]+mount.*auid>=.*(key=mounts|-k[[:space:]]+mounts)
endef
export PAT_6_2_3_19

check-6.2.3.19:
	@ID=6.2.3.19 TITLE='Аудит монтирования файловых систем' MODE=match CMD_VAR=CMD_6_2_3_19 PAT_VAR=PAT_6_2_3_19 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.20 — Аудит запуска и завершения сессий
define CMD_6_2_3_20
auditctl -l | grep -Ps -- '(\/var\/run\/utmp|\/var\/log\/wtmp|\/var\/log\/btmp)'
grep -Ps -- '(\/var\/run\/utmp|\/var\/log\/wtmp|\/var\/log\/btmp)' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_20

define PAT_6_2_3_20
-w /var/run/utmp[[:space:]]+-p wa[[:space:]]+-k session
-w /var/log/wtmp[[:space:]]+-p wa[[:space:]]+-k session
-w /var/log/btmp[[:space:]]+-p wa[[:space:]]+-k session
endef
export PAT_6_2_3_20

check-6.2.3.20:
	@ID=6.2.3.20 TITLE='Аудит запуска и завершения сессий' MODE=match CMD_VAR=CMD_6_2_3_20 PAT_VAR=PAT_6_2_3_20 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.21 — Аудит входов и выходов из системы
define CMD_6_2_3_21
auditctl -l | grep -Ps -- '(lastlog|faillock)'
grep -Ps -- '(lastlog|faillock)' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_21

define PAT_6_2_3_21
-w /var/log/lastlog[[:space:]]+-p wa[[:space:]]+-k logins
-w /var/run/faillock[[:space:]]+-p wa[[:space:]]+-k logins
endef
export PAT_6_2_3_21

check-6.2.3.21:
	@ID=6.2.3.21 TITLE='Аудит входов и выходов из системы' MODE=match CMD_VAR=CMD_6_2_3_21 PAT_VAR=PAT_6_2_3_21 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.22 — Аудит удаления файлов пользователями
define CMD_6_2_3_22
grep -Ps -- '^ *-a *always,exit.*-S.*(unlink|rename).*auid>=.*key= *delete' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- '^ *-a *always,exit.*-S.*(unlink|rename).*auid>=.*key=delete'
endef
export CMD_6_2_3_22

define PAT_6_2_3_22
arch=b64.*unlink.*rename.*auid>=.*(key=delete|-k[[:space:]]+delete)
arch=b32.*unlink.*rename.*auid>=.*(key=delete|-k[[:space:]]+delete)
endef
export PAT_6_2_3_22

check-6.2.3.22:
	@ID=6.2.3.22 TITLE='Аудит удаления файлов пользователями' MODE=match CMD_VAR=CMD_6_2_3_22 PAT_VAR=PAT_6_2_3_22 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.23 — Аудит изменений конфигурации AppArmor
define CMD_6_2_3_23
auditctl -l | grep -Ps -- 'apparmor'
grep -Ps -- 'apparmor' /etc/audit/rules.d/*.rules
endef
export CMD_6_2_3_23

define PAT_6_2_3_23
-w /etc/apparmor/[[:space:]]+-p wa[[:space:]]+-k MAC-policy
-w /etc/apparmor\.d/[[:space:]]+-p wa[[:space:]]+-k MAC-policy
endef
export PAT_6_2_3_23

check-6.2.3.23:
	@ID=6.2.3.23 TITLE='Аудит изменений конфигурации AppArmor' MODE=match CMD_VAR=CMD_6_2_3_23 PAT_VAR=PAT_6_2_3_23 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.24 — Аудит использования команды chcon
define CMD_6_2_3_24
grep -Ps -- '^ *-a *always,exit.*path=\/usr\/bin\/chcon.*perm=x.*key= *perm_chng' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- 'path=\/usr\/bin\/chcon.*perm=x.*key=perm_chng'
endef
export CMD_6_2_3_24

define PAT_6_2_3_24
path=/usr/bin/chcon.*auid>=.*auid!=unset.*perm_chng
rules\.d/[^[:space:]]*:.*path=/usr/bin/chcon.*perm_chng
endef
export PAT_6_2_3_24

check-6.2.3.24:
	@ID=6.2.3.24 TITLE='Аудит использования команды chcon' MODE=match CMD_VAR=CMD_6_2_3_24 PAT_VAR=PAT_6_2_3_24 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.25 — Аудит использования команды setfacl
define CMD_6_2_3_25
grep -Ps -- '^ *-a *always,exit.*path=\/usr\/bin\/setfacl.*perm=x.*key= *perm_chng' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- 'path=\/usr\/bin\/setfacl.*perm=x.*key=perm_chng'
endef
export CMD_6_2_3_25

define PAT_6_2_3_25
path=/usr/bin/setfacl.*auid>=.*auid!=unset.*perm_chng
rules\.d/[^[:space:]]*:.*path=/usr/bin/setfacl.*perm_chng
endef
export PAT_6_2_3_25

check-6.2.3.25:
	@ID=6.2.3.25 TITLE='Аудит использования команды setfacl' MODE=match CMD_VAR=CMD_6_2_3_25 PAT_VAR=PAT_6_2_3_25 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.26 — Аудит использования команды chacl
define CMD_6_2_3_26
grep -Ps -- '^ *-a *always,exit.*path=\/usr\/bin\/chacl.*perm=x.*key= *perm_chng' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- 'path=\/usr\/bin\/chacl.*perm=x.*key=perm_chng'
endef
export CMD_6_2_3_26

define PAT_6_2_3_26
path=/usr/bin/chacl.*auid>=.*auid!=unset.*perm_chng
rules\.d/[^[:space:]]*:.*path=/usr/bin/chacl.*perm_chng
endef
export PAT_6_2_3_26

check-6.2.3.26:
	@ID=6.2.3.26 TITLE='Аудит использования команды chacl' MODE=match CMD_VAR=CMD_6_2_3_26 PAT_VAR=PAT_6_2_3_26 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.27 — Аудит использования команды usermod
define CMD_6_2_3_27
grep -Ps -- '^ *-a *always,exit.*path=\/usr\/sbin\/usermod.*perm=x.*key= *usermod' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- 'path=\/usr\/sbin\/usermod.*perm=x.*key=usermod'
endef
export CMD_6_2_3_27

define PAT_6_2_3_27
path=/usr/sbin/usermod.*auid>=.*auid!=unset.*(key=usermod|-k[[:space:]]+usermod)
rules\.d/[^[:space:]]*:.*path=/usr/sbin/usermod.*perm=x.*(key=usermod|-k[[:space:]]+usermod)
endef
export PAT_6_2_3_27

check-6.2.3.27:
	@ID=6.2.3.27 TITLE='Аудит использования команды usermod' MODE=match CMD_VAR=CMD_6_2_3_27 PAT_VAR=PAT_6_2_3_27 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.28 — Аудит загрузки и выгрузки модулей ядра
define CMD_6_2_3_28
grep -Ps -- '^ *-a *always,exit.*-S.*(init_module|finit_module|delete_module|create_module|query_module).*key= *kernel_modules' /etc/audit/rules.d/*.rules
grep -Ps -- '^ *-a *always,exit.*path=\/usr\/bin\/kmod.*perm=x.*key= *kernel_modules' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- '(init_module|finit_module|delete_module|create_module|query_module).*key=kernel_modules'
auditctl -l | grep -Ps -- 'path=\/usr\/bin\/kmod.*key=kernel_modules'
for f in /usr/sbin/lsmod /usr/sbin/rmmod /usr/sbin/insmod /usr/sbin/modinfo /usr/sbin/modprobe /usr/sbin/depmod; do [ "$$(readlink -f "$$f")" = "$$(readlink -f /bin/kmod)" ] && echo "OK: $$f" || echo "Issue: $$f"; done
endef
export CMD_6_2_3_28

define PAT_6_2_3_28
always,exit.*init_module.*finit_module.*delete_module.*create_module.*query_module.*kernel_modules
path=/usr/bin/kmod.*perm=x.*kernel_modules
OK:[[:space:]]+/usr/sbin/
!Issue:
endef
export PAT_6_2_3_28

check-6.2.3.28:
	@ID=6.2.3.28 TITLE='Аудит загрузки и выгрузки модулей ядра' MODE=match CMD_VAR=CMD_6_2_3_28 PAT_VAR=PAT_6_2_3_28 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.29 — Неизменяемость конфигурации аудита
define CMD_6_2_3_29
grep -Ph -- '^\h*-e\h+2\b' /etc/audit/rules.d/*.rules | tail -1
endef
export CMD_6_2_3_29

define PAT_6_2_3_29
^-e[[:space:]]+2$$
endef
export PAT_6_2_3_29

check-6.2.3.29:
	@ID=6.2.3.29 TITLE='Неизменяемость конфигурации аудита' MODE=match CMD_VAR=CMD_6_2_3_29 PAT_VAR=PAT_6_2_3_29 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.3.30 — Совпадение активных и дисковых правил аудита
define CMD_6_2_3_30
augenrules --check
endef
export CMD_6_2_3_30

define PAT_6_2_3_30
augenrules:[[:space:]]+No change
endef
export PAT_6_2_3_30

check-6.2.3.30:
	@ID=6.2.3.30 TITLE='Совпадение активных и дисковых правил аудита' MODE=match CMD_VAR=CMD_6_2_3_30 PAT_VAR=PAT_6_2_3_30 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.4.1 — Права на каталог журналов auditd
define CMD_6_2_4_1
l_audit_log_directory="$$(dirname "$$(awk -F= '/^\s*log_file\s*/{print $$2}' /etc/audit/auditd.conf | xargs)")"
stat -Lc '%#a' "$$l_audit_log_directory"
endef
export CMD_6_2_4_1

define PAT_6_2_4_1
(^|[[:space:]])0?[0-7][0145]0([[:space:]]|$$)
endef
export PAT_6_2_4_1

check-6.2.4.1:
	@ID=6.2.4.1 TITLE='Права на каталог журналов auditd' MODE=match CMD_VAR=CMD_6_2_4_1 PAT_VAR=PAT_6_2_4_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.4.2 — Права на файлы журналов auditd
define CMD_6_2_4_2
l_audit_log_directory="$$(dirname "$$(awk -F= '/^\s*log_file\s*/{print $$2}' /etc/audit/auditd.conf | xargs)")"
find "$$l_audit_log_directory" -maxdepth 1 -type f -perm /0137 -print
endef
export CMD_6_2_4_2

check-6.2.4.2:
	@ID=6.2.4.2 TITLE='Права на файлы журналов auditd' MODE=empty CMD_VAR=CMD_6_2_4_2 PAT_VAR=PAT_6_2_4_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.4.3 — Владелец файлов журналов auditd
define CMD_6_2_4_3
l_audit_log_directory="$$(dirname "$$(awk -F= '/^\s*log_file\s*/{print $$2}' /etc/audit/auditd.conf | xargs)")"
find "$$l_audit_log_directory" -maxdepth 1 -type f ! -user root -print
endef
export CMD_6_2_4_3

check-6.2.4.3:
	@ID=6.2.4.3 TITLE='Владелец файлов журналов auditd' MODE=empty CMD_VAR=CMD_6_2_4_3 PAT_VAR=PAT_6_2_4_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.4.4 — Группа файлов журналов auditd
define CMD_6_2_4_4
grep -Piws '^\h*log_group\h*=\h*\H+\b' /etc/audit/auditd.conf
l_fpath="$$(dirname "$$(awk -F "=" '/^\s*log_file/ {print $$2}' /etc/audit/auditd.conf | xargs)")"
find -L "$$l_fpath" -maxdepth 1 -not -path "$$l_fpath"/lost+found -type f \( ! -group root -a ! -group adm \) -exec ls -l {} +
endef
export CMD_6_2_4_4

define PAT_6_2_4_4
(^|[[:space:]])log_group[[:space:]]*=[[:space:]]*(adm|root)([[:space:]]|$$)
!(^|[[:space:]])-[rwxstST-]{9}[[:space:]]+[0-9]+
endef
export PAT_6_2_4_4

check-6.2.4.4:
	@ID=6.2.4.4 TITLE='Группа файлов журналов auditd' MODE=match CMD_VAR=CMD_6_2_4_4 PAT_VAR=PAT_6_2_4_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.4.5 — Права на конфигурацию auditd
define CMD_6_2_4_5
find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) -exec stat -Lc '%#a %n' {} +
endef
export CMD_6_2_4_5

define PAT_6_2_4_5
(^|[[:space:]])0[0-7][0145]0([[:space:]]|$$)
!(^|[[:space:]])0[0-7]([2367][0-7]|[0145][1-7])
endef
export PAT_6_2_4_5

check-6.2.4.5:
	@ID=6.2.4.5 TITLE='Права на конфигурацию auditd' MODE=match CMD_VAR=CMD_6_2_4_5 PAT_VAR=PAT_6_2_4_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.4.6 — Владелец файлов конфигурации auditd
define CMD_6_2_4_6
find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -user root
endef
export CMD_6_2_4_6

check-6.2.4.6:
	@ID=6.2.4.6 TITLE='Владелец файлов конфигурации auditd' MODE=empty CMD_VAR=CMD_6_2_4_6 PAT_VAR=PAT_6_2_4_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.4.7 — Группа файлов конфигурации auditd
define CMD_6_2_4_7
find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -group root
endef
export CMD_6_2_4_7

check-6.2.4.7:
	@ID=6.2.4.7 TITLE='Группа файлов конфигурации auditd' MODE=empty CMD_VAR=CMD_6_2_4_7 PAT_VAR=PAT_6_2_4_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.4.8 — Права на утилиты аудита
define CMD_6_2_4_8
stat -Lc '%#a %n' /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules
endef
export CMD_6_2_4_8

define PAT_6_2_4_8
(^|[[:space:]])0[0-7][0145][0145]([[:space:]]|$$)
!(^|[[:space:]])0[0-7]([2367][0-7]|[0145][2367])
endef
export PAT_6_2_4_8

check-6.2.4.8:
	@ID=6.2.4.8 TITLE='Права на утилиты аудита' MODE=match CMD_VAR=CMD_6_2_4_8 PAT_VAR=PAT_6_2_4_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.4.9 — Владелец утилит аудита
define CMD_6_2_4_9
stat -Lc '%n %U' /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules | awk '$$2 != "root" {print}'
endef
export CMD_6_2_4_9

check-6.2.4.9:
	@ID=6.2.4.9 TITLE='Владелец утилит аудита' MODE=empty CMD_VAR=CMD_6_2_4_9 PAT_VAR=PAT_6_2_4_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.2.4.10 — Группа утилит аудита
define CMD_6_2_4_10
stat -Lc '%n %G' /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules | awk '$$2 != "root" {print}'
endef
export CMD_6_2_4_10

check-6.2.4.10:
	@ID=6.2.4.10 TITLE='Группа утилит аудита' MODE=empty CMD_VAR=CMD_6_2_4_10 PAT_VAR=PAT_6_2_4_10 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.3.1 — Установка AIDE и aide-common
define CMD_6_3_1
dpkg-query -s aide &>/dev/null && echo "aide is installed"
dpkg-query -s aide-common &>/dev/null && echo "aide-common is installed"
endef
export CMD_6_3_1

define PAT_6_3_1
(^|[[:space:]])aide is installed([[:space:]]|$$)
aide-common is installed
endef
export PAT_6_3_1

check-6.3.1:
	@ID=6.3.1 TITLE='Установка AIDE и aide-common' MODE=match CMD_VAR=CMD_6_3_1 PAT_VAR=PAT_6_3_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.3.2 — Ежедневная проверка целостности AIDE
define CMD_6_3_2
systemctl list-unit-files | awk '$$1~/^dailyaidecheck\.(timer|service)$$/{print $$1 "\t" $$2}'
systemctl is-active dailyaidecheck.timer
endef
export CMD_6_3_2

define PAT_6_3_2
dailyaidecheck\.timer[[:space:]]+enabled
dailyaidecheck\.service[[:space:]]+(static|enabled)
(^|[[:space:]])active([[:space:]]|$$)
endef
export PAT_6_3_2

check-6.3.2:
	@ID=6.3.2 TITLE='Ежедневная проверка целостности AIDE' MODE=match CMD_VAR=CMD_6_3_2 PAT_VAR=PAT_6_3_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 6.3.3 — Контроль целостности утилит аудита в AIDE
define CMD_6_3_3
whereis aide
find -L /etc -type f -name 'aide.conf'
for f in auditctl auditd ausearch aureport autrace augenrules; do aide --config /etc/aide/aide.conf -p f:/sbin/$$f; done
endef
export CMD_6_3_3

define PAT_6_3_3
/sbin/(auditctl|auditd|ausearch|aureport|autrace|augenrules) includes:
p i n u g s b acl xattrs sha512
!Missing
endef
export PAT_6_3_3

check-6.3.3:
	@ID=6.3.3 TITLE='Контроль целостности утилит аудита в AIDE' MODE=match CMD_VAR=CMD_6_3_3 PAT_VAR=PAT_6_3_3 $(PYTHON) "$(KIT_DIR)audit.py" run
```

## Раздел 7 CIS — System Maintenance

Файл: `Makefile.7-system-maintenance` · отчёт: `reports/7-system-maintenance.md`

```makefile
# Makefile.7-system-maintenance
# Раздел 7 CIS — System Maintenance
# Сгенерировано из [[Чек-лист аудита Ubuntu 24.04 (CIS)]]
# Запуск: make -f Makefile.7-system-maintenance report

include audit.mk

TABLE_ID := 7
TABLE_TITLE := 7 System Maintenance
REPORT := reports/7-system-maintenance.md

CHECKS := \
  check-7.1.1 \
  check-7.1.2 \
  check-7.1.3 \
  check-7.1.4 \
  check-7.1.5 \
  check-7.1.6 \
  check-7.1.7 \
  check-7.1.8 \
  check-7.1.9 \
  check-7.1.10 \
  check-7.1.11 \
  check-7.1.12 \
  check-7.1.13 \
  check-7.2.1 \
  check-7.2.2 \
  check-7.2.3 \
  check-7.2.4 \
  check-7.2.5 \
  check-7.2.6 \
  check-7.2.7 \
  check-7.2.8 \
  check-7.2.9 \
  check-7.2.10

# 7.1.1 — Права на файл /etc/passwd
define CMD_7_1_1
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/passwd
endef
export CMD_7_1_1

define PAT_7_1_1
Access: \(0?[0-7][04][04]/
Uid: \( 0/ root\)
Gid: \( 0/ root\)
endef
export PAT_7_1_1

check-7.1.1:
	@ID=7.1.1 TITLE='Права на файл /etc/passwd' MODE=match CMD_VAR=CMD_7_1_1 PAT_VAR=PAT_7_1_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.2 — Права на файл /etc/passwd-
define CMD_7_1_2
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/passwd-
endef
export CMD_7_1_2

define PAT_7_1_2
Access: \(0?[0-7][04][04]/
Uid: \( 0/ root\)
Gid: \( 0/ root\)
endef
export PAT_7_1_2

check-7.1.2:
	@ID=7.1.2 TITLE='Права на файл /etc/passwd-' MODE=match CMD_VAR=CMD_7_1_2 PAT_VAR=PAT_7_1_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.3 — Права на файл /etc/group
define CMD_7_1_3
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/group
endef
export CMD_7_1_3

define PAT_7_1_3
Access: \(0?[0-7][04][04]/
Uid: \( 0/ root\)
Gid: \( 0/ root\)
endef
export PAT_7_1_3

check-7.1.3:
	@ID=7.1.3 TITLE='Права на файл /etc/group' MODE=match CMD_VAR=CMD_7_1_3 PAT_VAR=PAT_7_1_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.4 — Права на файл /etc/group-
define CMD_7_1_4
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/group-
endef
export CMD_7_1_4

define PAT_7_1_4
Access: \(0?[0-7][04][04]/
Uid: \( 0/ root\)
Gid: \( 0/ root\)
endef
export PAT_7_1_4

check-7.1.4:
	@ID=7.1.4 TITLE='Права на файл /etc/group-' MODE=match CMD_VAR=CMD_7_1_4 PAT_VAR=PAT_7_1_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.5 — Права на файл /etc/shadow
define CMD_7_1_5
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/shadow
endef
export CMD_7_1_5

define PAT_7_1_5
Access: \(0?[0-7][04]0/
Uid: \( 0/ root\)
Gid: \( (0/ root|42/ shadow)\)
endef
export PAT_7_1_5

check-7.1.5:
	@ID=7.1.5 TITLE='Права на файл /etc/shadow' MODE=match CMD_VAR=CMD_7_1_5 PAT_VAR=PAT_7_1_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.6 — Права на файл /etc/shadow-
define CMD_7_1_6
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/shadow-
endef
export CMD_7_1_6

define PAT_7_1_6
Access: \(0?[0-7][04]0/
Uid: \( 0/ root\)
Gid: \( 42/ shadow\)
endef
export PAT_7_1_6

check-7.1.6:
	@ID=7.1.6 TITLE='Права на файл /etc/shadow-' MODE=match CMD_VAR=CMD_7_1_6 PAT_VAR=PAT_7_1_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.7 — Права на файл /etc/gshadow
define CMD_7_1_7
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/gshadow
endef
export CMD_7_1_7

define PAT_7_1_7
Access: \(0?[0-7][04]0/
Uid: \( 0/ root\)
Gid: \( (0/ root|42/ shadow)\)
endef
export PAT_7_1_7

check-7.1.7:
	@ID=7.1.7 TITLE='Права на файл /etc/gshadow' MODE=match CMD_VAR=CMD_7_1_7 PAT_VAR=PAT_7_1_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.8 — Права на файл /etc/gshadow-
define CMD_7_1_8
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/gshadow-
endef
export CMD_7_1_8

define PAT_7_1_8
(Access: \(0?[0-7][04]0/.*Uid: \( 0/ root\) Gid: \( (0/ root|42/ shadow)\)|gshadow-.*No such file or directory|No such file or directory.*gshadow-)
endef
export PAT_7_1_8

check-7.1.8:
	@ID=7.1.8 TITLE='Права на файл /etc/gshadow-' MODE=match CMD_VAR=CMD_7_1_8 PAT_VAR=PAT_7_1_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.9 — Права на файл /etc/shells
define CMD_7_1_9
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/shells
endef
export CMD_7_1_9

define PAT_7_1_9
Access: \(0?[0-7][04][04]/
Uid: \( 0/ root\)
Gid: \( 0/ root\)
endef
export PAT_7_1_9

check-7.1.9:
	@ID=7.1.9 TITLE='Права на файл /etc/shells' MODE=match CMD_VAR=CMD_7_1_9 PAT_VAR=PAT_7_1_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.10 — Права на /etc/security/opasswd
define CMD_7_1_10
[ -e "/etc/security/opasswd" ] && stat -Lc '%n Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/security/opasswd
[ -e "/etc/security/opasswd.old" ] && stat -Lc '%n Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/security/opasswd.old
endef
export CMD_7_1_10

define PAT_7_1_10
!Access: \([0-9]*[1-7]/
!Access: \([0-9]*[1-7]0/
!Uid: \( ([1-9][0-9]*/|0/ [^r])
!Gid: \( ([1-9][0-9]*/|0/ [^r])
endef
export PAT_7_1_10

check-7.1.10:
	@ID=7.1.10 TITLE='Права на /etc/security/opasswd' MODE=match CMD_VAR=CMD_7_1_10 PAT_VAR=PAT_7_1_10 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.11 — Файлы и каталоги, доступные на запись всем
define CMD_7_1_11
find / -xdev -type f -perm -0002 2>/dev/null
find / -xdev -type d -perm -0002 ! -perm -1000 2>/dev/null
endef
export CMD_7_1_11

check-7.1.11:
	@ID=7.1.11 TITLE='Файлы и каталоги, доступные на запись всем' MODE=empty CMD_VAR=CMD_7_1_11 PAT_VAR=PAT_7_1_11 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.12 — Файлы без владельца и группы
define CMD_7_1_12
find / -xdev \( -type f -o -type d \) \( -nouser -o -nogroup \) 2>/dev/null
endef
export CMD_7_1_12

check-7.1.12:
	@ID=7.1.12 TITLE='Файлы без владельца и группы' MODE=empty CMD_VAR=CMD_7_1_12 PAT_VAR=PAT_7_1_12 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.1.13 — Ревизия SUID и SGID файлов
define CMD_7_1_13
find / -xdev -type f \( -perm -4000 -o -perm -2000 \) 2>/dev/null
endef
export CMD_7_1_13

check-7.1.13:
	@ID=7.1.13 TITLE='Ревизия SUID и SGID файлов' MODE=manual CMD_VAR=CMD_7_1_13 PAT_VAR=PAT_7_1_13 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.2.1 — Теневые пароли в /etc/passwd
define CMD_7_2_1
awk -F: '($$2 != "x" ) { print "User: \"" $$1 "\" is not set to shadowed passwords "}' /etc/passwd
endef
export CMD_7_2_1

check-7.2.1:
	@ID=7.2.1 TITLE='Теневые пароли в /etc/passwd' MODE=empty CMD_VAR=CMD_7_2_1 PAT_VAR=PAT_7_2_1 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.2.2 — Пустые пароли в /etc/shadow
define CMD_7_2_2
awk -F: '($$2 == "" ) { print $$1 " does not have a password "}' /etc/shadow
endef
export CMD_7_2_2

check-7.2.2:
	@ID=7.2.2 TITLE='Пустые пароли в /etc/shadow' MODE=empty CMD_VAR=CMD_7_2_2 PAT_VAR=PAT_7_2_2 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.2.3 — Группы из /etc/passwd существуют в /etc/group
define CMD_7_2_3
comm -23 <(cut -d: -f4 /etc/passwd | sort -u) <(cut -d: -f3 /etc/group | sort -u)
endef
export CMD_7_2_3

check-7.2.3:
	@ID=7.2.3 TITLE='Группы из /etc/passwd существуют в /etc/group' MODE=empty CMD_VAR=CMD_7_2_3 PAT_VAR=PAT_7_2_3 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.2.4 — Пустая группа shadow
define CMD_7_2_4
awk -F: '($$1=="shadow") {print $$NF}' /etc/group
awk -F: -v g="$$(getent group shadow | cut -d: -f3)" '$$4 == g {print $$1}' /etc/passwd
endef
export CMD_7_2_4

check-7.2.4:
	@ID=7.2.4 TITLE='Пустая группа shadow' MODE=empty CMD_VAR=CMD_7_2_4 PAT_VAR=PAT_7_2_4 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.2.5 — Дубликаты UID в /etc/passwd
define CMD_7_2_5
cut -d: -f3 /etc/passwd | sort -n | uniq -c | awk '$$1 > 1'
endef
export CMD_7_2_5

check-7.2.5:
	@ID=7.2.5 TITLE='Дубликаты UID в /etc/passwd' MODE=empty CMD_VAR=CMD_7_2_5 PAT_VAR=PAT_7_2_5 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.2.6 — Дубликаты GID в /etc/group
define CMD_7_2_6
cut -d: -f3 /etc/group | sort -n | uniq -c | awk '$$1 > 1'
endef
export CMD_7_2_6

check-7.2.6:
	@ID=7.2.6 TITLE='Дубликаты GID в /etc/group' MODE=empty CMD_VAR=CMD_7_2_6 PAT_VAR=PAT_7_2_6 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.2.7 — Дубликаты имён пользователей
define CMD_7_2_7
cut -d: -f1 /etc/passwd | sort | uniq -c | awk '$$1 > 1'
endef
export CMD_7_2_7

check-7.2.7:
	@ID=7.2.7 TITLE='Дубликаты имён пользователей' MODE=empty CMD_VAR=CMD_7_2_7 PAT_VAR=PAT_7_2_7 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.2.8 — Дубликаты имён групп
define CMD_7_2_8
cut -d: -f1 /etc/group | sort | uniq -c | awk '$$1 > 1'
endef
export CMD_7_2_8

check-7.2.8:
	@ID=7.2.8 TITLE='Дубликаты имён групп' MODE=empty CMD_VAR=CMD_7_2_8 PAT_VAR=PAT_7_2_8 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.2.9 — Домашние каталоги интерактивных пользователей
define CMD_7_2_9
awk -F: '$$NF !~ /(nologin|false)$$/ {print $$1, $$(NF-1)}' /etc/passwd | while read -r u h; do [ -d "$$h" ] || echo "$$u: нет каталога $$h"; stat -Lc '%U %#a %n' "$$h"; done
endef
export CMD_7_2_9

define PAT_7_2_9
!нет каталога
!(^| )0?[0-7][0-7][1-7] /
!(^| )0?[0-7][2367][0-7] /
!(^| )root [0-9]+ /home/
endef
export PAT_7_2_9

check-7.2.9:
	@ID=7.2.9 TITLE='Домашние каталоги интерактивных пользователей' MODE=match CMD_VAR=CMD_7_2_9 PAT_VAR=PAT_7_2_9 $(PYTHON) "$(KIT_DIR)audit.py" run

# 7.2.10 — Права на dot-файлы пользователей
define CMD_7_2_10
find /home -maxdepth 2 \( -name .forward -o -name .rhost -o -name .netrc \) 2>/dev/null
find /home -maxdepth 2 -type f -name '.*' -exec stat -Lc '%a %U %G %n' {} + 2>/dev/null
endef
export CMD_7_2_10

define PAT_7_2_10
!(^| )/[^ ]*/\.(forward|rhost|netrc)( |$$)
!(^| )0?[0-7][123567][0-7] [^ ]+ [^ ]+ /
!(^| )0?[0-7][0-7][123567] [^ ]+ [^ ]+ /
!(^| )0?([0-57][0-7][0-7]|6[1-7][0-7]|60[1-7]) [^ ]+ [^ ]+ /[^ ]*/\.bash_history( |$$)
!(^| )[0-9]?[0-7]{3} root [^ ]+ /home/
!(^| )[0-9]?[0-7]{3} [^ ]+ root /home/
endef
export PAT_7_2_10

check-7.2.10:
	@ID=7.2.10 TITLE='Права на dot-файлы пользователей' MODE=match CMD_VAR=CMD_7_2_10 PAT_VAR=PAT_7_2_10 $(PYTHON) "$(KIT_DIR)audit.py" run
```

## Общие практики безопасности Ubuntu Server (закрытый контур)

Файл: `Makefile.8-general-practices` · отчёт: `reports/8-general-practices.md`

```makefile
# Makefile.8-general-practices
# Общие практики безопасности Ubuntu Server (закрытый контур)
# Сгенерировано из [[Чек-лист аудита Ubuntu 24.04 (CIS)]]
# Запуск: make -f Makefile.8-general-practices report

include audit.mk

TABLE_ID := 8
TABLE_TITLE := 8 General Practices (закрытый контур)
REPORT := reports/8-general-practices.md

CHECKS := \
  check-G1 \
  check-G2 \
  check-G3 \
  check-G4 \
  check-G5 \
  check-G6 \
  check-G7 \
  check-G8 \
  check-G9 \
  check-G10 \
  check-G11 \
  check-G12 \
  check-G13 \
  check-G14

# G1 — Внутренние доверенные зеркала APT
define CMD_G1
grep -RhsE '^[[:space:]]*(deb|URIs:)' /etc/apt/sources.list /etc/apt/sources.list.d/ 2>/dev/null | sort -u
endef
export CMD_G1

define PAT_G1
(deb[[:space:]]+https?://|URIs:[[:space:]]*https?://)
!archive\.ubuntu\.com
!security\.ubuntu\.com
!download\.vendor-example\.com
endef
export PAT_G1

check-G1:
	@ID=G1 TITLE='Внутренние доверенные зеркала APT' MODE=match CMD_VAR=CMD_G1 PAT_VAR=PAT_G1 $(PYTHON) "$(KIT_DIR)audit.py" run

# G2 — Автоматическое обновление безопасности и контроль расписания
define CMD_G2
systemctl is-enabled unattended-upgrades.service apt-daily.timer apt-daily-upgrade.timer 2>/dev/null
systemctl is-active unattended-upgrades.service
grep -RhE '^[[:space:]]*Unattended-Upgrade::(Allowed-Origins|Origins-Pattern)' /etc/apt/apt.conf.d/ 2>/dev/null
endef
export CMD_G2

define PAT_G2
enabled
!disabled
active
(Allowed-Origins|Origins-Pattern)
!archive\.ubuntu\.com
!security\.ubuntu\.com
endef
export PAT_G2

check-G2:
	@ID=G2 TITLE='Автоматическое обновление безопасности и контроль расписания' MODE=match CMD_VAR=CMD_G2 PAT_VAR=PAT_G2 $(PYTHON) "$(KIT_DIR)audit.py" run

# G3 — Ubuntu Pro/ESM/Livepatch или компенсирующий офлайн-регламент
define CMD_G3
pro status --format=json 2>/dev/null
ua status 2>/dev/null
canonical-livepatch status --verbose 2>/dev/null
endef
export CMD_G3

check-G3:
	@ID=G3 TITLE='Ubuntu Pro/ESM/Livepatch или компенсирующий офлайн-регламент' MODE=manual CMD_VAR=CMD_G3 PAT_VAR=PAT_G3 $(PYTHON) "$(KIT_DIR)audit.py" run

# G4 — Поддерживаемый релиз Ubuntu и план офлайн-обновления
define CMD_G4
lsb_release -ds
grep -E '^(NAME|VERSION_ID|VERSION_CODENAME)=' /etc/os-release
grep -E '^[[:space:]]*Prompt=' /etc/update-manager/release-upgrades 2>/dev/null
endef
export CMD_G4

define PAT_G4
Ubuntu 24\.04
VERSION_CODENAME=noble
Prompt=(lts|manual)
!Prompt=never
endef
export PAT_G4

check-G4:
	@ID=G4 TITLE='Поддерживаемый релиз Ubuntu и план офлайн-обновления' MODE=match CMD_VAR=CMD_G4 PAT_VAR=PAT_G4 $(PYTHON) "$(KIT_DIR)audit.py" run

# G5 — Утверждённый перечень ПО, отсутствие лишних snap/сторонних пакетов
define CMD_G5
test -f /etc/security/approved-packages.txt || echo 'NO_BASELINE'
comm -23 <(apt-mark showmanual | sort -u) <(sort /etc/security/approved-packages.txt) 2>/dev/null | sed 's/^/EXTRA_PKG: /'
snap list 2>/dev/null | tail -n +2 | sed 's/^/SNAP_PKG: /'
endef
export CMD_G5

define PAT_G5
!NO_BASELINE
!EXTRA_PKG:
!SNAP_PKG:
endef
export PAT_G5

check-G5:
	@ID=G5 TITLE='Утверждённый перечень ПО, отсутствие лишних snap/сторонних пакетов' MODE=match CMD_VAR=CMD_G5 PAT_VAR=PAT_G5 $(PYTHON) "$(KIT_DIR)audit.py" run

# G6 — Персональные учётные записи администраторов и наименьшие привилегии
define CMD_G6
awk -F: '$$3==0{print $$1}' /etc/passwd | paste -sd, -
getent group sudo 2>/dev/null | cut -d: -f4
passwd -S root
endef
export CMD_G6

define PAT_G6
^root[[:space:]]
root[[:space:]]+(L|LK|NP)([[:space:]]|$$)
endef
export PAT_G6

check-G6:
	@ID=G6 TITLE='Персональные учётные записи администраторов и наименьшие привилегии' MODE=match CMD_VAR=CMD_G6 PAT_VAR=PAT_G6 $(PYTHON) "$(KIT_DIR)audit.py" run

# G7 — Централизованная аутентификация LDAP/Kerberos/SSSD/AD
define CMD_G7
systemctl is-enabled sssd 2>/dev/null
systemctl is-active sssd 2>/dev/null
grep -E '^[[:space:]]*(domains|id_provider|auth_provider|ldap_uri|krb5_server)[[:space:]]*=' /etc/sssd/sssd.conf 2>/dev/null
realm list 2>/dev/null
endef
export CMD_G7

define PAT_G7
enabled
active
domains[[:space:]]*=
(id_provider[[:space:]]*=[[:space:]]*(ad|ldap|ipa|kerberos)|ldap_uri[[:space:]]*=|krb5_server[[:space:]]*=)
endef
export PAT_G7

check-G7:
	@ID=G7 TITLE='Централизованная аутентификация LDAP/Kerberos/SSSD/AD' MODE=match CMD_VAR=CMD_G7 PAT_VAR=PAT_G7 $(PYTHON) "$(KIT_DIR)audit.py" run

# G8 — MFA для административного SSH (FIDO2/U2F, TOTP/HOTP, смарт-карта)
define CMD_G8
sshd -T | grep -E '^(pubkeyauthentication|passwordauthentication|kbdinteractiveauthentication|authenticationmethods) '
grep -RhsE 'pam_(u2f|google_authenticator|oath)|pam_sss' /etc/pam.d/sshd /etc/pam.d/common-auth 2>/dev/null
grep -RhE '^(sk-ssh-ed25519@openssh.com|sk-ecdsa-sha2-nistp256@openssh.com)' /home/*/.ssh/authorized_keys /root/.ssh/authorized_keys 2>/dev/null
endef
export CMD_G8

define PAT_G8
pubkeyauthentication[[:space:]]+yes
passwordauthentication[[:space:]]+no
(pam_u2f|pam_google_authenticator|pam_oath|sk-ssh-ed25519@openssh.com|sk-ecdsa-sha2-nistp256@openssh.com)
endef
export PAT_G8

check-G8:
	@ID=G8 TITLE='MFA для административного SSH (FIDO2/U2F, TOTP/HOTP, смарт-карта)' MODE=match CMD_VAR=CMD_G8 PAT_VAR=PAT_G8 $(PYTHON) "$(KIT_DIR)audit.py" run

# G9 — Смарт-карты/PKI для консольного и SSH-доступа
define CMD_G9
dpkg-query -W -f='$${Package} $${Status}\n' opensc-pkcs11 libpam-sss sssd 2>/dev/null
grep -Ps 'pam_sss\.so.*(require_cert_auth|try_cert_auth)' /etc/pam.d/common-auth 2>/dev/null
dpkg -L opensc-pkcs11 2>/dev/null | grep 'opensc-pkcs11\.so$$'
endef
export CMD_G9

define PAT_G9
opensc-pkcs11[[:space:]]+install ok installed
libpam-sss[[:space:]]+install ok installed
pam_sss\.so.*(require_cert_auth|try_cert_auth)
opensc-pkcs11\.so
endef
export PAT_G9

check-G9:
	@ID=G9 TITLE='Смарт-карты/PKI для консольного и SSH-доступа' MODE=match CMD_VAR=CMD_G9 PAT_VAR=PAT_G9 $(PYTHON) "$(KIT_DIR)audit.py" run

# G10 — Консольная безопасность: Ctrl+Alt+Del и Magic SysRq отключены
define CMD_G10
systemctl is-enabled ctrl-alt-del.target
sysctl kernel.sysrq
grep -RsE '^[[:space:]]*kernel\.sysrq[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d/ 2>/dev/null
endef
export CMD_G10

define PAT_G10
masked
kernel\.sysrq[[:space:]]*=[[:space:]]*0
(sysctl\.conf|sysctl\.d/[^:[:space:]]*):kernel\.sysrq[[:space:]]*=[[:space:]]*0
endef
export PAT_G10

check-G10:
	@ID=G10 TITLE='Консольная безопасность: Ctrl+Alt+Del и Magic SysRq отключены' MODE=match CMD_VAR=CMD_G10 PAT_VAR=PAT_G10 $(PYTHON) "$(KIT_DIR)audit.py" run

# G11 — VPN для удалённого/межсетевого доступа
define CMD_G11
systemctl list-units --type=service --state=running | grep -Ei 'wg-quick|openvpn'
wg show 2>/dev/null
ufw status verbose | grep -E '(22/tcp|OpenSSH|Anywhere|Default)'
endef
export CMD_G11

define PAT_G11
Default:[[:space:]]+deny[[:space:]]+\(incoming\)
!ALLOW[[:space:]]+Anywhere
endef
export PAT_G11

check-G11:
	@ID=G11 TITLE='VPN для удалённого/межсетевого доступа' MODE=match CMD_VAR=CMD_G11 PAT_VAR=PAT_G11 $(PYTHON) "$(KIT_DIR)audit.py" run

# G12 — Внутренний CA, TLS-сертификаты и доверенные корни
define CMD_G12
find /usr/local/share/ca-certificates -type f -name '*.crt' -exec sh -c 'for f; do echo "CA: $$f"; openssl x509 -in "$$f" -noout -subject -enddate; openssl x509 -in "$$f" -checkend 0 >/dev/null 2>&1 || echo "EXPIRED: $$f"; done' sh {} + 2>/dev/null
find /usr/local/share/ca-certificates -type f -name '*.crt' 2>/dev/null | grep -q . || echo 'NO_INTERNAL_CA'
endef
export CMD_G12

define PAT_G12
!EXPIRED:
!NO_INTERNAL_CA
subject=CN[[:space:]]*=
endef
export PAT_G12

check-G12:
	@ID=G12 TITLE='Внутренний CA, TLS-сертификаты и доверенные корни' MODE=match CMD_VAR=CMD_G12 PAT_VAR=PAT_G12 $(PYTHON) "$(KIT_DIR)audit.py" run

# G13 — Криптографические библиотеки и политика TLS
define CMD_G13
openssl version -a | head -n 3
dpkg -l | awk '/^ii/ && $$2 ~ /^(openssl|libssl[0-9]|libgnutls[0-9]|libnss3)/ {print $$2, $$3}'
grep -RhsE '^[[:space:]]*(MinProtocol|CipherString)[[:space:]]*=' /etc/ssl/openssl.cnf /etc/ssl/openssl.cnf.d 2>/dev/null
endef
export CMD_G13

define PAT_G13
OpenSSL[[:space:]]+[0-9]+\.[0-9]+
MinProtocol[[:space:]]*=[[:space:]]*TLSv1\.[23]
!MinProtocol[[:space:]]*=[[:space:]]*(None|TLSv1(\.0|\.1)?)
!CipherString[[:space:]]*=[[:space:]]*DEFAULT@SECLEVEL=0
endef
export PAT_G13

check-G13:
	@ID=G13 TITLE='Криптографические библиотеки и политика TLS' MODE=match CMD_VAR=CMD_G13 PAT_VAR=PAT_G13 $(PYTHON) "$(KIT_DIR)audit.py" run

# G14 — Резервное копирование и проверка восстановления в закрытом контуре
define CMD_G14
command -v restic borgbackup duplicity rsnapshot 2>/dev/null
systemctl list-timers --all --no-pager | grep -Ei 'backup|borg|restic|duplicity|rsnapshot'
ls -lh /var/backups 2>/dev/null | tail -n 5
endef
export CMD_G14

check-G14:
	@ID=G14 TITLE='Резервное копирование и проверка восстановления в закрытом контуре' MODE=manual CMD_VAR=CMD_G14 PAT_VAR=PAT_G14 $(PYTHON) "$(KIT_DIR)audit.py" run
```
