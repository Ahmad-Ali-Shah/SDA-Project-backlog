# NetShield: Local Area Network Governance and Anomaly Sentinel

## Deliverable 3: Complete Use Case Model and Specifications (12 Use Cases)

- **Course:** Software Design and Architecture (CS-3004), Section E
- **Institution:** FAST National University of Computer and Emerging Sciences, Islamabad
- **Group Members:**
  - **Ahmad Ali Shah** (Roll Number: `25i-0817`)
  - **Muhammad Osaid Zahid** (Roll Number: `25i-0576`)
- **Date:** September 2026

---

## Part One: Use Case Diagram and Architecture Model 
### 1.1 Diagram Specifications
- **System Boundary:** Highlighted by the enclosing rectangle labeled **"NetShield LAN Sentinel and Governance System Boundary"**.
- **Actors Involved:**
  - **`Network Administrator (Primary IT Operator / Proctor)`:** Primary desktop operator managing network sentinel policies, device authorization, rogue quarantine, exposed port audits, database backups, and broadcast notices.
  - **`User (Student / Lab Device Owner)`:** Primary client-side operator utilizing self-service identity onboarding and multi-tier network performance diagnostics (Wi-Fi ping, jitter, and process attribution).
  - **`OS Network System <<system>>`:** Secondary external system actor providing low-level socket counters and ARP cache tables.
- **Actor Associations:** Clean, non-crossing direct associations connecting actors strictly to their base operational goals.
- **Use Case Relationships:**
  - `<<include>>`: Factored-out mandatory subfunction (`UC-08: Log Audit Event`) called by security-critical use cases (`UC-02: Quarantine Rogue Device`, `UC-10: Audit Exposed Ports`, `UC-12: Diagnose Internet Uplink and Gateway Health`).
  - `<<extend>>`: Conditional branching from base use cases with explicit business triggers:
    - `UC-02: Quarantine Rogue Device` extends `UC-01` on condition `[Unrecognized Device Detected]`.
    - `UC-03: Profile and Authorize Device` extends `UC-01` on condition `[Device Approved]`.
    - `UC-10: Audit Exposed Ports` extends `UC-01` on condition `[Deep Port Audit Request]`.
    - `UC-06: Export Compliance Report` extends `UC-05` on condition `[on export request]`.
- **Group Member Identification:** Prominently placed in the dedicated metadata box in the lower-right quadrant of the diagram.

---

## Part Two: Fully Dressed Use Case Specifications 
Below are the **exactly 12 complete use cases** formatted strictly according to Craig Larman's *Applying UML and Patterns (3rd Edition)* and the course lecture slide template (featuring the exact two-column **Actor Action** vs. **System Response** layout).

---


### Use Case UC-01: Scan Network Devices (Audit Subnet Endpoints)

#### Use Case Details

- **Use Case Name:** Scan Network Devices (Audit Subnet Endpoints)
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

#### Stakeholders and Interests

- **Network Administrator:** Demands complete, real-time visibility iof the network.
- **Device Owners (Students / Staff):** Require accurate representation of their connected hardware without false-positive rogue alerts.

#### Pre-conditions

1. NetShield application is launched with local network interface access permissions.
2. Host machine is connected to an active IPv4 subnet.
3. Local SQLite database connection is established.

#### Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator initiates the subnet audit by selecting the 'Scan Subnet' action on the dashboard. |
| 2. System queries the local network adapter to obtain the subnet , local IP, and deafult gateway. |
| 3. Administrator confirms the target subnet range or inputs custom subnet parameters. |
| 4. System executes ICMP echo sweeps across all hosts in the target subnet. |
| 5. System queries the OS ARP cache table to extract MAC addresses for all responding IP endpoints. |
| 6. System inspects the database to resolve manufacturer identity and classifies address type (Global vs Locally Administered / Randomized). |
| 7. System renders the updated active device roster in the UI, highlighting newly discovered and rogue endpoints. |

#### Extensions

- **3a. Custom CIDR range is malformed or outside active network mask:**
  - 3a.1. System highlights invalid subnet syntax and prompts for correction.
  - 3a.2. Administrator corrects CIDR and resumes scan.
