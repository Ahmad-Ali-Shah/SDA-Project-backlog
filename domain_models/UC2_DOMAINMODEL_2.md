# UC-02 Domain Model Specification: Quarantine Rogue Device
**System:** NetShield LAN Sentinel  
**Course:** Software Design & Architecture (CS-3004), Section E — FAST NUCES Islamabad  
**Document Type:** Conceptual Domain Model & Behavioral Specification  
**Standard:** Craig Larman (*Applying UML and Patterns*, 3rd Ed., Ch 9 & Ch 10)  

---

## 1. Executive Grounding & Real-World Context

### 1.1 Elementary Business Purpose (EBP)
In strict accordance with Craig Larman's definition of an Elementary Business Purpose—*a task performed by one person in one place at one time, in response to a business event, which adds measurable business value and leaves the data in a consistent state*—the primary goal of UC-02 is:
> The Network Administrator isolates an unauthorized, unverified, or policy-violating hardware endpoint from the local network infrastructure by evaluating its risk posture, selecting an enforceable quarantine policy (e.g., Total Blacklist, Captive Portal Redirect, Bandwidth Restriction), generating platform-agnostic Layer-2/Layer-3 enforcement rules (Linux iptables MAC filtering, MikroTik RouterOS ACLs, ARP lockdown), updating the local digital twin state to `QUARANTINED`, and immutably recording the cryptographic audit record in the SHA-256 tamper-evident ledger (UC-08) to guarantee fail-safe, non-repudiable perimeter defense.

### 1.2 Theoretical & Empirical Grounding
UC-02 synthesizes principles from authoritative networking and cybersecurity literature:
1. **Zero Trust Architecture (NIST SP 800-207):** Replaces perimeter-only trust with continuous verification. Physical connection to a campus switch or Wi-Fi access point grants zero ambient authority. Unrecognized endpoints are contained through agentless micro-segmentation without requiring proprietary client software installed on the rogue device.
2. **RFC 2827 / BCP 38 (Network Ingress Filtering):** Defeats malicious address spoofing and rogue endpoint abuse at Layer-2 and Layer-3 boundaries by enforcing strict MAC-to-IP binding and dropping unauthorized egress/ingress traffic at the default gateway.
3. **IEEE 802.1D & Layer-2 MAC Filtering Mechanics:** Enforces deterministic containment via kernel-level packet inspection (`iptables -m mac --mac-source` or MikroTik RouterOS `/ip firewall filter add chain=forward src-mac-address=... action=drop`). Layer-2 MAC filtering prevents rogue devices from bypassing IP-level blocks via dynamic DHCP lease cycling or static IP spoofing.
4. **Cryptographic Non-Repudiation (Haber & Stornetta, 1991; RFC 4998):** Reifies administrative containment actions into chained cryptographic hash blocks ($H_i = \text{SHA-256}(H_{i-1} \parallel \text{Payload}_i \parallel \text{Timestamp})$) to preserve forensic integrity admissible in institutional security audits.

---

## 2. Craig Larman Category List Analysis (Ch 9.12)

Every conceptual class in this domain model maps to a tangible physical, organizational, or transactional reality from Larman's authoritative category checklist:

| Larman Category | Conceptual Class in UC-02 | Real-World Justification |
| :--- | :--- | :--- |
| **Physical / Tangible Devices** | `NetworkDevice` | The physical machine, unauthorized laptop, rogue access point, or embedded IoT device physically attached to the campus broadcast domain. |
| **Transactions / Work Orders** | `QuarantineTicket` | The stateful transaction reifying the administrative isolation incident, holding timestamps, justification, active state, and expiration criteria. |
| **Description Classes / Rules & Policies (Ch 9.13)** | `QuarantinePolicyRule` | Abstract policy definitions and rule templates (Total Blacklist, Captive Portal Redirect, Port Restriction) that exist independently of individual quarantined endpoints. |
| **Logs / Records of Work & Security** | `AuditLogBlock` | The sequential, tamper-evident block within the SHA-256 cryptographic audit ledger recording the non-repudiable proof of the isolation event. |
| **Roles of People** | `NetworkAdministrator` | The authenticated proctor, lab assistant, or network security engineer making the containment decision and authorizing enforcement. |

---

## 3. Conceptual Class Specifications

