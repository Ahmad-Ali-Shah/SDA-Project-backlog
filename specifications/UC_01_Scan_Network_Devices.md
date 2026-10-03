# Use Case UC-01: Scan Network Devices (Audit Subnet Endpoints)

## Use Case Details

- **Use Case Name:** Scan Network Devices (Audit Subnet Endpoints)
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

## Stakeholders and Interests

- **Network Administrator:** Demands complete, real-time visibility iof the network.
- **Device Owners (Students / Staff):** Require accurate representation of their connected hardware without false-positive rogue alerts.

## Pre-conditions

1. NetShield application is launched with local network interface access permissions.
2. Host machine is connected to an active  IPv4 subnet.
3. Local SQLite database connection is established.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator initiates the subnet audit by selecting the 'Scan Subnet' action on the dashboard. |
| 2. System queries the local network adapter to obtain the subnet , local IP, and deafult gateway. |
| 3. Administrator confirms the target subnet range or inputs custom subnet parameters. |
| 4. System executes  ICMP echo sweeps across all hosts in the target subnet. |
| 5. System queries the OS ARP cache table to extract  MAC addresses for all responding IP endpoints. |
| 6. System inspects the database to resolve manufacturer identity and classifies address type (Global vs Locally Administered / Randomized). |
| 7. System renders the updated active device roster in the UI, highlighting newly discovered and rogue endpoints. |

## Extensions

- **3a. Custom CIDR range is malformed or outside active network mask:**
  - 3a.1. System highlights invalid subnet syntax and prompts for correction.
  - 3a.2. Administrator corrects CIDR and resumes scan.
- **4a. ICMP ping sweep is blocked by client personal firewalls:**
  - 4a.1. System automatically falls back to lightweight UDP port 53/137 discovery packets for ARP table population.
  - 4a.2. System proceeds to harvest responding ARP entries.

## Post-conditions

1. Discovered active endpoints are updated in the SQLite `devices` registry with IP, MAC, hostname, and timestamp.
2. Bit-1 of each MAC address is evaluated to classify hardware as Physical vs Randomized.
3. Any newly discovered unrecognized MAC addresses trigger staged security alerts.

## Special Requirements

1. Subnet sweep of a standard /24 subnet (254 hosts) must complete in under 5.0 seconds.

## Technology and Data Variations List

1. Desktop Application
