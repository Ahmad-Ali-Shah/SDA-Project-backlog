<p align="center">
  <a href="https://www.canva.com/d/DDTXvd8Huht7iyq">
    <img src="./NetShield_Logo.svg" alt="NetShield Animated Logo" width="260"/>
  </a>
</p>

<p align="center">
  <a href="./Deliverable4/README.md">
    <img src="./Deliverable4/canva_assets/netshield_retro_hero.svg" alt="NetShield Canva Retro Banner" width="900"/>
  </a>
</p>

<p align="center">
  <a href="./Deliverable4/README.md"><img src="./Deliverable4/canva_assets/canva_folder.svg" alt="System Design Gallery" width="68"/></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://app.diagrams.net/#G1nRwCzrJhfgOZ1Y6eqKLwyh9LTZHH2wgM"><img src="./Deliverable4/canva_assets/canva_pin.svg" alt="Domain Model Editor" width="58"/></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://app.diagrams.net/#G1RvNqpo5HQvuI67l3NtzMoTUfMNSAp3Ib"><img src="./Deliverable4/canva_assets/canva_cursor.svg" alt="System Sequence Diagrams Editor" width="58"/></a>
</p>

# NetShield 1.0: Local Area Network Governance & Anomaly Sentinel

<p align="center">
  <a href="./Deliverable4/README.md"><img src="https://img.shields.io/badge/Architecture%20Gallery-Domain%20Model%20%26%2012%20SSDs-C8FF2E?style=for-the-badge&labelColor=16301B" alt="Architecture Gallery"/></a>
  <a href="https://app.diagrams.net/#G1nRwCzrJhfgOZ1Y6eqKLwyh9LTZHH2wgM"><img src="https://img.shields.io/badge/Draw.io-Interactive%20Domain%20Model-F8B830?style=for-the-badge&labelColor=16301B" alt="Interactive Domain Model"/></a>
  <a href="https://app.diagrams.net/#G1RvNqpo5HQvuI67l3NtzMoTUfMNSAp3Ib"><img src="https://img.shields.io/badge/Draw.io-12%20Sequence%20Diagrams-1700D1?style=for-the-badge&labelColor=16301B" alt="12 Sequence Diagrams"/></a>
  <a href="https://www.canva.com/d/DDTXvd8Huht7iyq"><img src="https://img.shields.io/badge/Canva-Brand%20Identity-00C4CC?style=for-the-badge&logo=canva&logoColor=white" alt="Canva Brand Identity"/></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Language-Java%2021%20(Virtual%20Threads)-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white" alt="Java 21"/>
  <img src="https://img.shields.io/badge/Desktop%20Cockpit-JavaFX%2021-FF4081?style=for-the-badge" alt="JavaFX 21"/>
  <img src="https://img.shields.io/badge/Persistence-SQLite%203%20(WAL%20Mode)-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite 3 WAL"/>
  <img src="https://img.shields.io/badge/Security-SHA--256%20%26%20AES--256--GCM-16301B?style=for-the-badge" alt="Cryptography"/>
</p>

**NetShield 1.0** is an agentless, self-hosted desktop security platform for local area network access governance, passive Layer-2 hardware discovery, rogue endpoint containment, real-time 3-Sigma anomaly detection, multi-tier performance diagnostics, and tamper-evident SHA-256 cryptographic audit logging.

Directly addressing the **Bring Your Own Device (BYOD) campus laboratory governance challenges documented in the UNESCO IITE 2025 SCO ICT in Education Report**, NetShield 1.0 eliminates reliance on expensive enterprise hardware controllers, opaque third-party cloud services, or complex router firmware modifications by uniting a high-performance desktop cockpit (JavaFX 21) with an embedded zero-trust onboarding portal.

---

## 🏛️ Lead Systems Architect & Project Provenance

