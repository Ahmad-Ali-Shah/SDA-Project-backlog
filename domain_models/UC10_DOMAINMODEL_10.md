# UC-10 Domain Model Specification: Audit Exposed Ports (Vulnerability Inspection)
**System:** NetShield LAN Sentinel  
**Course:** Software Design & Architecture (CS-3004), Section E — FAST NUCES Islamabad  
**Document Type:** Conceptual Domain Model & Behavioral Specification  
**Standard:** Craig Larman (Applying UML and Patterns, 3rd Ed., Ch 9 & Ch 10)  
**Relationship:** Extends UC-01 (Audit Subnet Endpoints) on condition `[Deep Port Audit Request]`; Includes UC-08 (Log Audit Event); Triggers UC-02 (Quarantine Rogue Device) on Critical Risk  

---

## 1. Executive Grounding & Real-World Context

### 1.1 Elementary Business Purpose (EBP)
In Craig Larman's formulation (Ch 6 & Ch 9), an Elementary Business Purpose (EBP) is a task performed by one person in one place at one time, in response to a business event, which adds measurable business value and leaves data in a consistent state.

For UC-10, the Elementary Business Purpose is:  
> **"An authenticated Network Administrator audits the exposed transport-layer attack surface of a designated LAN endpoint by executing a curated, non-disruptive port sweep, grabbing service greeting banners, computing a normalized vulnerability risk score against compliance security rules, committing the cryptographic inspection record to the immutable audit ledger (UC-08), and rendering an actionable security scorecard to enable remediation or quarantine decisions (UC-02)."**

### 1.2 Theoretical & Empirical Grounding
UC-10 synthesizes established empirical standards and peer-reviewed computer systems security research:
1. **RFC 793 (Transmission Control Protocol) & RFC 1122 (Host Requirements):** Governs active open handshake sequences (`SYN` $\rightarrow$ `SYN-ACK` $\rightarrow$ `ACK` / `RST`). The inspection relies strictly on non-destructive TCP transport connection attempts. Sockets are cleanly terminated via `close()` immediately following handshake negotiation to prevent host socket exhaustion or denial of service.
2. **Gordon & Lyon (Nmap Network Scanning, 2008):** Differentiates between non-intrusive port auditing and offensive penetration exploits. UC-10 adheres strictly to unprivileged, non-exploitative connection testing and banner acquisition without dispatching weaponized fuzzing or exploit payloads.
3. **NIST SP 800-115 (Technical Guide to Information Security Testing and Assessment):** Mandates target attack surface reduction by identifying high-risk legacy daemons (e.g., unencrypted Telnet port 23, cleartext FTP port 21, vulnerable SMB port 445).
4. **CWE-319 (Cleartext Transmission of Sensitive Information) & CIS Benchmarks:** Directs immediate high-severity classification for protocols transmitting authentication credentials without TLS/cryptographic encapsulation.
5. **Java NIO Non-Blocking Multiplexing (`java.nio.channels.SocketChannel`):** Utilizes event-driven, non-blocking I/O selectors to evaluate the curated 8-port profile across concurrent threads with a strict 500 ms per-port timeout, satisfying the non-functional constraint of completing the endpoint audit in under 1.5 seconds.

---

## 2. Craig Larman Category List Analysis (Ch 9.12)

Every conceptual class in this domain model maps directly to an authoritative category from Craig Larman's Section 9.12 Category Checklist. Software design artifacts (e.g., UI controllers, DAO handlers, network sockets) are strictly excluded:

| Larman Ch 9.12 Category | Conceptual Class in UC-10 | Real-World Domain Justification |
| :--- | :--- | :--- |
| **Physical / Tangible Devices** | `NetworkDevice` | The concrete physical hardware machine (laptop, lab desktop, smartphone, network printer) physically connected to the subnet, identified by its IEEE 802 MAC address. |
| **Human Roles** | `NetworkAdministrator` | The human actor (IT administrator, proctor, security officer) authenticated into NetShield who triggers the audit and inspects endpoint vulnerabilities. |
| **Transactions / Execution Records** (Larman 9.14) | `PortScanInspection` | Reification of the port scanning event into an immutable transaction recording timestamp, target addressing coordinates, execution parameters, and calculated risk metrics. |
| **Physical / Logical Service State & Finding** | `DiscoveredService` | The tangible transport-layer daemon active on the target endpoint, characterized by port number, protocol, service banner, and assessed risk rating. |
| **Rules, Policies, or Specifications** (Larman 9.13) | `SecurityRule` | The institutional policy and compliance rule defining risk weights, vulnerability descriptions, and remediation guidance for exposed port targets (Description Class Pattern). |
| **Logs, Ledgers, & Audit Records** | `AuditLogBlock` | The cryptographic, tamper-evident SHA-256 blockchain record permanently sealing the inspection findings into NetShield's verifiable audit ledger (UC-08). |

