# NetShield: Product Backlog & Scrum Implementation Framework

**Project Title:** NetShield: Local Area Network Governance & Anomaly Sentinel  
**Course:** Software Design and Architecture (CS-3004), Section E  
**Institution:** FAST National University of Computer and Emerging Sciences, Islamabad  
**Scrum Team:**
- **Product Owner / Lead Architect:** Ahmad Ali Shah (`25i-0817`)
- **Scrum Master / Lead Engineer:** Muhammad Osaid Zahid (`25i-0576`)  
**Methodology:** Agile / Scrum Framework (Strictly aligned with FAST NUCES SDA Syllabus)  
**Date:** September 2026  

---

# 1. Scrum Framework Foundation & Commitments

In accordance with the official Scrum Guide and FAST NUCES SDA curriculum, NetShield's software development lifecycle binds each artifact to its mandatory commitment:

| Scrum Artifact | Mandatory Commitment | NetShield Implementation Definition |
| :--- | :--- | :--- |
| **Product Backlog** | **Product Goal** | Deliver an agentless, self-hosted Java desktop application providing continuous Layer-2/Layer-3 LAN visibility, rogue quarantine governance, student onboarding/quarantine appeals, and tamper-evident SHA-256 auditing for university computing labs. |
| **Sprint Backlog** | **Sprint Goal** | The specific, agreed-upon milestone objective selected by the Developers for execution during a 2-week Sprint. |
| **Increment** | **Definition of Done (DoD)** | A fully integrated, tested, and functional JavaFX application build passing all unit tests, static analysis, and cryptographic audit checks, ready for deployment. |

---

# 2. Global Definition of Done (DoD)

A Product Backlog Item (PBI) is marked as **Done** only when:
1. **Unit Test Coverage:** All domain logic and utility classes achieve $\ge 85\%$ branch coverage via JUnit 5.
2. **Static Code Analysis:** Clean compilation with zero compiler warnings and zero SonarQube/Checkstyle critical violations.
3. **Database Integrity:** SQLite schema migrations execute cleanly; foreign keys and indices are enforced.
4. **Cryptographic Validation:** Any state-altering action appends a verified SHA-256 hash-chained block to the audit ledger.
5. **UI Responsiveness:** All network probes run asynchronously on Java background threads (`javafx.concurrent.Task`), maintaining a smooth 60 FPS UI rendering.
6. **Peer Review:** Code reviewed and approved by both team members on GitHub (`Ahmad Ali Shah` & `Muhammad Osaid Zahid`).

---

# 3. Epic Breakdown & Feature Map

```mermaid
graph TD
    EPIC["NetShield Core System"] --> E1["Epic 1: Discovery & Hardware Profiling"]
    EPIC --> E2["Epic 2: Access Governance & Rogue Containment"]
    EPIC --> E3["Epic 3: Client Onboarding & Quarantine Dispute"]
    EPIC --> E4["Epic 4: Sentinel Telemetry & Performance Diagnostics"]
    EPIC --> E5["Epic 5: Administrative Broadcast & Advisory"]
    EPIC --> E6["Epic 6: Tamper-Evident Ledger, Backup & Reporting"]```

---

# 4. Master Product Backlog (Prioritized & Sized)

*Estimation Scale: Fibonacci Story Points (1, 2, 3, 5, 8, 13).*  
*Priority Scale: MoSCoW (Must Have, Should Have, Could Have).*

