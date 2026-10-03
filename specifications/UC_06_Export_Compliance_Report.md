# Use Case UC-06: Export Compliance Report

## Use Case Details

- **Use Case Name:** Export Compliance Report
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

## Stakeholders and Interests

- **Network Administrator:** Requires official, exportable compliance documentation for audits.
- **External Auditor / Management:** Requires formal proof of network hygiene and authorized access control.

## Pre-conditions

1. User is currently viewing the Audit Ledger.
2. Local filesystem has write permissions for target export directory.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator clicks 'Export Compliance Report' within the Audit Ledger view. |
| 2. System opens report configuration modal prompting for export format  and date scope. |
| 3. Administrator selects format, specifies destination path, and confirms export. |
| 4. System aggregates network inventory statistics, quarantine actions, authorization logs, and cryptographic verification status. |
| 5. System compiles and writes the formatted compliance report to the designated local file path. |
| 6. System logs the event.  |

## Extensions


- **5a. Export generation exceeds timeout threshold:**
  - 5a.1. System cancels export task, cleans temporary files, and displays diagnostic error.

## Post-conditions

1. Formatted compliance document is generated containing certified audit events and summary statistics.
2. Export action is logged into the audit ledger.

## Special Requirements

1. PDF report must include university/organization header, generation timestamp, total endpoints, and cryptographic ledger hash.
2. PDF generation must be executed on background worker thread.

## Technology and Data Variations List

Desktop Application