---

## 3. Conceptual Class Specifications

Strict Craig Larman compliance requires that domain classes contain **zero methods** and **zero foreign keys**. Associations model structural connectivity. Derived attributes are explicitly designated with a leading forward slash (`/`).

### 3.1 Class: `NetworkDevice`
Represents the physical endpoint active on the local subnet whose transport security is under audit.
- `macAddress: String` — The immutable 48-bit IEEE 802 hardware identifier (e.g., `"00:1A:2B:3C:4D:5E"`).
- `currentIp: String` — The dynamically assigned IPv4 address assigned to the host (e.g., `"192.168.1.45"`).
- `hostname: String` — NetBIOS/mDNS/DNS hostname resolved on the local network (e.g., `"lab-pc-09.fast.edu"`).
- `deviceType: String` — Inferred hardware category (e.g., `"Workstation"`, `"Server"`, `"Mobile"`, `"IoT Endpoint"`).
- `status: String` — Operational compliance state (`"Verified"`, `"Unrecognized"`, `"Quarantined"`, `"Audited"`).
- `lastSeenTimestamp: DateTime` — Point-in-time when the endpoint was last confirmed active on the subnet.

*Domain Rationale:* `NetworkDevice` is a tangible physical object. It does not contain inspection logic or foreign keys to inspection sessions.

### 3.2 Class: `PortScanInspection`
Reifies the audit event into a persistent transaction record (Larman Section 9.14).
- `inspectionId: String` — Unique enterprise tracking identifier (e.g., `"INSP-20261014-0042"`).
- `targetIp: String` — The snapshot IPv4 address probed during this inspection.
- `targetMac: String` — The snapshot MAC address of the target machine.
- `inspectionTimestamp: DateTime` — Precise system date and time when the port sweep was dispatched.
- `portRangeProfile: String` — Profile identifier used (e.g., `"Curated Fast Profile [21,22,23,80,443,445,3389,8080]"`).
- `/vulnerabilityRiskScore: Integer` — Derived total risk score (0 to 100), calculated as the bounded sum of risk weights of all discovered open services.
- `/totalPortsProbed: Integer` — Derived count of total ports targeted in the execution profile.
- `/openPortCount: Integer` — Derived count of actively responsive ports detected.
- `scanDurationMs: Long` — Actual clock duration of the inspection in milliseconds (NFR: < 1500 ms).
- `inspectionStatus: String` — Execution outcome (`"Completed"`, `"Partial_Firewall_Drop"`, `"Aborted_Host_Unreachable"`).

*Domain Rationale:* In accordance with Larman Ch 9, `targetIp` and `targetMac` record the immutable historical snapshot coordinates of the device at the moment of inspection, preventing ambiguity if DHCP later reallocates the IP.

### 3.3 Class: `DiscoveredService`
Represents an individual transport-layer service found exposed and listening on the target device.
- `portNumber: Integer` — TCP/UDP port number (e.g., `21`, `22`, `23`, `80`, `443`, `445`, `3389`, `8080`).
- `transportProtocol: String` — Layer-4 protocol (e.g., `"TCP"`, `"UDP"`).
- `serviceName: String` — Canonical service descriptor (e.g., `"FTP"`, `"SSH"`, `"Telnet"`, `"HTTP"`, `"HTTPS"`, `"SMB"`, `"RDP"`).
- `serviceBanner: String` — Extracted initial greeting string or sanitized hex payload (e.g., `"SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.4"`).
- `securityRiskRating: String` — Categorical risk severity (`"Critical"`, `"High"`, `"Medium"`, `"Low"`, `"Informational"`).
- `connectionLatencyMs: Double` — Socket connection establishment latency in milliseconds.

