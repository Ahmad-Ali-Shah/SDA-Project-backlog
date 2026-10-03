# Use Case UC-07B: Appeal Device Quarantine (Dispute Ban And Submit Evidence)

## Use Case Details

- **Use Case Name:** Appeal Device Quarantine 
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** User (Student / Lab Device Owner)

## Stakeholders and Interests

- **Quarantined Student:** Requires a fair, transparent mechanism to dispute an erroneous quarantine (e.g. false-positive alert or unintentional file share) and restore academic network connectivity.
- **Network Administrator / Lab Proctor:** Demands automated, verifiable evidence that the security violation has ceased before restoring access, preventing repeat offenders.

## Pre-conditions

1. Device is in 'QUARANTINED' state in the NetShield database.

2. HTTP server is active and intercepting client HTTP port 80/8080 traffic.
3. Student is connected to the local subnet.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. Quarantined user connects to the network, opens a web browser, and isshowed quarantine status and violation reason. |
| 2. User selects 'Dispute Quarantine and Submit Remediation Evidence'. |
| 3. System displays the Appeal Verification Form, requiring student Roll Number (e.g., '25i-0817'), Full Name, device description, and remediation checklist. |
| 4. User fills in the required credentials, checks the remediation affirmations, and clicks 'Submit Evidence for Verification'. |
| 5. System validates student credentials against the institutional enrollment registry. |
| 6. System confirms that the offending port/service is closed, packet flood has ceased, and no ARP spoofing signatures exist. |
| 7. System transitions device state from 'QUARANTINED' to 'AUTHORIZED' . |
| 8. System audits the event. |
| 9. System displays 'Appeal Approved: Network Access Restored' on the student's browser and redirects to the standard campus network. |

## Extensions

- **4a. Student enters an unregistered or invalid Roll Number format:**
  - 4a.1. System displays 'Invalid Student Roll Number' and requires correction.
  - 4a.2. User re-enters valid roll number.
- **5a. CRITICAL FAILURE: Re-verification Probe Detects Policy Violation Still Active (Proof Fails):**
  - 5a.1. System probe detects offending service is STILL open and leaking packets.
  - 5a.2. System immediately rejects the appeal and updates the captive portal: 'Appeal Rejected: Re-verification Failed. Illegal share is still active on your host.'
 
  - 5a.3. System logs a high severity alert.
  - 5a.4. System dispatches a high-priority alert to the Administrator Cockpit flagging the student for manual academic disciplinary review.
- **5b. Roll Number is already linked to another active, authorized hardware MAC:**
  - 5b.1. System flags possible credential sharing or identity theft.
  - 5b.2. System freezes appeal and routes ticket to Administrator manual review queue.
- **7a. Administrator has enabled 'Mandatory Proctor Approval' for all quarantine releases:**
  - 7a.1. System places device in 'Appeal Pending IT Approval' state.
  - 7a.2. System alerts Administrator cockpit with the student's verification scorecard.
  - 7a.3. Administrator clicks 'Approve' to release quarantine.

## Post-conditions

**On Success:**

1. Device state transitions to 'AUTHORIZED' with full  network access restored.
2. Student Roll Number is bound to the device MAC in DB
3. Successful remediation event is audited.

## Special Requirements


3. Strict rate limiting: a device cannot submit more than 3 failed appeals.
## Technology and Data Variations List

1. Desktop Application