- **Lead Software Architect & QA Manager:** **Ahmad Ali Shah** (FAST National University of Computer and Emerging Sciences, Department of Computer Science, Islamabad)
- **Co-Architect & UI Designer:** **Muhammad Osaid Zahid**
- **Academic & Industry Grounding:** Software Design and Architecture (CS-3004), Craig Larman UML Standards, UNESCO IITE SCO Digital Infrastructure Framework.
- **Verified Repository:** https://github.com/Ahmad-Ali-Shah/SDA-Project-backlog.git

---

<p align="center">
  <img src="./Deliverable4/canva_assets/banner_overview.svg" alt="Key Engineering Highlights Banner" width="900"/>
</p>

## 🚀 Core Security & Systems Engineering Capabilities (NetShield 1.0)

1. **Sub-5-Second Agentless Subnet Discovery (`UC-01`):** Discovers all active subnet endpoints in under 5 seconds using Java 21 virtual threads, parallel ICMP/UDP echo sweeps, and local Layer-2 OS ARP cache harvesting without client agents.
2. **IEEE 802.3 Hardware Identity Classification (`UC-03`):** Inspects Bit-1 of the first MAC octet (`(octet[0] & 0x02) != 0`) to distinguish **Globally Unique Factory Hardware (OUI)** from **Locally Administered / Randomized MAC Addresses** before binding devices to verified identities.
3. **Zero-Trust Layer-2 Rogue Containment & Automated Appeal Verification (`UC-02`, `UC-07`):** Isolates unauthorized endpoints at Layer-2 and intercepts browser traffic via an embedded captive portal. When a quarantined host submits a remediation appeal, NetShield runs an automated non-blocking socket verification sweep to confirm risky services (e.g., SMB port 445) are closed before restoring access.
4. **Real-Time 3-Sigma Traffic Anomaly Sentinel (`UC-04`):** Continuous 1 Hz socket telemetry computes a rolling Gaussian baseline (`Rate > μ + 3σ`) per host to detect ARP poisoning, broadcast storms, and packet floods automatically.
5. **Tamper-Evident SHA-256 Hash-Chained Audit Ledger (`UC-05`, `UC-06`, `UC-08`):** Every security action is committed to a forward-linked cryptographic ledger (`Hash[n] = SHA-256(BlockID[n] || Timestamp[n] || EventType[n] || Actor[n] || Payload[n] || Hash[n-1])`) with one-click chain integrity verification and sealed PDF/CSV compliance exports.
6. **Multi-Tier Latency, Jitter & Process Socket Attribution (`UC-09`):** Benchmarks local gateway RTT, upstream WAN latency, statistical jitter (`σ`), and packet loss while mapping active sockets to local OS processes (`ProcessHandle` API).
7. **Non-Blocking Port Vulnerability Inspector (`UC-10`):** Asynchronous `SocketChannel` scanner auditing critical exposure ports (`21, 22, 23, 80, 443, 445, 3389`) with automated service banner grabbing and risk scoring.
8. **Dual-Channel In-Band Subnet Advisories (`UC-11`):** Dispatches cryptographically signed network advisories across `255.255.255.255:45454` (UDP broadcast) and real-time Server-Sent Events (SSE).
9. **4-Hop Uplink Self-Healing & Encrypted Snapshots (`UC-12`):** Diagnoses *"Connected without Internet"* failures across `NIC → Gateway → DNS → WAN` hops and creates AES-256-GCM encrypted SQLite `VACUUM INTO` database snapshots.

---

<p align="center">
  <img src="./Deliverable4/canva_assets/banner_architecture.svg" alt="System Architecture Banner" width="900"/>
</p>

## 🏛️ Clean Layered System Architecture

NetShield 1.0 is architected using **Domain-Driven Design (DDD)** and strict separation of concerns across four decoupled tiers:

