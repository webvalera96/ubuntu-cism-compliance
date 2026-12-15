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
