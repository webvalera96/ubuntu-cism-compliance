# Spec Delta

## MODIFIED Requirements

### Requirement: Selective execution
The playbook SHALL accept tag filters (`cis`, `section-N`, `check-<ID>`) and variables `audit_sections` and `audit_check_ids` to limit which CIS sections or checks run. With no filter, all 333 CIS checks across sections 1–7 SHALL run. Filtering SHALL apply within the CIS role without altering catalog contents.

#### Scenario: Default run executes everything
- **WHEN** the playbook runs with no tags and no filter variables
- **THEN** all 333 CIS checks execute

#### Scenario: Section filter
- **WHEN** `audit_sections` is set to section 4
- **THEN** only section 4 checks execute and its report is generated

#### Scenario: Single check filter
- **WHEN** `audit_check_ids` contains one check ID
- **THEN** only that check executes and its result is written

#### Scenario: Tag-based selection
- **WHEN** a user runs with `--tags section-2` or `--tags check-1.1.1.1`
- **THEN** only the matching section or check executes

### Requirement: Legacy command parity through Ansible
The playbook SHALL provide `ansible-playbook --list-tags` to discover selectable tags and SHALL replace the legacy Make `report`, `list`, and `clean` workflows with playbook runs.

#### Scenario: Discover tags
- **WHEN** a user runs `ansible-playbook site.yml --list-tags`
- **THEN** available tags include `cis`, section tags, and check tags from the CIS catalogs
