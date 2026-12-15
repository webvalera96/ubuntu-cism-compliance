# audit-reporting Specification

## Purpose

Turns audit results into per-host Markdown reports and per-check JSON files, and lets operators select sections or checks and optionally clean prior output.

## Requirements

### Requirement: Per-host Markdown reports
The playbook SHALL write one Markdown report per audited host and section on the controller at `reports/<host>/<section>.md`. Each report SHALL contain a header with date, host, platform, check count, and PASS/FAIL/REVIEW counts; a summary table with ID, title, status, return code, and reason; and a detail block per check with status, mode, return code, reason, patterns, command, and combined stdout/stderr.

#### Scenario: Section report generation
- **WHEN** a host completes section 4 checks
- **THEN** `reports/<host>/4-firewall.md` is created with a header, summary table, and one detail block per check

#### Scenario: Combined output in report
- **WHEN** a check produces both stdout and stderr
- **THEN** the detail block shows both combined in order and renders empty output as an explicit placeholder

#### Scenario: Reports isolated per host
- **WHEN** the playbook audits multiple inventory hosts
- **THEN** each host's reports are written under its own `reports/<host>/` directory without overwriting another host's output

### Requirement: Per-check JSON persistence
The playbook SHALL write each check result as JSON on the controller at `.audit/<host>/<table>/<id>.json` using the structured result contract, and SHALL isolate results per host.

#### Scenario: JSON written after a check
- **WHEN** a check completes for a host
- **THEN** `.audit/<host>/<table>/<id>.json` exists and contains the full result object

#### Scenario: Multiple hosts keep separate history
- **WHEN** two hosts are audited with the same check IDs
- **THEN** each host has its own `.audit/<host>/` tree and neither replaces the other's files

### Requirement: Selective execution
The playbook SHALL accept tag filters (`cis`, `general`, `section-N`, `check-<ID>`) and variables `audit_sections` and `audit_check_ids` to limit which sections or checks run. With no filter, all CIS sections and general checks SHALL run. Filtering SHALL apply within both roles without altering catalog contents.

#### Scenario: Default run executes everything
- **WHEN** the playbook runs with no tags and no filter variables
- **THEN** all 333 CIS checks and all 14 general checks execute

#### Scenario: Section filter
- **WHEN** `audit_sections` is set to section 4
- **THEN** only section 4 checks execute and its report is generated

#### Scenario: Single check filter
- **WHEN** `audit_check_ids` contains one check ID
- **THEN** only that check executes and its result is written

#### Scenario: Tag-based selection
- **WHEN** a user runs with `--tags section-2` or `--tags check-1.1.1.1`
- **THEN** only the matching section or check executes

### Requirement: Optional cleanup
The playbook SHALL delete `.audit/<host>/` and `reports/<host>/` for audited hosts only when `audit_clean` is truthy. Normal audit runs MUST NOT delete existing results or reports.

#### Scenario: Cleanup disabled by default
- **WHEN** `audit_clean` is unset or false and the playbook runs
- **THEN** existing JSON and Markdown files are left in place and refreshed where checks run

#### Scenario: Cleanup enabled
- **WHEN** `audit_clean` is true
- **THEN** the audited host's `.audit/<host>/` and `reports/<host>/` directories are removed and not other hosts' directories

### Requirement: Legacy command parity through Ansible
The playbook SHALL provide `ansible-playbook --list-tags` to discover selectable tags and SHALL replace the legacy Make `report`, `list`, and `clean` workflows with playbook runs.

#### Scenario: Discover tags
- **WHEN** a user runs `ansible-playbook site.yml --list-tags`
- **THEN** available tags include `cis`, `general`, section tags, and check tags from the catalogs
