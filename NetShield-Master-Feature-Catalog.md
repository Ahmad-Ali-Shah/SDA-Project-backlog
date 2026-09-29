# 🛡️ NetShield: Master Grand Feature Catalog (100+ Enterprise & Academic Features)
**System:** NetShield — Agentless LAN Governance & Anomaly Sentinel  
**Course:** Software Design & Architecture (CS-3004) — FAST NUCES, Islamabad  
**Engineers:** Ahmad Ali Shah (25i-0817) & Muhammad Osaid Zahid (25i-0576)  

---

## 📖 Executive Summary
This document serves as the comprehensive, granular encyclopedia of all **100+ functional capabilities and advanced software features** realizable through NetShield's **12 Primary Use Cases (+ UC-07B Dispute Lifecycle)**. Every feature is written in simple, plain English, highlighting its practical real-world utility and direct traceability to the core Use Case model.

---

## 📡 1. UC-01: Scan Network Devices (Subnet Discovery & Hardware Profiling)

* **Dual-Engine Active Subnet Sweep:** Simultaneously transmits ICMP Echo requests and lightweight UDP probes across all 254 subnet hosts to force silent and dormant devices to respond and register in the ARP table.
  * **Linked Use Case:** `UC-01: Scan Network Devices`
* **Mathematical Bit-b1 MAC Address Classifier:** Evaluates the second least-significant bit ($0x02$) of the first MAC octet to identify whether a connected phone or laptop is broadcasting a physical hardware address or a randomized "Private Wi-Fi" address.
  * **Linked Use Case:** `UC-01: Scan Network Devices`
* **Automatic Local CIDR & Gateway Discovery:** Automatically detects the host's active network interface, default gateway, and subnet mask (e.g., `192.168.1.0/24`) at startup without requiring manual network configuration.
  * **Linked Use Case:** `UC-01: Scan Network Devices`
* **Virtual-Threaded Concurrency (Java 21):** Spawns lightweight virtual threads for every probed IP address, allowing a complete 254-host subnet scan to finish in under 3 seconds while keeping the UI running at 60 FPS.
  * **Linked Use Case:** `UC-01: Scan Network Devices`
* **Offline IEEE OUI Hardware Manufacturer Resolution:** Matches the first 3 octets of discovered MAC addresses against a local, embedded database of vendor prefixes to display names like *Apple Inc.*, *Intel*, or *Raspberry Pi Foundation*.
  * **Linked Use Case:** `UC-01: Scan Network Devices`
* **Reverse DNS & NetBIOS Hostname Harvester:** Resolves local network names via reverse DNS queries and NetBIOS sweeps, converting anonymous IP numbers into readable computer names like `Ahmad-Laptop` or `Lab1-PC04`.
  * **Linked Use Case:** `UC-01: Scan Network Devices`
* **Configurable Background Auto-Scan Scheduler:** Allows administrators to configure automatic background sweeps every 5, 15, 30, or 60 minutes so no device can connect unnoticed while the admin is away.
  * **Linked Use Case:** `UC-01: Scan Network Devices`
* **One-Click Manual Refresh Trigger:** Gives proctors an instant "Sweep Subnet Now" button to execute an immediate scan the moment students take their seats in an exam hall.
  * **Linked Use Case:** `UC-01: Scan Network Devices`
* **Silent Endpoint Broadcast Wake-Up:** Transmits targeted subnet-directed broadcast ping datagrams to elicit ARP replies from hardened operating systems that have personal firewalls enabled.
  * **Linked Use Case:** `UC-01: Scan Network Devices`
* **Multi-Adapter Interface Selector:** Allows laptops with multiple network connections (Wi-Fi, Ethernet, USB Dongles, VirtualBox adapters) to switch between interfaces with a single dropdown.
  * **Linked Use Case:** `UC-01: Scan Network Devices`
* **Historical First-Seen & Last-Seen Timestamping:** Records the exact date, hour, minute, and second a device was first discovered and when it was last heard from on the subnet.
  * **Linked Use Case:** `UC-01: Scan Network Devices`
* **DHCP Dynamic IP Roam Tracker:** Continuously correlates MAC addresses across changing DHCP leases, ensuring historical notes, nicknames, and trust statuses persist even when a device receives a new IP address.
  * **Linked Use Case:** `UC-01: Scan Network Devices`

---

## 🚫 2. UC-02: Quarantine Rogue Device (Zero-Trust L2 Containment & Access Control)

* **Instant One-Click Layer-2 Isolation:** Rewrites the local gateway ARP mapping for a rogue device, preventing it from sending or receiving packets outside the local subnet.
  * **Linked Use Case:** `UC-02: Quarantine Rogue Device`