```mermaid
flowchart TB
    subgraph Presentation["Presentation Layer - Desktop Cockpit & Web Portal"]
        UI_Dash["Admin Dashboard Cockpit"]
        UI_Dev["Device Inspector & Security Modal"]
        UI_Diag["Connection Quality Chart & Heatmap"]
        UI_Audit["Tamper-Evident Security History View"]
        UI_Portal["Captive Onboarding Portal"]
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

<p align="center">
  <img src="./Deliverable4/canva_assets/banner_usecases.svg" alt="Core Security Workflows Banner" width="900"/>
</p>

## 📊 Core Security Workflows & Traceability Matrix

<p align="center">
  <img src="diagrams/NetShield_Crisp_Diagram.png" alt="NetShield System Use Case Topology" width="760"/>
</p>

| ID | Security Workflow | Primary Actor | Architectural Pattern | Specification | Domain Model & SSD |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **UC-01** | **Scan Network Devices** | Network Administrator | Async Subnet Discovery | [`Scan_Network_Devices_Done.md`](specifications/done/Scan_Network_Devices_Done.md) | [`UC1_DOMAINMODEL_1.md`](domain_models/UC1_DOMAINMODEL_1.md) |
| **UC-02** | **Isolate Rogue Device** | Network Administrator | `<<extend>>` UC-01 · `<<include>>` UC-08 | [`Isolate_Rogue_Device_Done.md`](specifications/done/Isolate_Rogue_Device_Done.md) | [`UC2_DOMAINMODEL_2.md`](domain_models/UC2_DOMAINMODEL_2.md) |
| **UC-03** | **Authorize Device** | Network Administrator | `<<extend>>` UC-01 | [`Authorize_Device_Done.md`](specifications/done/Authorize_Device_Done.md) | [`UC3_DOMAINMODEL_3.md`](domain_models/UC3_DOMAINMODEL_3.md) |
| **UC-04** | **Detect Suspicious Activity** | Network Administrator | 3-Sigma Anomaly Sentinel | [`Detect_Suspicious_Activity_Done.md`](specifications/done/Detect_Suspicious_Activity_Done.md) | [`UC4_DOMAINMODEL_4.md`](domain_models/UC4_DOMAINMODEL_4.md) |
| **UC-05** | **Inspect Security History** | Network Administrator | Forward Hash Verification | [`Inspect_Security_History_Done.md`](specifications/done/Inspect_Security_History_Done.md) | [`UC5_DOMAINMODEL_5.md`](domain_models/UC5_DOMAINMODEL_5.md) |
| **UC-06** | **Generate Security Report** | Network Administrator | `<<extend>>` UC-05 | [`Generate_Security_Report_Done.md`](specifications/done/Generate_Security_Report_Done.md) | [`UC6_DOMAINMODEL_6.md`](domain_models/UC6_DOMAINMODEL_6.md) |
| **UC-07** | **Claim Device Identity** | Endpoint User | Zero-Trust Captive Onboarding | [`Claim_Device_Identity_Done.md`](specifications/done/Claim_Device_Identity_Done.md) | [`UC7_DOMAINMODEL_7.md`](domain_models/UC7_DOMAINMODEL_7.md) |
| **UC-08** | **Record Security Event** | Security Kernel | `<<include>>` SHA-256 Commit | [`Record_Security_Event_Done.md`](specifications/done/Record_Security_Event_Done.md) | [`UC8_DOMAINMODEL_8.md`](domain_models/UC8_DOMAINMODEL_8.md) |
| **UC-09** | **Check Connection Quality** | Endpoint User | Multi-Tier RTT, Jitter & PID | [`Check_Connection_Quality_Done.md`](specifications/done/Check_Connection_Quality_Done.md) | [`UC9_DOMAINMODEL_9.md`](domain_models/UC9_DOMAINMODEL_9.md) |
| **UC-10** | **Inspect Device Security** | Network Administrator | `<<extend>>` UC-01 · `<<include>>` UC-08 | [`Inspect_Device_Security_Done.md`](specifications/done/Inspect_Device_Security_Done.md) | [`UC10_DOMAINMODEL_10.md`](domain_models/UC10_DOMAINMODEL_10.md) |
| **UC-11** | **Send Network Announcement** | Network Administrator | UDP & SSE Subnet Broadcast | [`Send_Network_Announcement_Done.md`](specifications/done/Send_Network_Announcement_Done.md) | [`UC11_DOMAINMODEL_11.md`](domain_models/UC11_DOMAINMODEL_11.md) |
| **UC-12** | **Restore Internet Access** | Network Administrator | 4-Hop Self-Healing & Backup | [`Restore_Internet_Access_Done.md`](specifications/done/Restore_Internet_Access_Done.md) | [`UC12_DOMAINMODEL_12.md`](domain_models/UC12_DOMAINMODEL_12.md) |

---

## 🔬 The 10 Peer-Reviewed Research Pillars Behind NetShield 1.0

Every capability in NetShield 1.0 is grounded in peer-reviewed networking and systems publications (available in [`resruch Backlog/`](./resruch%20Backlog/) and [`idea.md`](./idea.md)):

| # | Landmark Paper / Standard | Core Mathematical / Architectural Rule | NetShield 1.0 Implementation |
| :---: | :--- | :--- | :--- |
| **1** | **Mohmmed & Sultan** *(IJFMR 2024)* | Autonomous Layer-2 and Layer-3 intranet security middleware without router firmware flashing. | `UC-01` to `UC-03`: Zero-router-modification desktop sentinel. |
| **2** | **Martin (2017) & Fenske** *(ACM WiSec 2021)* | **IEEE 802 Bit-1 MAC Check:** `(Octet[0] & 0x02) != 0` identifies a Randomized Private MAC address. | `UC-01` & `UC-03`: Eliminates 15x phantom duplicate phone records on campus Wi-Fi. |
| **3** | **SmartLens** *(Halder et al., IEEE CNS 2023)* | **3-Sigma Behavioral Baseline:** `Rate > μ + 3σ` achieves 98.5% detection accuracy with under 4.8% false positives. | `UC-04`: Catches ARP floods, port sweeps, and P2P torrent storms without static rules. |
| **4** | **Netalyzr** *(ACM IMC)* & **BISmark** *(USENIX ATC)* | **4-Hop "Ahmad Way" Canary Ladder:** `NIC → Gateway → DNS → WAN` tested in under 1.2s and under 2 KB. | `UC-09` & `UC-12`: Isolates the exact failed hop without inducing router bufferbloat. |
| **5** | **NetPrints** *(Aggarwal et al., USENIX NSDI)* | **Automated Configuration Change Trees:** `Broken State → Minimal Fix → Healthy State` cures 75%+ of edge faults. | `UC-12`: Auto-switches dead ISP DNS to `1.1.1.1`, renews DHCP, and flushes poisoned ARP tables. |
| **6** | **RFC 8952** *(IETF Standards Track 2020)* | **Captive Portal JSON API & In-Band UDP Advisories** bypassing browser HSTS/SSL errors. | `UC-07` & `UC-11`: Clean roll-number onboarding and Port `45454` UDP broadcasts. |
| **7** | **Shanmughan / Verizon** *(JICRCR 2026)* | **5-Phase Agentic Loop:** `Observe → Analyze → Plan → Execute → Verify`. | `UC-12`: Closed-loop self-healing with post-mutation canary verification. |
| **8** | **Datadog Watchdog & Averineni** *(IJCESEN 2026)* | **Causal Chain Root Cause Analysis (RCA)** & Local Temporal Network Digital Twin. | `UC-04` & `UC-12`: Collapses cascading timeouts to the single broken hop origin. |
| **9** | **NetBrain Next-Gen** *(2024)* | **Triple-Defense Verification:** `Before (Policy Check) → During (Live Probe) → After (Audit Commit)`. | `UC-07B`: Automated lie-detector socket verification for quarantine appeals. |
| **10** | **TM Forum L0–L5 Taxonomy** *(2025)* & **Haber-Stornetta** | **Level 2/3 Conditional LAN Autonomy** + Forward-Linked SHA-256 Blockchain Audit Ledger. | `UC-05`, `UC-06`, `UC-08`: Court-admissible, tamper-evident SQLite WAL hash chain. |

---

## 🏆 Head-to-Head Comparison: NetShield 1.0 vs. Existing Tools

| Capability / Feature | **NetShield 1.0 Sentinel** | **Fing Desktop** | **Angry IP Scanner** | **Pi.Alert / NetAlertX** | **Wireshark** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Agentless Subnet Discovery** | ✅ **Yes (<5s Virtual Threads)** | ✅ Yes | ✅ Yes | ✅ Yes | ⚠️ Passive only |
| **IEEE 802 Bit-1 MAC Disambiguation** | ✅ **Yes (`(Octet[0] & 0x02) != 0`)** | ❌ No | ❌ No | ❌ No | ⚠️ Manual hex |
| **Active 3-Sigma Anomaly Detection** | ✅ **Yes (SmartLens 98.5%)** | ⚠️ Paid Cloud | ❌ No | ⚠️ Static only | ❌ No |
| **4-Hop `<1.2s` Diagnostic Ladder** | ✅ **Yes (Ahmad Way)** | ❌ No | ❌ No | ❌ No | ❌ No |
| **Automated Self-Healing (`UC-12`)** | ✅ **Yes (NetPrints Change Tree)** | ❌ No | ❌ No | ❌ No | ❌ No |
| **SHA-256 Blockchain Audit Ledger** | ✅ **Yes (Tamper-Evident)** | ❌ No | ❌ No | ❌ No | ❌ No |
| **RFC 8952 Captive Onboarding** | ✅ **Yes** | ❌ No | ❌ No | ❌ No | ❌ No |
| **100% Offline / Zero Cloud Telemetry** | ✅ **Yes (100% Local SQLite)** | ❌ Cloud Sync | ✅ Yes | ✅ Yes | ✅ Yes |
| **Cost** | 🆓 **Free & Open Source** | 💰 Subscription | 🆓 Free | 🐳 Linux/Docker | 🆓 Free |

---

## 📁 Repository Navigation

- **[`Deliverable4/README.md`](./Deliverable4/README.md)** — Interactive Visual Architecture Gallery (24-Class Conceptual Domain Model, all 12 System Sequence Diagrams with direct Draw.io editor links, Craig Larman GRASP Design Sequence Diagram, and Java OOP Polymorphism).
- **[`Deliverable4/SD/`](./Deliverable4/SD/)** — White-Box Design Sequence Diagrams (`UC_01_SD.png`, `UC_01_SD.drawio.xml`) and Complete CS-3004 GRASP Study Guides.
- **[`domain_models/`](./domain_models/README.md)** — Deep-dive Conceptual Domain Models, behavioral flowcharts, and operation contracts (`UC-01` through `UC-12`).
- **[`specifications/done/`](./specifications/done/)** — Complete black-box Use Case specifications and scenario extensions.
- **[`idea.md`](./idea.md)** — Master Innovation Dossier, Research Grounding, and Future Expansion Backlog.
- **[`graphify-out/`](./graphify-out/GRAPH_REPORT.md)** — Automated Knowledge Graph (`graph.json`, `GRAPH_REPORT.md`, `graph.html`).

---

## 🛠️ Technology Stack

- **Runtime:** OpenJDK 21 (LTS) with Virtual Threads (`Executors.newVirtualThreadPerTaskExecutor()`)
- **Desktop Cockpit:** OpenJFX 21 (Hardware-Accelerated JavaFX Scene Graph)
- **Persistence:** SQLite 3 via `org.sqlite.JDBC` (Write-Ahead Logging `WAL` mode)
- **Network Stack:** `java.net.InetAddress`, `java.nio.channels.SocketChannel`, `com.sun.net.httpserver.HttpServer`, `DatagramSocket`
- **Cryptography:** `java.security.MessageDigest` (`SHA-256`), `javax.crypto.Cipher` (`AES-256-GCM` + `PBKDF2WithHmacSHA256`)

---

<p align="center">
  <a href="./Deliverable4/README.md">
    <img src="./Deliverable4/canva_assets/netshield_thanks_retro.svg" alt="Thanks For Reading :)" width="900"/>
  </a>
</p>
