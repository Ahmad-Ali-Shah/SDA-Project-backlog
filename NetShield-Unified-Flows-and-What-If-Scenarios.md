# 🔄 NetShield: Complete Unified Flows & "What-If" Branching Matrix
**System:** NetShield — Agentless LAN Governance & Anomaly Sentinel  
**Course:** Software Design & Architecture (CS-3004) — FAST NUCES, Islamabad  
**Engineers:** Ahmad Ali Shah (25i-0817) & Muhammad Osaid Zahid (25i-0576)  

---

## 📖 Introduction: The Architecture of "What-If" Modeling
In real-world computer networks (exam halls, university computer labs, offices, and smart homes), operations rarely follow a single straight line. Network packets get dropped, students attempt to evade detection using randomized MACs, unauthorized file shares are kept open, rogue routers are plugged in, and dishonest appeals are submitted.

This document unifies the **complete end-to-end operational flow** of NetShield. For every primary Use Case, it provides:
1. **The Base Case (Main Success Scenario / Happy Path):** Step-by-step execution when everything goes right.
2. **The "What-If" Sub-Cases (Alternative Flows, Exceptions & Threat Responses):** Exhaustive branching scenarios covering every anomaly, evasion attempt, and failure condition.
3. **The Concrete System Resolution:** Exactly how NetShield detects, handles, and resolves that "What-If" automatically.

---

## 📡 Flow 1: UC-01 — Scan Network Devices

### 🟢 Base Flow (Happy Path)
1. The Administrator launches NetShield or clicks **"Scan Network Devices"** on the dashboard.
2. NetShield automatically derives the active network interface and local CIDR (`192.168.1.0/24`).
3. NetShield launches parallel virtual threads to sweep all 254 IP addresses using ICMP Echo and UDP discovery probes.
4. Every active host responds, populating the local OS ARP cache table.
5. NetShield harvests the ARP cache (`/proc/net/arp` on Linux or `arp -a` on Windows).
6. NetShield checks Bit-1 of the first octet of each MAC address (`(octet[0] & 0x02) == 0`), confirming all are physical factory addresses.
7. NetShield resolves the OUI vendor against the offline IEEE database (e.g., *HP*, *Dell*, *Intel*).
8. Discovered endpoints are upserted into the SQLite `devices` table and displayed on the JavaFX Cockpit grid within 3 seconds.

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 1.1: A device is configured with a personal firewall that ignores standard ICMP ping packets?**
  * *System Detection:* The ICMP echo request times out without a reply.
  * *NetShield Resolution:* The dual-engine scanner automatically falls back to an unprivileged UDP probe on port 137 (NetBIOS) and a subnet broadcast ping (`255.255.255.255`). This forces the firewalled OS network stack to emit an ARP response, registering its physical MAC address in the OS ARP table.

* **What If 1.2: A student connects an iPhone or Android phone using a randomized "Private Wi-Fi" MAC address?**
  * *System Detection:* NetShield evaluates the first MAC octet and discovers Bit-1 is set to `1` (`(octet[0] & 0x02) != 0`).
  * *NetShield Resolution:* The device is classified as `LOCALLY_ADMINISTERED / RANDOMIZED_MAC`. NetShield flags it with an amber badge, records `is_randomized_mac = true` in SQLite, and prevents it from masquerading as a recognized physical lab PC.

* **What If 1.3: Mobile phones are strictly prohibited during an exam?**
  * *System Detection:* The proctor enables "Exam Lockdown Mode", and a device with a randomized MAC or smartphone OUI (e.g., Apple, Samsung, Xiaomi) joins the network.
  * *NetShield Resolution:* NetShield skips the `PENDING` state and automatically invokes `UC-02: Quarantine Rogue Device`, redirecting the phone's browser to an exam warning screen and alerting the proctor.

* **What If 1.4: The administrator's PC switches from Wi-Fi to wired Ethernet midway through monitoring?**
  * *System Detection:* The network interface listener detects an OS adapter state change.
  * *NetShield Resolution:* NetShield automatically recalculates the new local subnet CIDR (e.g., switching from `192.168.1.0/24` to `10.0.0.0/24`), flushes stale ARP entries, and initiates a clean sweep of the new subnet without crashing.

