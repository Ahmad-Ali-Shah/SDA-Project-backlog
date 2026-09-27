# Use Case UC-01: Scan Network Devices<br>*(Also referred to as: Audit Subnet Endpoints)*  
**System:** NetShield Desktop System  
**Level:** User Goal (Elementary Business Process — EBP)  
**Primary Actor:** Network Administrator (Generic Role: Exam Proctor / SOHO IT Manager / Home Guardian)  
**Status:** Draft / Under Active Review  
**Date:** September 2026  <br>

---



## 1. Stakeholders and Interests<br>* **Network Administrator:** Wants an accurate, real-time visual census of all active devices on the local area network without freezing the user interface, dropping connections, or rebooting routers.<br>* **Connected Device Owner:** Wants their legitimate device to be correctly recognized and verified so their connection remains smooth, unflagged, and unhindered.<br>* **Organization / Lab Proctor:** Wants immediate detection of unauthorized devices (e.g., student rogue hotspots during exams or untrusted laptops in private offices) and a permanent, tamper-evident compliance audit trail.<br>

---



## 2. Preconditions<br>*(Conditions that must already be true before Step 1 starts. These are assumed to be true and are NOT checked inside the use case logic.)*<br>1. The Administrator is authenticated into the NetShield desktop console.<br>2. The host machine network interface has an active link with an assigned local IPv4 address and subnet mask.<br>3. The local persistence storage engine (SQLite) is initialized and accessible for read and write operations.<br>

---



## 3. Success Guarantee (Postconditions)<br>*(The observable state of the system upon successful completion of the use case. Ensures system and data consistency.)*<br>1. All active, responding endpoints on the local subnet are identified, classified, and recorded or updated in the persistent database.<br>2. Physical factory hardware identities (IEEE OUI) are distinguished from private, randomized mobile privacy MAC addresses.<br>3. Any previously authorized device whose dynamic IP address changed is updated without creating duplicate phantom records.<br>4. Any unrecognized or unauthorized endpoint is placed into a "Quarantined / Unverified" state, and an alert is raised.<br>5. A tamper-evident audit record documenting the completed sweep and its outcome is appended to the permanent SQLite ledger.<br>

---



## 4. Main Success Scenario (The Black-Box Happy Path)<br>
| Step | Initiator | Action / System Response |
| :---: | :--- | :--- |
| **1** | **Trigger** | The use case begins via one of three triggers:<br>• **Manual:** Administrator requests an on-demand subnet audit.<br>• **Periodic:** The configured background audit timer expires.<br>• **System Event:** Operating system signals a network interface reconnection or gateway change. |
| **2** | System | Identifies the primary active network adapter and determines the local subnet address boundary (CIDR range). |
| **3** | System | Tests responsiveness across all valid host addresses within the detected subnet boundary using non-blocking probes. |
| **4** | System | Captures responding hardware and network identities (IP and MAC address pairings). |
| **5** | System | Evaluates hardware address characteristics, mathematically distinguishing factory-assigned manufacturer addresses from private randomized addresses. |
| **6** | System | Resolves device hostnames and network roles. |
| **7** | System | Correlates discovered identities with the existing authorized inventory in the database. |
| **8** | System | Updates the persistent inventory with verified statuses, round-trip latency measurements, and active timestamps. |
| **9** | System | Presents the updated interactive visual device roster and network vital signs to the Administrator. |
| **10** | System | Commits a tamper-evident audit record documenting the completed sweep and summary metrics to the database ledger. |<br>

---



## 5. Extensions (Alternative Flows & Failure Scenarios)<br>

### Network Link Failures<br>* ***a. Network connection is lost at any point during execution:**<br>  1. System detects loss of physical network carrier link.<br>  2. System displays a warning: *"Network Interface Disconnected"*.<br>  3. System halts active probing and preserves all partially collected data safely in volatile memory.<br>  4. System logs an audit warning: `AUDIT_ABORTED_NETWORK_DOWN`.<br>  5. Use case terminates in partial failure without corrupting persistent database state.<br>

### Interface & Subnet Variations<br>* **2a. Multiple active network adapters detected (e.g., Wi-Fi and Ethernet active simultaneously):**<br>  1. System checks if a preferred monitoring interface was previously configured.<br>  2. If not configured, System prompts Administrator to select the target network adapter.<br>  3. Administrator selects the desired network adapter.<br>  4. System recalculates the subnet boundary for the selected adapter and resumes at **Step 3**.<br><br>* **2b. Host has an unconfigured or self-assigned IP address (APIPA e.g., 169.254.x.x):**<br>  1. System detects that the network interface lacks a valid DHCP lease and default gateway.<br>  2. System notifies Administrator: *"No DHCP Gateway Detected — Please verify network link/cable"*.<br>  3. System logs a `CONFIGURATION_WARNING` audit entry.<br>  4. Use case terminates without probing.<br><br>* **2c. Abnormally large subnet detected (e.g., /16 enterprise scope with 65,000+ addresses):**<br>  1. System notifies Administrator that sweeping a /16 range exceeds standard desktop performance thresholds.<br>  2. System offers options: audit the local /24 neighborhood slice or prioritize gateway neighbors.<br>  3. Administrator selects the preferred targeted scope.<br>  4. System continues at **Step 3**.<br>

