# NetShield: Local Area Network Governance & Anomaly Sentinel

![Java](https://img.shields.io/badge/Language-Java%2021-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![JavaFX](https://img.shields.io/badge/GUI-JavaFX%2021-FF4081?style=for-the-badge)
![SQLite](https://img.shields.io/badge/Storage-SQLite%203%20(JDBC)-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Course](https://img.shields.io/badge/Course-CS--3004%20SDA%20(Sec%20E)-0284c7?style=for-the-badge)
![Institution](https://img.shields.io/badge/Institution-FAST%20NUCES%20Islamabad-0f172a?style=for-the-badge)

**NetShield** is an agentless, self-hosted desktop application for local area network access management, passive hardware device discovery, rogue endpoint containment, performance diagnostics, and cryptographic audit governance. 

Engineered specifically for university computer laboratories and private organizational subnets, NetShield eliminates reliance on opaque third-party cloud services or complex router firmware configurations by providing network proctors and system operators with a high-fidelity **JavaFX Cockpit**.

---

## 👥 Scrum Team & Academic Metadata

- **Institution:** FAST National University of Computer and Emerging Sciences, Islamabad Campus
- **Department:** Department of Computer Science
- **Course:** Software Design and Architecture (CS-3004), Section E
- **Deliverable:** Deliverable 3 — Complete Use Case Model & Agile Scrum Backlog
- **Team Members:**
  - **Ahmad Ali Shah** (`25i-0817`) · *Product Owner, Lead Architect & QA Manager*
  - **Muhammad Osaid Zahid** (`25i-0576`) · *Scrum Master, Lead Developer & UI Designer*

---

## 🚀 Key Engineering Highlights

1. **Continuous Agentless Discovery (`UC-01`):** Discovers all active subnet hosts in under 5 seconds via asynchronous parallel ICMP/UDP echo sweeps and local Layer-2 OS ARP cache harvesting without requiring client agents.
2. **Hardware Identity Resolution & Smart Device Profiling (`UC-03`):** Evaluates Bit-1 of the first MAC octet (`(octet[0] & 0x02) != 0`) to classify endpoints into **Physical Factory Hardware** vs. **Locally Administered / Randomized Addresses**. Decodes ambiguous hostnames (like `ESP_4920` or `Unknown-01`) via OUI heuristics and provides a full hardware profile inspection modal.
3. **Active Rogue Quarantine & Evidence-Based Dispute Verification (`UC-02`, `UC-07B`):** Isolates rogue nodes at Layer-2. Quarantined students accessing the network are intercepted by an embedded captive portal where they can dispute the ban. **If remediation proof fails (e.g. illegal open SMB share on port 445 is still active), the appeal is immediately rejected, escalated to strict Layer-2 blacklist, and flagged as fraudulent.**
4. **Multi-Tier Latency Diagnostics with Process Attribution (`UC-09`):** Measures Wi-Fi ping, statistical jitter (σ), and packet loss. Dissects whether lag stems from local Wi-Fi, upstream ISP buffer bloat, or specific local processes hogging sockets (via Java 9+ `ProcessHandle` and OS socket tables).
5. **Deep Exposed Port Auditing (`UC-10`):** Rapid, non-blocking socket sweeps (ports 21, 22, 23, 80, 443, 445, 3389) detecting dangerous cleartext services and unauthenticated network shares.
6. **In-Band Subnet Broadcasting (`UC-11`):** Dispatches instant exam advisories, quarantine notices, and maintenance alerts across the subnet via UDP broadcast (`255.255.255.255:45454`) and embedded Server-Sent Events (SSE).
7. **Tamper-Evident SHA-256 Audit Ledger (`UC-05`, `UC-08`):** Implements cryptographic hash chaining:  
   `Hash[n] = SHA-256(BlockID[n] || Timestamp[n] || EventType[n] || Actor[n] || Payload[n] || Hash[n-1])`  
   Guarantees mathematically verifiable, non-repudiable audit trails for all security actions.
8. **Multi-Hop Internet Uplink Diagnostics & Automated Self-Healing (`UC-12`):** Directly resolves the widespread *"Connected without Internet"* failure across shared and institutional Wi-Fi via a 4-hop probe (NIC $\rightarrow$ Gateway $\rightarrow$ DNS $\rightarrow$ WAN). Beyond diagnosis, NetShield executes **automated self-healing remediation** (NetPrints Change Trees: auto-switch DNS to 1.1.1.1, auto-renew DHCP socket leases, bypass RFC 8952 captive portal HSTS traps, or shift to backup tethering).

---

## 🏛️ System Architecture

NetShield is structured according to **Clean Layered Architecture (Domain-Driven Design)**:

```mermaid
flowchart TB
    subgraph Presentation["Presentation Layer (JavaFX Cockpit)"]
        UI_Dash["Admin Dashboard Cockpit"]
        UI_Dev["Device Inspector & Port Modal"]
        UI_Diag["Diagnostic LineChart & Heatmap"]
        UI_Audit["Tamper-Evident Ledger View"]
        UI_Portal["Student Captive Onboarding Portal"]
    end

    subgraph Controllers["Application & Orchestration Layer"]
        C_Gov["Device Governance Controller"]
        C_Diag["Performance Diagnostic Service"]
        C_Audit["Audit Ledger Orchestrator"]
        C_Appeal["Quarantine Appeal Verification Coordinator"]
    end

    subgraph Domain["Domain & Sentinel Engine"]
        E_Scan["ArpScanEngine & virtual threads"]
        E_Class["MacAddressClassifier - Bit-1 OUI"]
        E_Port["PortAuditor - Non-blocking SocketChannels"]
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

## 📊 Complete Use Case Model (12 Primary UCs + UC-07B Appeal Lifecycle)

![NetShield Deliverable 3 UML Use Case Diagram](diagrams/NetShield_Deliverable3_Use_Case_Diagram.png)

### Use Case Summary Table

| ID | Use Case Name | Primary Actor | Flow Nature | Key Purpose & Business Benefit |
| :---: | :--- | :--- | :---: | :--- |
| **UC-01** | **Scan Network Devices** | Network Administrator | Base EBP | Asynchronous sweep of subnet; harvests Layer-2 ARP cache and classifies MAC addresses. |
| **UC-02** | **Quarantine Rogue Device** | Network Administrator | Extends `UC-01` | Isolates unrecognized or malicious endpoints at Layer-2 via gateway redirect. |
| **UC-03** | **Profile and Authorize Device** | Network Administrator | Extends `UC-01` | Smart device recognition (resolving cryptic names) & full info inspection modal + whitelist binding. |
| **UC-04** | **Monitor Subnet Traffic** | Administrator & OS System | Base Sentinel | Background telemetry tracking packet velocity, volume anomalies, and ARP spoofing churn. |
| **UC-05** | **Inspect Audit Ledger** | Network Administrator | Base Auditor | Cryptographically validates SHA-256 hash chains across historic security blocks. |
| **UC-06** | **Export Compliance Report** | Network Administrator | Extends `UC-05` | Generates signed CSV/PDF audit evidence reports for departmental compliance. |
| **UC-07** | **Claim Device Identity** | User (Student / Lab Member)| Primary User | Self-service web portal allowing students to bind their Roll Number and device nickname. |
| **UC-07B**| **Appeal Device Quarantine** | User (Quarantined Student) | Extends `UC-02` | **Allows banned users to dispute quarantine and submit remediation proof. If proof fails, triggers strict blacklist and proctor fraud escalation.** |
| **UC-08** | **Log Audit Event** | Security Kernel | `<<include>>` | Reusable subfunction appending tamper-evident SHA-256 chained blocks to SQLite. |
| **UC-09** | **Diagnose Network Performance**| User & Administrator | Primary Goal | Measures Wi-Fi ping, jitter, and packet loss while isolating culprit application processes. |
| **UC-10** | **Audit Exposed Ports** | Network Administrator | Extends `UC-01` | Probes suspicious hosts for unencrypted Telnet 23, FTP 21, SMB 445, or plaintext HTTP. |
| **UC-11** | **Broadcast Subnet Notice** | Network Administrator | Base Admin | Pushes urgent broadcast advisories (e.g. exam start, maintenance) via UDP + Web SSE. |
| **UC-12** | **Diagnose and Remediate Internet Uplink** | Administrator & User | Base Goal | 4-hop trace (NIC -> Gateway -> DNS -> WAN) with automated self-healing cures (DNS auto-shift, lease renew, RFC 8952 captive launch). |

---

## 🔄 Sequence: Quarantine Dispute & Evidence Verification (`UC-07B`)

```mermaid
sequenceDiagram
    autonumber
    actor Student as Quarantined Student [25i-0817]
    participant Portal as NetShield Captive Portal
    participant Engine as NetShield Sentinel Engine
    participant OS as OS Sockets / Port Auditor
    participant Ledger as SHA-256 Audit Ledger [UC-08]
    actor Proctor as IT Proctor Dashboard

    Student->>Portal: Intercepted by Captive Portal [Status: QUARANTINED]
    Student->>Portal: Submits Remediation Appeal [Roll No 25i-0817]
    Portal->>Engine: Dispatches Appeal Verification Request
    Engine->>OS: Runs automated non-blocking probe against Student IP:445
    
    alt Proof Succeeds - Port 445 Closed and Traffic Normal
        OS-->>Engine: Socket Connection Refused [Service Closed]
        Engine->>Engine: Transition State: QUARANTINED to AUTHORIZED
        Engine->>Ledger: include UC-08: Log Audit Event [APPEAL_APPROVED]
        Engine-->>Portal: Render Access Restored
        Portal-->>Student: Full Network Access Granted
    else Proof Fails - Illegal Share Still Active or Sockets Open
        OS-->>Engine: Socket Connection Established [Port 445 STILL OPEN]
        Engine->>Engine: Escalate State: SOFT_QUARANTINE to STRICT_BLACKLIST
        Engine->>Ledger: include UC-08: Log Audit Event [FRAUDULENT_APPEAL_REJECTED]
        Engine->>Proctor: Trigger Academic Integrity Violation Banner
        Engine-->>Portal: Render Appeal Rejected
        Portal-->>Student: Banned for 60 Mins - Incident Dispatched to Proctor
    end
```

---

## 📁 Repository Structure

```
.
├── README.md                                    # Master project documentation
├── NetShield-Unified-Flows-and-What-If-Scenarios.md # Complete operational flows with all "What-If" exception branches
├── NetShield-Master-Feature-Catalog.md          # Complete 122-feature encyclopedia mapped to 12 Use Cases
├── Project-Backlog.md                           # Formal Agile / Scrum Product Backlog (SDA syllabus)
├── NetShield-Diagrams.md                        # Complete suite of native GitHub Mermaid diagrams
├── NetShield-UML-and-Features.md                # In-depth architectural & software engineering guide
├── NetShield-Sprint-Checklist.md                # Sprint-by-sprint team execution checklist
├── diagrams/
│   ├── NetShield_Deliverable3_Use_Case_Diagram.png   # 260 DPI pristine use case diagram
│   └── NetShield_Deliverable3_Diagram.drawio.xml    # Diagrams.net (draw.io) source modeling file
└── specifications/
    ├── NetShield_Deliverable3_Complete_12_UseCases.md # Master 12 use cases (two-column slide format)
    └── Individual_Use_Cases/                        # Individual markdown files for all use cases (UC-01 to UC-12 + UC-07B)
```

---

## 🛠️ Technology Stack & Requirements

- **JDK Version:** OpenJDK 21 (LTS) or OpenJDK 17
- **GUI Framework:** OpenJFX 21
- **Database Engine:** SQLite 3 via `org.sqlite.JDBC` (WAL mode enabled)
- **Networking:** Standard `java.net`, `java.nio.channels.SocketChannel`, `com.sun.net.httpserver.HttpServer`
- **Cryptography:** `java.security.MessageDigest` (SHA-256), `javax.crypto.Cipher` (AES-256-GCM)
