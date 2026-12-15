#!/usr/bin/python
# -*- coding: utf-8 -*-
"""Aggregate per-section Markdown audit reports into one HTML page."""

from __future__ import annotations

import html
import os
import re
import tempfile

try:
    from ansible.module_utils.basic import AnsibleModule
except ImportError:  # pragma: no cover - allows unit tests without Ansible
    AnsibleModule = None

STATUS_VALUES = ("PASS", "FAIL", "REVIEW")

_HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.*)$")
_FENCE_OPEN_RE = re.compile(r"^ {0,3}(`{3,})([^\s`]*)[ \t]*$")
_BULLET_RE = re.compile(r"^([ \t]*)[-*][ \t]+(.*)$")
_CALLOUT_RE = re.compile(r"^\[!([A-Za-z0-9_-]+)\]\s*(.*)$")
_HR_RE = re.compile(r"^(?:-{3,}|\*{3,}|_{3,})$")
_SEPARATOR_CELL_RE = re.compile(r"^:?-+:?$")

_PAGE_CSS = """
:root { --fg: #1f2933; --muted: #52606d; --border: #d9e2ec; --bg: #ffffff;
  --panel: #f5f7fa; --pass: #1b7f4b; --fail: #b42318; --review: #946200; }
* { box-sizing: border-box; }
body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI",
  Roboto, Helvetica, Arial, sans-serif; color: var(--fg); background: var(--bg);
  line-height: 1.5; }
.page-header { padding: 1.25rem 1.5rem; border-bottom: 1px solid var(--border);
  background: var(--panel); }
.page-header h1 { margin: 0 0 .75rem; font-size: 1.5rem; }
.totals { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; }
.badge { display: inline-block; padding: .15rem .55rem; border-radius: 4px;
  font-size: .875rem; font-weight: 600; border: 1px solid var(--border);
  background: var(--bg); }
.badge-pass { color: var(--pass); border-color: var(--pass); }
.badge-fail { color: var(--fail); border-color: var(--fail); }
.badge-review { color: var(--review); border-color: var(--review); }
.layout { display: flex; align-items: flex-start; max-width: 1500px;
  margin: 0 auto; }
.toc { flex: 0 0 18rem; position: sticky; top: 0; max-height: 100vh;
  overflow: auto; padding: 1rem 1.25rem; border-right: 1px solid var(--border);
  background: var(--panel); }
.toc h2 { font-size: .95rem; text-transform: uppercase; letter-spacing: .04em;
  color: var(--muted); margin: 0 0 .5rem; }
.toc ul { list-style: none; margin: 0; padding: 0; }
.toc li { margin: .35rem 0; }
.toc a { color: var(--fg); text-decoration: none; font-size: .92rem; }
.toc a:hover { text-decoration: underline; }
main { flex: 1 1 auto; min-width: 0; padding: 1rem 1.5rem 2rem; }
.report-section { margin: 0 0 2.5rem; }
.report-title { font-size: 1.35rem; margin: 0 0 .75rem; padding-bottom: .4rem;
  border-bottom: 2px solid var(--border); }
.subheading { font-size: 1.05rem; margin: 1rem 0 .4rem; }
.summary-heading { font-size: 1.15rem; margin: 1rem 0 .5rem; }
ul.meta { margin: .4rem 0; padding-left: 1.25rem; }
ul.meta ul.meta { margin: .2rem 0; }
.callout { border-left: 4px solid #2f6f9f; background: #f0f6fb;
  padding: .6rem .85rem; margin: .75rem 0; }
.callout-title { margin: 0 0 .25rem; font-weight: 700; }
.callout p { margin: .25rem 0; }
.summary-table { border-collapse: collapse; width: 100%; margin: .75rem 0 1rem;
  font-size: .9rem; display: block; overflow-x: auto; }
.summary-table th, .summary-table td { border: 1px solid var(--border);
  padding: .35rem .5rem; text-align: left; vertical-align: top; }
.summary-table th { background: var(--panel); position: sticky; top: 0; }
.code-block { background: #111827; color: #f3f4f6; padding: .75rem .9rem;
  overflow-x: auto; border-radius: 4px; margin: .5rem 0 1rem;
  font-size: .82rem; line-height: 1.4; }
.code-block code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas,
  monospace; white-space: pre; }
code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .9em; }
details.check { border: 1px solid var(--border); border-radius: 4px;
  margin: .5rem 0; padding: 0; }
details.check > summary { cursor: pointer; padding: .5rem .7rem;
  background: var(--panel); font-weight: 600; }
details.check[open] > summary { border-bottom: 1px solid var(--border); }
.check-id { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas,
  monospace; }
.check-title { font-weight: 500; }
.check-body { padding: .5rem .85rem .75rem; }
p { margin: .5rem 0; }
blockquote { margin: .75rem 0; padding: .5rem .85rem;
  border-left: 4px solid var(--border); background: var(--panel); }
@media (max-width: 900px) {
  .layout { display: block; }
  .toc { position: static; max-height: none; border-right: 0;
    border-bottom: 1px solid var(--border); }
}
""".strip()


