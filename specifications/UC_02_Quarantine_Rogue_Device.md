# Use Case UC-02: Quarantine Rogue Device

## Use Case Details

- **Use Case Name:** Quarantine Rogue Device
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

## Stakeholders and Interests

- **Network Administrator:** Wants immediate, fail-safe isolation of unauthorized or suspicious devices to protect network resources.
- **Compliance Auditor:** Requires non-repudiable audit records of all isolation actions.
- **Target Device Owner:** Is alerted to unauthorized status upon connection attempt.

## Pre-conditions

1. At least one unverified, unrecognized, or policy-violating device is displayed in the active device roster.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator selects an unrecognized or high-risk device from the roster. |
| 2. System displays the device security inspector detailing MAC address, randomized status, IP history, and risk score. |
| 3. Administrator commands the system to isolate the device by triggering 'Quarantine Device'. |
| 4. System prompts the administrator to select a quarantine policy profile (e.g. Total Blacklist, Captive Portal Redirect, or Bandwidth Restrict). |
| 5. Administrator specifies policy parameters and confirms the quarantine command. |
| 6. System updates the device entity status to 'QUARANTINED' . |
| 7. System audits the event. |
| 8. System generates ACL and displays visual quarantine confirmation on the cockpit. |

## Extensions

- **5a. Administrator cancels the quarantine action before confirmation:**
  - 5a.1. System aborts rule generation and restores cockpit view without state alteration.
## Post-conditions

1. Target device state in the DB is updated.
2. Staged gateway isolation rules are generated and exported.
3. The event is recorded

## Special Requirements


3. State change must reflect on UI within 100 milliseconds.

## Technology and Data Variations List

Desktop Application