* **What If 1.5: A device changes its IP address via DHCP renewal?**
  * *System Detection:* The scan discovers a new IP address associated with an existing known MAC address.
  * *NetShield Resolution:* NetShield updates the IP column in the database but preserves the original device history, custom nickname, roll number binding, and trust status, preventing duplicate phantom records.

---

## 🚫 Flow 2: UC-02 — Quarantine Rogue Device

### 🟢 Base Flow (Happy Path)
1. NetShield detects an unrecognized device on the subnet that does not exist in the authorized whitelist.
2. The Administrator selects the device and clicks **"Quarantine Device"** (or auto-quarantine triggers).
3. NetShield updates the device state in SQLite from `PENDING` to `QUARANTINED`.
4. NetShield deploys Layer-2 gateway redirection, intercepting outgoing traffic from the device.
5. When the user attempts to browse the web, NetShield's embedded HTTP server intercepts the request and serves the Quarantine Notice screen.
6. NetShield invokes `UC-08: Log Audit Event` to cryptographically record `DEVICE_QUARANTINED` into the SHA-256 ledger.

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 2.1: The quarantined student disconnects their Wi-Fi and immediately reconnects hoping to bypass the ban?**
  * *System Detection:* Upon reconnecting, the subnet sweep immediately rediscovers the MAC address.
  * *NetShield Resolution:* NetShield checks SQLite, sees `status = 'QUARANTINED'`, and instantly reinstates the Layer-2 redirect before the device can establish outbound internet connections.

* **What If 2.2: The quarantined device attempts to access local lab intranet servers by direct IP?**
  * *System Detection:* Packets are routed toward internal subnet IPs (e.g., `192.168.1.5`).
  * *NetShield Resolution:* NetShield's Layer-2 ARP intercept drops internal forwarding packets, isolating the rogue machine from both the internet and neighboring workstations.

* **What If 2.3: The administrator wishes to quarantine 15 devices simultaneously?**
  * *System Detection:* Admin selects multiple rows in the JavaFX table.
  * *NetShield Resolution:* NetShield processes the batch quarantine asynchronously, updating records and applying gateway redirects in a single virtual-thread pool without freezing the dashboard.

* **What If 2.4: The administrator accidentally quarantines the lab gateway router (`192.168.1.1`) or the NetShield host itself?**
  * *System Detection:* Input validation checks if the selected MAC matches the default gateway or local host adapter.
  * *NetShield Resolution:* Action is strictly blocked with an error dialog: *"Cannot quarantine default gateway or monitoring host."*

---

## 🔍 Flow 3: UC-03 — Profile and Authorize Device

### 🟢 Base Flow (Happy Path)
1. Administrator inspects a discovered machine in the `PENDING` list (e.g., a newly connected laptop or lab PC).
2. Administrator notices a cryptic hostname (e.g., `ESP_4920` or `Unknown-01`) and clicks **"Inspect Device Profile"**.
3. NetShield opens the **Device Profile Inspector Modal**, displaying complete hardware intelligence: MAC address, OUI vendor resolution (e.g., *Espressif Systems*), IP lease, first/last seen timestamps, randomized address status, and preview of open ports.
4. Administrator verifies physical authenticity, replaces the cryptic name with a friendly alias (e.g., `Lab2-Sensor-01` or `Student-Ahmad-Laptop`), and assigns a physical seat tag (`Row 2, Desk 4`).
5. Administrator clicks **"Authorize Device"**.
6. NetShield updates the device state in the SQLite registry to `AUTHORIZED` and assigns it to the permanent whitelist.
7. The device is granted full, unrestricted network access.
8. NetShield invokes `UC-08: Log Audit Event` to commit a signed `DEVICE_AUTHORIZED` record with the admin's username and device fingerprint.

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 3.1: A device advertises a cryptic or blank hostname (e.g. `ESP_4920` or `android-unspecified`)?**
  * *System Detection:* NetShield identifies uninformative hostnames during subnet discovery.
  * *NetShield Resolution:* NetShield's Smart Recognition Engine cross-references the MAC OUI against the IEEE vendor registry and queries mDNS/SSDP broadcast signatures, automatically classifying the device category (e.g., "Smart IoT Microcontroller / Espressif") and suggesting a meaningful label for the admin.

* **What If 3.2: Administrator wants to inspect all technical details before granting network trust?**
  * *System Detection:* Administrator double-clicks the pending host entry.
  * *NetShield Resolution:* NetShield renders a comprehensive Inspection Modal showing MAC, IP, vendor, randomized MAC status, round-trip latency, passive port telemetry, and historic appearance logs before prompting for authorization.

