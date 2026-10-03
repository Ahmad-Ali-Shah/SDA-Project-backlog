# Use Case UC-12: Diagnose and Remediate Internet Uplink

## Use Case Details

- **Use Case Name:** Diagnose and Remediate Internet Uplink
- **Scope:** NetShield LAN Sentinel Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator And User (Student / Lab Member / Home User)

## Stakeholders and Interests

- **Network Administrator AndUser:** Need not only to diagnose why 'Wi-Fi is connected but there is no internet', but to automatically fix it on the spot.
- **Exam Proctor:** Needs instant automated verification of whether an exam outage is local Wi-Fi or ISP fiber, with automated ticket generation.
- **University IT Compliance:** Requires verifiable SHA-256 logs of all self-healing network mutations.

## Pre-conditions

1. NetShield host has an active network interface (Wi-Fi or Ethernet).

## Main Success Scenario

| Actor Action |
| :--- |
| 1. Actor initiates Internet Uplink Diagnostic and Self-Healing from the cockpit or student dashboard. | |
| 2. System computes end-to-end path health and renders visual 4-hop diagnostic ladder with color-coded status badges and latency metrics. |
| 3. System evaluates diagnostic outcome against NetPrints Change Trees. |
| 4. Actor confirms or allows automatic execution of the recommended remediation cure. |
| 5. System executes remediation. |
| 6. System logs Event. |


## Extensions


## Post-conditions

1. 4-hop uplink trace is completed and displayed with exact latency figures.
2. Root cause of connectivity failure is explicitly diagnosed.
3. Software-resolvable faultsare automatically remediated.
4. Remediated or escalated state is recorded in the audit ledger.

## Special Requirements

1. Complete 4-hop diagnostic and remediation cycle must execute in under 2.5 seconds.
2. Client-side operation requires zero router administrator credentials.

## Technology and Data Variations List

1. Desktop Application