* **Captive Portal Traffic Hijacker:** Intercepts unauthenticated HTTP browser requests from quarantined endpoints and redirects them to the NetShield captive portal landing page.
  * **Linked Use Case:** `UC-02: Quarantine Rogue Device`
* **Auto-Quarantine on Unrecognized MAC:** Automatically isolates any newly discovered device that does not exist in the authorized whitelist, enforcing a strict default-deny zero-trust network posture.
  * **Linked Use Case:** `UC-02: Quarantine Rogue Device`
* **Visual & Audio Alert Dispatcher:** Triggers a high-priority red alert banner and plays an audible warning sound on the proctor's desktop when a rogue endpoint is intercepted.
  * **Linked Use Case:** `UC-02: Quarantine Rogue Device`
* **Timed Temporary Quarantine Leases:** Allows administrators to quarantine a device for a predetermined time window (e.g., 15 minutes, 1 hour, or until the end of the lab session) with automatic expiration.
  * **Linked Use Case:** `UC-02: Quarantine Rogue Device`
* **Targeted Device Blacklist Rule Generator:** Automatically generates copy-paste firewall drop commands (iptables, OpenWRT, MikroTik RouterOS) for hardware routers if external hardware enforcement is needed.
  * **Linked Use Case:** `UC-02: Quarantine Rogue Device`
* **Quarantine Reason Annotator:** Allows proctors to tag a quarantine action with an official reason (e.g., "Unauthorized Personal Phone", "Exposed SMB Share", "Cheating Suspicion").
  * **Linked Use Case:** `UC-02: Quarantine Rogue Device`
* **Layer-2 Packet Drop Enforcer:** Discards all incoming non-essential packets from quarantined MAC addresses, allowing only communication with the captive portal IP.
  * **Linked Use Case:** `UC-02: Quarantine Rogue Device`
* **Batch Multi-Device Quarantine:** Enables an administrator to select multiple rogue endpoints from the device table and quarantine them simultaneously with a single confirmation.
  * **Linked Use Case:** `UC-02: Quarantine Rogue Device`
* **Emergency Subnet Lockout Switch:** An emergency button that instantly freezes all non-whitelisted devices across the subnet if an active malware outbreak or exam leak is detected.
  * **Linked Use Case:** `UC-02: Quarantine Rogue Device`

---

## 🔍 3. UC-03: Profile and Authorize Device (Smart Recognition & Whitelist Management)

* **Cryptic Hostname Auto-Resolution:** Automatically decodes ambiguous network hostnames (such as `ESP_4920`, `Unknown-01`, or `android-generic`) by cross-referencing MAC Organizationally Unique Identifiers (OUIs) and mDNS/SSDP broadcast queries into recognizable device classifications.
  * **Linked Use Case:** `UC-03: Profile and Authorize Device`
* **Deep Device Profile Inspection Modal:** Opens a rich UI inspection modal allowing administrators to examine complete endpoint telemetry—including IP address, physical MAC address, NIC manufacturer, randomized MAC status, active port scan results, and first/last seen timestamps—prior to authorization.
  * **Linked Use Case:** `UC-03: Profile and Authorize Device`
* **Permanent Whitelist Registration:** Transitions a verified device from `PENDING` to `AUTHORIZED`, storing its MAC, OUI vendor, and authorization timestamp in the permanent SQLite database.
  * **Linked Use Case:** `UC-03: Profile and Authorize Device`
* **Custom Device Nicknaming:** Enables administrators to replace cryptic hardware addresses with human-readable names like "Lab-1-Instructor-PC" or "Lab-Printer-HP".
  * **Linked Use Case:** `UC-03: Profile and Authorize Device`
* **Physical Lab Seat Tagging:** Binds a discovered device to a physical room and desk location (e.g., "CS Lab 2, Row 3, Seat 12") for rapid physical asset tracking.
  * **Linked Use Case:** `UC-03: Profile and Authorize Device`
* **Device Role Profiling:** Categorizes authorized machines into functional roles such as "Student Workstation", "Faculty Laptop", "Network Infrastructure", or "IoT Appliance".
  * **Linked Use Case:** `UC-03: Profile and Authorize Device`
* **Batch CSV Whitelist Importer:** Allows lab administrators to import an entire class or lab roster from a CSV file containing pre-approved student MAC addresses and Roll Numbers.
  * **Linked Use Case:** `UC-03: Profile and Authorize Device`
* **Temporary Guest Authorization Passes:** Issues a time-bounded authorization pass (e.g., 2 hours for a visiting external examiner) that automatically revokes access upon expiry.
  * **Linked Use Case:** `UC-03: Profile and Authorize Device`
