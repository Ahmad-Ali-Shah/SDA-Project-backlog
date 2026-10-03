# Use Case UC-07: Claim Device Identity

## Use Case Details

- **Use Case Name:** Claim Device Identity
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** User (Student / Employee / Guest Device Owner)

## Stakeholders and Interests

- **User (Student / Guest):** Wants fast, self-service device registration to gain authorized campus LAN and Wi-Fi access without manual IT office visits.
- **Network Administrator:** Demands authenticated identity attribution linking physical hardware to student roll numbers or employee IDs.

## Pre-conditions

1. NetShield  onboarding service is active.
2. User device is associated with the local Wi-Fi / Ethernet subnet.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. User opens web browser on their device and navigates to the NetShield onboarding URL (e.g. `http://netshield.local:8080/onboard`). |
| 2. System detects client IP from the HTTP socket connection, resolves MAC address, and displays the self-service onboarding form. |
| 3. User enters personal credentials (Student ID / Roll Number, Full Name, Department) and assigns a device label. |
| 4. User submits the registration claim. |
| 5. System validates input syntax and binds user details to the detected MAC address. |
| 6. System updates DB. |
| 7. System triggers live desktop notification on administrator cockpit and displays claim confirmation receipt .` |

## Extensions

- **2a. Client MAC address cannot be resolved from HTTP request:**
  - 2a.1. System prompts user to verify connection to the local intranet Wi-Fi rather than mobile cellular data.
  - 2a.2. User re-connects Wi-Fi and reloads page.
- **5a. Mandatory fields missing or Student Roll Number format invalid:**
  - 5a.1. System highlights invalid fields with descriptive error messages.
  - 5a.2. User corrects entries and re-submits form.
- **5b. Device is already registered and authorized:**
  - 5b.1. System displays status card 'Device Already Authorized' with existing ownership information.

## Post-conditions

1. Device claim record is inserted into SQLite linking MAC, IP, Student Roll No, Full Name, and Device Nickname.
2. Device state is marked as 'CLAIMED' / 'PENDING_APPROVAL' for administrator review.

## Special Requirements

1. Lightweight web portal for mobile phones and laptops.
2. Zero client app or agent installation required on user device.

## Technology and Data Variations List

1. Desktop Application