- **4a. ICMP ping sweep is blocked by client personal firewalls:**
  - 4a.1. System automatically falls back to lightweight UDP port 53/137 discovery packets for ARP table population.
  - 4a.2. System proceeds to harvest responding ARP entries.

#### Post-conditions

1. Discovered active endpoints are updated in the SQLite `devices` registry with IP, MAC, hostname, and timestamp.
2. Bit-1 of each MAC address is evaluated to classify hardware as Physical vs Randomized.
3. Any newly discovered unrecognized MAC addresses trigger staged security alerts.

#### Special Requirements

1. Subnet sweep of a standard /24 subnet (254 hosts) must complete in under 5.0 seconds.

#### Technology and Data Variations List

1. Desktop Application

---


### Use Case UC-02: Quarantine Rogue Device

#### Use Case Details

- **Use Case Name:** Quarantine Rogue Device
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

#### Stakeholders and Interests

- **Network Administrator:** Wants immediate, fail-safe isolation of unauthorized or suspicious devices to protect network resources.
- **Compliance Auditor:** Requires non-repudiable audit records of all isolation actions.
- **Target Device Owner:** Is alerted to unauthorized status upon connection attempt.

#### Pre-conditions

1. At least one unverified, unrecognized, or policy-violating device is displayed in the active device roster.

#### Main Success Scenario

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

#### Extensions

- **5a. Administrator cancels the quarantine action before confirmation:**
  - 5a.1. System aborts rule generation and restores cockpit view without state alteration.

#### Post-conditions

1. Target device state in the DB is updated.
2. Staged gateway isolation rules are generated and exported.
3. The event is recorded

#### Special Requirements

3. State change must reflect on UI within 100 milliseconds.

#### Technology and Data Variations List

Desktop Application

---


### Use Case UC-03: Profile and Authorize Device

#### Use Case Details

- **Use Case Name:** Profile and Authorize Device
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator

#### Stakeholders and Interests

- **Network Administrator:** Needs to resolve device names , inspect full hardware profiles, and approve legitimate laptops, lab equipment, and mobile devices.
- **Device Owner / Student:** Requires recognition of their hardware and persistent, unrestricted access to local subnet resources and Internet gateway.

#### Pre-conditions

1. Target device is present in the database registry under 'UNVERIFIED', 'PENDING', or 'CLAIMED' status.

#### Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator clicks on an unverified, newly discovered, or claimed device in the cockpit pending queue to inspect its profile. |
| 2. System opens Device Profile Inspector modal, displaying full details. |
| 3. Administrator validates the resolved hardware identity, assigns/updates friendly nickname (e.g. 'Lab2-Row3-Desk12' or 'Ahmad-ThinkPad'), binds student Roll Number, and selects access role (Student, Faculty, Lab Equipment). |
| 4. Administrator confirms authorization approval. |
| 5. System updates the DB. |
| 6. System logs the event. |
| 7. System displays updated information. |

#### Extensions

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

#### Post-conditions

1. Device state in database is updated to 'AUTHORIZED'.
2. Device nickname, owner identity, seat tag, and role assignment are persisted.
3. Event is logged.

#### Special Requirements

2. Profile Inspector modal must render complete device intelligence in under 300 ms.
3. Cockpit grid must refresh authorized card badge instantly without page reload.

#### Technology and Data Variations List

Desktop

---


### Use Case UC-04: Monitor Subnet Traffic

#### Use Case Details

- **Use Case Name:** Monitor Subnet Traffic
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

#### Stakeholders and Interests

- **Network Administrator:** Demands real-time visibility into subnet bandwidth utilization and instant alerts on DDoS/packet flood anomalies.
- **Network Users:** Depend on stable network availability free from bandwidth hogs and network storms.

#### Pre-conditions

1. NetShield is permitted to the active local network interface.
2. Anomaly detection baseline thresholds are defined in configuration.

#### Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator activates the 'Traffic Monitor' module. |
| 3. System displays real-time visual throughput graphs (bytes/sec, packet rates) per active subnet endpoint. |
| 4. Administrator configures or adjusts traffic anomaly sensitivity thresholds (e.g. >500 pkts/sec or >20 MB/s per host). |
| 5. System evaluates continuous traffic flows against the baseline threshold model. |
| 6. Upon detecting an abnormal traffic spike, system highlights the offending host in red, emits an audio alert, and records the anomaly in the event stream. |

#### Extensions

- **6a. Anomaly matches denial-of-service / rogue flood pattern:**
  - 6a.1. System offers one-click shortcut to invoke UC-02 (Quarantine Rogue Device) against the offending host.
  - 6a.2. Administrator confirms isolation shortcut or dismisses alert.

#### Post-conditions

1. Bandwidth utilization counters (packets/sec, bytes/sec) are sampled and displayed in real time.
2. Anomaly detection engine evaluates traffic against baseline rates and triggers warnings on threshold breaches.

#### Special Requirements

None

#### Technology and Data Variations List

Desktop Application

---


### Use Case UC-05: Inspect Audit Ledger

#### Use Case Details

- **Use Case Name:** Inspect Audit Ledger
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

#### Stakeholders and Interests

- **Network Administrator:** Needs to search, review, and forensically verify all historical security interventions and subnet events.
- **Compliance Auditor:** Relies on cryptographic verification of log integrity.

#### Pre-conditions

1. Database is available.

#### Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator navigates to the 'Audit Ledger' module in NetShield. |
| 2. System retrieves historical audit events and populates the paginated forensic table. |
| 3. Administrator enters filter criteria (e.g. Date Range, Event Type, Target MAC, Severity Level). |
| 4. System queries and displays matching records with timestamps and cryptographic hashes. |
| 5. Administrator requests ledger integrity verification by triggering 'Verify Chain Integrity'. |
| 6. System recalculates the forward hash chain across all records to the head. |
| 7. System displays forensic verification banner certifying 100% cryptographic ledger consistency. |

#### Extensions

- **3a. No records match filter criteria:**
  - 3a.1. System displays informational message 'No audit events found matching specified parameters' and offers to reset filters.
- **6a. Cryptographic hash mismatch detected (unauthorized manual edit of database):**
  - 6a.1. System displays severe red alert 'CRITICAL: Forensic Hash Chain Broken at Record #N'.
  - 6a.2. System highlights tampered row and generates forensic integrity breach report.

#### Post-conditions

1. Filtered audit events are displayed in a searchable, paginated forensic view.
2. SHA-256 cryptographic chain integrity status (Valid / Broken) is explicitly verified.

#### Special Requirements

1. Cryptographic chain recalculation must verify 10,000 records in under 200 ms.

#### Technology and Data Variations List

1. Desktop Application

---


### Use Case UC-06: Export Compliance Report

#### Use Case Details

- **Use Case Name:** Export Compliance Report
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

#### Stakeholders and Interests

- **Network Administrator:** Requires official, exportable compliance documentation for audits.
- **External Auditor / Management:** Requires formal proof of network hygiene and authorized access control.

#### Pre-conditions

1. User is currently viewing the Audit Ledger.
2. Local filesystem has write permissions for target export directory.

#### Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator clicks 'Export Compliance Report' within the Audit Ledger view. |
| 2. System opens report configuration modal prompting for export format and date scope. |
| 3. Administrator selects format, specifies destination path, and confirms export. |
| 4. System aggregates network inventory statistics, quarantine actions, authorization logs, and cryptographic verification status. |
| 5. System compiles and writes the formatted compliance report to the designated local file path. |
| 6. System logs the event. |

#### Extensions

- **5a. Export generation exceeds timeout threshold:**
  - 5a.1. System cancels export task, cleans temporary files, and displays diagnostic error.

#### Post-conditions

1. Formatted compliance document is generated containing certified audit events and summary statistics.
2. Export action is logged into the audit ledger.

#### Special Requirements

1. PDF report must include university/organization header, generation timestamp, total endpoints, and cryptographic ledger hash.
2. PDF generation must be executed on background worker thread.

#### Technology and Data Variations List

Desktop Application

---