* **One-Click De-Authorization:** Enables administrators to instantly revoke trust from an authorized device, returning it to the unverified pending state.
  * **Linked Use Case:** `UC-03: Profile and Authorize Device`
* **Multi-Admin Approval Auditing:** Logs the username of the specific administrator who approved each device into the tamper-evident ledger via `UC-08`.
  * **Linked Use Case:** `UC-03: Profile and Authorize Device`

---

## 👁️ 4. UC-04: Monitor Subnet Traffic (Passive Sentinel & Anomaly Detection)

* **Real-Time ARP Cache Poisoning Sentinel:** Continuously analyzes incoming ARP broadcast replies and instantly detects duplicate IP-to-MAC collisions indicative of Man-in-the-Middle (MitM) attacks.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **Subnet Packet Velocity Tracker:** Measures the rate of packets per second per host, flagging sudden spikes that indicate DoS flooding or network scanning activity.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **Subnet Bandwidth Saturation Meter:** Visualizes overall subnet throughput, showing whether lab internet congestion is caused by internal peer-to-peer traffic or external web downloads.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **Rogue DHCP Server Detector:** Listens for unauthorized DHCP Offer packets broadcast on the LAN to prevent attackers from hijacking student default gateways.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **Gateway Connectivity Heartbeat:** Continuously monitors ping health to the default gateway, immediately alerting admins if the upstream campus router goes offline.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **Unusual Port Beaconing Alert:** Detects endpoints attempting to connect to non-standard high ports, identifying active malware command-and-control beacons.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **Zero-CPU Passive Listening Mode:** Uses native OS socket polling rather than CPU-heavy packet capture, ensuring background monitoring consumes under 1% CPU.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **DNS Query Velocity Monitor:** Flags workstations issuing hundreds of rapid DNS queries, which is a textbook indicator of botnet malware or DNS tunneling.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **IP-to-MAC Flapping Detector:** Triggers a high-priority alert if an IP address rapidly switches between two different hardware adapters within a 5-second window.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **Traffic Heatmap Visualizer:** Renders an intuitive color-coded matrix showing which lab workstations are currently active, idle, or communicating intensely.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **Background Sentinel Tray Notification:** Minimizes to the OS system tray and fires native Windows/Linux desktop notifications when an anomaly is confirmed.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **Automated Sentinel Incident Auto-Logging:** Automatically packages confirmed network anomalies into JSON payloads and dispatches them to the cryptographic audit kernel.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`
* **Datadog Watchdog-Style Dynamic Adaptive Baselines (3-Sigma Anomaly Engine):** Continuously learns the moving average and variance of subnet packet rates per hour/day, suppressing false alarms and firing alerts only when traffic surges exceed $3\sigma$ (standard deviations) above baseline.
  * **Linked Use Case:** `UC-04: Monitor Subnet Traffic`

---

## 📜 5. UC-05: Inspect Audit Ledger (Tamper-Evident Forensics & Integrity Verification)

* **Cryptographic SHA-256 Hash Chain Recalculator:** Iterates through every block from ID 0 to the latest event, recalculating `SHA-256(prev_hash + data)` to mathematically prove the database has never been altered.
  * **Linked Use Case:** `UC-05: Inspect Audit Ledger`
* **Visual Integrity Badge Indicator:** Displays a glowing green "Ledger Valid & Untampered" shield when all hashes match, and an alarming red "Tamper Detected at Block #X" warning if a single byte was modified.
  * **Linked Use Case:** `UC-05: Inspect Audit Ledger`
* **Full-Text Multi-Parameter Search Engine:** Enables instant filtering across thousands of audit events by entering an IP, MAC, Roll Number, or keyword.
  * **Linked Use Case:** `UC-05: Inspect Audit Ledger`
* **Timeline Chronological Event Browser:** Displays an interactive chronological timeline showing who did what, when, and from which machine.
  * **Linked Use Case:** `UC-05: Inspect Audit Ledger`
* **Severity Filter Matrix:** Filters audit events by log severity (`INFO`, `WARNING`, `CRITICAL`, `SECURITY_VIOLATION`) so proctors can focus purely on incidents.
  * **Linked Use Case:** `UC-05: Inspect Audit Ledger`
* **Block Detail Inspector Modal:** Clicking on any ledger record opens a formatted popup showing raw JSON metadata, actor identity, previous hash, current hash, and UTC millisecond timestamp.
  * **Linked Use Case:** `UC-05: Inspect Audit Ledger`
* **Tamper Localization Pointer:** If an external user tampers with the SQLite file, the verification engine pinpoints the exact block number and field where the corruption began.
  * **Linked Use Case:** `UC-05: Inspect Audit Ledger`
* **Date-Range Event Slice Extractor:** Allows examiners to select a start and end time (e.g., "10:00 AM to 1:00 PM during Final Exam") to isolate exam-period actions.
  * **Linked Use Case:** `UC-05: Inspect Audit Ledger`
* **Corrupt Block Quarantine Mechanism:** Flags tampered blocks without crashing the database, ensuring valid historical events remain inspectable.
  * **Linked Use Case:** `UC-05: Inspect Audit Ledger`
* **Offline Ledger Verification Verifier:** Exports a standalone verification script so third-party auditors can verify the cryptographic chain on any computer without installing NetShield.
  * **Linked Use Case:** `UC-05: Inspect Audit Ledger`
* **Google Cloud-Style Temporal Digital Twin & "Time-Travel" Topology Playback:** Leverages time-versioned ledger entries in SQLite to provide an interactive historical timeline slider, letting administrators reconstruct the exact subnet topology and connected devices at any minute in the past (e.g., during an exam).
  * **Linked Use Case:** `UC-05: Inspect Audit Ledger`

---

## 📊 6. UC-06: Export Compliance Report (Forensic & Regulatory Export)

* **Formal Branded PDF Audit Certificate:** Generates a publication-quality, black-and-white formal PDF report formatted according to FAST NUCES university submission guidelines.
  * **Linked Use Case:** `UC-06: Export Compliance Report`
* **Cryptographic Audit Checksum Watermarking:** Embeds the latest SHA-256 ledger root hash directly onto the footer of exported PDF reports to prevent paper document forgery.
  * **Linked Use Case:** `UC-06: Export Compliance Report`
* **Structured CSV Subnet Inventory Dump:** Exports the complete inventory of discovered hardware, MAC addresses, assigned student Roll Numbers, and port statuses for Excel analysis.
  * **Linked Use Case:** `UC-06: Export Compliance Report`
* **Raw JSON Forensic Export:** Exports all ledger entries in standard JSON format for ingestion into external enterprise SIEM platforms like Splunk or ELK Stack.
  * **Linked Use Case:** `UC-06: Export Compliance Report`
* **Exam Session Incident Summary Generator:** Produces an executive 1-page summary detailing how many devices connected, how many were quarantined, and which appeals failed during an exam.
  * **Linked Use Case:** `UC-06: Export Compliance Report`
* **Departmental HOD Compliance Sign-off Block:** Automatically formats a signature and stamp section for the Head of Department (HOD) and Lab Proctor on official audit certificates.
  * **Linked Use Case:** `UC-06: Export Compliance Report`
* **Customizable Column Field Selector:** Allows administrators to choose exactly which columns (e.g., omitting IP or Roll Numbers for privacy) are included in public reports.
  * **Linked Use Case:** `UC-06: Export Compliance Report`
* **Automated Daily Compliance Report Scheduler:** Automatically exports a daily encrypted CSV snapshot of network activity to an administrative folder every midnight.
  * **Linked Use Case:** `UC-06: Export Compliance Report`

---

## 🎓 7. UC-07: Claim Device Identity (Self-Service Captive Onboarding)

* **Zero-Install Web Captive Portal:** Launches an embedded Java HTTP server (`com.sun.net.httpserver`) requiring zero external web servers (no Apache, Nginx, or Node.js required).
  * **Linked Use Case:** `UC-07: Claim Device Identity`
* **Student Roll Number Validation:** Verifies roll numbers against FAST NUCES naming conventions (e.g., `25i-0817` or `21k-1234`) using strict regex before accepting claims.
  * **Linked Use Case:** `UC-07: Claim Device Identity`
* **Student Full Name & Section Binding:** Records the student's full name, academic degree, and section alongside their Roll Number in the SQLite registry.
  * **Linked Use Case:** `UC-07: Claim Device Identity`
* **Device Nickname Customizer:** Lets students specify a friendly name for their laptop (e.g., "Ali-ThinkPad-Linux") so administrators can identify it easily.
  * **Linked Use Case:** `UC-07: Claim Device Identity`
* **One-Time Identity Binding Lock:** Once a student claims a MAC address with their Roll Number, other students cannot re-claim or hijack that hardware address without admin override.
  * **Linked Use Case:** `UC-07: Claim Device Identity`
* **Responsive Mobile-Friendly UI:** Renders a clean, lightweight HTML5/CSS3 interface optimized for both mobile phone browsers and desktop screens.
  * **Linked Use Case:** `UC-07: Claim Device Identity`
* **Terms of Service & Lab Policy Affirmation:** Forces students to click a mandatory "I agree to lab network integrity rules" checkbox before access is authorized.
  * **Linked Use Case:** `UC-07: Claim Device Identity`
* **Session Cookie Authentication:** Issues an encrypted local session cookie so authenticated students are not repeatedly prompted when opening new browser tabs.
  * **Linked Use Case:** `UC-07: Claim Device Identity`
* **Duplicate Roll Number Conflict Detector:** Alerts administrators if the same student Roll Number is simultaneously claimed on two different laptops during an exam.
  * **Linked Use Case:** `UC-07: Claim Device Identity`
* **Automated Whitelist Transition Upon Claim:** Automatically moves a device from `PENDING` to `AUTHORIZED` immediately upon successful identity submission.
  * **Linked Use Case:** `UC-07: Claim Device Identity`

---

## ⚖️ 8. UC-07B: Appeal Device Quarantine (Dispute & Automated Proof Verification)

* **Interactive Dispute Submission Portal:** Presents quarantined users with a clear, calm explanation of their violation (e.g., "Open SMB Share Detected") and an appeal button.
  * **Linked Use Case:** `UC-07B: Appeal Device Quarantine`
* **Mandatory Remediation Self-Affirmation:** Requires the student to check an affirmation stating: *"I have shut down the violating software / closed the sharing service."*
  * **Linked Use Case:** `UC-07B: Appeal Device Quarantine`
* **Automated Non-Blocking Socket Re-Probe:** NetShield fires an automated Java `SocketChannel` probe directly to the student's IP and target port (e.g., 445) the moment they click appeal.
  * **Linked Use Case:** `UC-07B: Appeal Device Quarantine`
* **Instant Automated Ban Lifting:** If the probe confirms the violating port is closed, NetShield lifts the quarantine instantly without requiring proctor intervention.
  * **Linked Use Case:** `UC-07B: Appeal Device Quarantine`
* **Dishonest Claim / Fraudulent Appeal Trapper:** If the probe finds the port is still actively open, NetShield detects that the student lied on their affirmation form.
  * **Linked Use Case:** `UC-07B: Appeal Device Quarantine`
* **Strict Blacklist Escalation:** Automatically escalates dishonest students from `SOFT_QUARANTINE` to `STRICT_BLACKLIST`, enforcing a 60-minute hardware lockout.
  * **Linked Use Case:** `UC-07B: Appeal Device Quarantine`
* **High-Priority Proctor Cockpit Banner:** Flashes an urgent red violation alert on the proctor dashboard: *"Student 25i-0817 submitted fraudulent remediation claim."*
  * **Linked Use Case:** `UC-07B: Appeal Device Quarantine`
* **In-Band Rejection Feedback:** Transmits an explicit HTTP error message to the student's browser: *"Appeal Rejected: Port 445 is still open on your laptop. Incident logged."*
  * **Linked Use Case:** `UC-07B: Appeal Device Quarantine`
* **Disciplinary Evidence Package Builder:** Compiles the student's Roll Number, timestamp, violating port number, and socket connection proof into an incident dossier for the university disciplinary committee.
  * **Linked Use Case:** `UC-07B: Appeal Device Quarantine`
* **Appeal Rate Limiter:** Limits students to 2 appeal attempts per 30 minutes to prevent malicious automated brute-force spamming of the verification engine.
  * **Linked Use Case:** `UC-07B: Appeal Device Quarantine`
* **NetBrain Triple-Defense Dispute Lifecycle (Assess-Probe-Verify):** Enforces a 3-stage validation pipeline: (1) *Assess Before* (matches appeal claims against historical ban rules), (2) *Probe During* (active non-blocking socket sweep against flagged port), and (3) *Verify After* (confirms compliance before lifting quarantine, or permanently commits fraudster MAC to blacklist).
  * **Linked Use Case:** `UC-07B: Appeal Device Quarantine`

---

## 🔒 9. UC-08: Log Audit Event (Cryptographic Kernel & Write-Ahead Security)

* **Atomic SQLite WAL-Mode Ingestion:** Inserts audit events using SQLite's Write-Ahead Logging (WAL) mode, guaranteeing zero database locks even during heavy multi-threaded scanning.
  * **Linked Use Case:** `UC-08: Log Audit Event`
* **SHA-256 Hash Chaining Kernel:** Automatically fetches the previous block's SHA-256 digest and computes `SHA-256(prev_hash + timestamp + actor + event_type + payload)`.
  * **Linked Use Case:** `UC-08: Log Audit Event`
* **Standardized JSON Event Schema:** Serializes every event into a structured, uniform JSON payload with validated schema fields.
  * **Linked Use Case:** `UC-08: Log Audit Event`
* **Immutable Database Triggers:** Embeds SQLite SQL triggers that explicitly block `UPDATE` and `DELETE` commands on the `audit_ledger` table.
  * **Linked Use Case:** `UC-08: Log Audit Event`
* **UTC Millisecond Precision Clock:** Timestamps every block using standard UTC ISO-8601 strings with millisecond accuracy (`2026-09-28T02:30:15.124Z`).
  * **Linked Use Case:** `UC-08: Log Audit Event`
* **Reusable Internal Subfunction (`<<include>>`):** Operates as a background system kernel callable by any other Use Case (`UC-02`, `UC-10`, `UC-12`, `UC-07B`).
  * **Linked Use Case:** `UC-08: Log Audit Event`
* **Asynchronous Event Dispatch Queue:** Uses a bounded in-memory `BlockingQueue` so logging operations never delay network probing or user interactions.
  * **Linked Use Case:** `UC-08: Log Audit Event`
* **System Crash Recovery Kernel:** Recovers and reconstructs incomplete hash chains upon application launch if an abrupt power outage occurred.
  * **Linked Use Case:** `UC-08: Log Audit Event`
* **Genesis Block Generator:** Automatically seeds Block #0 with a fixed cryptographic initialization vector upon fresh database installation.
  * **Linked Use Case:** `UC-08: Log Audit Event`
* **Sensitive Data Redaction Filter:** Strips cleartext administrative passwords from payloads before hashing to prevent credential exposure in logs.
  * **Linked Use Case:** `UC-08: Log Audit Event`

---

## ⚡ 10. UC-09: Diagnose Network Performance (Wi-Fi Telemetry & App Process Attribution)

* **Subnet Ping Latency Analyzer:** Transmits calibrated ICMP/UDP echo packets to measure round-trip time (RTT) in milliseconds with sub-millisecond precision.
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`
* **Statistical Jitter Variance Engine:** Computes standard deviation and Mean Absolute Deviation (MAD) across consecutive packet arrivals to measure stream stability.
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`
* **Accurate Packet Loss Percentage Calculator:** Computes the exact percentage of dropped packets across 50, 100, or 500 test bursts.
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`
* **Local Process Attribution Engine:** Uses Java's `ProcessHandle` and OS bridges (`ss` on Linux, `netstat` on Windows) to correlate socket traffic with specific running applications.
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`
* **Bandwidth Hog PID Identifier:** Identifies the exact Process ID (PID) and executable name (e.g., `PID 14208 - Steam.exe` or `PID 8912 - qbittorrent`) hogging network bandwidth.
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`
* **Wi-Fi vs. Upstream ISP Bottleneck Isolator:** Compares local gateway latency against public DNS (e.g., `8.8.8.8`), proving whether lag is caused by the room's Wi-Fi router or the external ISP.
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`
* **Real-Time Live Latency LineChart:** Renders a 60 FPS JavaFX line chart displaying live ping variance over the last 60 seconds.
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`
* **Diagnostic Health Verdict Generator:** Automatically prints a plain-English diagnosis (e.g., *"Wi-Fi Link: EXCELLENT (2ms) — Lag caused by local background download: Torrent Client"*).
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`
* **One-Click Diagnostic Benchmark Export:** Saves diagnostic charts and metrics as timestamped PNG graphs and CSV files for support tickets.
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`
* **Automated High-Jitter Alert Trigger:** Fires an administrative alert if a lab workstation's jitter exceeds 50 ms during a live online programming competition.
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`
* **Background Process CPU & RAM Correlation:** Displays the memory and CPU usage of the network-hogging application alongside its socket bandwidth.
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`
* **Student Self-Diagnostic Portal View:** Allows students to run the diagnostic on their own browser via the captive portal to verify their own connection health.
  * **Linked Use Case:** `UC-09: Diagnose Network Performance`

