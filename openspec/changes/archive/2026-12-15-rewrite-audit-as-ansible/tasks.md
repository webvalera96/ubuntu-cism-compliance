# Tasks

## 1. Ansible project scaffolding and configuration

- [x] 1.1 Create the Ansible project skeleton under `ubuntu-audit/` (`ansible.cfg`, `inventory.ini`, `site.yml`, `library/`, `module_utils/`, `filter_plugins/`, `templates/`, `roles/cis/`, `roles/general/`, `tests/`) and verify all paths exist with `test -e`.
- [x] 1.2 Configure `ansible.cfg` (inventory, roles path, library, module_utils, filter_plugins) and `inventory.ini` with a default `localhost` host using local connection; verify `ansible-inventory -i inventory.ini --list` returns `localhost` and `ansible-playbook site.yml --syntax-check` succeeds.
- [x] 1.3 Add the play in `site.yml` that applies the `cis` and `general` roles with `become: true` and controller-side output defaults; verify `ansible-playbook site.yml --syntax-check` passes once placeholder role tasks exist.

## 2. Shared audit engine and custom modules

- [x] 2.1 Implement `module_utils/audit_common.py` with bash command execution (`cwd=/`, `LC_ALL=C`, `LANG=C`, timeout default 60s, captured stdout/stderr) and all evaluation modes (`match` using `grep -Eiq` with required/`!`-forbidden patterns, `empty`, `self`, `manual`), including timeout handling and result fields; verify `python3 -m unittest discover -s tests/unit` passes tests for every mode and timeout.
- [x] 2.2 Implement `library/cis_audit.py` accepting a batch list of checks and returning one structured result per check without failing on non-zero command returns; verify a localhost fixture playbook calling `cis_audit` with multiple checks returns all result fields and isolates a failing check.
- [x] 2.3 Implement `library/general_audit.py` as a separate module delegating to `audit_common.py` with the same batch/result contract; verify a localhost fixture playbook calling `general_audit` returns results identical in shape and evaluation outcomes to `cis_audit`.

## 3. Check catalog migration

- [x] 3.1 Write and run a one-off converter that parses `CMD_<ID>`, `PAT_<ID>`, and `check-<ID>` definitions from `Makefile.1`–`Makefile.8` into per-section YAML catalogs under `roles/cis/vars/sections/` and `roles/general/vars/sections/`, plus section metadata files; verify counts are exactly 333 CIS checks across 7 sections and 14 general checks in 1 section.
- [x] 3.2 Validate migrated catalogs field-by-field against the legacy Makefiles (IDs, titles, modes, commands, patterns, natural order, quoted string types) and remove the converter after validation; verify the parity check reports zero mismatches and the converter is absent.
- [x] 3.3 Add catalog schema unit tests (required fields, valid modes, string IDs, pattern lists, natural ordering, no float coercion of dotted IDs) and verify `python3 -m unittest discover -s tests/unit` passes.

## 4. Shared report generation

- [x] 4.1 Implement `filter_plugins/audit_filters.py` with `md_escape`, `fence_for`, and natural sort helpers ported from legacy report behavior; verify unit tests match expected escaping, fence selection, and ordering.
- [x] 4.2 Create the shared `templates/report.md.j2` rendering the legacy Markdown structure (header with date/host/platform/counts, info callout, summary table, per-check detail blocks with patterns, command, combined output, and empty-output placeholder); verify a fixture render matches the expected Markdown for sample PASS/FAIL/REVIEW results.
- [x] 4.3 Add report-rendering unit tests for combined stdout/stderr, content containing triple backticks, and pipe characters in table cells; verify `python3 -m unittest discover -s tests/unit` passes.

## 5. Selection logic and tag manifest

- [x] 5.1 Implement shared selection resolution from `ansible_run_tags`, `ansible_skip_tags`, `audit_sections`, and `audit_check_ids`, including default-all behavior, intersection of provided filters, skip-tag exclusions, and empty selection for unrecognized-only tags; verify unit tests cover every rule and pass.
- [x] 5.2 Generate `tasks/tag_manifest.yml` with a no-op task declaring all static tags (`cis`, `general`, `section-1`–`section-7`, and every `check-<ID>`) and include it in the play; verify `ansible-playbook site.yml --list-tags` lists `cis`, `general`, all section tags, and all 347 check tags.

## 6. CIS role

- [x] 6.1 Implement `roles/cis/tasks/main.yml` to resolve selection, load selected section catalogs, invoke `cis_audit` with `become`, write per-check JSON to `.audit/<host>/<table>/<id>.json` on the controller, and render `reports/<host>/<section>.md` from accumulated JSON using the shared template; verify a localhost run with `-e audit_sections=[4]` produces 5 JSON files and `reports/<host>/4-firewall.md` with a summary table and detail blocks.
- [x] 6.2 Verify CIS selection behavior with `--tags cis`, `--tags section-1`, `--tags check-1.1.1.1`, `-e audit_check_ids=...`, and a skipped tag; confirm only selected checks execute and only corresponding results/reports are written.
- [x] 6.3 Add role-level tests using fixture catalogs and a localhost inventory to assert CIS report content, result ordering, and PASS/FAIL/REVIEW status propagation; verify `python3 -m unittest discover -s tests/unit` passes.

## 7. General-practices role

- [x] 7.1 Implement `roles/general/tasks/main.yml` using the separate `general_audit` module, the `G1`–`G14` catalog, selection resolution, JSON persistence, and report rendering via the shared template; verify a localhost run writes 14 JSON files under `.audit/<host>/8/` and `reports/<host>/8-general-practices.md` with `G3` and `G14` as REVIEW.
- [x] 7.2 Verify `--tags general` executes only general checks, `--tags cis` executes only CIS checks, and a default run produces results for all 333 CIS checks plus 14 general checks without cross-module execution.

## 8. Host isolation, cleanup, and integration

- [x] 8.1 Implement `audit_clean` handling in both roles to remove only the audited host's `.audit/<host>/` and `reports/<host>/` on the controller when truthy; verify seeded `host-a` and `host-b` output directories retain `host-b` files and untouched behavior when `audit_clean` is false.
- [x] 8.2 Verify multi-host isolation with a fixture inventory using two localhost aliases; confirm each host gets its own `.audit/<host>/` and `reports/<host>/` tree without overwriting the other.
- [x] 8.3 Run integration checks on an Ubuntu 24.04 target: `ansible-playbook site.yml --syntax-check`, `--list-tags`, one section run, one general run, and a full run; verify counts (333 CIS and 14 general results), JSON contract fields, report files, and no reported Ansible failures.

## 9. Legacy kit replacement and documentation

- [x] 9.1 Update `ubuntu-audit/README.md` for the Ansible workflow: requirements (`ansible-core` on controller, Python 3/grep on targets, `become`), inventory usage, report/JSON paths, tags and variables, timeout override, cleanup, and sensitive-output warning; verify every documented command is syntactically valid against the playbook and inventory.
- [x] 9.2 Update root `README.md` structure and quick-start sections to describe the Ansible project while noting `ubuntu-audit-makefiles.zip` as the historical archive; verify listed paths exist and commands match the Ansible workflow.
- [x] 9.3 Remove legacy Makefile kit files from `ubuntu-audit/` (`audit.py`, `audit.mk`, `Makefile`, `Makefile.1`–`Makefile.8`) while keeping `ubuntu-audit-makefiles.zip` unchanged; verify `ubuntu-audit/` contains only the Ansible project files and `ansible-playbook site.yml --syntax-check` still passes.
