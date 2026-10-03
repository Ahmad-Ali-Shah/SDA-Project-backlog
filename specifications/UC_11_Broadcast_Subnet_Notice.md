# Use Case UC-11: Broadcast Subnet Notice

## Use Case Details

- **Use Case Name:** Broadcast Subnet Notice 
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

## Stakeholders and Interests

- **Network Administrator:** Requires immediate, reliable mechanism to push urgent broadcast notifications directly to all connected users.
- **Students / Lab Users:** Need authoritative, real-time administrative instructions delivered to their onboarding portal or desktop notifications without checking email.

## Pre-conditions

1. Administrator is authenticated in the NetShield desktop application.
3. Embedded portal server is active.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator navigates to the 'Subnet Broadcast' section of the NetShield cockpit. |
| 2. System loads the current connected device count and presents the broadcast template composer. |
| 3. Administrator drafts the advisory title, message body, target recipient scope, and selects 'Transmit Broadcast'. |
| 4. System signs the message with NetShield instance private key / administrator session token. |
| 5. System dispatches the advisory  on the embedded onboarding portal. |
| 6. System audits the event. |
| 7. System displays broadcast transmission confirmation with delivery acknowledgment statistics. |

## Extensions

- **3a. Administrator attempts to send empty message body or invalid character payload:**
  - 3a.1. System prompts administrator that message body must contain at least 5 characters.
  - 3a.2. Administrator provides valid text.

## Post-conditions

1. Broadcast notice is recorded in DB.
2. Active student portal sessions display the administrative alert modal.
3. An event is logged.

## Special Requirements

1. Broadcast delivery across a /24 subnet must occur within 500 milliseconds.
3. Alert UI on client portals must display a prominent dismiss button and timestamp.

## Technology and Data Variations List

1. Desktop Application