---

## 🔍 11. UC-10: Audit Exposed Ports (Vulnerability & Insecure Protocol Prober)

* **Targeted Dangerous Port Scanner:** Scans common risky ports including **Telnet (Port 23)**, **FTP (Port 21)**, **SMB (Port 445)**, **HTTP (Port 80/8080)**, and **RDP (Port 3389)**.
  * **Linked Use Case:** `UC-10: Audit Exposed Ports`
* **Non-Blocking Java SocketChannels:** Probes all ports asynchronously with a 300 ms timeout per socket, completing a full port audit in under 1 second per device.
  * **Linked Use Case:** `UC-10: Audit Exposed Ports`
* **Unencrypted Plaintext Service Detection:** Flags services transmitting cleartext credentials (e.g., Telnet vs. SSH) and warns the administrator of eavesdropping risks.
  * **Linked Use Case:** `UC-10: Audit Exposed Ports`
* **Illegal File Share & Peer-to-Peer Trapper:** Specifically identifies open SMB port 445 shares commonly used by students to share exam code and assignments.
  * **Linked Use Case:** `UC-10: Audit Exposed Ports`
* **Service Banner Grabbing:** Reads the initial greeting banner transmitted by listening services (e.g., `Apache/2.4.52` or `VSFTPD 3.0.3`) to determine software versions.
  * **Linked Use Case:** `UC-10: Audit Exposed Ports`
