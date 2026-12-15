# Design

## Context

See `proposal.md` — Why. The legacy kit is data-driven already: each check is `{id, title, mode, command, patterns}` and `audit.py` owns execution, evaluation, and report rendering. The rewrite keeps the check data and evaluation behavior while moving execution to the managed host through Ansible and moving report assembly to the controller.

Constraints that shape the design:

- Managed hosts are Ubuntu 24.04 with Python 3, bash, grep, and standard utilities; checks run as root via `become`.
- Pattern evaluation in the legacy kit calls `grep -Eiq` over normalized `stdout + stderr`. This must be preserved because patterns use POSIX bracket expressions such as `[[:space:]]` that Python `re` does not interpret the same way.
- Reports and `.audit/` are written next to the playbook on the controller, isolated per inventory host.
- Two distinct custom modules are required: one for CIS checks, one for non-CIS general practices.

## Goals / Non-Goals

**Goals:**

- Preserve all 347 check definitions, PASS/FAIL/REVIEW semantics, JSON result fields, and per-section Markdown report format.
- Run audits against inventory hosts with `become`, writing output to the controller per host.
- Keep check catalogs declarative and grouped by section, with selection by tags and variables.
- Keep the CIS and general-practice entry points as separate modules sharing one evaluation implementation.

**Non-Goals:**

- No remediation or automatic fixing — the playbook is audit-only.
- No change to check set, wording, modes, commands, patterns, or report schema.
- No bundled web UI, database, or persistent service.
- No conversion of the legacy zip archive; it stays as historical reference.

## Decisions

### Decision: Two thin modules over a shared helper

`library/cis_audit.py` and `library/general_audit.py` are separate Ansible modules in `library/`, both delegating execution and evaluation to `module_utils/audit_common.py`. Each module takes a batch of checks and returns a `results` list using the standard exit JSON contract. Modules are pure evaluators: they never write report or JSON files.

Alternatives considered:

- One generic module: rejected because the request explicitly separates CIS and non-CIS modules, and separate modules give distinct entry points for future divergence.
- Running shell tasks directly in roles: rejected because evaluation logic (`match`/`empty`/`self`/`manual`, timeouts, reason text) would be duplicated in YAML/Jinja and drift from the legacy behavior.
- One module call per check: rejected in favor of batches to avoid 347 Ansible task round-trips.

Batch failures are isolated: a non-zero command return code, failed pattern, or per-check timeout produces a result (FAIL or REVIEW) rather than failing the task. Only invalid module arguments or a module crash fail the task.

### Decision: Preserve grep-based pattern evaluation

`audit_common.py` runs each check command as `bash -c` with `cwd=/`, `LC_ALL=C`, `LANG=C`, capturing combined `stdout`/`stderr` with a configurable timeout (default 60s). For `match` mode it evaluates each pattern using `grep -Eiq -- <pattern>` on normalized output, exactly like `audit.py`. Patterns prefixed with `!` are forbidden patterns; any match yields FAIL, a missing required pattern yields FAIL, and a grep ERE error yields REVIEW. A subprocess timeout produces REVIEW with `timed_out: true`, captured partial output, and the timeout notice.

Alternatives considered:

