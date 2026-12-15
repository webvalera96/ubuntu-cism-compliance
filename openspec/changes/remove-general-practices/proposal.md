# Proposal

## Why

The audit kit currently includes a separate set of non-CIS "general security practices" checks (`G1`–`G14`, section 8) alongside the CIS Benchmark checks. These practices are outside the CIS Benchmark scope and are not wanted in the checklist or in the audit automation, which should cover only the CIS Ubuntu 24.04 checks.

## What Changes

- Remove the "Общие практики безопасности Ubuntu Server (вне CIS Benchmark, закрытый контур)" section (`G1`–`G14`) from `Чек-лист аудита Ubuntu 24.04 (CIS).md`.
- Remove the general-practices automation from `ubuntu-audit/`:
  - delete the `general` role, including its section metadata and `8-general-practices.yml` catalog;
  - delete `library/general_audit.py`;
  - stop applying the `general` role in `site.yml`;
  - remove the `general` and `check-G*` tags from `tasks/tag_manifest.yml`;
  - remove general-specific check ID handling from `filter_plugins/audit_filters.py`;
  - remove general-specific tests and fixtures.
- Update documentation (`README.md`, `ubuntu-audit/README.md`) to describe 333 CIS checks across sections 1–7 and seven section reports, without the general-practices role, module, tags, or report.
- Delete the historical Makefile archive artifacts `ubuntu-audit-makefiles.zip` and `Makefile-проверки Ubuntu 24.04 (CIS).md`, and remove references to them from `README.md`.
- **BREAKING**: the `general` tag, section 8 selection, `check-G*` tags, and `8-general-practices.md` report no longer exist; automation covers only 333 CIS checks.

## Capabilities

### New Capabilities

<!-- None: this change removes an existing capability and narrows an existing one. -->

### Modified Capabilities

- `general-practices-audit`: capability removed entirely, including its module, catalog, role, selection behavior, and reporting.
- `audit-reporting`: selective execution and tag discovery now cover only CIS sections and checks; the default run executes 333 CIS checks and produces seven section reports.

## Impact

- Affected files: `Чек-лист аудита Ubuntu 24.04 (CIS).md`, `ubuntu-audit/site.yml`, `ubuntu-audit/roles/general/`, `ubuntu-audit/library/general_audit.py`, `ubuntu-audit/tasks/tag_manifest.yml`, `ubuntu-audit/filter_plugins/audit_filters.py`, general-related unit tests and fixtures, `README.md`, and `ubuntu-audit/README.md`.
- Shared components `module_utils/audit_common.py`, `library/cis_audit.py`, `roles/cis/`, `templates/report.md.j2`, and `filter_plugins/audit_filters.py` remain, with general-specific handling removed.
- Deleted files: `Makefile-проверки Ubuntu 24.04 (CIS).md` and `ubuntu-audit-makefiles.zip`.
