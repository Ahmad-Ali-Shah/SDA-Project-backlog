# Use Case UC-05: Inspect Audit Ledger

## Use Case Details

- **Use Case Name:** Inspect Audit Ledger
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

## Stakeholders and Interests

- **Network Administrator:** Needs to search, review, and forensically verify all historical security interventions and subnet events.
- **Compliance Auditor:** Relies on cryptographic verification of log integrity.

## Pre-conditions

1. Database is available.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator navigates to the 'Audit Ledger' module in NetShield. |
| 2. System retrieves historical audit events and populates the paginated forensic table. |
| 3. Administrator enters filter criteria (e.g. Date Range, Event Type, Target MAC, Severity Level). |
| 4. System queries and displays matching records with timestamps and cryptographic hashes. |
| 5. Administrator requests ledger integrity verification by triggering 'Verify Chain Integrity'. |
| 6. System recalculates the forward hash chain across all records to the head. |
| 7. System displays forensic verification banner certifying 100% cryptographic ledger consistency. |

## Extensions

- **3a. No records match filter criteria:**
  - 3a.1. System displays informational message 'No audit events found matching specified parameters' and offers to reset filters.
- **6a. Cryptographic hash mismatch detected (unauthorized manual edit of database):**
  - 6a.1. System displays severe red alert 'CRITICAL: Forensic Hash Chain Broken at Record #N'.
  - 6a.2. System highlights tampered row and generates forensic integrity breach report.

## Post-conditions

1. Filtered audit events are displayed in a searchable, paginated forensic view.
2. SHA-256 cryptographic chain integrity status (Valid / Broken) is explicitly verified.

## Special Requirements

1. Cryptographic chain recalculation must verify 10,000 records in under 200 ms.
## Technology and Data Variations List

1. Desktop Application

