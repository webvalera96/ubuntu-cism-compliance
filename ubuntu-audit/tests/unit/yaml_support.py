"""Small YAML loader for unit tests.

Uses PyYAML when available and falls back to a parser for the limited YAML
subset emitted by the catalog files (mappings, block lists, flow `[]`, and
double-quoted JSON-compatible scalars).
"""

from __future__ import annotations

import json
from pathlib import Path


def _parse_scalar(token: str):
    token = token.strip()
    if token.startswith("!unsafe "):
        token = token[len("!unsafe ") :].strip()
    if token == "[]":
        return []
    if token.startswith('"'):
        return json.loads(token)
    if token in ("true", "false"):
        return token == "true"
    if token.isdigit():
        return int(token)
    return token


def _load_subset(text: str):
    entries = []
    for raw in text.splitlines():
        if not raw.strip() or raw.strip() == "---" or raw.lstrip().startswith("#"):
            continue
        entries.append((len(raw) - len(raw.lstrip(" ")), raw.strip()))
    if not entries:
        return None

    pos = 0

    def parse_block(indent: int):
        if entries[pos][1].startswith("- "):
            return parse_list(indent)
        return parse_map(indent)

    def parse_map(indent: int, initial=None):
        nonlocal pos
        result = {} if initial is None else initial
        while pos < len(entries):
            line_indent, content = entries[pos]
            if line_indent < indent:
                break
            if line_indent > indent:
                raise ValueError(f"unexpected indentation near: {content!r}")
            if content.startswith("- "):
                break
            if ":" not in content:
                raise ValueError(f"expected mapping entry: {content!r}")
            key, _, rest = content.partition(":")
            key = key.strip()
            rest = rest.strip()
            pos += 1
            if rest:
                result[key] = _parse_scalar(rest)
            elif pos < len(entries) and entries[pos][0] > indent:
                result[key] = parse_block(entries[pos][0])
            else:
                result[key] = None
        return result

    def parse_list(indent: int):
        nonlocal pos
        result = []
        while pos < len(entries):
            line_indent, content = entries[pos]
            if line_indent != indent or not content.startswith("- "):
                break
            rest = content[2:].strip()
            pos += 1
            if ":" in rest and not rest.startswith('"'):
                key, _, value = rest.partition(":")
                key = key.strip()
                item = {}
                if value.strip():
                    item[key] = _parse_scalar(value.strip())
                elif pos < len(entries) and entries[pos][0] > indent + 2:
                    item[key] = parse_block(entries[pos][0])
                else:
                    item[key] = None
                parse_map(indent + 2, initial=item)
                result.append(item)
            else:
                result.append(_parse_scalar(rest))
        return result

    return parse_block(entries[0][0])


def load_yaml_file(path):
    text = Path(path).read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore
    except ImportError:
        return _load_subset(text)

    class _Loader(yaml.SafeLoader):
        pass

    _Loader.add_constructor("!unsafe", lambda loader, node: loader.construct_scalar(node))
    return yaml.load(text, Loader=_Loader)