* **What If 3.3: An administrator wants to authorize an entire 40-seat lab before classes begin?**
  * *System Detection:* Admin clicks "Import Whitelist from CSV".
  * *NetShield Resolution:* NetShield parses the CSV containing MAC addresses, Student Roll Numbers, and Seat IDs, batch-inserts them into SQLite, and automatically authorizes the machines the moment they power on.

* **What If 3.4: A visiting guest speaker or external examiner needs network access for only 2 hours?**
  * *System Detection:* Admin selects "Issue Temporary Authorization Pass" and sets expiry to 120 minutes.
  * *NetShield Resolution:* NetShield authorizes the device and starts a background timer. When the timer expires, NetShield automatically revokes authorization and returns the device to the pending list.

* **What If 3.5: An authorized device begins exhibiting abnormal traffic behavior weeks later?**
  * *System Detection:* `UC-04: Monitor Subnet Traffic` flags a traffic flood, ARP collision, or malicious port.
  * *NetShield Resolution:* NetShield allows the administrator to click "Revoke Authorization", instantly dropping the device into `QUARANTINED` status and logging the revocation.

---

## 👁️ Flow 4: UC-04 — Monitor Subnet Traffic

### 🟢 Base Flow (Happy Path)
1. NetShield's background Sentinel engine continuously samples OS network sockets and listens for broadcast frames.
2. The Sentinel tracks packet arrival rates, socket counts, and IP-to-MAC associations.
3. Network traffic operates within historical baselines, and no collisions are detected.
4. NetShield updates the live dashboard traffic meter with zero UI lag.

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 4.1: A malicious student runs `arpspoof` or `NetCut` to launch a Man-in-the-Middle (MitM) attack?**
  * *System Detection:* NetShield detects that the default gateway IP (`192.168.1.1`) is suddenly claimed by a student laptop's MAC address (IP-to-MAC collision / ARP poisoning).
  * *NetShield Resolution:* NetShield triggers an emergency red banner: *"ARP Cache Poisoning Detected from MAC 3C:22:FB:..."*, immediately quarantines the offending student's MAC (`UC-02`), and broadcasts ARP repair packets to restore the true gateway.

* **What If 4.2: A rogue router or smartphone mobile hotspot is plugged into a lab wall switch?**
  * *System Detection:* NetShield inspects incoming packet headers and discovers IP packets with decremented TTLs (Time-to-Live) or multiple disparate hostnames communicating behind a single MAC address.
  * *NetShield Resolution:* NetShield flags the endpoint as `ROGUE_ROUTER / TETHERED_HOTSPOT`, alerting the proctor to the exact room location.

* **What If 4.3: An infected device on the subnet launches a UDP flood or network port sweep?**
  * *System Detection:* Packet velocity counters for that endpoint exceed the 500 packets/second safety threshold.
  * *NetShield Resolution:* NetShield flags the machine as `TRAFFIC_ANOMALY_FLOOD`, logs the incident to the audit ledger, and isolates the host to protect lab switch bandwidth.

* **What If 4.4: The upstream campus internet connection crashes, but the local lab switch is working?**
  * *System Detection:* NetShield's Gateway Heartbeat pings `192.168.1.1` (succeeds) and `8.8.8.8` (fails).
  * *NetShield Resolution:* The dashboard informs the admin: *"Local Wi-Fi/Switch is Healthy. Upstream ISP / Gateway Internet Link is Down."*

---

## 📜 Flow 5: UC-05 — Inspect Audit Ledger

### 🟢 Base Flow (Happy Path)
1. Administrator opens the **Audit Ledger** tab to review security and administrative history.
2. NetShield queries the SQLite `audit_ledger` table and displays all records in a chronological timeline.
3. The Administrator clicks **"Verify Ledger Integrity"**.
4. NetShield iterates through every block from 0 to N, recalculating `SHA-256(prev_hash + data)`.
5. All hashes match; NetShield renders a glowing green shield: *"Ledger Verified: 100% Cryptographically Untampered."*

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 5.1: A malicious user or hacker opens the SQLite database file directly in an external editor and alters a historical quarantine record?**
  * *System Detection:* During verification, the calculated SHA-256 hash of the modified block fails to match the `current_hash` column, and the subsequent block's `prev_hash` does not match.
  * *NetShield Resolution:* NetShield immediately halts verification, displays an alarming red alert: *"DATABASE TAMPER DETECTED AT BLOCK #142"*, displays the exact field that was altered, and isolates the tampered records.

