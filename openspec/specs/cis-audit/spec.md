# cis-audit Specification

## Purpose

Runs the CIS Ubuntu 24.04 benchmark checks in batches against inventory hosts and produces structured PASS/FAIL/REVIEW results.

## Requirements

### Requirement: Batch CIS check execution
The playbook SHALL expose a `cis_audit` Ansible module that accepts a list of CIS checks and executes all commands in the batch on the managed host, returning one structured result per check. Each check definition SHALL include an ID, title, evaluation mode, shell command, and optional patterns.

#### Scenario: Run a section batch
- **WHEN** the CIS role invokes `cis_audit` with checks for section 1
- **THEN** the module executes every check command on the managed host and returns one result for each requested check

#### Scenario: Batch contains multiple sections
- **WHEN** all seven CIS section catalogs are selected
- **THEN** the module processes all 333 CIS checks and returns 333 results with no omitted IDs

### Requirement: CIS check catalog fidelity
The CIS check catalogs SHALL contain all 333 checks from sections 1 through 7 with the same IDs, titles, commands, modes, and patterns as the legacy Makefile kit. Section grouping and natural ID ordering SHALL be preserved.

#### Scenario: Compare migrated catalog to legacy kit
- **WHEN** the CIS catalog is compared against Makefiles 1 through 7
- **THEN** every ID, title, mode, command, and pattern list matches and no check is added or lost

#### Scenario: Ordered results within a section
- **WHEN** results for section 1 are written
- **THEN** checks appear in natural ID order such as `1.1.1.1` before `1.1.1.2` and `1.1.1.10` before `1.1.2.1`

### Requirement: Check evaluation semantics
Each check SHALL be evaluated with its configured mode: `match` requires all required ERE patterns to match and no forbidden (`!`) pattern to match; `empty` requires empty combined output; `self` reports PASS/FAIL based on PASS/FAIL markers in output; `manual` always reports REVIEW. A check that exceeds the configured timeout SHALL report REVIEW and retain any captured output and a timeout notice.

#### Scenario: Match check succeeds
- **WHEN** mode is `match` and every required pattern matches while no forbidden pattern matches
- **THEN** the result status is PASS with a reason stating all conditions were met

#### Scenario: Forbidden pattern matches
- **WHEN** mode is `match` and a `!`-prefixed pattern matches the output
- **THEN** the result status is FAIL with a reason naming that forbidden pattern

#### Scenario: Required pattern missing
- **WHEN** mode is `match` and a required pattern does not match the output
- **THEN** the result status is FAIL with a reason naming the missing pattern

#### Scenario: Empty output mode
- **WHEN** mode is `empty` and combined stdout and stderr contain only whitespace
- **THEN** the result status is PASS; otherwise it is FAIL

#### Scenario: Self-evaluating command
- **WHEN** mode is `self` and the output contains a FAIL marker
- **THEN** the result status is FAIL; when it contains only a PASS marker the status is PASS; otherwise it is REVIEW

#### Scenario: Manual check
- **WHEN** a check has mode `manual`
- **THEN** the result status is REVIEW and the command output is still captured

#### Scenario: Command times out
- **WHEN** a check command does not finish within the configured timeout
- **THEN** the result status is REVIEW, `timed_out` is true, and captured output plus a timeout notice are preserved

### Requirement: Command execution environment
Check commands SHALL run via a shell with locale forced to `C`, working directory `/`, combined stdout and stderr, and a default timeout of 60 seconds that can be overridden per run.

#### Scenario: Locale and directory normalization
- **WHEN** a check command executes on a host
- **THEN** it runs with `LC_ALL=C`, `LANG=C`, and working directory `/`

### Requirement: Structured result contract
Every CIS check result SHALL include the check ID, title, table/section ID, status, reason, mode, patterns, command, return code, stdout, stderr, timeout flag, timestamp, hostname, and platform.

#### Scenario: Result fields present
- **WHEN** any CIS check completes, fails, or times out
- **THEN** its result object contains all required contract fields with status one of PASS, FAIL, or REVIEW