def _escape(value) -> str:
    return html.escape(str(value), quote=True)


def _slugify(value) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", str(value).lower()).strip("-")
    return slug or "section"


def _natural_key(value):
    return [
        int(part) if part.isdigit() else part.lower()
        for part in re.split(r"(\d+)", str(value))
    ]


def _ends_with_escaped_pipe(line: str) -> bool:
    if not line.endswith("|"):
        return False
    backslashes = 0
    index = len(line) - 2
    while index >= 0 and line[index] == "\\":
        backslashes += 1
        index -= 1
    return backslashes % 2 == 1


def split_table_row(line: str):
    """Split a GFM table row honoring backslash-escaped pipes."""
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|") and not _ends_with_escaped_pipe(text):
        text = text[:-1]
    cells = []
    buffer = []
    index = 0
    length = len(text)
    while index < length:
        char = text[index]
        if char == "\\" and index + 1 < length and text[index + 1] in ("|", "\\"):
            buffer.append(text[index + 1])
            index += 2
            continue
        if char == "|":
            cells.append("".join(buffer).strip())
            buffer = []
            index += 1
            continue
        buffer.append(char)
        index += 1
    cells.append("".join(buffer).strip())
    return cells


def _is_separator_row(cells) -> bool:
    return bool(cells) and all(_SEPARATOR_CELL_RE.match(cell.strip()) for cell in cells)


def render_inline(text: str) -> str:
    """Render the small inline Markdown subset with full HTML escaping."""
    parts = []
    index = 0
    buffer_start = 0
    length = len(text)
    while index < length:
        if text.startswith("**", index):
            end = text.find("**", index + 2)
            if end != -1:
                if buffer_start < index:
                    parts.append(_escape(text[buffer_start:index]))
                parts.append("<strong>" + render_inline(text[index + 2:end]) + "</strong>")
                index = end + 2
                buffer_start = index
                continue
        if text[index] == "`":
            end_run = index
            while end_run < length and text[end_run] == "`":
                end_run += 1
            fence = "`" * (end_run - index)
            end = text.find(fence, end_run)
            if end != -1:
                if buffer_start < index:
                    parts.append(_escape(text[buffer_start:index]))
                parts.append("<code>" + _escape(text[end_run:end]) + "</code>")
                index = end + len(fence)
                buffer_start = index
                continue
            index = end_run
            continue
        index += 1
    if buffer_start < length:
        parts.append(_escape(text[buffer_start:]))
    return "".join(parts)


