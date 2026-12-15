# general-practices-audit Specification

## Purpose

Runs the non-CIS general security-practice checks for restricted environments (`G1`–`G14`) in batches through a dedicated module that shares the CIS result contract.

## Requirements

### Requirement: Separate general-practice module
The playbook SHALL provide a `general_audit` module distinct from the CIS module, accepting a batch list of non-CIS checks and returning the same structured result contract. General-practice checks MUST remain independently selectable from CIS checks.

#### Scenario: General checks run through their own module
- **WHEN** the general role is executed
- **THEN** it invokes `general_audit` rather than the CIS module and returns one result per selected general check

#### Scenario: Select only general checks
- **WHEN** the playbook is run with the `general` tag or the general section selected
- **THEN** only the `G1`–`G14` checks execute and no CIS section checks run

#### Scenario: Select only CIS checks
- **WHEN** the playbook is run with the `cis` tag
- **THEN** only CIS checks execute and no general-practice checks run

### Requirement: General check catalog
The general-practice catalog SHALL contain all 14 checks `G1` through `G14` with the same IDs, titles, commands, modes, and patterns as the legacy `Makefile.8-general-practices`.

#### Scenario: Catalog parity
- **WHEN** the general catalog is compared against the legacy section 8 Makefile
- **THEN** all 14 checks match exactly in IDs, titles, modes, commands, and patterns

### Requirement: Shared evaluation behavior
General-practice checks SHALL use the same evaluation modes (`match`, `empty`, `self`, `manual`), pattern rules, timeout behavior, execution environment normalization, and PASS/FAIL/REVIEW statuses as CIS checks.

#### Scenario: General match check evaluation
- **WHEN** a general check with mode `match` has all required patterns matched and no forbidden pattern matched
- **THEN** its status is PASS

#### Scenario: General manual check evaluation
- **WHEN** a general check has mode `manual`, such as `G3` or `G14`
- **THEN** its status is REVIEW while its command output is still captured

### Requirement: General result contract
Every general-practice result SHALL include the same fields as a CIS result: ID, title, table/section ID, status, reason, mode, patterns, command, return code, stdout, stderr, timeout flag, timestamp, hostname, and platform.

#### Scenario: General result fields present
- **WHEN** any general check completes, fails, or times out
- **THEN** its result object contains all required contract fields with status one of PASS, FAIL, or REVIEW
