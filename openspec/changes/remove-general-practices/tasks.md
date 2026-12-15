# Tasks

## 1. Checklist and historical artifacts cleanup

- [ ] 1.1 Delete the appended "Общие практики безопасности Ubuntu Server (вне CIS Benchmark, закрытый контур)" section (`G1`–`G14`) from `Чек-лист аудита Ubuntu 24.04 (CIS).md`; verify the file ends with the CIS section 7 table (`7.2.10`) and `grep -nE "Общие практики|^\\| G[0-9]+ " "Чек-лист аудита Ubuntu 24.04 (CIS).md"` returns no matches.
- [x] 1.2 Delete `Makefile-проверки Ubuntu 24.04 (CIS).md` and `ubuntu-audit-makefiles.zip`, and remove their references from `README.md`; verify `test ! -e "Makefile-проверки Ubuntu 24.04 (CIS).md" && test ! -e ubuntu-audit-makefiles.zip`, and `grep -nE "ubuntu-audit-makefiles\\.zip|Makefile-проверки Ubuntu 24\\.04" README.md ubuntu-audit/README.md "Чек-лист аудита Ubuntu 24.04 (CIS).md"` returns no matches.

## 2. Ansible automation removal

- [ ] 2.1 Delete `ubuntu-audit/roles/general/` and `ubuntu-audit/library/general_audit.py`, and remove the `general` role entry from `ubuntu-audit/site.yml`; verify `test ! -e ubuntu-audit/roles/general && test ! -e ubuntu-audit/library/general_audit.py` succeeds, `site.yml` lists only `cis` under roles, and `cd ubuntu-audit && ansible-playbook site.yml --syntax-check` succeeds.
- [ ] 2.2 Remove the `general` tag, `check-G1`–`check-G14` tags, and the general ID branch from `ubuntu-audit/tasks/tag_manifest.yml` and `ubuntu-audit/filter_plugins/audit_filters.py`; verify `cd ubuntu-audit && ansible-playbook site.yml --list-tags` shows `cis`, `section-1`–`section-7`, and CIS `check-*` tags with no `general`, `section-8`, or `check-G*` tags.
- [ ] 2.3 Update general-related unit tests and fixtures (`tests/unit/test_selection.py`, `tests/unit/test_catalogs.py`, `tests/unit/test_audit_filters.py`, and delete `tests/fixtures/general_module_playbook.yml`) so catalog expectations assert only 333 CIS checks and selection tests assert `general`/`section-8`/`check-G*` or `G*` check IDs select nothing; verify `cd ubuntu-audit && python3 -m unittest discover -s tests/unit` passes.

## 3. Documentation

- [x] 3.1 Update `ubuntu-audit/README.md` to describe 333 CIS checks across sections 1–7 and seven reports, removing the general role, `general_audit` module, `general`/`check-G*` tags, section 8, `G1`–`G14`, and `8-general-practices.md` instructions; verify `grep -nEi "general_audit|roles/general|8-general-practices|G1|G14|section-8" ubuntu-audit/README.md` returns no matches and all documented commands are valid against the playbook and inventory.
- [x] 3.2 Update root `README.md` structure and quick-start sections to describe only the CIS project (333 checks, sections 1–7, seven reports) and remove general-practices references; verify `grep -nEi "general_audit|roles/general|8-general-practices|G1|G14|14 общ" README.md` returns no matches and every listed path exists.

## 4. Integration verification

- [ ] 4.1 Verify the active audit tree has no remaining general-practice references: search `ubuntu-audit/` and the checklist for `general`, `G1`, `G14`, `8-general-practices`, and `Общие практики`, confirming no matches remain; verify `openspec validate remove-general-practices --strict` passes.