*Domain Rationale:* Captures the specific finding of an open port. It contains no foreign key referencing `PortScanInspection` or `SecurityRule`; structural associations establish those bindings.

### 3.4 Class: `SecurityRule` (Description Class Pattern)
Represents institutional compliance rules and vulnerability baselines (Larman Section 9.13).
- `ruleId: String` — Canonical rule identifier (e.g., `"SEC-RULE-023-TELNET"`).
- `portTarget: Integer` — The destination port governed by this rule (e.g., `23`).
- `riskWeight: Integer` — Quantitative penalty weight added to the overall risk score (e.g., `45` for Telnet, `30` for SMB, `0` for HTTPS).
- `description: String` — Detailed explanation of the threat (e.g., `"Unencrypted legacy terminal protocol; credentials and traffic exposed in cleartext"`).
- `remediationRecommendation: String` — Prescriptive guidance (e.g., `"Disable in.telnetd daemon immediately; replace with OpenSSH (Port 22)"`).

*Domain Rationale:* Following the Description Class pattern, `SecurityRule` instances exist in the system catalog independently of whether any scan has detected an open port. This prevents duplicating rule text across thousands of historical service discoveries.

### 3.5 Class: `NetworkAdministrator`
Represents the human actor operating the NetShield console.
- `adminId: String` — Institutional employee or proctor identifier (e.g., `"ADM-504"`).
- `username: String` — Console login identity (e.g., `"proctor_ahmad"`).
- `roleTitle: String` — Role designation (e.g., `"Lab Proctor"`, `"Chief Network Engineer"`).
- `sessionToken: String` — Ephemeral authentication token validating console authorization.

*Domain Rationale:* Identifies the authenticated proctor initiating the audit and reviewing the resulting scorecard.

### 3.6 Class: `AuditLogBlock`
Represents the tamper-evident cryptographic block sealing the inspection event (Larman Sections 9.12 & 9.14).
- `blockIndex: Long` — Monotonically increasing sequence number in the audit chain.
- `blockHash: String` — SHA-256 cryptographic digest of the block header and payload.
- `previousBlockHash: String` — SHA-256 digest of the preceding block, enforcing chain immutability.
- `timestamp: DateTime` — Cryptographic timestamp when the block was mined and sealed.
- `merkleRoot: String` — Merkle tree root hash summarizing the committed security event.

*Domain Rationale:* Fulfills the mandatory inclusion of UC-08 (Log Audit Event). Security findings must be tamper-evident for forensic and accreditation audits.

---

## 4. Associations, Multiplicities & Reading Directions

All associations adhere strictly to Craig Larman's guidelines and Dr. Javaria's FAST CS-3004 rubrics:
- Named with active, descriptive verb phrases.
- Explicit reading direction arrows (`>` or `<`).
- Multiplicities placed at the target endpoint being navigated to.
- Complete bidirectional validation.

```
+----------------------+              assessedBy              +--------------------+
|    NetworkDevice     | (1) <------------------------- (0..*) | PortScanInspection |
+----------------------+                                      +--------------------+
                                                                        |
                                                                        | (1)
                                                                        |
                                                                        | discovers >
                                                                        |
                                                                        v (0..*)
+----------------------+             evaluatedBy              +--------------------+
|     SecurityRule     | (1) <------------------------- (0..*) | DiscoveredService  |
+----------------------+                                      +--------------------+
```

### 4.1 `NetworkDevice (1) <--- assessedBy --- (0..*) PortScanInspection`
- **Reading Direction:** One `NetworkDevice` is assessed by zero or more `PortScanInspection`s (`<`).
- **Target Multiplicity Rationale:**
  - *Navigating toward `PortScanInspection`:* A `NetworkDevice` newly discovered on the LAN may have never been subjected to a port audit yet (`0`), or it may have undergone repeated periodic audits over its lifecycle (`*`). Hence, `0..*`.
  - *Navigating toward `NetworkDevice`:* Every single `PortScanInspection` instance evaluates exactly one physical `NetworkDevice` (`1`). A port scan cannot evaluate half a device or multiple physical machines simultaneously.

