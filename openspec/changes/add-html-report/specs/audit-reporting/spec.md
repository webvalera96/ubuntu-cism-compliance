# Spec Delta

## ADDED Requirements

### Requirement: Single-page HTML report
The playbook SHALL generate a single self-contained HTML report for each audited host at `reports/<host>/index.html` from all Markdown section reports present. It SHALL include natural-order section navigation, combined PASS/FAIL/REVIEW totals, all report content with HTML escaping, embedded styles and no external resources, and SHALL rewrite the file only when its content changes.

#### Scenario: Full report aggregation
- **WHEN** a host has multiple Markdown section reports and the playbook completes
- **THEN** `reports/<host>/index.html` is generated containing every section in natural order, table-of-contents links, per-check blocks, and combined PASS/FAIL/REVIEW totals across sections

#### Scenario: Markdown content is safely escaped
- **WHEN** a report contains angle brackets, ampersands, quotes, or script-like text from raw command output
- **THEN** the HTML report renders that content as escaped text and does not interpret it as HTML or executable markup

#### Scenario: Self-contained offline page
- **WHEN** the generated HTML report is opened without network access
- **THEN** layout, navigation, collapsible check details, and summary tables work without loading external styles, scripts, or fonts

#### Scenario: Idempotent regeneration
- **WHEN** the playbook runs again and no Markdown report changed
- **THEN** the existing HTML report is left unchanged and the task reports no change
- **WHEN** any Markdown report changed
- **THEN** the HTML report is regenerated from the current reports

#### Scenario: Partial or absent reports
- **WHEN** only a subset of sections was executed for a host
- **THEN** the HTML report aggregates only the Markdown reports that exist
- **WHEN** a host has no Markdown reports
- **THEN** no HTML report is created and the task completes without failure or change
