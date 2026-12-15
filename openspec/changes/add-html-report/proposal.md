# Proposal

## Why

Operators currently have to open up to seven separate Markdown reports per audited host to review results. A single self-contained HTML page generated from those reports allows the full audit to be reviewed offline in a browser with navigation and combined totals, without adding external dependencies or sending report data outside the controller.

## What Changes

- Add a Python stdlib-only custom Ansible module `ubuntu-audit/library/html_report.py` that aggregates all Markdown reports in a host report directory into one self-contained HTML page (`index.html`).
- Invoke the module automatically from `site.yml` `post_tasks` on the controller (`delegate_to: localhost`, `become: false`), writing `reports/<inventory_hostname>/index.html`.
- Parse the Markdown subset emitted by the report template (headings, metadata lists, GFM tables with escaped pipes, `[!info]` callouts, bold and inline code, dynamically fenced code blocks), HTML-escaping all content with no raw HTML pass-through.
- Render embedded CSS, a section table of contents with anchor links, combined PASS/FAIL/REVIEW totals across sections, and collapsible per-check blocks while preserving full report content.
- Keep repeated runs idempotent (write only when content changes) and skip cleanly when a host report directory is missing or empty.
- Add unit and fixture tests and update the README documentation.

## Capabilities

### New Capabilities

### Modified Capabilities

- `audit-reporting`: add a requirement for automatic single-page HTML report generation from per-host Markdown reports.

## Impact

- Adds `ubuntu-audit/library/html_report.py`.
- Modifies `ubuntu-audit/site.yml` by adding `post_tasks`.
- Adds tests under `ubuntu-audit/tests/` and a fixture playbook.
- Updates `README.md` and `ubuntu-audit/README.md`.
- Does not modify target hosts; rendering happens on the controller. Generated `reports/` output stays gitignored and confidential. The aggregation works on whichever section `.md` files exist, so it is compatible with the in-flight `remove-general-practices` change.