| PBI ID | Epic | User Story | Mapped Use Case | Est. (SP) | Priority |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **PBI-01** | Epic 1 | **As a** Network Administrator, **I want** to execute an asynchronous subnet sweep, **so that** I can discover all active IP and MAC addresses in the lab within 5 seconds. | `UC-01` | **5** | **Must Have** |
| **PBI-02** | Epic 1 | **As a** Network Administrator, **I want** to classify MAC addresses into Physical vs. Randomized/Private hardware, **so that** I can flag evasive student mobile devices. | `UC-01` | **3** | **Must Have** |
| **PBI-03** | Epic 2 | **As a** Network Administrator, **I want** to isolate rogue or unrecognized devices via Layer-2 gateway redirect, **so that** unauthorized hosts cannot access lab intranet resources. | `UC-02` | **8** | **Must Have** |
| **PBI-04** | Epic 2 | **As a** Network Administrator, **I want** to inspect smart device profiles (resolving cryptic names like ESP_xxxx) and authorize them into the whitelist registry, **so that** legitimate lab workstations and student laptops receive recognized, persistent authorization. | `UC-03` | **3** | **Must Have** |
| **PBI-05** | Epic 2 | **As a** Network Administrator, **I want** to perform a targeted port audit (FTP, SSH, Telnet, HTTP, SMB) on suspicious devices, **so that** I can identify unencrypted services or illegal file shares. | `UC-10` | **5** | **Should Have** |
| **PBI-06** | Epic 3 | **As a** Student / Lab User, **I want** to access a local web onboarding portal on my browser, **so that** I can claim my hardware device by entering my Roll Number and Name. | `UC-07` | **5** | **Must Have** |
| **PBI-07** | Epic 3 | **As a** Quarantined Student, **I want** to dispute an erroneous ban by providing proof of remediation, **so that** I can have my network connectivity restored if the verification succeeds. | `UC-07B` | **8** | **Must Have** |
| **PBI-08** | Epic 3 | **As a** Proctor / System, **I want** to automatically reject an appeal and permanently blacklist a device if re-verification fails (illegal share still open), **so that** cheating or fraudulent claims are blocked. | `UC-07B` | **5** | **Must Have** |
| **PBI-09** | Epic 4 | **As a** Student / Administrator, **I want** to run a multi-tier network diagnostic measuring Wi-Fi ping, jitter, and packet loss, **so that** I can determine whether latency is caused by local Wi-Fi or upstream ISP. | `UC-09` | **5** | **Must Have** |
| **PBI-10** | Epic 4 | **As a** Student / Administrator, **I want** to identify which local application process is consuming high socket bandwidth, **so that** I can terminate the offending process causing network lag. | `UC-09` | **8** | **Should Have** |
| **PBI-11** | Epic 4 | **As a** Network Administrator, **I want** passive background sentinel monitoring for ARP poisoning or traffic floods, **so that** the system alerts me without manual scans. | `UC-04` | **8** | **Should Have** |
| **PBI-12** | Epic 5 | **As a** Network Administrator, **I want** to broadcast in-band network notices (advisories, exam rules, maintenance alerts) across the subnet, **so that** all students receive instant notifications on their portal. | `UC-11` | **5** | **Should Have** |
| **PBI-13** | Epic 6 | **As a** Security Kernel, **I want** to record every state change into an immutable SHA-256 hash-chained ledger, **so that** historical security records cannot be retrospectively altered. | `UC-08` | **5** | **Must Have** |
| **PBI-14** | Epic 6 | **As an** Auditor / Administrator, **I want** to inspect the audit ledger and verify mathematical chain integrity, **so that** I can prove compliance and detect database tampering. | `UC-05` | **3** | **Must Have** |
| **PBI-15** | Epic 6 | **As a** Network Administrator, **I want** to export tamper-evident compliance reports to CSV/PDF, **so that** I can present forensic evidence to the department head. | `UC-06` | **3** | **Should Have** |
| **PBI-16** | Epic 4 | **As a** User / Administrator, **I want** to execute a 4-hop internet uplink diagnostic and automated self-healing remediation (auto-fixing DNS, DHCP leases, and RFC 8952 captive portal traps), **so that** I can instantly solve the issue when 'Wi-Fi is connected but there is no internet' without human intervention. | `UC-12` | **5** | **Must Have** |

---

# 5. Detailed Acceptance Criteria for Critical User Stories

### Story PBI-07 & PBI-08: Dispute Quarantine & Proof Failure Lifecycle (`UC-07B`)
- **Scenario 1: Legitimate Appeal with Successful Proof**
  - **Given** a student laptop (`MAC: 3C:52:82:AA:BB:CC`) is quarantined due to an open illegal SMB share (port 445),
  - **When** the student navigates to `http://netshield.local/quarantine`, fills in Roll Number `25i-0817`, affirms they closed the share, and clicks `Submit Evidence`,
  - **Then** NetShield triggers an automated non-blocking probe against port 445,
  - **And** confirming port 445 is closed, NetShield transitions the device to `AUTHORIZED`, lifts Layer-2 isolation, and commits a SHA-256 audit entry.

