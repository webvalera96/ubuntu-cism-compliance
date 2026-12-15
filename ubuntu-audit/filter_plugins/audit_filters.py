"""Jinja2 filters for audit report rendering and check selection."""

from __future__ import annotations

import re


def natural_key(name: str):
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", str(name))]


def natural_sort(value, attribute=None):
    if attribute is None:
        return sorted(value, key=natural_key)
    return sorted(
        value,
        key=lambda item: natural_key(
            item.get(attribute, "") if isinstance(item, dict) else getattr(item, attribute, "")
        ),
    )


def md_escape(text) -> str:
    return str(text).replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def fence_for(text) -> str:
    longest = max([len(match.group(0)) for match in re.finditer(r"`+", text or "")] + [2])
    return "`" * max(3, longest + 1)


def _wrap_unsafe_value(value, unsafe_text):
    if isinstance(value, unsafe_text):
        return value
    if isinstance(value, str):
        return unsafe_text(value)
    if isinstance(value, dict):
        return {
            _wrap_unsafe_value(key, unsafe_text): _wrap_unsafe_value(item, unsafe_text)
            for key, item in value.items()
        }
    if isinstance(value, (list, tuple, set)):
        return [_wrap_unsafe_value(item, unsafe_text) for item in value]
    return value


def wrap_unsafe(value):
    """Mark literal check data as unsafe so Ansible does not template it again."""
    try:
        from ansible.utils.unsafe_proxy import AnsibleUnsafeText
    except Exception:
        return value
    return _wrap_unsafe_value(value, AnsibleUnsafeText)


def _as_list(value):
    if value is None:
        return []
    if isinstance(value, (list, tuple, set)):
        return list(value)
    return [value]


def _as_str_list(value):
    result = []
    for item in _as_list(value):
        if isinstance(item, str):
            stripped = item.strip()
            if stripped.startswith("[") and stripped.endswith("]"):
                inner = stripped[1:-1].strip()
                if not inner:
                    continue
                for part in inner.split(","):
                    text = part.strip().strip("'\"")
                    if text:
                        result.append(text)
                continue
        text = str(item).strip()
        if text:
            result.append(text)
    return result


def _classify_check_id(role, section_ids, check_id):
    """Return the section id owning a check id, or None for this role."""
    cid = str(check_id).strip()
    if not cid:
        return None
    for sid in sorted(section_ids, key=len, reverse=True):
        if cid == sid or cid.startswith(sid + "."):
            return sid
    if role == "general" and re.fullmatch(r"G\d+", cid):
        if "8" in section_ids:
            return "8"
        if len(section_ids) == 1:
            return section_ids[0]
    return None


def _match_section_values(values, sections):
    matched = set()
    for value in values:
        text = str(value).strip()
        if not text:
            continue
        for meta in sections:
            sid = str(meta.get("id", ""))
            report = str(meta.get("report", ""))
            report_stem = report[:-3] if report.endswith(".md") else report
            candidates = {
                sid,
                f"section-{sid}",
                str(meta.get("title", "")),
                report,
                report_stem,
            }
            if text in candidates:
                matched.add(sid)
    return matched


def _empty_selection(excluded_check_ids=None):
    return {
        "active": False,
        "sections": [],
        "section_ids": [],
        "excluded_check_ids": list(excluded_check_ids or []),
    }