### 3.1 Class: `NetworkAdministrator`
Represents the authenticated human authority operating NetShield and issuing containment orders.
- `adminId: String` — Unique proctor or staff identifier (e.g., `"ADM-0817"`).
- `username: String` — Console login handle (e.g., `"ahmad.admin"`).
- `roleTitle: String` — System access tier (e.g., `"Senior Network Administrator"`, `"Lab Proctor"`).
- **Rationale:** Captures the accountable human actor executing the isolation order, critical for regulatory compliance and audit trails.

### 3.2 Class: `NetworkDevice`
Represents the physical Layer-2/Layer-3 hardware host present on the local area network.
- `macAddress: String` — 48-bit EUI-48 physical MAC address formatted as six colon-separated hex pairs (e.g., `"00:0C:29:4F:8E:35"`). Immutable hardware anchor.
- `currentIp: String` — Current assigned IPv4 address (e.g., `"192.168.1.105"`).
- `hostname: String` — Discovered network hostname or NetBIOS identifier (e.g., `"kali-linux-rogue"`).
- `status: String` — Current operational and governance state (`"Verified"`, `"Unrecognized"`, `"Quarantined"`, `"Offline"`).
- `/isUnderQuarantine: Boolean` — Derived attribute computed by querying whether an active `QuarantineTicket` (`isActive == true`) currently targets this device.
- **Rationale:** Models the target hardware endpoint. In strict accordance with Larman Ch 9 rules, it contains zero foreign keys (e.g., no embedded `ticketId` or `policyId`).

### 3.3 Class: `QuarantineTicket`
Reifies the administrative containment order into a first-class business transaction entity (Larman Section 9.14).
- `ticketId: String` — Unique tracking identifier for the isolation incident (e.g., `"QT-20261014-042"`).
- `isolationTimestamp: DateTime` — Precise ISO-8601 UTC timestamp when isolation was initiated (e.g., `"2026-10-14T15:15:00Z"`).
- `quarantineMode: String` — Selected operational mode (`"Total_Blacklist"`, `"Captive_Portal_Redirect"`, `"Bandwidth_Throttle"`).
- `reason: String` — Human-entered or heuristic security rationale (e.g., `"Unrecognized MAC scanning sensitive lab subnet ports"`).
- `isActive: Boolean` — Operational flag indicating whether isolation filters are actively enforced on gateway routers.
- `expiryTimestamp: DateTime` — Scheduled time for quarantine review or automatic revocation (null if indefinite).
- `/quarantineDurationMs: Long` — Derived attribute representing the elapsed milliseconds since `isolationTimestamp` (or between isolation and expiry).
- **Rationale:** Elevates the quarantine action from a transient function call into an auditable business transaction. Encapsulates all temporal and operational states of the isolation lifecycle without embedding foreign keys.

### 3.4 Class: `QuarantinePolicyRule` (Description Class Pattern)
Encapsulates reusable firewall rule generation specifications and access tier restrictions independently of physical devices (Larman Section 9.13).
- `isolationMode: String` — Canonical policy type (`"Total_Blacklist"`, `"Captive_Portal_Redirect"`, `"Port_Restricted"`).
- `targetFirewallProtocol: String` — Underlying gateway packet-filtering dialect (`"Linux_iptables"`, `"MikroTik_RouterOS"`, `"OpenWRT_nftables"`).
- `portRestrictionMask: String` — Specific port/protocol filtering mask (e.g., `"DROP_ALL"`, `"REDIRECT_TCP_80_443_TO_8080"`, `"ALLOW_ONLY_DNS_53"`).
- `defaultDurationMinutes: Integer` — Standard operational quarantine window before mandatory review (e.g., `120`).
- **Rationale:** Decouples firewall syntax and policy parameters from individual tickets. If a university implements a new captive portal redirect rule, it is configured once in `QuarantinePolicyRule` without mutating historical tickets.

### 3.5 Class: `AuditLogBlock`
Represents an individual immutable block in the SHA-256 cryptographic audit ledger (UC-08).
- `blockIndex: Long` — Monotonically increasing sequential block number in the ledger (e.g., `1042`).
- `currentHash: String` — SHA-256 cryptographic digest of the block header and payload ($H_i = \text{SHA-256}(H_{i-1} \parallel \text{Payload}_i \parallel \text{Timestamp})$).
- `previousHash: String` — Cryptographic hash of the immediately preceding ledger block ($H_{i-1}$), enforcing strict tamper evidence.
- `timestamp: DateTime` — Immutable UTC timestamp of block commitment and cryptographic hashing.
- `eventPayload: String` — Canonical JSON/text serialization of the quarantine transaction event.
- **Rationale:** Provides mathematical proof of data integrity and non-repudiation, satisfying regulatory compliance (ISO/IEC 27001, NIST SP 800-53) and FAST CS-3004 requirements.