### Use Case UC-07: Claim Device Identity

#### Use Case Details

- **Use Case Name:** Claim Device Identity
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** User (Student / Employee / Guest Device Owner)

#### Stakeholders and Interests

- **User (Student / Guest):** Wants fast, self-service device registration to gain authorized campus LAN and Wi-Fi access without manual IT office visits.
- **Network Administrator:** Demands authenticated identity attribution linking physical hardware to student roll numbers or employee IDs.

#### Pre-conditions

1. NetShield onboarding service is active.
2. User device is associated with the local Wi-Fi / Ethernet subnet.

#### Main Success Scenario

| Actor Action |
| :--- |
| 1. User opens web browser on their device and navigates to the NetShield onboarding URL (e.g. `http://netshield.local:8080/onboard`). |
| 2. System detects client IP from the HTTP socket connection, resolves MAC address, and displays the self-service onboarding form. |
| 3. User enters personal credentials (Student ID / Roll Number, Full Name, Department) and assigns a device label. |
| 4. User submits the registration claim. |
| 5. System validates input syntax and binds user details to the detected MAC address. |
| 6. System updates DB. |
| 7. System triggers live desktop notification on administrator cockpit and displays claim confirmation receipt . |

#### Extensions

- **2a. Client MAC address cannot be resolved from HTTP request:**
  - 2a.1. System prompts user to verify connection to the local intranet Wi-Fi rather than mobile cellular data.
  - 2a.2. User re-connects Wi-Fi and reloads page.
- **5a. Mandatory fields missing or Student Roll Number format invalid:**
  - 5a.1. System highlights invalid fields with descriptive error messages.
  - 5a.2. User corrects entries and re-submits form.
- **5b. Device is already registered and authorized:**
  - 5b.1. System displays status card 'Device Already Authorized' with existing ownership information.

#### Post-conditions

1. Device claim record is inserted into SQLite linking MAC, IP, Student Roll No, Full Name, and Device Nickname.
2. Device state is marked as 'CLAIMED' / 'PENDING_APPROVAL' for administrator review.

#### Special Requirements

1. Lightweight web portal for mobile phones and laptops.
2. Zero client app or agent installation required on user device.

#### Technology and Data Variations List

1. Desktop Application

---


### Use Case UC-07B: Appeal Device Quarantine (Dispute Ban And Submit Evidence)

#### Use Case Details

- **Use Case Name:** Appeal Device Quarantine
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** User (Student / Lab Device Owner)

#### Stakeholders and Interests

- **Quarantined Student:** Requires a fair, transparent mechanism to dispute an erroneous quarantine (e.g. false-positive alert or unintentional file share) and restore academic network connectivity.
- **Network Administrator / Lab Proctor:** Demands automated, verifiable evidence that the security violation has ceased before restoring access, preventing repeat offenders.

#### Pre-conditions

1. Device is in 'QUARANTINED' state in the NetShield database.
2. HTTP server is active and intercepting client HTTP port 80/8080 traffic.
3. Student is connected to the local subnet.

#### Main Success Scenario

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

#### Extensions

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

#### Post-conditions

**On Success:**

1. Device state transitions to 'AUTHORIZED' with full network access restored.
2. Student Roll Number is bound to the device MAC in DB
3. Successful remediation event is audited.

#### Special Requirements

3. Strict rate limiting: a device cannot submit more than 3 failed appeals.

#### Technology and Data Variations List

1. Desktop Application

---


### Use Case UC-08: Log Audit Event

#### Use Case Details

- **Use Case Name:** Log Audit Event
- **Scope:** NetShield Desktop Application
- **Level:** User Goal
- **Primary Actor:** System

#### Stakeholders and Interests

- **Network Administrator:** Demands immutable non-repudiable logs of administrative interventions.
- **Compliance Auditor:** Requires forward-chained SHA-256 cryptographic integrity guaranteeing no logs were tampered with.

#### Pre-conditions

1. Local DB is active.

#### Main Success Scenario

