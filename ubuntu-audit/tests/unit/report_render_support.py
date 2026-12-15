"""Render the shared report template inside unit tests.

The test suite runs with the system Python, which may not have Jinja2 installed
(for example when Ansible comes from Homebrew and keeps its dependencies in a
private Python environment). If Jinja2 cannot be imported in-process, this
helper delegates rendering to another local Python that can import it.
"""

from __future__ import annotations

import importlib.util
import json
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE_PATH = ROOT / "templates" / "report.md.j2"
PLUGIN_PATH = ROOT / "filter_plugins" / "audit_filters.py"


def _load_filters():
    spec = importlib.util.spec_from_file_location("audit_filters", PLUGIN_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.FilterModule().filters()


def _render_in_process(template_text: str, variables: dict) -> str:
    import jinja2

    env = jinja2.Environment(
        trim_blocks=True,
        lstrip_blocks=False,
        keep_trailing_newline=False,
    )
    env.filters.update(_load_filters())
    return env.from_string(template_text).render(**variables)


def _candidate_interpreters():
    candidates = []
    if sys.executable:
        candidates.append(sys.executable)
    candidates.append("/usr/bin/python3")

    ansible_playbook = shutil.which("ansible-playbook")
    if ansible_playbook:
        try:
            first_line = Path(ansible_playbook).read_text(encoding="utf-8", errors="ignore").splitlines()[0]
        except (OSError, IndexError):
            first_line = ""
        if first_line.startswith("#!"):
            parts = shlex.split(first_line[2:].strip())
            if parts:
                candidates.append(parts[0])

    unique = []
    for candidate in candidates:
        if candidate and candidate not in unique:
            unique.append(candidate)
    return unique


def _has_jinja2(python: str) -> bool:
    try:
        proc = subprocess.run(
            [python, "-c", "import jinja2"],
            capture_output=True,
            timeout=15,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return proc.returncode == 0


def _render_via_subprocess(python: str, template_text: str, variables: dict) -> str:
    payload = json.dumps({"template": template_text, "variables": variables}, ensure_ascii=False)
    proc = subprocess.run(
        [python, str(Path(__file__).resolve()), "--render"],
        input=payload,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=30,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"renderer exited with {proc.returncode}")
    return proc.stdout


def render_report(variables: dict) -> str:
    """Render templates/report.md.j2 with the given variables."""
    template_text = TEMPLATE_PATH.read_text(encoding="utf-8")

    try:
        import jinja2  # noqa: F401
    except ImportError:
        pass
    else:
        return _render_in_process(template_text, variables)

    for python in _candidate_interpreters():
        if python != sys.executable and _has_jinja2(python):
            return _render_via_subprocess(python, template_text, variables)

    raise RuntimeError("No Python interpreter with Jinja2 is available to render the report template")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] != "--render":
        raise SystemExit("Usage: report_render_support.py --render < payload.json")
    request = json.loads(sys.stdin.read())
    rendered = _render_in_process(request["template"], request["variables"])
    sys.stdout.write(rendered)