### Probing & Identity Anomalies<br>* **3a. Specific endpoints are firewalled or non-responsive to direct unicast probes:**<br>  1. System dispatches a subnet-wide discovery broadcast probe.<br>  2. Endpoints that answer the broadcast probe are merged into the captured roster.<br>  3. System resumes at **Step 4**.<br><br>* **4a. IP Conflict or MAC Spoofing detected (Multiple distinct MACs claim the same IP):**<br>  1. System detects two distinct physical hardware addresses responding for a single IP address.<br>  2. System flags the collision as a potential ARP Spoofing / Man-in-the-Middle security incident.<br>  3. System highlights both endpoints in red on the dashboard with an *"IP Collision / Spoofing Alert"*.<br>  4. System logs a high-priority `SECURITY_ALERT_SPOOFING` audit record containing both MACs and the disputed IP.<br>  5. System resumes at **Step 5**.<br><br>* **4b. Total silence: Zero endpoints respond:**<br>  1. System verifies default gateway responsiveness.<br>  2. If gateway also fails to respond, System notifies Administrator: *"Subnet Unreachable — Outgoing probes may be blocked by local firewall"*.<br>  3. System logs an `AUDIT_FAILED_NO_RESPONSE` audit entry and terminates.<br>

### Policy & Classification Branches<br>* **5a. Discovered endpoint is NOT on the authorized whitelist (Rogue Device Detected):**<br>  1. System assigns the device a `"QUARANTINED"` trust status.<br>  2. System emits a high-priority visual alert banner and audible notification on the Administrator dashboard.<br>  3. System generates a ready-to-use router firewall ACL block rule (e.g., OpenWRT / MikroTik / iptables syntax) for the rogue MAC.<br>  4. System logs an immutable `ROGUE_DEVICE_DETECTED` audit record.<br>  5. System resumes at **Step 6**.<br><br>* **6a. Hostname fails to resolve via reverse DNS:**<br>  1. System constructs a fallback identifier based on the resolved manufacturer name and IP address (e.g., `Apple-Device-192.168.1.45`).<br>  2. System presents an option for the Administrator to assign a custom persistent nickname.<br>  3. System resumes at **Step 7**.<br><br>* **7a. Known authorized device reconnected with a NEW IP address (DHCP Lease Renewal):**<br>  1. System recognizes the physical MAC address from the authorized whitelist.<br>  2. System updates the recorded IP address mapping for that device entity.<br>  3. System preserves the device's `"Authorized"` status without triggering a false intruder alert.<br>  4. System logs an audit event: `IP_REASSIGNED_FOR_KNOWN_DEVICE`.<br>  5. System resumes at **Step 8**.<br>

### Storage Failures<br>* **8a. Persistent storage failure (Database locked or disk full):**<br>  1. System retains newly discovered endpoints in volatile application memory.<br>  2. System displays a warning notification: *"Audit Storage Warning — Database busy or disk full"*.<br>  3. System schedules a background retry queue.<br>  4. System continues displaying live results on screen.<br>

---



## 6. Special Requirements<br>* **Asynchronous Execution:** Subnet sweep operations must execute strictly in background worker threads; the JavaFX application graphical interface must remain 100% responsive without stutter or frame drops.<br>* **Performance Budget:** A standard `/24` subnet sweep (254 addresses) must complete within **5 seconds** using multithreaded socket pools.<br>* **Non-Disruptive Bandwidth:** Active probe packets must consume less than **1%** of available local Wi-Fi bandwidth to avoid impacting ongoing user activities.<br>* **Unprivileged Execution:** System must execute within normal user-space privileges without requiring root, kernel-level drivers, or packet capture libraries (WinPcap/Npcap).<br>

---



## 7. Technology and Data Variations List<br>* **Trigger Variations:**<br>  * Interactive on-demand button trigger on the primary JavaFX dashboard.<br>  * Headless background timer invocation managed by a scheduled executor service.<br>  * System tray background trigger while the main dashboard window is minimized.<br>* **Layer-2 ARP Harvesting Variations:**<br>  * Windows hosts: Operating system native `arp -a` cache retrieval.<br>  * Linux / macOS hosts: Operating system native `ip neigh` or `arp -n` table parsing.<br>