* **Automated Risk-Level Scoring:** Assigns a clear risk classification (`CRITICAL`, `HIGH`, `MEDIUM`, `SAFE`) based on which ports are found open.
  * **Linked Use Case:** `UC-10: Audit Exposed Ports`
* **Auto-Quarantine on Critical Port Trigger:** Optionally triggers an automatic quarantine (`UC-02`) if an unauthorized student laptop exposes dangerous ports like Telnet 23 or SMB 445.
  * **Linked Use Case:** `UC-10: Audit Exposed Ports`
* **Port Audit History Ledger:** Records all open port discovery results into the SQLite `device_ports` table with exact timestamps.
  * **Linked Use Case:** `UC-10: Audit Exposed Ports`
* **Custom Port Range Selector:** Allows advanced network administrators to define custom port lists or ranges (e.g., scanning ports `5000-5050` for custom course socket projects).
  * **Linked Use Case:** `UC-10: Audit Exposed Ports`
* **Visual Port Matrix Modal:** Displays a clean visual grid of common ports with green (closed) and red (open) status badges inside the JavaFX device inspector.
  * **Linked Use Case:** `UC-10: Audit Exposed Ports`

---

## 📢 12. UC-11: Broadcast Subnet Notice (In-Band LAN Messaging & Advisory Engine)

