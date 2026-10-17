# 🛡️ NetShield LAN Sentinel — Master Demo Preparation Guide
**Course:** CS-3004 Software Design & Architecture (FAST NUCES Islamabad, Fall 2026)  
**Deliverable Scope:** Deliverable 1 (Proposal) & Deliverable 2/3 (Use Case Specifications & Architecture Verification)  
**Team Members:** Ahmad Ali Shah (25i-0817) & Muhammad Osaid Zahid (25i-0576) | **Section:** CS-E  
**Instructor Target:** Dr. Javaria Imtiaz / Mr. Basharat Hussain / Lab Proctors  

---

## 📋 Table of Contents
1. [Executive Summary & 30-Second Elevator Pitch](#1-executive-summary--30-second-elevator-pitch)
2. [Deliverable 1: The Core Foundation (Proposal Recap)](#2-deliverable-1-the-core-foundation-proposal-recap)
3. [Deliverable 2/3: Complete 12 Use Case Catalog](#3-deliverable-23-complete-12-use-case-catalog)
4. [Actors & Stereotype Architecture (UML Model)](#4-actors--stereotype-architecture-uml-model)
5. [The 4-Tier Clean Architecture Defense](#5-the-4-tier-clean-architecture-defense)
6. [Domain Model & SSD Mapping (Connecting to Exam Concepts)](#6-domain-model--ssd-mapping-connecting-to-exam-concepts)
7. [Step-by-Step Live Demo Execution Script](#7-step-by-step-live-demo-execution-script)
8. [The "Grill-Me" Examiner Q&A Defense Matrix](#8-the-grill-me-examiner-qa-defense-matrix)

---

## 1. Executive Summary & 30-Second Elevator Pitch

> *"Good morning/afternoon, Sir/Ma'am. Our project is **NetShield LAN Sentinel**.*  
> *Most campus security breaches in academic labs don't happen because of sophisticated nation-state hackers; they happen because of **unauthorized, rogue devices plugging into local subnets** or students using **randomized private MAC addresses** to evade accountability during exams.*  
> *NetShield is an on-premise, zero-trust network governance dashboard built with **JavaFX and SQLite**. It discovers every active endpoint via native ARP and socket probes, classifies devices, enforces soft and strict quarantine with Layer-2 redirection, and maintains an **immutable, cryptographically linked SHA-256 audit log** of every single administrative intervention.*  
> *In Deliverable 1, we defined this operational problem. In Deliverables 2 & 3, we engineered 12 Craig Larman Level-5 fully dressed use cases, complete with what-if exception handling, performance metrics, and Cucumber BDD verification."*

---

## 2. Deliverable 1: The Core Foundation (Proposal Recap)

### The Core Problem Statement
* Real-world exposures are driven by weak permissions, lack of visibility, and unmanaged BYOD (Bring Your Own Device) hardware.
* Academic labs have 40+ student machines where installing invasive proprietary agent software is impossible.
* NetShield provides a **transparent, self-hosted, lightweight governance platform** without requiring external cloud dependencies.

### Key Objectives Committed in Deliverable 1:
1. **Single Unified Dashboard:** One console for complete visibility and control.
2. **Automated Discovery:** Subnet discovery via `ProcessBuilder` executing system `arp` and socket scans.
3. **One-Click Governance:** Immediate authorization or isolation of target devices.
4. **Instant Alerts:** Real-time visual notification when unrecognized hardware appears.
5. **Tamper-Evident Audit Trail:** Permanent event logs with search and export capabilities.
6. **Traffic Monitoring (Stretch Goal):** Flagging anomalous bandwidth spikes indicating DDoS or exfiltration.

### Technology Stack:
* **Core Language:** Java 17+ (OOP, multithreading, concurrency)
* **Presentation Layer:** JavaFX (FXML, responsive controls) & Web Captive Portal
* **Persistence:** SQLite via JDBC (WAL mode for zero-lock concurrency)
* **Discovery Engine:** OS `ProcessBuilder` (native ARP cache + non-blocking Java NIO socket channels)
* **Testing & Modeling:** JUnit 5, Cucumber BDD, Eclipse Papyrus UML

---

## 3. Deliverable 2/3: Complete 12 Use Case Catalog

All 12 use cases strictly satisfy Craig Larman's **Elementary Business Process (EBP)** standard (one person, one place, one time, leaving data in a consistent state):

| UC # | Use Case Name | Primary Actor | Stereotype Link | Core Business Purpose |
|:---:|---|---|---|---|
| **UC-01** | **Scan Network Devices** | Network Administrator | Base EBP | Discovers active hosts via ARP; identifies vendor OUI and flags Bit-$b_1$ randomized MACs. |
| **UC-02** | **Isolate Rogue Device** | Network Administrator | `<<extend>>` UC-01 | Quarantines unauthorized hardware via Layer-2 redirection and firewall isolation. |
| **UC-03** | **Authorize Device** | Network Administrator | `<<extend>>` UC-01 | Whitelists verified student/faculty devices and binds hardware to university Roll Numbers. |
| **UC-04** | **Detect Suspicious Activity** | Network Administrator | Base EBP | Continuously monitors traffic; flags volume surges and duplicate MAC/IP ARP spoofing. |
| **UC-05** | **Inspect Security History** | Network Administrator | Base EBP | Reviews chronological event timeline with automated SHA-256 integrity seal checks. |
| **UC-06** | **Generate Security Report** | Network Administrator | `<<extend>>` UC-05 | Compiles compliance reports with summary statistics, exportable to PDF/CSV. |
| **UC-07** | **Claim Device Identity** | User (Student) | Base EBP | Student self-onboarding portal capturing Roll Number, Full Name, and binding to device MAC. |
| **UC-08** | **Record Security Event** | Automated Internal Service | `<<include>>` (shared) | Computes SHA-256 hash-chain block and commits immutable audit record (shared by UC-02, 10, 12). |
| **UC-09** | **Check Connection Quality** | User (Student) | Base EBP | Diagnostic tool measuring latency, packet loss, and inspecting top bandwidth-consuming apps. |
| **UC-10** | **Inspect Device Security** | Network Administrator | `<<extend>>` UC-01 | Active port/channel scanner detecting vulnerable open ports (SMB, Telnet, unencrypted HTTP). |
| **UC-11** | **Send Network Announcement** | Network Administrator | Base EBP | Broadcasts urgent exam alerts, lab closing reminders, or security notices to all screens. |
| **UC-12** | **Restore Internet Access** | Network Administrator | Base EBP | Automated self-healing diagnostic resolving DNS lookup failures by failing over to backup resolvers. |

---

## 4. Actors & Stereotype Architecture (UML Model)

```
                       NETSHIELD ACTOR-SYSTEM BOUNDARY
                       
    +-----------------------+                    +-----------------------+
    | Network Administrator |                    |   OS Network System   |
    |    (Primary Actor)    |                    |   (Secondary Actor)   |
    +-----------+-----------+                    +-----------+-----------+
                │                                            │
                │ initiates                                  │ provides ARP &
                │ UC-01, 02, 03, 04, 05, 06, 10, 11, 12      │ socket probes
                ▼                                            ▼
   ┌──────────────────────────────────────────────────────────────┐
   │                     NETSHIELD SYSTEM                         │
   │                                                              │
   │  UC-01: Scan Devices <───<<extend>>─── UC-02: Isolate Rogue  │
   │                      <───<<extend>>─── UC-03: Authorize      │
   │                      <───<<extend>>─── UC-10: Inspect Sec    │
   │                                                              │
   │  UC-02, UC-10, UC-12 ───<<include>>──> UC-08: Record Event  │
   │                                        (Hash-Chain Service)  │
   │                                                              │
   │  UC-05: Inspect History <─<<extend>>── UC-06: Gen Report     │
   │                                                              │
   │  UC-07: Claim Identity (Captive Portal)                      │
   │  UC-09: Check Connection Quality (Self-Diagnostics)          │
   └──────────────────────────────────────────────────────────────┘
                ▲
                │ initiates
                │ UC-07, UC-09
    +-----------+-----------+
    |         User          |
    |   (Student / BYOD)    |
    +-----------------------+
```

### The 2 Stereotype Defense Rules (Guaranteed Exam Questions):
1. **Why is `Record Security Event` an `<<include>>`?**
   * *Answer:* Because immutable logging is **unconditionally executed** across multiple distinct base use cases (`Isolate Rogue Device`, `Inspect Device Security`, `Restore Internet Access`). Factoring it into a shared subroutine eliminates duplication.
2. **Why are `Isolate`, `Authorize`, and `Inspect` modeled as `<<extend>>`?**
   * *Answer:* Because during a network scan (`UC-01`), isolating or whitelisting a device is **conditional and optional**. An admin only isolates a device *if* an unauthorized rogue MAC is found at the extension point. The base scanning workflow can complete without isolation.

---

## 5. The 4-Tier Clean Architecture Defense

When the instructor asks: *"How is your code structured?"* or *"Where does the business logic live?"*, recite this 4-tier model:

```
┌─────────────────────────────────────────────────────────────────────────┐
│ 1. PRESENTATION TIER (JavaFX Cockpit & Web Captive Portal)              │
│    • Labeled text fields, Action Buttons, TableViews, Status Badges     │
│    • Strictly decoupled: ZERO business logic or SQL queries in UI!      │
├─────────────────────────────────────────────────────────────────────────┤
│ 2. APPLICATION / CONTROLLER TIER (GRASP Controllers)                    │
│    • NetShieldController, ScanManager, QuarantineCoordinator            │
│    • Manages background worker threads and handles SSD system events    │
├─────────────────────────────────────────────────────────────────────────┤
│ 3. DOMAIN & SENTINEL ENGINE TIER (Pure Business Models)                 │
│    • MacClassifier (Bit-b1 IEEE check), JitterEngine, HashChainService  │
│    • Independent of UI framework and database engine                    │
├─────────────────────────────────────────────────────────────────────────┤
│ 4. INFRASTRUCTURE & DATA PERSISTENCE TIER                               │
│    • SQLite JDBC (WAL Mode), ProcessBuilder ARP scanner, SocketChannels │
│    • Manages persistent device profiles and immutable audit records     │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 6. Domain Model & SSD Mapping (Connecting to Exam Concepts)

### The Description Pattern in NetShield:
* **Physical Item Class:** `NetworkDevice` (`macAddress`, `currentIp`, `hostname`, `discoveryTimestamp`).
* **Description Class:** `DeviceSecurityProfile` (`vendorOUI`, `isRandomizedMac`, `assignedVlan`, `policyTier`).
* **Multiplicity:** `DeviceSecurityProfile (1) <--- describes --- (0..*) NetworkDevice`.
* *Justification:* 100 student laptops share the exact same Intel Wi-Fi chip and policy rules. Deleting an active device session does not destroy the organization's security profile.

### Core System Sequence Diagram: `UC-02 Isolate Rogue Device`
```
:NetworkAdmin                                                          :NetShieldSystem
   │                                                                          │
   │ 1. selectTargetDevice(targetMAC)                                         │
   ├─────────────────────────────────────────────────────────────────────────>│
   │                                                                          │
   │    deviceDetails, securityRiskRating                                     │
   │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -┤
   │                                                                          │
   │ 2. applyQuarantine(targetMAC, isolationMode, quarantineReason)           │
   ├─────────────────────────────────────────────────────────────────────────>│
   │                                                                          │
   │    quarantineTicketID, auditHash, isolationStatus                        │
   │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -┤
   │                                                                          │
```

---

## 7. Step-by-Step Live Demo Execution Script

During the demo, execute this **3-minute walkthrough**:

### Minute 1: Discovery & Identity Classification (UC-01 & UC-07)
1. **Launch the Application:** Show the JavaFX dashboard. Point out the clean layout: summary metric cards at top, active device table in center, security log at bottom.
2. **Trigger Scan (`UC-01`):** Click `[ Run Subnet Scan ]`.
   * *Speak:* *"The system uses ProcessBuilder to query the local OS ARP table and sends ICMP/UDP echo packets across the /24 subnet in under 5 seconds."*
3. **Show MAC Randomization Tagging:** Point to a mobile device with a randomized MAC.
   * *Speak:* *"Notice the yellow warning badge 'Randomized MAC'. NetShield inspects Bit-b1 of the first octet. If the locally administered bit is set, the student is using private MAC evasion."*

### Minute 2: Rogue Device Isolation & Hash Chaining (UC-02 & UC-08)
1. **Isolate an Unknown Host (`UC-02`):** Select an unrecognized device and click `[ Isolate Rogue ]`.
2. **Confirm Isolation:** Select `Redirect to Captive Portal`.
   * *Speak:* *"This triggers UC-02. Status immediately flips to ISOLATED. At the same time, UC-08 is invoked via <<include>>."*
3. **Show Immutable Hash Chain (`UC-05`):** Navigate to the `Audit History` tab.
   * *Speak:* *"Notice the cryptographic hash column. Every record stores `SHA-256(previousHash + eventData)`. If an attacker opens the SQLite database file and edits an IP address, the entire chain breaks and displays a red tamper alert."*

### Minute 3: Self-Healing & Reporting (UC-12 & UC-06)
1. **Show Self-Healing Internet Diagnostic (`UC-12`):** Click `[ Diagnose Connection ]`.
   * *Speak:* *"If internet access fails during a lab exam, NetShield checks gateway ping vs DNS resolution. If DNS is unresponsive, it automatically fails over to backup resolvers."*
2. **Generate Formal PDF Audit Report (`UC-06`):** Click `[ Export Compliance Report ]`.
   * *Speak:* *"It compiles an official, executive-ready report complete with incident timestamps, verification seals, and university branding."*

---

## 8. The "Grill-Me" Examiner Q&A Defense Matrix

| Potential Examiner Question | The 100% Lethal Defense Answer |
|---|---|
| **"Why did you use `<<extend>>` between Scan Devices and Isolate Rogue Device?"** | *"Because a network scan represents a complete, standalone EBP. An administrator does NOT isolate devices on every scan; isolation is conditional and only occurs at the extension point when an unauthorized or rogue MAC is discovered."* |
| **"Why is the system lifeline in your SSD labeled `:System` instead of `:Database` or `:Controller`?"** | *"According to Craig Larman Chapter 10, an SSD treats the system as a single black box at the system boundary. Showing internal software classes in an SSD is a formal UML violation; internal classes belong to Chapter 15 Design Sequence Diagrams."* |
| **"What prevents a student from changing their MAC address to bypass quarantine?"** | *"Modern mobile devices randomize MACs, which NetShield flags via Bit-b1. When a randomized MAC is detected, it is placed in Soft Quarantine and redirected to the UC-07 captive onboarding portal, requiring student Roll Number authentication before network access is granted."* |
| **"How do you ensure audit logs cannot be forged by someone with SQLite access?"** | *"Every security event in UC-08 is cryptographically sealed using a blockchain-style hash chain: `H_n = SHA-256(H_{n-1} + Timestamp + DeviceMAC + Action)`. Modifying a single character in a past record invalidates all subsequent verification seals."* |
| **"Why did you not show buttons or screen clicks in your use case or SSD?"** | *"Craig Larman Chapter 6 & 10 dictates that requirements and SSDs must be written at the Essential (abstract) level of user intention. UI mechanics like 'click button' or 'type in textfield' are presentation details that belong to implementation, not analysis."* |
| **"What is the difference between your Primary and Secondary actors?"** | *"The Network Administrator is the Primary Actor because they initiate the use case to accomplish a conscious goal. The OS Network System is a Supporting/Secondary Actor because it provides external system services (ARP tables, network sockets) requested by NetShield."* |

---

*Compiled for Ahmad Ali Shah (25i-0817) | FAST School of Computing | CS-3004 Software Design & Architecture*