| Actor Action |
| :--- |
| 1. When a event occurs, it is logged. |
| 2. System queries SQLite ledger to fetch the cryptographic hash of the latest committed entry. |
| 3. System captures timestamp from the system clock. |
| 4. System canonicalizes event attributes and computes SHA-256 digest. |
| 5. System commits database. |
| 6. System returns execution acknowledgment to invoking base use case. |

#### Extensions

- **2a. Ledger is empty (cold initialization / genesis event):**
  - 2a.1. System initializes `previous_hash` to canonical 64-zero genesis constant.
  - 2a.2. System proceeds to Step 3.

#### Post-conditions

1. An immutable audit record is committed to SQLite table.
2. Record containstimestamp, actor ID, action category, target endpoint attributes, payload, and computed SHA-256 digest.
3. Audit receipt returned to caller.

#### Special Requirements

2. Strict forward cryptographic chaining guaranteeing tamper evidence.

#### Technology and Data Variations List

1. Desktop Application

---


### Use Case UC-09: Diagnose Network Performance (Wi-Fi Ping, Jitter And App Attribution)

#### Use Case Details

- **Use Case Name:** Diagnose Network Performance (Wi-Fi Ping, Jitter And App Attribution)
- **Scope:** NetShield LAN Sentinel Desktop Application
- **Level:** User-Goal
- **Primary Actor:** User (Student / Lab Device Owner) And Network Administrator

#### Stakeholders and Interests

- **User (Student / Lab Member):** Demands immediate, transparent diagnosis of network degradation (lag, ping spikes, buffer bloat) and actionable guidance.
- **Network Administrator:** Needs standardized endpoint diagnostic metrics to eliminate frivolous network tickets and identify rogue endpoint saturation.

#### Pre-conditions

1. User machine has an active network interface.

#### Main Success Scenario

| Actor Action |
| :--- |
| 1. User launches the Network Diagnostic Sentinel and selects 'Run Multi-Tier Diagnostic'. |
| 2. System dispatches a burst of 10 ICMP/UDP echo probes to measure local link latency, jitter, and packet loss. |
| 3. System dispatches parallel probes t measure WAN uplink round-trip time and packet loss. |
| 4. System computes statistical metrics: Minimum RTT, Maximum RTT, Average RTT, Jitter standard deviation, and Packet Loss percentage. |
| 5. System queries active OS socket bindings and maps socket counts to running application processes. |
| 6. System correlates the latency spike with process socket volume, isolating whether the root cause is local Wi-Fi interference, ISP congestion, or local background app bandwidth hogging. |
| 7. System renders the diagnostic dashboard with color-coded health indicators (Green/Yellow/Red) and specific root-cause remediation advice. |

#### Extensions

#### Post-conditions

1. Diagnostic metrics (RTT min/avg/max, jitter, packet loss %, high-socket process list) are saved to local session history.
2. Root-cause classification (Local Wi-Fi, ISP WAN, or Local App) is rendered to the user.
3. An optional diagnostic telemetry summary can be shared with the administrator for troubleshooting.

#### Special Requirements

1. Diagnostic execution sweep must complete within 3.5 seconds.
3. UI graph must render real-time ping wave.

#### Technology and Data Variations List

1. Desktop Application

---


### Use Case UC-10: Audit Exposed Ports (Vulnerability Inspection)

#### Use Case Details

- **Use Case Name:** Audit Exposed Ports (Vulnerability Inspection)
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

#### Stakeholders and Interests

- **Network Administrator:** Demands fast, non-intrusive security audits of suspicious or unclassified devices to detect dangerous services..
- **Devices:** Must not experience denial of service.
- **Compliance Auditor:** Requires documented proof of open ports and protocol versions for forensic records.

#### Pre-conditions

1. Target endpoint is active on the local subnet with a verified IP address.
2. NetShield possesses local socket creation privileges on the host OS.

#### Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator selects an active endpoint from the discovered device roster and triggers 'Audit Exposed Ports'. |
| 2. System loads the targeted port profile. |
| 3. System evaluates open ports against security risk rules. |
| 4. System audit event to commit vulnerability findings into the tamper-evident SHA-256 audit ledger. |
| 5. System presents the vulnerability scorecard in the device inspector modal, highlighting critical security flags. |