### 4.2 `PortScanInspection (1) --- discovers > (0..*) DiscoveredService`
- **Reading Direction:** One `PortScanInspection` discovers zero or more `DiscoveredService`s (`>`).
- **Target Multiplicity Rationale:**
  - *Navigating toward `DiscoveredService`:* An inspection run against a hardened host or one protected by a local packet filter will detect `0` open services. An audit against a vulnerable host will detect multiple open ports (`*`). Hence, `0..*`.
  - *Navigating toward `PortScanInspection`:* Each concrete `DiscoveredService` finding is tied to the specific historical inspection event that detected it (`1`).

### 4.3 `DiscoveredService (0..*) --- evaluatedBy > (1) SecurityRule`
- **Reading Direction:** Zero or more `DiscoveredService`s are evaluated by one `SecurityRule` (`>`).
- **Target Multiplicity Rationale:**
  - *Navigating toward `SecurityRule`:* Each discovered open service (e.g., port 23) is evaluated against exactly one authoritative `SecurityRule` mapped to that port target (`1`).
  - *Navigating toward `DiscoveredService`:* A given `SecurityRule` in the compliance catalog (e.g., Rule for Port 23 Telnet) may evaluate `0` services if no host on the network exposes Telnet, or it may evaluate many (`*`) discovered services across multiple endpoints and scans. Hence, `0..*`.

### 4.4 `PortScanInspection (1) --- recordedIn > (1) AuditLogBlock`
- **Reading Direction:** One `PortScanInspection` is recorded in one `AuditLogBlock` (`>`).
- **Target Multiplicity Rationale:**
  - *Navigating toward `AuditLogBlock`:* In compliance with UC-08, every finished port inspection must be immutably recorded in exactly one cryptographic `AuditLogBlock` (`1`).
  - *Navigating toward `PortScanInspection`:* Each dedicated vulnerability audit block encapsulates the specific inspection record (`1`).

### 4.5 `NetworkAdministrator (1) --- initiates > (0..*) PortScanInspection`
- **Reading Direction:** One `NetworkAdministrator` initiates zero or more `PortScanInspection`s (`>`).
- **Target Multiplicity Rationale:**
  - *Navigating toward `PortScanInspection`:* An administrator on duty may initiate `0` inspections during quiet monitoring, or initiate multiple (`*`) audits during proactive vulnerability sweeps. Hence, `0..*`.
  - *Navigating toward `NetworkAdministrator`:* Every inspection execution is initiated and authorized by exactly one authenticated administrator (`1`).

---

## 5. Visual Mermaid Class Diagram

```mermaid
classDiagram
    direction LR

    class NetworkAdministrator {
        adminId: String
        username: String
        roleTitle: String
        sessionToken: String
    }

    class PortScanInspection {
        inspectionId: String
        targetIp: String
        targetMac: String
        inspectionTimestamp: DateTime
        portRangeProfile: String
        /vulnerabilityRiskScore: Integer
        /totalPortsProbed: Integer
        /openPortCount: Integer
        scanDurationMs: Long
        inspectionStatus: String
    }

    class NetworkDevice {
        macAddress: String
        currentIp: String
        hostname: String
        deviceType: String
        status: String
        lastSeenTimestamp: DateTime
    }

    class DiscoveredService {
        portNumber: Integer
        transportProtocol: String
        serviceName: String
        serviceBanner: String
        securityRiskRating: String
        connectionLatencyMs: Double
    }

    class SecurityRule {
        ruleId: String
        portTarget: Integer
        riskWeight: Integer
        description: String
        remediationRecommendation: String
    }

    class AuditLogBlock {
        blockIndex: Long
        blockHash: String
        previousBlockHash: String
        timestamp: DateTime
        merkleRoot: String
    }

    NetworkAdministrator "1" --> "0..*" PortScanInspection : initiates >
    NetworkDevice "1" <-- "0..*" PortScanInspection : assessedBy <
    PortScanInspection "1" --> "0..*" DiscoveredService : discovers >
    DiscoveredService "0..*" --> "1" SecurityRule : evaluatedBy >
    PortScanInspection "1" --> "1" AuditLogBlock : recordedIn >
```

---

## 6. Real-World Behavioral Flowchart

The following flowchart captures the real-world operational execution of UC-10, highlighting asynchronous non-blocking probing, banner grabbing, rule matching, scorecard derivation, UC-08 ledger commit, and proctor UI presentation:

