# Use Case UC-10: Audit Exposed Ports (Vulnerability Inspection)

## Use Case Details

- **Use Case Name:** Audit Exposed Ports (Vulnerability Inspection)
- **Scope:** NetShield  Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

## Stakeholders and Interests

- **Network Administrator:** Demands fast, non-intrusive security audits of suspicious or unclassified devices to detect dangerous services..
- **Devices:** Must not experience denial of service.
- **Compliance Auditor:** Requires documented proof of open ports and protocol versions for forensic records.

## Pre-conditions

1. Target endpoint is active on the local subnet with a verified IP address.
2. NetShield possesses local socket creation privileges on the host OS.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator selects an active endpoint from the discovered device roster and triggers 'Audit Exposed Ports'. |
| 2. System loads the targeted port profile. | |
| 3. System evaluates open ports against security risk rules. |
| 4. System audit event to commit vulnerability findings into the tamper-evident SHA-256 audit ledger. |
| 5. System presents the vulnerability scorecard in the device inspector modal, highlighting critical security flags. |

## Extensions


- **3a. Critical unencrypted port detected:**
  - 3a.1. System flags device with a high-priority security badge.
  - 3a.2. System suggests immediate quarantine via Quarantine Rogue Device.

## Post-conditions

1. Port scan results and service banner details are updated in the DB.
2. Device risk score is recomputed based on detected exposed services.
3. The event is audited

## Special Requirements

1. Rapid execution: 8-port security profile scan must complete in under 1.5 seconds per endpoint.
3. Zero payload exploitation:probe strictly limited to RFC connection handshakes.

## Technology and Data Variations List

1. Desktop Application