* **What If 5.2: An external auditor wants to verify the audit chain without installing NetShield?**
  * *System Detection:* Admin clicks "Export Standalone Ledger Verifier".
  * *NetShield Resolution:* NetShield exports a portable, zero-dependency Python/Java verification script alongside the raw CSV audit dump so any third party can verify the math independently.

* **What If 5.3: The ledger contains over 100,000 historic events?**
  * *System Detection:* User applies date and search filters.
  * *NetShield Resolution:* NetShield utilizes SQLite index pagination (`LIMIT / OFFSET` over indexed `block_id`), rendering results in under 50 ms without memory bloat.

---

## 📊 Flow 6: UC-06 — Export Compliance Report

### 🟢 Base Flow (Happy Path)
1. Administrator clicks **"Generate Compliance Report"** at the conclusion of an exam session.
2. NetShield queries total connected devices, quarantined endpoints, resolved disputes, and audit records.
3. NetShield compiles the data into a formal, black-and-white PDF document formatted with university headers.
4. NetShield embeds the latest SHA-256 root hash as a tamper-evident digital watermark.
5. The PDF is saved to disk and presented to the proctor for printing and signing.

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 6.1: The external accreditation auditor requires raw data for spreadsheet analysis?**
  * *System Detection:* Administrator selects "Export as Structured CSV".
  * *NetShield Resolution:* NetShield outputs a sanitized, formatted CSV spreadsheet of all device inventories and timestamps.

* **What If 6.2: Privacy regulations require student personal names and roll numbers to be hidden from public logs?**
  * *System Detection:* Administrator checks "Anonymize Personally Identifiable Information (PII)".
  * *NetShield Resolution:* NetShield hashes student roll numbers and masks student names, displaying them as `STUDENT-0817` on the public report.

---

## 🎓 Flow 7: UC-07 — Claim Device Identity

### 🟢 Base Flow (Happy Path)
1. Student connects their personal laptop to the campus Wi-Fi.
2. Student opens any browser tab; NetShield's embedded HTTP server intercepts the request and displays the Onboarding Portal.
3. Student enters their Roll Number (`25i-0817`), Full Name (`Ahmad Ali Shah`), and device nickname (`Ahmad-Laptop`).
4. Student accepts the network integrity terms and clicks **"Submit Claim"**.
5. NetShield validates the Roll Number regex and binds `25i-0817 <--> MAC <--> IP` in SQLite.
6. The device state transitions from `PENDING` to `AUTHORIZED`, and full internet access is granted.

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 7.1: A student enters an invalid or gibberish Roll Number format?**
  * *System Detection:* The input string fails the regex validation pattern `^[0-9]{2}[a-zA-Z]-[0-9]{4}$`.
  * *NetShield Resolution:* The web portal rejects the submission in real time with an error message: *"Invalid Roll Number format. Please use standard FAST format (e.g., 25i-0817)."*

* **What If 7.2: A student attempts to steal someone else's Roll Number that has already been claimed on another laptop?**
  * *System Detection:* NetShield queries SQLite and discovers `claimed_roll_no = '25i-0817'` is already bound to a different MAC address.
  * *NetShield Resolution:* NetShield rejects the claim: *"Roll Number already registered to another active hardware device."* An `IDENTITY_THEFT_ATTEMPT` warning is simultaneously dispatched to the proctor's cockpit.

* **What If 7.3: A student attempts to claim multiple devices using the same student identity?**
  * *System Detection:* Policy limits each student to 1 registered device during an exam.
  * *NetShield Resolution:* Second device is blocked and flagged as an unauthorized duplicate.

---

## ⚖️ Flow 8: UC-07B — Appeal Device Quarantine (The Lie Detector Lifecycle)