def _render_table(lines):
    header = split_table_row(lines[0])
    rows = [split_table_row(line) for line in lines[2:]]
    counts = {status: 0 for status in STATUS_VALUES}
    status_index = None
    for idx, cell in enumerate(header):
        normalized = cell.strip().lower()
        if "статус" in normalized or "status" in normalized:
            status_index = idx
            break
    if status_index is None and len(header) >= 3:
        status_index = 2
        for row in rows:
            if len(row) <= 2 or row[2].strip().upper() not in STATUS_VALUES:
                status_index = None
                break
    if status_index is not None:
        for row in rows:
            if status_index < len(row):
                value = row[status_index].strip().upper()
                if value in counts:
                    counts[value] += 1
    parts = ['<table class="summary-table"><thead><tr>']
    for cell in header:
        parts.append("<th>" + render_inline(cell) + "</th>")
    parts.append("</tr></thead><tbody>")
    for row in rows:
        parts.append("<tr>")
        for cell in row:
            parts.append("<td>" + render_inline(cell) + "</td>")
        parts.append("</tr>")
    parts.append("</tbody></table>")
    return "".join(parts), counts


def _render_list(items) -> str:
    roots = []
    stack = [(-1, roots)]
    for indent, text in items:
        while len(stack) > 1 and stack[-1][0] >= indent:
            stack.pop()
        node = {"text": text, "children": []}
        stack[-1][1].append(node)
        stack.append((indent, node["children"]))

    def render_nodes(nodes):
        parts = ['<ul class="meta">']
        for node in nodes:
            inner = render_inline(node["text"])
            if node["children"]:
                inner += render_nodes(node["children"])
            parts.append("<li>" + inner + "</li>")
        parts.append("</ul>")
        return "".join(parts)

    return render_nodes(roots)


def _render_callout(lines) -> str:
    raw_lines = []
    for line in lines:
        content = line.lstrip()[1:]
        if content.startswith(" "):
            content = content[1:]
        raw_lines.append(content)
    if not raw_lines:
        return ""
    match = _CALLOUT_RE.match(raw_lines[0])
    if match:
        kind = _slugify(match.group(1))
        title = match.group(2).strip()
        parts = ['<aside class="callout callout-' + kind + '">']
        if title:
            parts.append('<p class="callout-title">' + render_inline(title) + "</p>")
        for line in raw_lines[1:]:
            if line.strip():
                parts.append("<p>" + render_inline(line.strip()) + "</p>")
        parts.append("</aside>")
        return "".join(parts)
    parts = ["<blockquote>"]
    for line in raw_lines:
        if line.strip():
            parts.append("<p>" + render_inline(line.strip()) + "</p>")
    parts.append("</blockquote>")
    return "".join(parts)


def _opens_block(line: str) -> bool:
    stripped = line.strip()
    return bool(
        not stripped
        or _HEADING_RE.match(line)
        or _FENCE_OPEN_RE.match(line)
        or stripped.startswith("|")
        or stripped.startswith(">")
        or _BULLET_RE.match(line)
        or _HR_RE.match(stripped)
    )


def extract_report_title(text: str, fallback: str) -> str:
    in_fence = False
    fence_len = 0
    for line in text.splitlines():
        stripped = line.strip()
        if in_fence:
            if stripped and set(stripped) == {"`"} and len(stripped) >= fence_len:
                in_fence = False
            continue
        match = _FENCE_OPEN_RE.match(line)
        if match:
            in_fence = True
            fence_len = len(match.group(1))
            continue
        heading = _HEADING_RE.match(line)
        if heading and len(heading.group(1)) == 1:
            title = heading.group(2).strip()
            if title.lower().startswith("отчёт проверки:"):
                title = title.split(":", 1)[1].strip() or title
            return title
    return fallback


