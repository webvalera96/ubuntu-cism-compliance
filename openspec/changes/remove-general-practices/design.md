# Design

## Context

See `proposal.md` — Why. The Ansible kit currently uses two thin modules over `module_utils/audit_common.py` and two roles (`roles/cis` and `roles/general`), with shared report rendering in `templates/report.md.j2` and `filter_plugins/audit_filters.py`. Selection is driven by `tasks/tag_manifest.yml`, role catalogs, and the selection filters. The general-practices catalog is isolated in `roles/general/vars/sections/8-general-practices.yml`, and the corresponding checklist content is an appended section after the CIS tables.

## Goals / Non-Goals

**Goals:**

- Remove every active reference to general practices (`G1`–`G14`, section 8, the `general` role/module/tag, and `8-general-practices.md`) from the checklist, automation, tests, and documentation.
- Keep the CIS audit behavior, catalogs, evaluation engine, report template, and selection semantics for sections 1–7 intact.
- Delete the historical Makefile archive artifacts (`Makefile-проверки Ubuntu 24.04 (CIS).md` and `ubuntu-audit-makefiles.zip`) and remove their references from active documentation.

**Non-Goals:**

- No changes to CIS check definitions, evaluation rules, result contract, or report structure.
- No refactoring of `module_utils/audit_common.py` or `roles/cis/` beyond removing general-only wiring.
- No rewriting of the archived OpenSpec change history under `openspec/changes/archive/`.
- No migration of existing generated audit output outside the repository.

## Decisions

### Decision: Remove general-practices plumbing completely

Delete `library/general_audit.py`, the whole `roles/general/` tree, the `general` role entry in `site.yml`, the `general` tag and `check-G1`–`check-G14` tags from `tasks/tag_manifest.yml`, and the general-specific branch in `filter_plugins/audit_filters.py`. Remove general-only tests, fixtures, and docs.

Alternatives considered:

- Keep the code but disable it by removing the role from `site.yml`: rejected because dead tests, docs, tags, and filter branches would still claim an unsupported capability.
- Keep `general_audit.py` as a reusable generic module: rejected because its only consumer is the removed general catalog, and the CIS module already shares the same engine.

### Decision: Keep shared components unchanged

`module_utils/audit_common.py`, `library/cis_audit.py`, `roles/cis/`, `templates/report.md.j2`, and the shared portions of `filter_plugins/audit_filters.py` remain. The report template already renders section-agnostic results and needs no structural change; only callers and selection inputs change.

Alternatives considered:

- Fold `cis_audit.py` back into the engine: rejected as unrelated churn that increases regression risk.

### Decision: Delete the standalone checklist section

Remove the appended section `## Общие практики безопасности Ubuntu Server (вне CIS Benchmark, закрытый контур)` from `Чек-лист аудита Ubuntu 24.04 (CIS).md` including its info/warning callouts, table header, and `G1`–`G14` rows. The preceding CIS tables end at section 7, so no CIS row or anchor is edited.

Alternatives considered:

- Mark the section as deprecated: rejected because the user requested removal from the checklist, and leaving `G1`–`G14` would keep the unsupported checks visible.

### Decision: Treat `general` and `check-G*` as unrecognized selections

After removing the tags from the manifest and the general branch from selection resolution, `--tags general`, `--tags section-8`, and `--tags check-G*` select nothing, consistent with the existing rule that unrecognized-only tags yield an empty selection. Variables such as `audit_sections: ["8"]` or `audit_check_ids: ["G1"]` likewise match no CIS checks. Tests will assert this behavior rather than introduce special rejection logic.

Alternatives considered:

- Emit an explicit error for removed tags: rejected because the selector intentionally treats unknown tags as empty selection; adding a removal-specific error path is extra behavior not needed for this removal.

### Decision: Delete historical Makefile archive artifacts

Delete `ubuntu-audit-makefiles.zip` and `Makefile-проверки Ubuntu 24.04 (CIS).md`, and remove their references from the root `README.md`, so the repository contains only the current checklist and Ansible kit. Archived OpenSpec change history remains untouched as process history.

Alternatives considered:

- Keep the files untouched: rejected because the user asked to remove historical artifacts, and their contents still document removed general practices.

## Risks / Trade-offs

- [Residual references to general practices remain] → Search the active tree for `general`, `G1`–`G14`, `8-general-practices`, and `Общие практики`; expect matches only in archived OpenSpec change artifacts and planning artifacts for this change.
- [Dangling references to deleted archive files] → Remove references from `README.md` and verify with a repository search.
- [Filter/selection regression for CIS] → Update general-specific selection tests and keep existing CIS selection/role tests passing; verify `ansible-playbook site.yml --list-tags` and single selection runs.
- [Dashboard/docs drift after removing counts] → Update both READMEs to 333 CIS checks and seven reports without general references.
- [OpenSpec archive ordering] → `rewrite-audit-as-ansible` is archived and its specs are synced to `openspec/specs/`; the removal deltas modify or remove requirements from those main specs, so keep them coherent before archiving this change.

## Migration Plan

1. Remove the checklist general-practices section and delete the historical Makefile archive artifacts with their README references.
2. Remove general role, module, tags, filter branch, tests, fixtures, and docs references.
3. Run `python3 -m unittest discover -s tests/unit`, `ansible-playbook site.yml --syntax-check`, and `ansible-playbook site.yml --list-tags`; verify only CIS tags remain.
4. `rewrite-audit-as-ansible` is already archived; archive `remove-general-practices` after implementation.
5. Rollback: restore the deleted role/module/checklist section and historical artifacts from version control; archived OpenSpec history remains untouched.