### 🟢 Base Flow (Happy Path — Honest Remediation)
1. Student was quarantined due to an open file share on port 445 during an exam.
2. Student opens their browser, sees the Quarantine Notice, and clicks **"Dispute / Submit Appeal"**.
3. Student turns off their Windows file share, checks the affirmation box (*"I have shut down the file sharing service"*), and clicks **"Verify Remediation"**.
4. NetShield immediately fires an automated non-blocking TCP SYN socket probe to `Student_IP:445`.
5. The student's laptop returns an `RST` (Connection Refused), proving port 445 is genuinely closed.
6. NetShield verifies remediation, updates status from `QUARANTINED` to `AUTHORIZED`, logs `APPEAL_APPROVED` in the ledger, and renders a green "Access Restored" screen.

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 8.1: The student lies on the appeal form and keeps their cheating file share running? (The Fraud Trap)**
  * *System Detection:* NetShield's TCP SYN probe to `Student_IP:445` receives a `SYN-ACK` packet (Port is STILL OPEN!).
  * *NetShield Resolution:* 
    1. NetShield immediately terminates the socket.
    2. Escalates device status from `SOFT_QUARANTINE` to `STRICT_BLACKLIST`.
    3. Rejects the appeal on the student's screen: *"Appeal Rejected: Port 445 is still actively open on your laptop. You are locked out for 60 minutes."*
    4. Triggers a high-priority Academic Integrity Violation banner on the proctor cockpit.
    5. Appends a signed `FRAUDULENT_APPEAL_REJECTED` block to the SHA-256 audit ledger.

* **What If 8.2: The student writes a custom text explanation instead of selecting a dropdown?**
  * *System Detection:* Student inputs text: *"I turned off Windows network discovery and shut down torrents."*
  * *NetShield Resolution:* NetShield uses semantic keyword matching to classify the text into the SMB/P2P category, but **still executes the physical TCP socket probe to verify the hardware reality**. The physical network probe is the final judge.

* **What If 8.3: The student writes a script to spam the appeal verification button?**
  * *System Detection:* NetShield's appeal rate-limiter detects more than 2 appeal attempts within 30 minutes from the same IP.
  * *NetShield Resolution:* NetShield throttles the endpoint and displays: *"Too many appeal attempts. Verification locked for 15 minutes."*

---

## ⚡ Flow 9: UC-09 — Diagnose Network Performance

### 🟢 Base Flow (Happy Path)
1. User or Administrator clicks **"Run Performance Diagnostic"** on an endpoint.
2. NetShield fires calibrated ping bursts to the gateway, calculating RTT (ms).
3. NetShield computes jitter (latency variance) and packet loss percentage.
4. NetShield inspects the local OS socket table (`ss` / `netstat`) and correlates sockets with process IDs via Java's `ProcessHandle`.
5. NetShield displays a clean verdict: *"Wi-Fi Link: EXCELLENT (2 ms ping, 0.4 ms jitter, 0% packet loss). No background bandwidth hogs detected."*

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 9.1: A student complains "The exam server is lagging", but their ping to the Wi-Fi gateway is 2 ms?**
  * *System Detection:* Local gateway ping is 2 ms, but ping to the external WAN resolver (`1.1.1.1`) is 250 ms.
  * *NetShield Resolution:* NetShield isolates the bottleneck: *"Local Wi-Fi is flawless. High latency is caused by upstream ISP congestion."*

* **What If 9.2: A student's laptop is lagging because of a hidden background torrent or game launcher?**
  * *System Detection:* Gateway ping is high (150 ms) and jitter is unstable. The Process Attributor identifies `PID 12480 (Steam.exe)` maintaining 40 active TCP sockets.
  * *NetShield Resolution:* NetShield pinpoints the exact culprit: *"Network lag caused by local background process: Steam.exe (PID 12480) consuming socket bandwidth."*

* **What If 9.3: The test experiences 100% packet loss to the gateway?**
  * *System Detection:* All 50 ICMP/UDP echo bursts time out.
  * *NetShield Resolution:* NetShield diagnoses: *"Total Physical Disconnection: The Wi-Fi adapter has lost association with the access point."*

---

## 🔍 Flow 10: UC-10 — Audit Exposed Ports

### 🟢 Base Flow (Happy Path)
1. Administrator selects an unverified endpoint and clicks **"Audit Ports"**.
2. NetShield dispatches non-blocking `SocketChannel` probes across risky ports (21, 22, 23, 80, 443, 445, 3389).
3. All management ports are closed or filtered.
4. NetShield assigns a `SAFE` security badge and records the audit in `device_ports`.

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 10.1: A student is exposing an unencrypted Telnet server on Port 23?**
  * *System Detection:* NetShield establishes a TCP connection on port 23 and grabs the cleartext login banner.
  * *NetShield Resolution:* NetShield flags the host with a `CRITICAL_SECURITY_RISK` badge and warns the proctor: *"Cleartext Telnet detected. Passwords transmitted across LAN are vulnerable to sniffing."*

