# Use Case UC-08: Log Audit Event

## Use Case Details

- **Use Case Name:** Log Audit Event
- **Scope:** NetShield Desktop Application
- **Level:** User Goal
- **Primary Actor:** System
## Stakeholders and Interests

- **Network Administrator:** Demands immutable non-repudiable logs of administrative interventions.
- **Compliance Auditor:** Requires forward-chained SHA-256 cryptographic integrity guaranteeing no logs were tampered with.

## Pre-conditions

1. Local DB is active.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. When a event occurs, it is logged. |
| 2. System queries SQLite ledger to fetch the cryptographic hash of the latest committed entry. |
| 3. System captures  timestamp from the system clock. |
| 4. System canonicalizes event attributes and computes SHA-256 digest. | |
| 5. System commits database. |
| 6. System returns execution acknowledgment to invoking base use case. |

## Extensions

- **2a. Ledger is empty (cold initialization / genesis event):**
  - 2a.1. System initializes `previous_hash` to canonical 64-zero genesis constant.
  - 2a.2. System proceeds to Step 3.

## Post-conditions

1. An immutable audit record is committed to SQLite table.
2. Record containstimestamp, actor ID, action category, target endpoint attributes, payload, and computed SHA-256 digest.
3. Audit receipt returned to caller.

## Special Requirements


2. Strict forward cryptographic chaining guaranteeing tamper evidence.

## Technology and Data Variations List

1. Desktop Application