#### Extensions

- **3a. Critical unencrypted port detected:**
  - 3a.1. System flags device with a high-priority security badge.
  - 3a.2. System suggests immediate quarantine via Quarantine Rogue Device.

#### Post-conditions

1. Port scan results and service banner details are updated in the DB.
2. Device risk score is recomputed based on detected exposed services.
3. The event is audited

#### Special Requirements

1. Rapid execution: 8-port security profile scan must complete in under 1.5 seconds per endpoint.
3. Zero payload exploitation:probe strictly limited to RFC connection handshakes.

#### Technology and Data Variations List

1. Desktop Application

---


### Use Case UC-11: Broadcast Subnet Notice

#### Use Case Details

- **Use Case Name:** Broadcast Subnet Notice
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

#### Stakeholders and Interests

- **Network Administrator:** Requires immediate, reliable mechanism to push urgent broadcast notifications directly to all connected users.
- **Students / Lab Users:** Need authoritative, real-time administrative instructions delivered to their onboarding portal or desktop notifications without checking email.

#### Pre-conditions

1. Administrator is authenticated in the NetShield desktop application.
3. Embedded portal server is active.

#### Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator navigates to the 'Subnet Broadcast' section of the NetShield cockpit. |
| 2. System loads the current connected device count and presents the broadcast template composer. |
| 3. Administrator drafts the advisory title, message body, target recipient scope, and selects 'Transmit Broadcast'. |
| 4. System signs the message with NetShield instance private key / administrator session token. |
| 5. System dispatches the advisory on the embedded onboarding portal. |
| 6. System audits the event. |
| 7. System displays broadcast transmission confirmation with delivery acknowledgment statistics. |

#### Extensions

- **3a. Administrator attempts to send empty message body or invalid character payload:**
  - 3a.1. System prompts administrator that message body must contain at least 5 characters.
  - 3a.2. Administrator provides valid text.

#### Post-conditions

1. Broadcast notice is recorded in DB.
2. Active student portal sessions display the administrative alert modal.
3. An event is logged.

#### Special Requirements

1. Broadcast delivery across a /24 subnet must occur within 500 milliseconds.
3. Alert UI on client portals must display a prominent dismiss button and timestamp.

#### Technology and Data Variations List

1. Desktop Application

---


### Use Case UC-12: Diagnose and Remediate Internet Uplink

#### Use Case Details

- **Use Case Name:** Diagnose and Remediate Internet Uplink
- **Scope:** NetShield LAN Sentinel Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator And User (Student / Lab Member / Home User)

#### Stakeholders and Interests

- **Network Administrator AndUser:** Need not only to diagnose why 'Wi-Fi is connected but there is no internet', but to automatically fix it on the spot.
- **Exam Proctor:** Needs instant automated verification of whether an exam outage is local Wi-Fi or ISP fiber, with automated ticket generation.
- **University IT Compliance:** Requires verifiable SHA-256 logs of all self-healing network mutations.

#### Pre-conditions

1. NetShield host has an active network interface (Wi-Fi or Ethernet).

#### Main Success Scenario

| Actor Action |
| :--- |
| 1. Actor initiates Internet Uplink Diagnostic and Self-Healing from the cockpit or student dashboard. |
| 2. System computes end-to-end path health and renders visual 4-hop diagnostic ladder with color-coded status badges and latency metrics. |
| 3. System evaluates diagnostic outcome against NetPrints Change Trees. |
| 4. Actor confirms or allows automatic execution of the recommended remediation cure. |
| 5. System executes remediation. |
| 6. System logs Event. |

#### Extensions

#### Post-conditions

1. 4-hop uplink trace is completed and displayed with exact latency figures.
2. Root cause of connectivity failure is explicitly diagnosed.
3. Software-resolvable faultsare automatically remediated.
4. Remediated or escalated state is recorded in the audit ledger.

#### Special Requirements

1. Complete 4-hop diagnostic and remediation cycle must execute in under 2.5 seconds.
2. Client-side operation requires zero router administrator credentials.

#### Technology and Data Variations List

1. Desktop Application

---