```mermaid
flowchart TD
    Start(["Admin Selects Endpoint from Discovered Roster (UC-01)"]) --> Step1["Load Target Coordinates (IP, MAC)"]
    Step1 --> Step2["Select Port Profile: Curated Fast Profile (21, 22, 23, 80, 443, 445, 3389, 8080)"]
    Step2 --> Step3["Spawn Asynchronous Java NIO SocketChannel Worker Pool"]
    
    subgraph Probe_Phase["Parallel Non-Blocking Transport Layer Probing"]
        Step3 --> P1["Dispatch TCP Handshake SYN Packets (500ms Timeout)"]
        P1 --> CheckConn{"Socket Handshake Status?"}
        
        CheckConn -->|"Connected (SYN-ACK)"| GrabBanner["Grab Service Greeting Banner (RFC Handshake)"]
        CheckConn -->|"Connection Refused (RST)"| MarkClosed["Tag Port as 'Closed'"]
        CheckConn -- "Timeout Exceeded (>500ms)" --> MarkFiltered["Tag Port as 'Filtered / Silent Drop'"]
    end
    
    GrabBanner --> CheckBanner{"Banner Contains Non-ASCII / Binary Bytes?"}
    CheckBanner -->|"Yes"| SanitizeBanner["Sanitize to Alphanumeric Hex Representation"]
    CheckBanner -->|"No"| KeepBanner["Preserve Raw ASCII Banner String"]
    
    SanitizeBanner --> CreateService["Instantiate DiscoveredService Record"]
    KeepBanner --> CreateService
    
    CreateService --> MatchRules["Evaluate against Static SecurityRule Catalog"]
    MatchRules --> CalcScore["Compute Aggregate /vulnerabilityRiskScore"]
    
    MarkClosed --> CheckMore{"All Profile Ports Processed?"}
    MarkFiltered --> CheckMore
    CalcScore --> CheckMore
    
    CheckMore -->|"No"| P1
    CheckMore -->|"Yes"| CheckCritical{"Critical Risk Detected? (e.g., Telnet 23 / SMB 445)"}
    
    CheckCritical -->|"Yes"| FlagBadge["Attach High-Priority Security Warning Badge\nSuggest Immediate UC-02 Quarantine"]
    CheckCritical -->|"No"| NormalState["Assign Normal Risk Tier"]
    
    FlagBadge --> CommitAudit["UC-08: Log Audit Event (SHA-256 Block Commit)"]
    NormalState --> CommitAudit
    
    CommitAudit --> UpdateTwin["Update SQLite device_ports & Local Digital Twin"]
    UpdateTwin --> RenderUI["Render Vulnerability Scorecard Modal on Proctor Cockpit"]
    RenderUI --> Finish(["Audit Complete (<1.5s Execution)"])```

---

## 7. System Sequence Diagram (SSD)

Strictly obeys Craig Larman Chapter 10:
- The system is treated as a black box labeled `:System`.
- The primary actor is `:NetworkAdministrator`.
- Operations represent abstract user intentions in camelCase with domain nouns as parameters.
- Return values and system feedback are carried on dashed arrows.

```mermaid
sequenceDiagram
    autonumber
    actor Admin as ":NetworkAdministrator"
    participant Sys as ":System"

    Admin->>Sys: selectDevice(targetMAC)
    Note over Sys: 1. Resolves target device from Digital Twin<br/>2. Retrieves current IP, hostname, and status<br/>3. Presents available audit profiles (Fast Curated vs Full)
    Sys-->>Admin: deviceDetails, availablePortProfiles

    Admin->>Sys: inspectDeviceSecurity(targetMAC, portProfile)
    Note over Sys: 1. Spawns asynchronous SocketChannel worker pool<br/>2. Dispatches parallel TCP connection probes (500ms timeout)<br/>3. Captures service greeting banners on responsive ports<br/>4. Evaluates open services against SecurityRule catalog<br/>5. Computes derived /vulnerabilityRiskScore<br/>6. Commits audit record to SHA-256 ledger (UC-08)<br/>7. Flags high-risk badges if Telnet 23 or SMB 445 open
    Sys-->>Admin: vulnerabilityRiskScore, openServiceList, riskRecommendations```

---

## 8. Why This Domain Model is GOAT (The 7-Pillar Engineering Proof)