* **What If 10.2: An unauthorized peer-to-peer file sharing port (SMB 445) is found open during an exam?**
  * *System Detection:* Socket connection on port 445 succeeds.
  * *NetShield Resolution:* NetShield automatically flags the device for quarantine (`UC-02`), preventing students from sharing code during the test.

---

## 📢 Flow 11: UC-11 — Broadcast Subnet Notice

### 🟢 Base Flow (Happy Path)
1. Administrator enters an advisory (e.g., *"10 minutes remaining in exam"*), selects `WARNING` severity, and clicks **"Broadcast"**.
2. NetShield transmits a UDP datagram to `255.255.255.255:45454`.
3. NetShield simultaneously pushes a Server-Sent Event (SSE) to all connected web browsers.
4. A clean pop-up banner flashes on every student's screen within 500 ms.
5. NetShield logs the notice to the `broadcasts` table in SQLite.

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 11.1: The campus Wi-Fi has Client Isolation enabled, blocking UDP broadcasts between peers?**
  * *System Detection:* UDP peer delivery is dropped by the Wi-Fi AP.
  * *NetShield Resolution:* The dual-channel delivery engine seamlessly falls back to browser **Server-Sent Events (SSE)** over the existing HTTP connection to the captive portal, ensuring 100% of students still receive the popup.

* **What If 11.2: The administrator needs to send an urgent private message to only one student?**
  * *System Detection:* Administrator selects "Unicast Targeted Notice" and specifies the student's IP.
  * *NetShield Resolution:* NetShield routes the notification solely to that student's browser session without alerting the rest of the class.

---

## 🌐 Flow 12: UC-12 — Diagnose and Remediate Internet Uplink

### 🟢 Base Flow (Happy Path)
1. User or Administrator clicks **"Diagnose and Fix Internet Uplink"** (or diagnostic is automatically triggered when latency spikes or connection drops).
2. NetShield initializes its concurrent 4-hop diagnostic probe sequence:
   * **Hop 1 (Local NIC):** Validates the local loopback (`127.0.0.1`) and active network interface binding.
   * **Hop 2 (Default Gateway):** Sends an ICMP echo and Layer-2 ARP probe to the default gateway router (e.g., `192.168.1.1`).
   * **Hop 3 (Public DNS Resolver):** Performs an unauthenticated UDP port 53 query to primary DNS servers (`8.8.8.8` and `1.1.1.1`).
   * **Hop 4 (Global WAN Uplink):** Dispatches a non-blocking HTTP HEAD request to a high-availability global endpoint (`http://connectivitycheck.gstatic.com/generate_204` and `https://1.1.1.1:443`).
3. NetShield analyzes responses across all 4 hops concurrently within 1.5 seconds.
4. NetShield renders a visual **4-Node Hop Ladder Cockpit** with green status badges, per-hop latency readouts, and a plain-English diagnosis: *"All 4 Hops Healthy — Local NIC, Gateway, DNS, and Global WAN are fully operational."*
5. NetShield matches any detected failure states against NetPrints Change Trees, automatically applies the corresponding self-healing cure (DNS auto-switch, DHCP lease renew, or RFC 8952 captive portal launch), and verifies connectivity restoration.
6. NetShield invokes `UC-08: Log Audit Event` to record the diagnostic and remediation telemetry in the immutable SHA-256 audit ledger.

---

### ❓ The "What-If" Sub-Cases & Exception Branches

* **What If 12.1: The user sees 'Wi-Fi Connected, No Internet' because an institutional captive portal requires login?**
  * *System Detection:* Hops 1, 2, and 3 pass, but Hop 4 (HTTP HEAD) receives an HTTP 302/307 Redirect response pointing to a campus authentication gateway (e.g., `https://portal.nu.edu.pk/login`).
  * *NetShield Automated Remediation:* NetShield identifies the RFC 8952 captive portal state, bypasses browser HSTS/SSL warnings, and automatically launches the campus authentication session (or executes headless auto-login if student credentials are saved in SQLite).