def render_report_section(text: str, section_index: int):
    """Render one Markdown report section and return (html, counts)."""
    lines = text.splitlines()
    parts = []
    counts = {status: 0 for status in STATUS_VALUES}
    details_open = False
    index = 0
    length = len(lines)

    def close_details():
        nonlocal details_open
        if details_open:
            parts.append("</div></details>")
            details_open = False

    while index < length:
        line = lines[index]
        stripped = line.strip()

        if not stripped:
            index += 1
            continue

        fence_match = _FENCE_OPEN_RE.match(line)
        if fence_match:
            fence = fence_match.group(1)
            language = fence_match.group(2) or ""
            content_lines = []
            cursor = index + 1
            while cursor < length:
                candidate = lines[cursor].strip()
                if candidate and set(candidate) == {"`"} and len(candidate) >= len(fence):
                    break
                content_lines.append(lines[cursor])
                cursor += 1
            code = "\n".join(content_lines)
            code_attr = ""
            if language and re.fullmatch(r"[A-Za-z0-9_+-]+", language):
                code_attr = ' class="language-' + _escape(language) + '"'
            parts.append(
                '<pre class="code-block"><code' + code_attr + ">"
                + _escape(code) + "</code></pre>"
            )
            index = cursor + 1 if cursor < length else cursor
            continue

        if stripped.startswith("|"):
            table_lines = []
            cursor = index
            while cursor < length and lines[cursor].strip().startswith("|"):
                table_lines.append(lines[cursor])
                cursor += 1
            if len(table_lines) >= 2 and _is_separator_row(split_table_row(table_lines[1])):
                table_html, table_counts = _render_table(table_lines)
                parts.append(table_html)
                for status in STATUS_VALUES:
                    counts[status] += table_counts[status]
                index = cursor
                continue

        if stripped.startswith(">"):
            callout_lines = []
            cursor = index
            while cursor < length and lines[cursor].lstrip().startswith(">"):
                callout_lines.append(lines[cursor])
                cursor += 1
            parts.append(_render_callout(callout_lines))
            index = cursor
            continue

        heading = _HEADING_RE.match(line)
        if heading:
            level = len(heading.group(1))
            heading_text = heading.group(2).strip()
            if level == 1:
                close_details()
                parts.append('<h2 class="report-title">' + render_inline(heading_text) + "</h2>")
            elif level == 2:
                close_details()
                if heading_text.lower() in ("сводка", "summary"):
                    parts.append(
                        '<h3 class="summary-heading">' + render_inline(heading_text) + "</h3>"
                    )
                else:
                    check_id, separator, check_title = heading_text.partition(" — ")
                    if not separator:
                        check_id, check_title = heading_text, ""
                    anchor = "check-%d-%s" % (section_index, _slugify(check_id))
                    parts.append('<details class="check" id="' + _escape(anchor) + '">')
                    parts.append('<summary class="check-summary">')
                    parts.append('<span class="check-id">' + render_inline(check_id) + "</span>")
                    if separator:
                        parts.append(" — ")
                    parts.append(
                        '<span class="check-title">' + render_inline(check_title) + "</span>"
                    )
                    parts.append('</summary><div class="check-body">')
                    details_open = True
            else:
                tag = "h3" if level == 3 else "h4"
                parts.append(
                    '<' + tag + ' class="subheading">' + render_inline(heading_text)
                    + "</" + tag + ">"
                )
            index += 1
            continue

        if _HR_RE.match(stripped):
            parts.append("<hr>")
            index += 1
            continue

        if _BULLET_RE.match(line):
            items = []
            cursor = index
            while cursor < length:
                bullet = _BULLET_RE.match(lines[cursor])
                if not bullet:
                    break
                indent = len(bullet.group(1).expandtabs(2))
                items.append((indent, bullet.group(2).strip()))
                cursor += 1
            parts.append(_render_list(items))
            index = cursor
            continue

        paragraph = [stripped]
        cursor = index + 1
        while cursor < length and not _opens_block(lines[cursor]):
            paragraph.append(lines[cursor].strip())
            cursor += 1
        parts.append("<p>" + render_inline(" ".join(paragraph)) + "</p>")
        index = cursor

    close_details()
    return "".join(parts), counts


def discover_reports(reports_dir: str):
    if not os.path.isdir(reports_dir):
        return []
    names = [
        name for name in os.listdir(reports_dir)
        if name.lower().endswith(".md")
        and os.path.isfile(os.path.join(reports_dir, name))
    ]
    return sorted(names, key=_natural_key)