def resolve_selection(
    sections,
    role,
    run_tags=None,
    skip_tags=None,
    audit_sections=None,
    audit_check_ids=None,
):
    """Resolve effective sections and check IDs from tags and variables.

    ``sections`` is the role metadata list (id, title, report, vars_file). The
    result contains the selected sections in catalog order, each with
    ``check_ids`` set to ``None`` (all checks in the section) or a natural
    sorted list of selected check IDs. ``excluded_check_ids`` lists check IDs
    removed by skip tags so roles can filter them from full-section selections.
    """
    section_records = []
    for section in sections or []:
        meta = dict(section)
        meta["id"] = str(meta.get("id", ""))
        if meta["id"]:
            section_records.append(meta)
    section_ids = [meta["id"] for meta in section_records]

    run_tag_list = _as_str_list(run_tags)
    if not run_tag_list:
        run_tag_list = ["all"]
    skip_tag_list = _as_str_list(skip_tags)
    section_filter = _as_str_list(audit_sections)
    check_filter = _as_str_list(audit_check_ids)

    if "all" in skip_tag_list or role in skip_tag_list:
        return _empty_selection()

    unrestricted_tags = "all" in run_tag_list
    section_selection = {}

    if unrestricted_tags or role in run_tag_list:
        section_selection = {sid: None for sid in section_ids}
    else:
        for sid in section_ids:
            if f"section-{sid}" in run_tag_list:
                section_selection[sid] = None
        for tag in run_tag_list:
            if not tag.startswith("check-"):
                continue
            cid = tag[len("check-"):]
            sid = _classify_check_id(role, section_ids, cid)
            if sid is None:
                continue
            if sid in section_selection and section_selection[sid] is None:
                continue
            section_selection.setdefault(sid, set()).add(cid)

    if not section_selection:
        return _empty_selection()

    for sid in list(section_selection):
        if f"section-{sid}" in skip_tag_list:
            del section_selection[sid]

    excluded_check_ids = []
    excluded_seen = set()
    for tag in skip_tag_list:
        if not tag.startswith("check-"):
            continue
        cid = tag[len("check-"):]
        if not cid or cid in excluded_seen:
            continue
        if _classify_check_id(role, section_ids, cid) is not None:
            excluded_seen.add(cid)
            excluded_check_ids.append(cid)
    excluded_set = set(excluded_check_ids)

    for sid in list(section_selection):
        bucket = section_selection[sid]
        if bucket is not None:
            bucket = {cid for cid in bucket if cid not in excluded_set}
            if not bucket:
                del section_selection[sid]
            else:
                section_selection[sid] = bucket

    if not section_selection:
        return _empty_selection()

    if section_filter:
        wanted = _match_section_values(section_filter, section_records)
        for sid in list(section_selection):
            if sid not in wanted:
                del section_selection[sid]
        if not section_selection:
            return _empty_selection()

    if check_filter:
        by_section = {}
        for cid in check_filter:
            sid = _classify_check_id(role, section_ids, cid)
            if sid is None:
                continue
            by_section.setdefault(sid, set()).add(cid)
        for sid in list(section_selection):
            allowed = by_section.get(sid, set())
            if not allowed:
                del section_selection[sid]
                continue
            current = section_selection[sid]
            if current is None:
                section_selection[sid] = set(allowed)
            else:
                intersection = current & allowed
                if not intersection:
                    del section_selection[sid]
                else:
                    section_selection[sid] = intersection
        if not section_selection:
            return _empty_selection()

    for sid in list(section_selection):
        bucket = section_selection[sid]
        if bucket is not None:
            bucket = {cid for cid in bucket if cid not in excluded_set}
            if not bucket:
                del section_selection[sid]
            else:
                section_selection[sid] = bucket

    if not section_selection:
        return _empty_selection()

    selected_sections = []
    for meta in section_records:
        sid = meta["id"]
        if sid not in section_selection:
            continue
        item = dict(meta)
        bucket = section_selection[sid]
        item["check_ids"] = None if bucket is None else natural_sort(bucket)
        selected_sections.append(item)

    selected_excluded = [
        cid
        for cid in excluded_check_ids
        if _classify_check_id(role, section_ids, cid) in section_selection
    ]
    return {
        "active": bool(selected_sections),
        "sections": selected_sections,
        "section_ids": [item["id"] for item in selected_sections],
        "excluded_check_ids": natural_sort(selected_excluded),
    }


class FilterModule(object):
    def filters(self):
        return {
            "md_escape": md_escape,
            "fence_for": fence_for,
            "natural_key": natural_key,
            "natural_sort": natural_sort,
            "resolve_selection": resolve_selection,
            "wrap_unsafe": wrap_unsafe,
        }