- Reimplement patterns with Python `re`: rejected because POSIX ERE semantics (`[[:space:]]`, grep's case-insensitive matching, error handling) would not be identical.
- Use Ansible `shell`/`assert` per pattern: rejected for batch performance and divergence from the legacy reason strings.

### Decision: Declarative check catalogs as YAML vars per section

Section metadata and check lists live in role vars:

```text
roles/cis/vars/
  sections.yml                 # section IDs, titles, report filenames, var files
  sections/1-initial-setup.yml
  ...
  sections/7-system-maintenance.yml
roles/general/vars/
  sections.yml
  sections/8-general-practices.yml
```

Each catalog entry is `{id, title, mode, command, patterns}`. IDs and patterns are quoted strings so YAML cannot coerce `1.1.1.1` to a float or treat a leading `!` as a tag. A one-off converter during implementation parses legacy `CMD_<ID>`/`PAT_<ID>` defines and `check-<ID>` environment lines into these files; the converter is validated against the Makefiles by comparing counts and field values, then removed.

Alternatives considered:

- Keeping checks in Makefiles and parsing them at runtime: rejected — leaves the old format as source of truth.
- Single monolithic `vars/checks.yml`: rejected — per-section files let a selected section be loaded without parsing all 347 checks.

### Decision: Role flow and controller-side persistence

Both `roles/cis` and `roles/general` follow the same flow:

1. Resolve effective selection from tags and vars.
2. If `audit_clean` is truthy, remove `.audit/<host>/` and `reports/<host>/` on the controller for the audited host only.
3. For each selected section, load its catalog, load selected checks, invoke the matching module on the managed host with `become: true`, and register results.
4. On the controller (`delegate_to: localhost`), create `.audit/<host>/<table>/` and write each result with `to_nice_json` to `<id>.json`.
5. Invoke `cis_audit`/`general_audit` for the next section, then render `reports/<host>/<section>.md` on the controller from JSON results using a shared template at `templates/report.md.j2` plus a custom filter plugin (`filter_plugins/audit_filters.py`) for `md_escape`, `fence_for`, and natural sort key.

Report rendering reads the accumulated `.audit/<host>/<table>/*.json` files sorted naturally, matching the legacy `audit.py report` behavior, so running a single check refreshes that result while preserving other results in the section report. Host and platform values come from the result contract; the report timestamp uses controller time at render.

Report filenames preserve the legacy mapping:

```text
reports/<host>/1-initial-setup.md ... 7-system-maintenance.md
reports/<host>/8-general-practices.md
```

Controls (`--tags`, `--extra-vars`, paths) stay in `site.yml`, `ansible.cfg`, and `inventory.ini` (default `localhost`, `connection: local`).

### Decision: Selection via tags manifest and internal filtering

Sections are simple to tag at task level, but a batch module call covers a whole section, so per-check tags cannot be attached to individual task items dynamically. The design exposes all static tags (`cis`, `general`, `section-N`, `check-<ID>`) from a generated tag-manifest task file (`tasks/tag_manifest.yml`) included in the play with `when: false`. Actual audit tasks are tagged `always` so they always reach the selection step regardless of `--tags`; selection logic reads the magic variables `ansible_run_tags` and `ansible_skip_tags` together with `audit_sections` and `audit_check_ids`, computes the effective section and check ID sets as an intersection of provided filters, and runs only matching checks.

Rules:

- Tags are `cis`, `general`, `section-<N>`, `check-<ID>`.
- `ansible_run_tags` containing `all` (the default) means no tag restriction.
- If the user supplies only unrecognized tags, no sections or checks are selected (prevents an unrelated `--tags` from triggering a full audit because tasks carry `always`).
- `--skip-tags` on `cis`/`general`, a section tag, or a check tag excludes those selections.
- Variables `audit_sections` (section IDs/names) and `audit_check_ids` (check IDs) intersect with tag selections; omitted filters impose no restriction.
- Default with no tags and no vars runs all sections and all checks.

Alternatives considered:

- One task per check with static tags: rejected — loses batch execution and creates 347 task round-trips.
- Tags on batch tasks only: rejected — cannot express per-check tags and `--list-tags` would not expose check IDs.
- Variables only: rejected — user explicitly wanted both tags and variables.

### Decision: Two roles, shared report template and filters

`roles/cis` and `roles/general` remain thin and own only their section metadata, catalogs, and module choice. The Markdown template and filter plugin are shared at the playbook root so both roles render identical reports; roles reference the template by absolute path via `playbook_dir`.

## Risks / Trade-offs

- [Dynamic tag filtering with `always` tasks can run work for unrelated tags] → Selection logic treats unrecognized-only tag sets as empty selection, and tests cover `--tags unknown`.
- [Custom modules require Python on the managed host] → Document `python3` requirement for Ubuntu 24.04 targets and Ansible interpreter discovery; fail with a clear message if Python is absent.
- [grep ERE semantics depend on GNU grep] → Keep grep as an explicit host prerequisite; legacy kit already required it, and exact parity matters more than avoiding the dependency.
- [Markdown parity edge cases such as backtick fences and pipe escaping] → Centralize `md_escape` and `fence_for` in a filter plugin ported directly from `audit.py`, with unit tests comparing representative legacy output.
- [Long batch commands can outrun connection timeouts] → Per-check timeout stays inside the module; document raising `TIMEOUT`/`audit_timeout` for slow hosts and note module call time includes all checks in the section.
- [Audit output may contain sensitive system data] → Keep the legacy `.audit/` and `reports/` location with controller file permissions; note in README that reports contain raw command output and should be protected.
- [YAML coercion of dotted IDs or `!` patterns] → Quote all IDs and patterns in catalogs; add validation in the converter that round-trips every entry against the Makefiles.

## Migration Plan

1. Generate YAML catalogs from the Makefiles and verify counts and field parity for all 347 checks (333 CIS + 14 general).
2. Implement `module_utils/audit_common.py`, `cis_audit.py`, and `general_audit.py`; port evaluation tests from legacy behavior.
3. Implement roles, shared report template, filter plugin, tag manifest, `site.yml`, `ansible.cfg`, and `inventory.ini`.
4. Replace the contents of `ubuntu-audit/` with the Ansible project, keeping `ubuntu-audit-makefiles.zip` unchanged.
5. Update `ubuntu-audit/README.md` and root `README.md` with inventory usage, `become`, report paths, tags/vars selection, timeout and cleanup options.
6. Validate with `ansible-playbook --syntax-check`, `--list-tags`, a single-check run, a section run, a general run, and a multi-host or local run; compare report structure against legacy output.
7. Rollback: restore the previous kit from `ubuntu-audit-makefiles.zip` or version control; reports and `.audit/` are disposable controller output.

## Open Questions

None.