def build_html_page(reports_dir: str, title: str):
    reports = discover_reports(reports_dir)
    if not reports:
        return None, {"sections": 0, "counts": {status: 0 for status in STATUS_VALUES}}

    combined = {status: 0 for status in STATUS_VALUES}
    sections = []
    toc_items = []
    for index, name in enumerate(reports, start=1):
        path = os.path.join(reports_dir, name)
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            text = handle.read()
        fallback_title = os.path.splitext(name)[0]
        section_title = extract_report_title(text, fallback_title)
        section_id = "section-%d-%s" % (index, _slugify(os.path.splitext(name)[0]))
        section_html, section_counts = render_report_section(text, index)
        for status in STATUS_VALUES:
            combined[status] += section_counts[status]
        sections.append(
            '<section class="report-section" id="' + _escape(section_id) + '">'
            + section_html + "</section>"
        )
        toc_items.append(
            '<li><a href="#' + _escape(section_id) + '">'
            + render_inline(section_title) + "</a></li>"
        )

    total_checks = sum(combined.values())
    page = [
        "<!DOCTYPE html>",
        '<html lang="ru">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>" + _escape(title) + "</title>",
        "<style>",
        _PAGE_CSS,
        "</style>",
        "</head>",
        "<body>",
        '<header class="page-header">',
        "<h1>" + _escape(title) + "</h1>",
        '<div class="totals" aria-label="Итоги">',
        '<span class="badge">Проверок: ' + str(total_checks) + "</span>",
        '<span class="badge badge-pass">PASS: ' + str(combined["PASS"]) + "</span>",
        '<span class="badge badge-fail">FAIL: ' + str(combined["FAIL"]) + "</span>",
        '<span class="badge badge-review">REVIEW: ' + str(combined["REVIEW"]) + "</span>",
        "</div>",
        "</header>",
        '<div class="layout">',
        '<nav class="toc" aria-label="Разделы">',
        "<h2>Разделы</h2>",
        "<ul>",
        "".join(toc_items),
        "</ul>",
        "</nav>",
        "<main>",
        "".join(sections),
        "</main>",
        "</div>",
        "</body>",
        "</html>",
        "",
    ]
    return "\n".join(page), {"sections": len(reports), "counts": combined}


def _write_atomic(path: str, content: str) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".html-report-", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
        os.chmod(temporary, 0o644)
        os.replace(temporary, path)
    except Exception:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def generate_html_report(reports_dir: str, output: str, title: str, check_mode: bool = False):
    page, info = build_html_page(reports_dir, title)
    if page is None:
        return {
            "changed": False,
            "report": output,
            "sections": 0,
            "counts": info["counts"],
            "msg": "No Markdown reports found; HTML report not generated",
        }
    existing = None
    if os.path.isfile(output):
        try:
            with open(output, "r", encoding="utf-8", errors="replace") as handle:
                existing = handle.read()
        except OSError:
            existing = None
    if existing == page:
        return {
            "changed": False,
            "report": output,
            "sections": info["sections"],
            "counts": info["counts"],
            "msg": "HTML report is up to date",
        }
    if not check_mode:
        _write_atomic(output, page)
    return {
        "changed": True,
        "report": output,
        "sections": info["sections"],
        "counts": info["counts"],
        "msg": "HTML report generated from %d section report(s)" % info["sections"],
    }


def main():
    if AnsibleModule is None:
        raise RuntimeError("ansible.module_utils.basic is required to run this module")
    module = AnsibleModule(
        argument_spec=dict(
            reports_dir=dict(type="path", required=True),
            output=dict(type="path", required=False, default=None),
            title=dict(type="str", required=False, default=None),
        ),
        supports_check_mode=True,
    )
    params = module.params
    reports_dir = params["reports_dir"]
    output = params["output"] or os.path.join(reports_dir, "index.html")
    title = params["title"] or (
        "Ubuntu 24.04 security audit — "
        + os.path.basename(os.path.normpath(reports_dir))
    )
    try:
        result = generate_html_report(
            reports_dir, output, title, check_mode=module.check_mode
        )
    except OSError as exc:
        module.fail_json(msg=str(exc))
        return
    module.exit_json(**result)


if __name__ == "__main__":
    main()
