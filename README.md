<p align="center">
  <img src="./NetShield_Logo.svg" alt="NetShield Logo" width="440"/>
</p>

# NetShield: Local Area Network Governance & Anomaly Sentinel

![Java](https://img.shields.io/badge/Language-Java%2021-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![JavaFX](https://img.shields.io/badge/GUI-JavaFX%2021-FF4081?style=for-the-badge)
![SQLite](https://img.shields.io/badge/Storage-SQLite%203%20(JDBC)-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Course](https://img.shields.io/badge/Course-CS--3004%20SDA%20(Sec%20E)-0284c7?style=for-the-badge)
![Institution](https://img.shields.io/badge/Institution-FAST%20NUCES%20Islamabad-0f172a?style=for-the-badge)

**NetShield** is an agentless, self-hosted desktop application for local area network access management, passive hardware device discovery, rogue endpoint containment, performance diagnostics, and cryptographic audit governance.

Engineered specifically for university computer laboratories and private organizational subnets, NetShield eliminates reliance on opaque third-party cloud services or complex router firmware configurations by providing network administrators and system operators with a unified desktop governance cockpit and embedded onboarding portal.

---

## 👥 Scrum Team & Academic Metadata

- **Institution:** FAST National University of Computer and Emerging Sciences, Islamabad Campus
- **Department:** Department of Computer Science
- **Course:** Software Design and Architecture (CS-3004), Section E
- **Instructor:** Dr. Javaria Imtiaz
- **Deliverables Included:**
  - **Deliverable 1 & 2:** Problem Formulation, Empirical Research Backlog & Agile Scrum Product Backlog
  - **Deliverable 3:** Complete 12-Use-Case Model, High-Resolution UML Diagram & Fully Dressed Specifications ([`Deliverable3_NetShield_Master.pdf`](Deliverable3_NetShield_Master.pdf))
  - **Deliverable 4:** Conceptual Domain Models & Black-Box System Sequence Diagrams ([`domain_models/`](domain_models/README.md))
- **Team Members:**
  - **Ahmad Ali Shah** (`25i-0817`) · *Product Owner, Lead Architect & QA Manager*
  - **Muhammad Osaid Zahid** (`25i-0576`) · *Scrum Master, Lead Developer & UI Designer*

---

## 🚀 Key Engineering Highlights

1. **Continuous Agentless Discovery (`UC-01`):** Discovers all active subnet hosts in under 5 seconds via asynchronous parallel ICMP/UDP echo sweeps and local Layer-2 OS ARP cache harvesting without requiring client agents.
2. **Hardware Identity Resolution & Smart Device Authorization (`UC-03`):** Evaluates Bit-1 of the first MAC octet (`(octet[0] & 0x02) != 0`) to classify endpoints into **Physical Factory Hardware** vs. **Locally Administered / Randomized Addresses**, binding verified endpoints to institutional identities.
3. **Active Rogue Isolation & Evidence-Based Dispute Verification (`UC-02`, `UC-07`):** Isolates rogue nodes at Layer-2. Quarantined students accessing the network are intercepted by an embedded captive portal where they can submit identity claims or dispute isolation. If remediation proof fails (e.g., an unauthorized share on port 445 remains active), the appeal is rejected, escalated to a strict Layer-2 blacklist, and recorded in the audit ledger.
4. **Real-Time Traffic Anomaly Sentinel (`UC-04`):** Continuous 1 Hz socket telemetry computes a moving 3-Sigma Gaussian baseline ($X_t > \mu + 3\sigma$) to detect ARP poisoning and packet floods automatically.
5. **Tamper-Evident SHA-256 Audit Ledger & Reporting (`UC-05`, `UC-06`, `UC-08`):** Implements cryptographic forward hash chaining (`Hash[n] = SHA-256(BlockID[n] || Timestamp[n] || EventType[n] || Actor[n] || Payload[n] || Hash[n-1])`) for non-repudiable security history and sealed PDF/CSV compliance reports.
6. **Multi-Tier Connection Quality Diagnostics (`UC-09`):** Measures local router ping, upstream WAN latency, statistical jitter ($\sigma$), and packet loss while attributing bandwidth consumption to local OS processes.
7. **Deep Device Security Inspection (`UC-10`):** Non-blocking socket sweeps across high-risk communication channels (21, 22, 23, 80, 443, 445, 3389) to detect exposed cleartext services.
8. **In-Band Network Announcements (`UC-11`):** Dispatches instant exam notices and urgent advisories across the subnet via UDP broadcast (`255.255.255.255:45454`) and embedded Server-Sent Events (SSE).
9. **Automated Uplink Diagnosis & Self-Healing Recovery (`UC-12`):** Resolves *"Connected without Internet"* failures via a 4-hop probe (NIC $\rightarrow$ Local Router $\rightarrow$ DNS $\rightarrow$ WAN) with automated fallback remediation and encrypted database snapshot protection.

---

## 🏛️ System Architecture

NetShield is structured according to **Clean Layered Architecture (Domain-Driven Design)**:

```mermaid
flowchart TB
    subgraph Presentation["Presentation Layer - Desktop Cockpit & Web Portal"]
        UI_Dash["Admin Dashboard Cockpit"]
        UI_Dev["Device Inspector & Security Modal"]
        UI_Diag["Connection Quality Chart & Heatmap"]
        UI_Audit["Tamper-Evident Security History View"]
        UI_Portal["Student Captive Onboarding Portal"]
    end

    subgraph Controllers["Application & Orchestration Layer"]
        C_Gov["Device Governance Controller"]
        C_Diag["Performance Diagnostic Service"]
        C_Audit["Audit Ledger Orchestrator"]
        C_Heal["Uplink Self-Healing Coordinator"]
    end

    subgraph Domain["Domain & Sentinel Engine"]
        E_Scan["ArpScanEngine - Virtual Threads"]
        E_Class["MacAddressClassifier - Bit-1 OUI"]
        E_Port["SecurityInspector - Non-Blocking Sockets"]
        E_Jitter["LatencyJitterEngine - Variance Calculator"]
        E_Socket["ProcessSocketAttributor - ProcessHandle API"]
        E_Hash["CryptographicHashChainKernel - SHA-256"]
    end

    subgraph Infrastructure["Infrastructure & Persistence Layer"]
        I_SQL[("SQLite Database via JDBC WAL Mode")]
        I_OS["ProcessBuilder OS Bridge - arp, ss, netstat"]
        I_HTTP["Embedded Java HttpServer - Portal & SSE"]
        I_UDP["UdpDatagramSocket Broadcast Engine"]
        I_Crypt["AesGcmCipherEngine - PBKDF2"]
    end

    Presentation --> Controllers
    Controllers --> Domain
    Domain --> Infrastructure
```

---

## 📊 Official Deliverable 3 Use Case Model (12 Canonical Use Cases)

<p align="center">
  <img src="diagrams/NetShield_Crisp_Diagram.png" alt="NetShield Deliverable 3 Official Use Case Diagram" width="760"/>
</p>

### Canonical 12 Use Case Summary & Traceability Matrix

| ID | Official Deliverable 3 Use Case Name | Primary Actor | Secondary / Internal | UML Relationship | Deliverable 3 Spec | Deliverable 4 Domain Model & SSD |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: |
| **UC-01** | **Scan Network Devices** | Network Administrator | OS Network System | Base EBP | [`Scan_Network_Devices_Done.md`](specifications/done/Scan_Network_Devices_Done.md) | [`UC1_DOMAINMODEL_1.md`](domain_models/UC1_DOMAINMODEL_1.md) |
| **UC-02** | **Isolate Rogue Device** | Network Administrator | None | `<<extend>>` UC-01<br>`<<include>>` UC-08 | [`Isolate_Rogue_Device_Done.md`](specifications/done/Isolate_Rogue_Device_Done.md) | [`UC2_DOMAINMODEL_2.md`](domain_models/UC2_DOMAINMODEL_2.md) |
| **UC-03** | **Authorize Device** | Network Administrator | None | `<<extend>>` UC-01 | [`Authorize_Device_Done.md`](specifications/done/Authorize_Device_Done.md) | [`UC3_DOMAINMODEL_3.md`](domain_models/UC3_DOMAINMODEL_3.md) |
| **UC-04** | **Detect Suspicious Activity** | Network Administrator | OS Network System | Base Sentinel EBP | [`Detect_Suspicious_Activity_Done.md`](specifications/done/Detect_Suspicious_Activity_Done.md) | [`UC4_DOMAINMODEL_4.md`](domain_models/UC4_DOMAINMODEL_4.md) |
| **UC-05** | **Inspect Security History** | Network Administrator | None | Base Auditor EBP | [`Inspect_Security_History_Done.md`](specifications/done/Inspect_Security_History_Done.md) | [`UC5_DOMAINMODEL_5.md`](domain_models/UC5_DOMAINMODEL_5.md) |
| **UC-06** | **Generate Security Report** | Network Administrator | None | `<<extend>>` UC-05 | [`Generate_Security_Report_Done.md`](specifications/done/Generate_Security_Report_Done.md) | [`UC6_DOMAINMODEL_6.md`](domain_models/UC6_DOMAINMODEL_6.md) |
| **UC-07** | **Claim Device Identity** | User (Student / Faculty) | None | Primary User EBP | [`Claim_Device_Identity_Done.md`](specifications/done/Claim_Device_Identity_Done.md) | [`UC7_DOMAINMODEL_7.md`](domain_models/UC7_DOMAINMODEL_7.md) |
| **UC-08** | **Record Security Event** | None (Automated Service) | Security Kernel | `<<include>>` by UC-02, UC-10, UC-12 | [`Record_Security_Event_Done.md`](specifications/done/Record_Security_Event_Done.md) | [`UC8_DOMAINMODEL_8.md`](domain_models/UC8_DOMAINMODEL_8.md) |
| **UC-09** | **Check Connection Quality** | User (Student / Faculty) | None | Primary User EBP | [`Check_Connection_Quality_Done.md`](specifications/done/Check_Connection_Quality_Done.md) | [`UC9_DOMAINMODEL_9.md`](domain_models/UC9_DOMAINMODEL_9.md) |
| **UC-10** | **Inspect Device Security** | Network Administrator | OS Network System | `<<extend>>` UC-01<br>`<<include>>` UC-08 | [`Inspect_Device_Security_Done.md`](specifications/done/Inspect_Device_Security_Done.md) | [`UC10_DOMAINMODEL_10.md`](domain_models/UC10_DOMAINMODEL_10.md) |
| **UC-11** | **Send Network Announcement** | Network Administrator | None | Base Admin EBP | [`Send_Network_Announcement_Done.md`](specifications/done/Send_Network_Announcement_Done.md) | [`UC11_DOMAINMODEL_11.md`](domain_models/UC11_DOMAINMODEL_11.md) |
| **UC-12** | **Restore Internet Access** | Network Administrator & User | OS Network System | `<<include>>` UC-08 | [`Restore_Internet_Access_Done.md`](specifications/done/Restore_Internet_Access_Done.md) | [`UC12_DOMAINMODEL_12.md`](domain_models/UC12_DOMAINMODEL_12.md) |

---

## 🔄 Sequence: Automated Isolation Dispute & Physical Ground-Truth Verification

```mermaid
sequenceDiagram
    autonumber
    actor Student as "Quarantined Student (25i-0817)"
    participant Portal as "NetShield Captive Portal"
    participant Engine as "NetShield Sentinel Engine"
    participant OS as "OS Network System"
    participant Ledger as "SHA-256 Audit Ledger (UC-08)"
    actor Proctor as "Network Administrator"

    Student->>Portal: Intercepted by Captive Portal (Status: ISOLATED)
    Student->>Portal: Submits Remediation Appeal (Roll No 25i-0817)
    Portal->>Engine: Dispatches Appeal Verification Request
    Engine->>OS: Runs automated non-blocking probe against Student IP port 445

    alt Proof Succeeds - Port 445 Closed and Traffic Normal
        OS-->>Engine: Socket Connection Refused (Service Closed)
        Engine->>Engine: Transition State from ISOLATED to AUTHORIZED
        Engine->>Ledger: include UC-08 Record Security Event (APPEAL_APPROVED)
        Engine-->>Portal: Render Access Restored
        Portal-->>Student: Full Network Access Granted
    else Proof Fails - Unauthorized Share Still Active
        OS-->>Engine: Socket Connection Established (Port 445 Still Open)
        Engine->>Engine: Escalate State from SOFT_ISOLATION to STRICT_BLACKLIST
        Engine->>Ledger: include UC-08 Record Security Event (FRAUDULENT_APPEAL_REJECTED)
        Engine->>Proctor: Trigger Academic Integrity Violation Alert
        Engine-->>Portal: Render Appeal Rejected
        Portal-->>Student: Access Locked for 60 Mins - Incident Reported to Administrator
    end
```

---

## 📁 Repository Structure

```text
.
├── NetShield_Logo.svg                                 # Animated vector brand emblem (dark/light adaptive)
├── README.md                                          # Master project overview & traceability index
├── Deliverable3_NetShield_Master.pdf                  # Official 27-page compiled Deliverable 3 report
├── Deliverable3_NetShield_Master.tex                  # Master LaTeX source for Deliverable 3
├── i250817_i250576_E_Deliverable3.pdf                 # Official submission PDF copy
├── NETSHIELD_MASTER_DELIVERABLE_REFERENCE.md          # Canonical design tokens, rubric checklist & 12 UC reference
├── NETSHIELD_DEMO_MASTER_PREPARATION_GUIDE.md         # Complete viva & demo preparation guide
├── Project-Backlog.md                                 # Agile Scrum Product Backlog, DoD & Sprint plan
├── NetShield-Diagrams.md                              # Complete suite of Mermaid architectural & behavioral diagrams
├── NetShield-UML-and-Features.md                      # Craig Larman 3-Test evaluation & Java technical proofs
├── NetShield-Master-Feature-Catalog.md                # Granular catalog of 120+ capabilities across 12 UCs
├── NetShield-Unified-Flows-and-What-If-Scenarios.md   # Operational flows & defensive "What-If" edge cases
├── NetShield-Sprint-Checklist.md                      # Sprint-by-sprint engineering checklist
├── diagrams/
│   ├── NetShield_Crisp_Diagram.png                    # High-resolution 300 DPI official Deliverable 3 Use Case Diagram
│   ├── NetShield_Vector_Diagram.pdf                   # Vector PDF of the Deliverable 3 Use Case Diagram
│   ├── NetShield_Deliverable3_Use_Case_Diagram.png    # Synchronized copy of the official Deliverable 3 diagram
│   └── NetShield_Deliverable3_Diagram.drawio.xml      # Editable Draw.io XML diagram source
├── domain_models/
│   ├── README.md                                      # Deliverable 4 Domain Model & SSD master navigation index
│   ├── NETSHIELD_MASTER_DOMAIN_SSD_DOSSIER.md         # Consolidated Craig Larman Ch. 9 & 10 domain dossier
│   └── UC1_DOMAINMODEL_1.md ... UC12_DOMAINMODEL_12.md# Individual Domain Models, Flowcharts & SSDs for UC-01 to UC-12
├── specifications/
│   ├── done/                                          # Finalized Deliverable 3 black-box Use Case specifications (12 UCs)
│   ├── NetShield_Deliverable3_Complete_12_UseCases.md # Consolidated two-column Use Case specification document
│   └── UC_01_Scan_Network_Devices.md ... UC_12_*.md   # Individual Use Case specification files
└── resruch Backlog/
    ├── NETSHIELD_ACADEMIC_RESEARCH_PAPER.md           # Empirical literature synthesis (9 peer-reviewed papers)
    ├── NETSHIELD_PROBLEM_STATEMENT_AND_FEATURE_MAPPING.md # Core operational blindspots & feature mapping
    ├── NETSHIELD_NICHE_AND_FEATURES_REPORT.pdf        # Deliverable 1 & 2 research report PDF
    ├── NETSHIELD_GOOGLE_FORM_SURVEY.md                # Campus user survey & validation findings
    └── Images_Backlog/                                # Extracted research figures & benchmark tables
```

---

## 🛠️ Technology Stack & Requirements

- **JDK Version:** OpenJDK 21 (LTS) or OpenJDK 17
- **Desktop Interface:** OpenJFX 21
- **Database Engine:** SQLite 3 via `org.sqlite.JDBC` (WAL mode enabled)
- **Networking:** Standard `java.net`, `java.nio.channels.SocketChannel`, `com.sun.net.httpserver.HttpServer`
- **Cryptography:** `java.security.MessageDigest` (SHA-256), `javax.crypto.Cipher` (AES-256-GCM)