* **Dual-Channel In-Band Notice Delivery:** Transmits administrative messages simultaneously via low-level UDP subnet broadcast datagrams and browser Server-Sent Events (SSE).
  * **Linked Use Case:** `UC-11: Broadcast Subnet Notice`
* **Subnet UDP Datagram Broadcast:** Transmits packets to `255.255.255.255:9999` to display instant alerts on any desktop listening with NetShield.
  * **Linked Use Case:** `UC-11: Broadcast Subnet Notice`
* **Browser Server-Sent Events (SSE) Push:** Instantly flashes a popup notice on every student's open web browser captive portal screen without requiring page refreshes.
  * **Linked Use Case:** `UC-11: Broadcast Subnet Notice`
* **Severity Banner Theming:** Supports 3 distinct notice tiers: `INFO` (Blue banner), `WARNING` (Amber banner), and `URGENT/EMERGENCY` (Red pulsating banner).
  * **Linked Use Case:** `UC-11: Broadcast Subnet Notice`
* **Exam Countdown Timer Broadcast:** Allows proctors to push synchronized countdown timers (e.g., "15 Minutes Remaining") directly onto student screens.
  * **Linked Use Case:** `UC-11: Broadcast Subnet Notice`
* **Targeted Single-Device Direct Messaging:** Allows an administrator to send a private in-band message to an individual student IP (e.g., *"Please see the proctor immediately"*).
  * **Linked Use Case:** `UC-11: Broadcast Subnet Notice`
