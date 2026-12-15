# Spec Delta

## REMOVED Requirements

### Requirement: Separate general-practice module
**Reason**: Non-CIS general security practices (`G1`–`G14`) are outside the requested checklist and audit automation scope.
**Migration**: Use the CIS audit capability and `cis_audit` module for all supported checks; no replacement module is provided for general practices.

### Requirement: General check catalog
**Reason**: The general-practices catalog is removed from the audit kit along with section 8 of the checklist.
**Migration**: Remove references to `G1`–`G14` and `8-general-practices`; the remaining catalog consists of the 333 CIS checks in sections 1–7.

### Requirement: Shared evaluation behavior
**Reason**: Evaluation of general-practice checks is removed with the catalog and module.
**Migration**: Use the shared CIS evaluation modes and result semantics for the remaining CIS checks; no general-practice checks are supported.

### Requirement: General result contract
**Reason**: General-practice results are no longer produced by the audit automation.
**Migration**: Use the structured result contract of the CIS audit capability for all produced results.