- **Scenario 2: Fraudulent Appeal with Proof Failure (Crucial Edge Case)**
  - **Given** a quarantined device submits an appeal claiming remediation,
  - **When** NetShield's automated probe runs and detects port 445 is **STILL OPEN** (or packet flood continues),
  - **Then** the appeal is immediately **REJECTED**,
  - **And** the device status is escalated to `STRICT_BLACKLIST` (all portal access locked for 60 minutes),
  - **And** an immutable security event `QUARANTINE_APPEAL_FRAUD` is logged in the SHA-256 ledger,
  - **And** a high-priority academic violation banner appears on the Administrator desktop cockpit.

---

# 6. Sprint Allocation Plan (Scrum Roadmap)

### Sprint 1: Foundation, Discovery & Tamper-Evident Core
- **Sprint Goal:** Establish the JavaFX application cockpit, SQLite database with SHA-256 chaining, asynchronous ARP subnet scanning, and MAC randomization classification.
- **Included PBIs:** PBI-01, PBI-02, PBI-04, PBI-13, PBI-14.
- **Total Story Points:** 19 SP.
- **Deliverable:** Working desktop application that discovers subnet hosts and logs immutable records.

### Sprint 2: Access Governance, Portal Onboarding & Quarantine Disputes
- **Sprint Goal:** Deliver active rogue device quarantine, embedded student onboarding portal, self-service device identity claims, and automated quarantine appeal verification.
- **Included PBIs:** PBI-03, PBI-05, PBI-06, PBI-07, PBI-08, PBI-15.
- **Total Story Points:** 29 SP.
- **Deliverable:** Functional access control system capable of isolating rogue endpoints, handling student registration, and processing remediation appeals.

### Sprint 3: Performance Sentinel, Diagnostics & System Resiliency
- **Sprint Goal:** Implement continuous traffic anomaly sentinel, multi-tier Wi-Fi ping/jitter diagnostics with OS process attribution, in-band subnet broadcasting, and encrypted backups.
- **Included PBIs:** PBI-09, PBI-10, PBI-11, PBI-12, PBI-16.
- **Total Story Points:** 31 SP.
- **Deliverable:** Enterprise-grade sentinel suite with real-time performance root-cause analysis and disaster recovery.

---

# 7. Software Engineering & Architectural Structure

NetShield is architected using the **Clean Layered Architecture (Domain-Driven Design)**:

```
+------------------------------------------------------------------------+
|                      PRESENTATION LAYER (JavaFX)                       |
|   - AdminCockpitView       - DeviceInspectorModal   - DiagnosticChart  |
|   - SubnetScannerView      - AuditLedgerView        - BroadcastComposer|
+------------------------------------------------------------------------+
                                   |
                                   v
+------------------------------------------------------------------------+
|                     APPLICATION & CONTROLLER LAYER                     |
|   - DeviceGovernanceController   - DiagnosticController                |
|   - SubnetAuditService           - AppealVerificationCoordinator       |
+------------------------------------------------------------------------+
                                   |
                                   v
+------------------------------------------------------------------------+
|                       DOMAIN & SENTINEL ENGINE                         |
|   - ArpScanEngine          - MacAddressClassifier    - AnomalyPipeline |
|   - LatencyJitterEngine    - ProcessSocketAttributor - PortAuditor     |
|   - CryptographicHashChain - Strategy Interfaces (Probe, Alert, Sink)  |
+------------------------------------------------------------------------+
                                   |
                                   v
+------------------------------------------------------------------------+
|                INFRASTRUCTURE & PERSISTENCE LAYER                      |
|   - SQLiteJdbcRepository   - ProcessBuilderOSBridge  - EmbeddedHttpServ|
|   - UdpDatagramBroadcast   - AesGcmCipherEngine      - ArpCacheReader  |
+------------------------------------------------------------------------+
```

### Applied Software Design Patterns:
1. **Strategy Pattern:** For pluggable network probes (`ArpPingProbe`, `UdpEchoProbe`, `SocketPortProbe`).
2. **Observer Pattern:** JavaFX `ObservableList` and `Property` bindings update the UI immediately upon packet detection.
3. **Singleton Pattern:** Manages `DatabaseConnectionManager` and `AuditHashChainKernel` ensuring a single point of truth.
4. **Template Method Pattern:** Encapsulates the multi-step diagnostic sequence (Gateway Probe -> WAN Probe -> Socket Attribution -> Root Cause Scoring).
5. **Chain of Responsibility Pattern:** Powers the `AnomalyPipeline` where incoming traffic flows through successive anomaly filters.