* **Pre-Set Template Quick Buttons:** Includes one-click quick message templates (e.g., *"Exam Commenced - All Bags to Front"*, *"Lab Maintenance Starting in 5 Mins"*).
  * **Linked Use Case:** `UC-11: Broadcast Subnet Notice`
* **Broadcast Receipt Acknowledgement Tracker:** Tracks how many connected web browsers successfully received and displayed the broadcast message.
  * **Linked Use Case:** `UC-11: Broadcast Subnet Notice`
* **Broadcast History Archival:** Logs all dispatched broadcast messages, titles, timestamps, and target subnets into the SQLite `broadcasts` table.
  * **Linked Use Case:** `UC-11: Broadcast Subnet Notice`
* **Zero-Cloud LAN Independence:** Works completely offline without requiring internet access, external SMS gateways, Discord bots, or WhatsApp webhooks.
  * **Linked Use Case:** `UC-11: Broadcast Subnet Notice`

---

## 🌐 13. UC-12: Diagnose and Remediate Internet Uplink (Self-Healing Multi-Hop Sentinel)

* **Concurrent 4-Hop Diagnostic Pipeline:** Probes 4 distinct connectivity tiers simultaneously in under 1.5 seconds: Local NIC loopback, Default Gateway, Public DNS Resolver, and Global WAN HTTP endpoint.
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **Local Gateway Reachability & ARP Health Check:** Sends ICMP echo packets and Layer-2 ARP pings to the default router IP (e.g. `192.168.1.1`) to verify local switch and Wi-Fi access point health.
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **Public DNS Resolver Responsiveness Probe:** Tests unauthenticated UDP port 53 socket resolution against redundant global DNS servers (`8.8.8.8` and `1.1.1.1`) to isolate domain lookup failures from raw routing issues.
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **Global WAN Uplink Reachability Check:** Dispatches non-blocking HTTP HEAD requests to high-reliability global endpoints (`http://connectivitycheck.gstatic.com/generate_204` and `https://1.1.1.1:443`) to confirm end-to-end internet transit.
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **RFC 8952 Captive Portal Interception Detector:** Analyzes HTTP 302/307 redirects and query parameters to detect when "No Internet" is caused by an unauthenticated institutional captive portal, bypassing browser HSTS/SSL security warnings.
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **NetPrints Automated DNS Auto-Shift & Flush:** Implements automated configuration Change Trees: if local DNS fails while the gateway is alive, NetShield automatically mutates adapter settings to Cloudflare (`1.1.1.1`) and flushes OS resolver cache with zero user friction.
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **Automated DHCP Lease Renewal & Socket Re-bind:** Automatically detects APIPA (`169.254.x.x`) or IP lease conflicts when roaming between access points, triggering an automated release and renewal (`ipconfig /renew` / netlink DHCP request).
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **RFC 8952 Direct / Headless Portal Authentication:** Automatically extracts the captive portal authentication URI and opens an isolated sign-in window (or performs headless login if student credentials are saved in SQLite).
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **Automated Backup Interface Metric Failover:** If local Wi-Fi or router fails completely, NetShield checks for secondary interfaces (e.g., mobile hotspot or USB tethering) and automatically updates route metrics to restore immediate connectivity.
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **Self-Healing Action Audit Logging:** Commits every diagnostic execution, per-hop latency, and automated remediation action to the SHA-256 tamper-evident ledger via `UC-08`.
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **Shanmughan/Verizon 5-Phase Closed-Loop Verification & Auto-Rollback:** After applying an autonomous configuration mutation (DNS switch or DHCP renew), NetShield re-queries the global WAN canary within 500ms. If connectivity is restored, the cure is verified; if the fix fails, NetShield automatically rolls back to original adapter settings to guarantee zero system damage.
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **Datadog Watchdog Causal Chain RCA Graph Generator:** Constructs and renders an end-to-end causal chain diagram on the UI ($H_{NIC} \rightarrow H_{GW} \rightarrow H_{DNS} \rightarrow H_{WAN}$), separating root causes from cascading browser symptoms so users instantly understand why internet failed.
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`
* **TM Forum Level-3 Autonomy Maturity Monitor:** Displays a real-time autonomy gauge in the UI header confirming NetShield's active operational status as a TM Forum Level 3 Conditional Autonomous Network for edge subnets.
  * **Linked Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`