### Pillar 1: Craig Larman Chapter 9 Law Compliance
- **Zero Software Artifacts or Methods:** The domain model contains no programming-level artifacts (e.g., `SocketChannel`, `Selector`, `parseBanner()`, `renderModal()`). All classes represent conceptual real-world entities.
- **Zero Foreign Keys:** Classes contain no relational foreign keys (e.g., `DiscoveredService` contains no `inspectionId` or `ruleId`). Associations are strictly represented as UML structural relationships with explicit verb phrases and directional indicators.
- **Category Checklist Verification:** Every entity is anchored in Larman's Section 9.12 checklist (Physical Device, Human Role, Transaction Event, Service State, Policy Rule, Audit Ledger).

### Pillar 2: Dr. Javaria & FAST CS-3004 Exam Rubric Compliance
- **Target-Endpoint Multiplicity Precision:** Multiplicities are positioned at the exact endpoint being navigated to. For instance, querying from `SecurityRule` toward `DiscoveredService` yields `0..*` (a rule may evaluate zero or many discovered services).
- **Mandatory Derived Attribute Notation:** The `/vulnerabilityRiskScore`, `/totalPortsProbed`, and `/openPortCount` attributes feature the required forward slash (`/`), signifying that they are computed from the collection of associated `DiscoveredService` instances rather than redundantly stored.
- **Syntactic Direction Arrows:** Every association uses clear reading direction arrows (`>` or `<`) accompanying descriptive verb phrases.

### Pillar 3: Empirical Transport-Layer & RFC Networking Grounding
- **RFC 793 TCP Handshake Semantics:** The model directly abstracts the 3-way handshake (`SYN` $\rightarrow$ `SYN-ACK` $\rightarrow$ `ACK`). Ports emitting `RST` are logged as closed, while unresponsive ports exceeding 500 ms are marked as filtered.
- **Banner Grabbing Ethics & Safety:** Captures service greeting banners without transmitting malicious payloads, ensuring RFC compliance and preventing accidental host denial-of-service.
- **Sanitized Payload Normalization:** Catches binary or malformed service banners (common in proprietary IoT protocols) and safely represents them as alphanumeric hex strings.

### Pillar 4: Craig Larman Description Class Pattern (Section 9.13)
- `SecurityRule` exemplifies the Description Class pattern:
  1. *Elimination of Redundancy:* Rather than repeating vulnerability descriptions, risk weights, and remediation advice across thousands of port scan findings, this metadata is centralized in `SecurityRule`.
  2. *Lifecycle Independence:* Security rules for critical services (e.g., Telnet Port 23 = Critical Cleartext Risk) exist in the system independently of whether any inspected endpoint currently exposes that port.

### Pillar 5: Transaction Reification (Larman Section 9.14)
- Port auditing is not treated as an ephemeral method call; it is reified into the first-class transaction class `PortScanInspection`.
- Satisfies the "need-to-remember" criterion: NetShield retains historical audit records to monitor risk score trajectories over time and feed the compliance reporting engine in UC-06.
- Preserves point-in-time coordinates (`targetIp`, `targetMac`), preventing historical data corruption if DHCP leases change.

### Pillar 6: High-Performance Asynchronous Architecture & Non-Disruptive Safety
- Reflects NetShield's non-blocking Java NIO architecture:
  - 8-port curated profile (21, 22, 23, 80, 443, 445, 3389, 8080) probed concurrently.
  - Per-port connection timeout strictly capped at 500 ms.
  - Total audit completed in under 1.5 seconds per endpoint, meeting stringent real-time proctor dashboard requirements.
- Zero payload exploitation ensures endpoints are never crashed or disrupted during academic exams or lab sessions.

### Pillar 7: Seamless Architectural Cohesion across NetShield Suite
- **Extends UC-01 (Audit Subnet Endpoints):** Initiated directly from the active device roster discovered in UC-01.
- **Includes UC-08 (Log Audit Event):** Automatically commits every completed inspection to an immutable `AuditLogBlock` sealed with SHA-256 hashing.
- **Triggers UC-02 (Quarantine Rogue Device):** If critical exposed services (e.g., unencrypted Telnet 23 or vulnerable SMB 445) are detected, the proctor is presented with an immediate one-click quarantine action.
- Not a single class in UC-10 conflicts with or duplicates classes across the 12 NetShield use cases.