* **What If 12.2: Upstream DNS fails while direct IP internet routing remains operational?**
  * *System Detection:* Hops 1 and 2 pass; Hop 4 direct IP ping (`1.1.1.1`) passes; but Hop 3 DNS hostname resolution times out or returns `SERVFAIL`.
  * *NetShield Automated Remediation:* Applying NetPrints Change Trees, NetShield automatically mutates local adapter DNS to Cloudflare (`1.1.1.1`) and flushes the OS DNS resolver cache, restoring web browsing in under 1 second without user intervention.

* **What If 12.3: Stale IP lease or DHCP collision occurs when walking between university access points?**
  * *System Detection:* Hop 1 detects APIPA (`169.254.x.x`) or an unroutable local gateway assignment.
  * *NetShield Automated Remediation:* NetShield automatically executes an asynchronous DHCP lease release and renew (`ipconfig /renew` / netlink DHCP request), re-acquiring a valid IP from the local pool.

* **What If 12.4: The local Wi-Fi router / default gateway crashes or drops connections under heavy exam load?**
  * *System Detection:* Hop 1 passes, but Hop 2 (Gateway `192.168.1.1`) fails with 100% packet loss and timeout.
  * *NetShield Automated Remediation:* NetShield checks for an active secondary network adapter (such as mobile hotspot or USB tethering) and automatically updates OS route metrics to restore instant connectivity, while dispatching a proctor alert via `UC-11`.

* **What If 12.5: The ISP's external fiber cable is cut or upstream provider has a blackout?**
  * *System Detection:* Hops 1 and 2 (Local Gateway) pass with sub-2ms ping, but Hops 3 and 4 fail with `Network Unreachable` / timeouts.
  * *NetShield Automated Remediation:* NetShield isolates the root cause exclusively to the external WAN, prevents the user from making damaging local configuration changes, and generates an exportable, signed ISP Outage Telemetry Report with exact failure timestamps.

---

## 🏆 Summary Matrix of All Unified Flows

| Flow / Use Case | Primary Goal | Key "What-If" Scenarios Covered |
| :--- | :--- | :--- |
| **UC-01 (Scan)** | Subnet Hardware Discovery | Firewalled ICMP hosts, randomized MAC evasion ($b_1$ bit), DHCP IP roaming, network adapter switching. |
| **UC-02 (Quarantine)** | L2 Isolation & Access Control | Disconnect-reconnect evasion, internal intranet access attempts, batch quarantine, gateway protection. |
| **UC-03 (Profile & Authorize)** | Smart Profiling & Whitelisting | Cryptic name auto-resolution (`ESP_xxxx`), deep profile modal inspection, 40-seat batch CSV import, temporary guest passes. |
| **UC-04 (Sentinel)** | Passive Anomaly Watchdog | ARP cache poisoning (MitM), rogue routers/hotspots (TTL decrement), DoS floods, gateway crashes. |
| **UC-05 (Audit)** | Cryptographic Forensics | Database byte tampering detection, standalone external auditor verification, 100K event pagination. |
| **UC-06 (Export)** | Regulatory Compliance | FAST NUCES university formal PDF generation, SHA-256 paper watermarking, PII privacy masking. |
| **UC-07 (Claim)** | Captive Onboarding | Invalid roll number regex, identity theft / duplicate roll number collision, multi-device limits. |
| **UC-07B (Appeal)** | Lie Detector Verification | Dishonest student appeal (Port 445 trap), natural language explanation mapping, appeal rate-limiting. |
| **UC-08 (Log)** | Immutable Security Kernel | Power failure crash recovery, SQL trigger write-protection, password redaction, WAL concurrency. |
| **UC-09 (Diagnose)** | Telemetry & Process Attribution| Wi-Fi vs. ISP buffer bloat differentiation, Steam/Torrent bandwidth hog PID isolation, total link loss. |
| **UC-10 (Port Audit)** | Vulnerability Probing | Cleartext Telnet 23 sniffing risks, open SMB 445 code sharing during exams, service banner grabbing. |
| **UC-11 (Broadcast)** | In-Band LAN Messaging | Wi-Fi client isolation bypass (UDP + SSE fallback), targeted single-student private notices. |
| **UC-12 (Self-Healing Uplink)**| Auto-Remediate Internet Uplink | 4-hop trace + automated self-healing (NetPrints DNS shift, DHCP lease renew, RFC 8952 captive bypass, backup tethering failover). |