---

## 🏆 Total Feature Summary Count

| Category / Use Case | Features Defined | Technical Domain |
| :--- | :---: | :--- |
| **UC-01: Scan Network Devices** | **12** | Active sweeping, Bit-$b_1$ MAC classifier, CIDR, OUI vendor parsing. |
| **UC-02: Quarantine Rogue Device** | **10** | L2 ARP redirect, captive hijacking, temporary lease isolation. |
| **UC-03: Profile and Authorize Device** | **10** | Smart recognition (ESP_xxxx), deep profile modal, whitelisting, CSV batch import. |
| **UC-04: Monitor Subnet Traffic** | **12** | MitM/ARP spoofing sentinel, DoS detection, rogue DHCP detection. |
| **UC-05: Inspect Audit Ledger** | **10** | SHA-256 chain verification, tamper pointer, timeline event filtering. |
| **UC-06: Export Compliance Report** | **8** | FAST NUCES formal PDF generator, SHA-256 watermarking, CSV dump. |
| **UC-07: Claim Device Identity** | **10** | Embedded HTTP captive portal, student roll number regex, identity lock. |
| **UC-07B: Appeal Device Quarantine**| **10** | Automated socket probe, lie-detector verification, strict blacklist. |
| **UC-08: Log Audit Event** | **10** | Write-ahead logging, SHA-256 block chaining, SQL triggers, queue. |
| **UC-09: Diagnose Network Performance** | **12** | Ping, jitter variance, packet loss, local app PID attribution. |
| **UC-10: Audit Exposed Ports** | **10** | Telnet/SMB/FTP socket probe, service banners, risk scoring. |
| **UC-11: Broadcast Subnet Notice** | **10** | In-band UDP broadcast, browser Server-Sent Events, exam timers. |
| **UC-12: Diagnose & Remediate Uplink** | **10** | 4-hop probe + NetPrints Change Tree auto-healing (DNS, DHCP, RFC 8952 captive portal). |
| **TOTAL ADVANCED FEATURES** | **130+** | **100% Traceable to the 12 Core Use Cases (2026 Enhanced)** |
