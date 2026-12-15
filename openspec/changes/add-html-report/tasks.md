# Tasks

## 1. HTML report module

- [x] 1.1 Create `ubuntu-audit/library/html_report.py` with the Ansible module interface and a stdlib-only parser/renderer for the report Markdown subset (headings, metadata bullets, pipe tables with escaped pipes, `[!info]` callout, inline bold/code, dynamic fenced code), producing one HTML page with embedded CSS, natural-order TOC, combined PASS/FAIL/REVIEW totals, and collapsible per-check blocks; verify a fixture render contains every section, TOC anchor, summary table, and detail block
- [x] 1.2 Ensure the renderer HTML-escapes all report text and code with no raw HTML pass-through, and aggregates only `*.md` files present in natural order; verify a test with `<script>`, `&`, quotes, and escaped pipes renders them as escaped text
- [x] 1.3 Implement idempotent file writing and early skip for missing or empty report directories; verify a second run with unchanged input reports no change and a missing directory creates no file
- [x] 1.4 Add unit tests in `ubuntu-audit/tests/unit/test_html_report.py` covering parsing, escaping, ordering, totals, and idempotency; verify `python -m unittest discover -s ubuntu-audit/tests/unit` passes

## 2. Playbook integration and documentation

- [x] 2.1 Add a `post_tasks` task to `ubuntu-audit/site.yml` that runs `html_report` with `delegate_to: localhost`, `become: false`, `tags: always`, and output `{{ audit_root }}/{{ audit_reports_dir }}/{{ inventory_hostname }}/index.html`; verify `ansible-playbook -i inventory.ini site.yml --syntax-check` succeeds
- [x] 2.2 Add a fixture playbook with sample Markdown reports under `ubuntu-audit/tests/fixtures/` that exercises the module end to end; verify the fixture run creates `index.html` and a second run is unchanged
- [x] 2.3 Add a unit test asserting `site.yml` contains the controller-local post-task wiring; verify the test fails if the task is removed and passes with it present
- [x] 2.4 Document single-page HTML report generation, output location, offline/confidential nature, and full-content/collapse behavior in `README.md` and `ubuntu-audit/README.md`; verify documented path and command match the implementation

## 3. Integration verification

- [x] 3.1 Run the full unit test suite and fixture integration playbook and verify all tests pass with no changes on a second run
- [x] 3.2 Render HTML from the existing local `ubuntu-audit/reports/192.168.1.13/` reports and verify all seven sections, combined totals, TOC links, and escaped raw output appear in the generated self-contained page