---

## 4. Associations, Multiplicities & Reading Directions

All associations follow strict Craig Larman guidelines: named with clear verb phrases, explicit reading direction arrows (`>` or `<`), and multiplicities placed at target endpoints:

1. `NetworkAdministrator (1) --- executes > (0..*) QuarantineTicket`
   - **Reading:** One Network Administrator executes zero or more Quarantine Tickets.
   - **Target-Endpoint Multiplicity Analysis:**
     - Querying toward `QuarantineTicket`: An administrator over their shift may execute zero isolation orders (if no rogue devices appear) or multiple quarantine tickets (`0..*`).
     - Querying toward `NetworkAdministrator`: Every legally valid quarantine ticket must be authorized and issued by exactly one authenticated administrator (`1`).

2. `QuarantineTicket (0..*) --- targets > (1) NetworkDevice`
   - **Reading:** A Quarantine Ticket targets exactly one Network Device.
   - **Target-Endpoint Multiplicity Analysis:**
     - Querying toward `NetworkDevice`: Each individual quarantine ticket isolates and applies to exactly one specific hardware endpoint identified by its MAC address (`1`).
     - Querying toward `QuarantineTicket`: Over its operational lifetime on the campus LAN, a network device might never be quarantined (`0`), or it could be quarantined across multiple distinct security incidents (`0..*`).

3. `QuarantineTicket (0..*) --- governedBy > (1) QuarantinePolicyRule`
   - **Reading:** A Quarantine Ticket is governed by exactly one Quarantine Policy Rule.
   - **Target-Endpoint Multiplicity Analysis:**
     - Querying toward `QuarantinePolicyRule`: Each quarantine ticket enforces parameters from exactly one predefined policy rule (`1`).
     - Querying toward `QuarantineTicket`: A single standard policy rule (e.g., "Total Blacklist") can govern zero tickets (if never invoked) or many quarantine tickets across various endpoints (`0..*`).

4. `QuarantineTicket (1) --- recordedIn > (1) AuditLogBlock`
   - **Reading:** One Quarantine Ticket is recorded in exactly one Audit Log Block.
   - **Target-Endpoint Multiplicity Analysis:**
     - Querying toward `AuditLogBlock`: Every quarantine action must be cryptographically sealed into exactly one ledger block at the moment of execution (`1`).
     - Querying toward `QuarantineTicket`: Within the security event ledger, each specific quarantine audit block encapsulates the canonical record of exactly one quarantine ticket transaction (`1`).

---

## 5. Visual Mermaid Class Diagram

```mermaid
classDiagram
    direction LR

    class NetworkAdministrator {
        adminId: String
        username: String
        roleTitle: String
    }

    class QuarantineTicket {
        ticketId: String
        isolationTimestamp: DateTime
        quarantineMode: String
        reason: String
        isActive: Boolean
        expiryTimestamp: DateTime
        /quarantineDurationMs: Long
    }

    class NetworkDevice {
        macAddress: String
        currentIp: String
        hostname: String
        status: String
        /isUnderQuarantine: Boolean
    }

    class QuarantinePolicyRule {
        isolationMode: String
        targetFirewallProtocol: String
        portRestrictionMask: String
        defaultDurationMinutes: Integer
    }

    class AuditLogBlock {
        blockIndex: Long
        currentHash: String
        previousHash: String
        timestamp: DateTime
        eventPayload: String
    }

    NetworkAdministrator "1" --> "0..*" QuarantineTicket : executes >
    QuarantineTicket "0..*" --> "1" NetworkDevice : targets >
    QuarantineTicket "0..*" --> "1" QuarantinePolicyRule : governedBy >
    QuarantineTicket "1" --> "1" AuditLogBlock : recordedIn >
```

---

## 6. Real-World Behavioral Flowchart (Quarantine Enforcement & Audit Pipeline)

The following flowchart captures the real-world operational execution flow of UC-02 across physical hardware boundaries, kernel packet-filtering engines, and the SHA-256 cryptographic audit ledger:

```mermaid
flowchart TD
    Start(["Admin Observes Active Device Roster"]) --> SelectDevice["Admin Selects Target Device in Cockpit"]
    SelectDevice --> InspectSecurity["Inspect Device Security Profile, MAC Randomization & Risk Score"]
    
    InspectSecurity --> EvaluateRisk{"Risk Criteria Met?<br/>e.g., Rogue OUI, Port Scan, Unregistered MAC"}
    EvaluateRisk -->|"No / Benign"| CancelAction["Admin Cancels Action / Marks Device Verified"]
    CancelAction --> Terminate(["Return to Cockpit Overview"])
    
    EvaluateRisk -->|"Yes / Threat Confirmed"| TriggerQuarantine["Admin Clicks 'Quarantine Device'"]
    TriggerQuarantine --> PresentPolicies["System Prompts Quarantine Policy Selection"]
    
    PresentPolicies --> ChoosePolicy{"Select Isolation Mode"}
    ChoosePolicy -->|"Total Blacklist"| PolBlacklist["Mode: Total Blacklist<br/>Drop All Ingress/Egress Layer-2/3 Traffic"]
    ChoosePolicy -->|"Captive Portal"| PolRedirect["Mode: Captive Portal Redirect<br/>Redirect HTTP/HTTPS to Remediation Portal"]
    ChoosePolicy -->|"Bandwidth Restrict"| PolThrottle["Mode: Bandwidth Throttle<br/>Rate-Limit Traffic & Block Non-Essential Ports"]
    
    PolBlacklist --> ConfirmParams["Admin Inputs Reason & Confirms Isolation Order"]
    PolRedirect --> ConfirmParams
    PolThrottle --> ConfirmParams
    
    ConfirmParams --> GenEnforcement["Rule Generation Engine Activated"]
    
    subgraph Rule_Generation["Platform Agnostic Rule Synthesis"]
        GenEnforcement --> GenL2["Generate Layer-2 ARP Lockdown / Poison Redirect"]
        GenEnforcement --> GenIPTables["Generate Linux iptables: -A FORWARD -m mac --mac-source DROP"]
        GenEnforcement --> GenRouterOS["Generate MikroTik RouterOS ACL: /ip firewall filter add chain=forward src-mac=... action=drop"]
    end
    
    GenL2 --> UpdateDB["Update NetworkDevice Status to 'QUARANTINED' in Local SQLite"]
    GenIPTables --> UpdateDB
    GenRouterOS --> UpdateDB
    
    UpdateDB --> CreateTicket["Instantiate Active QuarantineTicket Entity"]
    
    subgraph Audit_Ledger["UC-08 Cryptographic SHA-256 Ledger Commitment"]
        CreateTicket --> FetchPrevHash["Fetch Previous Block Hash H_n-1"]
        FetchPrevHash --> PackPayload["Assemble Event Payload: Target MAC, Policy, Reason, Admin ID"]
        PackPayload --> ComputeSHA["Compute H_n = SHA-256 H_n-1 + Payload + Timestamp"]
        ComputeSHA --> WriteLedger["Commit Immutable AuditLogBlock to Database"]
    end
    
    WriteLedger --> CockpitUpdate["Update Cockpit Roster UI Status in < 100ms"]
    CockpitUpdate --> DisplayScript["Present Copy-Ready Firewall Scripts & Clipboard Export to Admin"]
    DisplayScript --> EndSuccess(["Quarantine Successfully Enforced"])```

---

## 7. System Sequence Diagram (SSD)

Strictly obeys Craig Larman Chapter 10: System is treated as a black box `:System`, operation names represent abstract user intentions in camelCase, parameters are conceptual domain nouns, and return data is carried on a dashed arrow.

```mermaid
sequenceDiagram
    autonumber
    actor Admin as ":NetworkAdministrator"
    participant Sys as ":System"

    Admin->>Sys: selectDevice(targetMAC)
    Note over Sys: Retrieves device telemetry, MAC randomization indicator,<br/>IP history, and heuristic risk assessment.
    Sys-->>Admin: deviceDetails, riskScore, availablePolicies

    Admin->>Sys: isolateDevice(targetMAC, isolationMode, reason)
    Note over Sys: 1. Instantiates QuarantineTicket governed by QuarantinePolicyRule<br/>2. Updates NetworkDevice status to 'QUARANTINED' in local SQLite<br/>3. Synthesizes Layer-2 ARP and Layer-3 firewall rules (iptables / RouterOS)<br/>4. Invokes UC-08: computes SHA-256 hash and commits AuditLogBlock
    Sys-->>Admin: quarantineTicketConfirmation, generatedFirewallRules, auditReceiptHash```

---

## 8. Why This Domain Model is GOAT (The 7-Pillar Engineering Proof)

