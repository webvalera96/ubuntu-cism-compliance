# Design

## Context

See `proposal.md` for motivation and `specs/audit-reporting/spec.md` for the required behavior.

The CIS role renders one Markdown report per section to `reports/<inventory_hostname>/<section>.md` on the controller (`delegate_to: localhost`) using `templates/report.md.j2` and filters in `filter_plugins/audit_filters.py`. `site.yml` currently has `pre_tasks` and `roles` but no `post_tasks`, so nothing aggregates section reports into a single view. The reports are raw privileged output: they can contain arbitrary host text, HTML-sensitive characters, and very large code blocks (section 7 can reach tens of megabytes). The audit kit otherwise has no Python package dependencies on the controller.

## Goals / Non-Goals

**Goals:**

- Produce one offline, self-contained HTML page per host from existing Markdown reports.
- Escape all report content so raw host output cannot become active HTML.
- Keep the feature dependency-free and safe to rerun on every playbook execution.
- Preserve the full report content, including large sections.

**Non-Goals:**

- Changing the Markdown report template or per-check JSON contract.
- Replacing or removing the per-section Markdown reports.
- Adding interactivity that requires JavaScript or external assets.
- Filtering, redacting, or encrypting report content (reports remain confidential and gitignored).

## Decisions

### Decision: Custom stdlib-only Markdown subset renderer

Add `ubuntu-audit/library/html_report.py` using only the Python standard library. The report template emits a bounded Markdown subset: `#`/`##`/`###` headings, metadata bullet lists, GFM pipe tables with `\|`-escaped pipes, `> [!info]` callouts, bold and inline code, and dynamically sized fenced code blocks produced by `fence_for`.

Alternatives considered: a third-party Markdown library (adds a controller dependency and broad parsing surface for untrusted host output) and client-side JavaScript rendering (requires shipping Markdown and a JS library, breaks offline/no-script constraints). The custom parser keeps the dependency footprint at zero and lets every text node be escaped by construction rather than relying on library sanitization.

### Decision: Run from `site.yml` `post_tasks` on the controller

Invoke the module in `post_tasks` with `delegate_to: localhost`, `become: false`, and `tags: always`, passing the host report directory and `index.html` output path. The module skips cleanly (`changed=false`, no file) when the reports directory is missing or contains no `*.md` files, which keeps partial `--tags`/`--skip-tags` runs working. It naturally collects whatever section files exist, so it is compatible with `remove-general-practices` and any future section changes without a hardcoded section list.

### Decision: Render structure and full-content preservation

The HTML page embeds all CSS inline, shows a navigation/TOC in natural section order, renders a top summary with combined PASS/FAIL/REVIEW totals parsed from the section summary tables, and renders each check block as a `<details>` element collapsed by default so the browser does not lay out large code blocks until opened. Code fences are matched by exact fence length, matching the template's dynamic fences, and all text is HTML-escaped; raw HTML pass-through is not supported.

### Decision: Idempotent writes

Generate the HTML string in memory, compare it with the existing `index.html` content, and write only when it differs. This avoids touching the file on repeated unchanged runs and lets Ansible report `changed` accurately. Writes create parent directories and replace the target atomically where practical.

### Decision: Tests and documentation

Add unit tests for the parser and renderer (tables with escaped pipes, nested backticks inside longer fences, HTML escaping, natural ordering, idempotent write) plus a fixture playbook covering a small reports directory. Update both README files to document the generated page, its location, and its confidentiality.

## Risks / Trade-offs

- Very large Markdown sections produce a large HTML file (~30 MB) and the browser holds all content in memory → all check details are collapsed by default and no JavaScript libraries are added; full content is still preserved per requirements.
- Raw host output could contain unexpected Markdown-like structures → the parser only recognizes the template's known subset and escapes every text node, preventing markup injection.
- The parser could drift from `report.md.j2` changes → unit tests use the existing report fixture, and the parser tolerates unrecognized lines as escaped paragraphs rather than failing.
- The module runs for every host even when reports are absent → it exits early with `changed=false`.

## Migration Plan

Additive change: add the module, the `post_tasks` entry, tests, and documentation. Existing audit runs continue to produce the same Markdown reports; the HTML page is generated in addition. Rollback removes the `post_tasks` entry and `library/html_report.py` and deletes any generated `index.html` files.

## Open Questions

None.
