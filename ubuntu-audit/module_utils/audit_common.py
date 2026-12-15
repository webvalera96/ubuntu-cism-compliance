"""Shared execution and evaluation engine for the Ubuntu audit modules.

This module intentionally uses only the Python standard library so it can be
imported both by Ansible modules on managed hosts and by unit tests.
"""

import os
import platform
import re
import socket
import subprocess
from datetime import datetime

DEFAULT_TIMEOUT = 60


def normalize(text):
    """Collapse all whitespace runs into single spaces, matching audit.py."""
    return re.sub(r"\s+", " ", text or "").strip()


def eval_match(patterns, combined):
    """Evaluate match-mode patterns using grep -Eiq, as the legacy kit did."""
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


def evaluate(mode, patterns, combined):
    """Evaluate combined command output according to the check mode."""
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


def validate_check(check):
    """Validate and normalize one check definition, raising ValueError."""
    if not isinstance(check, dict):
        raise ValueError("each check must be a mapping")

    cid = check.get("id")
    if not isinstance(cid, str) or not cid.strip():
        raise ValueError("check 'id' must be a non-empty string")

    title = check.get("title", "")
    if not isinstance(title, str):
        raise ValueError(f"check {cid!r}: 'title' must be a string")

    mode = check.get("mode", "manual")
    if not isinstance(mode, str) or not mode:
        raise ValueError(f"check {cid!r}: 'mode' must be a non-empty string")

    command = check.get("command")
    if not isinstance(command, str):
        raise ValueError(f"check {cid!r}: 'command' must be a string")

    patterns = check.get("patterns", [])
    if patterns is None:
        patterns = []
    if not isinstance(patterns, list) or any(not isinstance(p, str) for p in patterns):
        raise ValueError(f"check {cid!r}: 'patterns' must be a list of strings")
    patterns = [line.strip() for line in patterns if line.strip()]

    return {
        "id": cid,
        "title": title,
        "mode": mode,
        "command": command,
        "patterns": patterns,
    }


def run_check(check, timeout=DEFAULT_TIMEOUT, table_id="0"):
    """Execute and evaluate one check, returning the structured result."""
    normalized = validate_check(check)
    cid = normalized["id"]
    title = normalized["title"]
    mode = normalized["mode"]
    cmd_text = normalized["command"]
    patterns = normalized["patterns"]

    env = os.environ.copy()
    env["LC_ALL"] = "C"
    env["LANG"] = "C"

    started = datetime.now().astimezone()
    timed_out = False
    try:
        proc = subprocess.run(
            ["bash", "-c", cmd_text],
            cwd="/" if os.path.isdir("/") else None,
            env=env,
            text=True,
            errors="replace",
            capture_output=True,
            timeout=timeout,
        )
        rc = proc.returncode
        stdout = proc.stdout or ""
        stderr = proc.stderr or ""
    except subprocess.TimeoutExpired as exc:
        timed_out = True
        rc = -1
        stdout = exc.stdout.decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode("utf-8", "replace") if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        stderr += f"\n[audit.py] TIMEOUT после {timeout} с"

    combined = stdout + ("\n" if stdout and stderr else "") + stderr
    if timed_out:
        status, reason = "REVIEW", f"команда не завершилась за {timeout} с"
    else:
        status, reason = evaluate(mode, patterns, combined)

    return {
        "id": cid,
        "title": title,
        "table_id": str(table_id),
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


def run_batch(checks, timeout=DEFAULT_TIMEOUT, table_id="0"):
    """Execute every check in order and return their results."""
    if not isinstance(checks, list):
        raise ValueError("'checks' must be a list")
    return [run_check(check, timeout=timeout, table_id=table_id) for check in checks]
