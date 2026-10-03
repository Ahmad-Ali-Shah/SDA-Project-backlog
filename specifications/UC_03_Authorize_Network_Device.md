# Use Case UC-03: Profile and Authorize Device

## Use Case Details

- **Use Case Name:** Profile and Authorize Device
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal 
- **Primary Actor:** Network Administrator 
## Stakeholders and Interests

- **Network Administrator:** Needs to resolve device names , inspect full hardware profiles, and approve legitimate laptops, lab equipment, and mobile devices.
- **Device Owner / Student:** Requires recognition of their hardware and persistent, unrestricted access to local subnet resources and Internet gateway.

## Pre-conditions

1. Target device is present in the database registry under 'UNVERIFIED', 'PENDING', or 'CLAIMED' status.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator clicks on an unverified, newly discovered, or claimed device in the cockpit pending queue to inspect its profile. |
| 2. System opens Device Profile Inspector modal, displaying full details. |
| 3. Administrator validates the resolved hardware identity, assigns/updates friendly nickname (e.g. 'Lab2-Row3-Desk12' or 'Ahmad-ThinkPad'), binds student Roll Number, and selects access role (Student, Faculty, Lab Equipment). |
| 4. Administrator confirms authorization approval. |
| 5. System updates the DB. |
| 6. System logs the event. |
| 7. System displays updated information. |

## Extensions

- **2a. Cryptic or obscure hostname detected (e.g., 'ESP_4920', 'Unknown-01'):**
  - 2a.1. System queries IEEE OUI hardware registry and mDNS service probes to deduce device type (IoT Controller, Smartphone, or Desktop).
  - 2a.2. System presents suggested smart recognition tag to administrator.
- **3a. Device utilizes a randomized MAC address (Bit-1 set):**
  - 3a.1. System warns administrator that randomized addresses may rotate, causing future phantom unverified alerts.
  - 3a.2. Administrator opts to bind device via permanent student Roll Number or hardware hostname.
  - 3a.3. System proceeds to Step 4.
- **4a. Duplicate MAC or conflicting IP assignment detected:**
  - 4a.1. System flags potential MAC spoofing anomaly.
  - 4a.2. Administrator investigates hardware identity and confirms override or aborts.

## Post-conditions

1. Device state in database is updated to 'AUTHORIZED'.
2. Device nickname, owner identity, seat tag, and role assignment are persisted.
3. Event is logged.
## Special Requirements


2. Profile Inspector modal must render complete device intelligence in under 300 ms.
3. Cockpit grid must refresh authorized card badge instantly without page reload.

## Technology and Data Variations List

Desktop