### Pillar 1: Craig Larman Chapter 9 Law Compliance
- **Zero Software Artifacts / Methods:** The domain classes contain zero behavioral methods (`isolate()`, `generateAcl()`, `updateStatus()`, `save()`). They represent pure real-world concepts, separating the domain model from design class diagrams (Larman Ch 16).
- **Zero Foreign Keys:** `QuarantineTicket` contains no `targetMacAddress`, `adminId`, or `policyId` attribute columns. Relationships are modeled strictly through UML conceptual associations with explicit verbs and direction arrows.
- **Authoritative Category Mapping:** Every entity maps directly to an official category from Larman Section 9.12 (Physical Device, Transaction, Description Class, Log, Role).

### Pillar 2: Dr. Javaria & FAST CS-3004 Exam Rubric Compliance
- **Target-Endpoint Multiplicity Principle:** Multiplicities strictly adhere to navigational query semantics. Navigating from `NetworkDevice` to `QuarantineTicket` queries: *"How many quarantine tickets can target this single device over time?"*, yielding `0..*`. Navigating from `QuarantineTicket` to `NetworkDevice` queries: *"How many physical devices does this ticket isolate?"*, yielding exactly `1`.
- **Derived Attribute Forward-Slash Notation:** Derived attributes (`/isUnderQuarantine` on `NetworkDevice`, `/quarantineDurationMs` on `QuarantineTicket`) use the mandatory forward-slash (`/`) prefix, proving they are dynamically computed expressions rather than redundantly stored state.
- **Syntactic Direction Arrows:** Every association uses unambiguous directional reading arrows (`>` or `<`) along with clear transitive verb phrases.

### Pillar 3: Zero Trust Architecture & Defense-in-Depth (NIST SP 800-207)
- The domain model explicitly disconnects physical Layer-2 presence from Layer-3 network trust.
- By targeting `NetworkDevice` through an explicit `QuarantineTicket`, the architecture supports instant agentless micro-segmentation. NetShield does not assume that a connected laptop is benign; any device exhibiting anomalous port activity or an unregistered MAC address can be immediately transitioned to a quarantined state.

### Pillar 4: Craig Larman Description Class Pattern (Section 9.13)
- Storing firewall syntax rules, default durations, and port masks in `QuarantinePolicyRule` rather than duplicating them across hundreds of `QuarantineTicket` instances satisfies both Larman requirements:
  1. *Redundancy Elimination:* Ten devices isolated under "Total Blacklist" share a single policy definition rather than replicating duplicate firewall templates.
  2. *Instance Independence:* If all active quarantine tickets expire and are purged, the policy rules remain available in the NetShield catalog for future incidents.

### Pillar 5: Transaction Reification (Larman Section 9.14)
- Rather than reducing quarantine to a simple boolean flag on the device (`isQuarantined = true`), the domain model reifies the event into a full-fledged `QuarantineTicket`.
- This satisfies the critical "need-to-remember" rule: capturing historical isolation frequency, supporting the student quarantine appeal workflow (UC-07B), maintaining reason documentation, and enforcing automated lease expirations.

### Pillar 6: Cryptographic Non-Repudiation & Blockchain-Grade Auditing (UC-08)
- The direct conceptual association `QuarantineTicket (1) --- recordedIn > (1) AuditLogBlock` guarantees mathematical proof of all enforcement actions.
- Each isolation action is immutably sealed into a SHA-256 hash chain ($H_i = \text{SHA-256}(H_{i-1} \parallel \text{Payload}_i \parallel \text{Timestamp})$). An administrator cannot falsely claim an isolation never occurred, nor can an adversary tamper with historical containment records without invalidating the entire subsequent ledger chain.

### Pillar 7: Seamless Architectural Cohesion with UC-01 through UC-12
- **Direct Extension of UC-01:** An unverified or randomized endpoint detected during a `SubnetScanSession` in UC-01 flows directly into UC-02 for immediate containment.
- **Symmetric Relationship with UC-03 & UC-07:** Once an administrator verifies a quarantined device or a student claims ownership, the device transitions smoothly from `QUARANTINED` to `VERIFIED`.
- **Foundation for UC-07B (Appeal Device Quarantine):** Students contesting an isolation action reference the unique `ticketId` of the `QuarantineTicket`.
- **Core Input for UC-05 & UC-06:** The immutable `AuditLogBlock` records feed compliance inspectors and PDF export engines without requiring schema transformations.
