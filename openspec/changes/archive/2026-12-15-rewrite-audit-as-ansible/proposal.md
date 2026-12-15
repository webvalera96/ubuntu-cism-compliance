# Proposal

## Why

The current audit kit is a set of Makefiles plus a custom Python runner (`audit.py`) driven by environment variables and shell targets. It only runs against the local machine, cannot audit remote hosts through inventory, and mixes execution, evaluation, and reporting concerns. Rewriting it as an Ansible playbook makes the audit runnable over inventory with `become`, while keeping the existing check catalog, PASS/FAIL/REVIEW semantics, JSON results, and Markdown reports intact.

## What Changes

- Replace the contents of `ubuntu-audit/` (Makefiles, `audit.mk`, `audit.py`) with an Ansible project; keep `ubuntu-audit-makefiles.zip` as the historical archive.
- Add two custom Ansible modules in `library/`:
  - `cis_audit` — runs a batch of CIS Ubuntu 24.04 checks on the managed host and returns structured results.
  - `general_audit` — runs a batch of non-CIS general-practice checks (`G1`–`G14`) with the same result contract.
- Add a shared `module_utils/audit_common.py` helper implementing the existing evaluation modes (`match` with required/forbidden ERE patterns, `empty`, `self`, `manual`), timeout handling, and locale/path normalization.
- Add two thin roles, `roles/cis` and `roles/general`, that own their check catalogs as YAML vars per section, invoke the corresponding module, and render section reports.
- Migrate all 347 checks (333 CIS checks across sections 1–7, 14 general practices) from Makefiles to YAML check catalogs with the same IDs, titles, commands, modes, and patterns.
- Add `site.yml`, `inventory.ini` (default `localhost`), and `ansible.cfg`.
- **BREAKING**: reports are written per host on the controller as `reports/<host>/<section>.md`, and per-check results as `.audit/<host>/<table>/<id>.json`, instead of the former `reports/<section>.md` and `.audit/<table>/<id>.json`.
- Preserve selective execution through `--tags` (`cis`, `section-N`, `check-<ID>`) and variables (`audit_sections`, `audit_check_ids`).
- Replace `list` with `ansible-playbook --list-tags`; provide optional cleanup via `audit_clean`.
- Update `ubuntu-audit/README.md` and the root `README.md` for the Ansible workflow and requirements.

## Capabilities

### New Capabilities

- `cis-audit`: batch execution of CIS Ubuntu 24.04 checks through the `cis_audit` module, including result evaluation and structured per-check results.
- `general-practices-audit`: batch execution of non-CIS general-practice checks through the `general_audit` module with the same evaluation contract.
- `audit-reporting`: per-host Markdown report generation and per-check JSON persistence, plus selective section/check execution and optional cleanup.

### Modified Capabilities

<!-- None; this is the first capability set for this repository. -->

## Impact

- Replaces `ubuntu-audit/audit.py`, `audit.mk`, `Makefile`, and `Makefile.1`–`Makefile.8` with Ansible roles, modules, playbooks, and YAML catalogs.
- Adds Ansible as a runtime dependency (`ansible-core`) on the controller; managed Ubuntu 24.04 hosts need Python 3 and standard utilities, with `become` for privileged checks.
- Keeps the original Makefile kit available only as `ubuntu-audit-makefiles.zip`.
- Documentation in `ubuntu-audit/README.md` and the repository root must reflect new commands, inventory usage, report paths, and selection/cleanup options.
