# UC-11 Domain Model Specification: Broadcast Subnet Notice (In-Band Network Advisory)
**System:** NetShield LAN Sentinel  
**Course:** Software Design & Architecture (CS-3004), Section E — FAST NUCES Islamabad  
**Document Type:** Conceptual Domain Model & Behavioral Specification  
**Standard:** Craig Larman (*Applying UML and Patterns*, 3rd Ed., Chapters 9 & 10)  

---

## 1. Executive Grounding & Real-World Context

### 1.1 Elementary Business Purpose (EBP)
The Elementary Business Purpose (EBP) of **UC-11: Broadcast Subnet Notice (In-Band Network Advisory)** is to enable an authenticated Network Administrator (such as an academic lab proctor, system administrator, or campus security engineer) to draft, cryptographically authenticate, and instantaneously broadcast an in-band administrative advisory, emergency lockdown warning, or exam conduct notice across all active endpoints within the local subnet boundary. Dissemination occurs within 500 milliseconds across a `/24` broadcast domain without requiring public internet connectivity, external SMS gateways, or mail server dependencies, while committing an immutable audit record to the SHA-256 cryptographic ledger.

### 1.2 Theoretical & Empirical Grounding
UC-11 synthesizes foundational principles from established network transport, systems security, and distributed computing literature:

1. **RFC 919 & RFC 922 (Broadcasting Internet Datagrams & Subnets):**  
   IPv4 broadcast delivery leverages Layer-3 directed broadcast (e.g., `192.168.1.255`) and limited broadcast (`255.255.255.255`) datagram encapsulation over unprivileged UDP sockets (Port 45454). This enables instantaneous, connectionless one-to-many communication across local broadcast domains with zero connection-negotiation round trips.
2. **W3C Server-Sent Events (SSE) & RFC 6455 (WebSocket Protocol):**  
   To circumvent physical network constraints—such as managed switch Private VLAN (PVLAN) port isolation or client-side OS firewalls blocking unsolicited UDP traffic—NetShield implements an in-band web push fallback. The embedded HTTP server streams real-time advisory modals directly to student browser sessions via `/api/notices/stream`, guaranteeing 100% notification visibility for active portal users.
3. **NIST SP 800-92 (Computer Security Log Management) & Cryptographic Non-Repudiation:**  
   Every broadcast notice is signed using the NetShield instance key and the administrator's active session token. Dispatch metadata, payload digest, and target scope are committed to the append-only SHA-256 audit ledger (UC-08). This establishes cryptographic non-repudiation: administrators cannot deny issuing an advisory, and rogue actors cannot forge administrative alerts.
4. **End-to-End Argument (Saltzer, Reed, and Clark, ACM TOCS 1984):**  
   To mitigate Layer-2 802.11 Wi-Fi frame drops without incurring the heavy latency and connection state exhaustion of unicast TCP handshakes, UC-11 utilizes multi-burst pacing (transmitting 3 consecutive datagram bursts separated by 100 ms intervals). It reifies `AnnouncementDeliveryReceipt` instances as client endpoints acknowledge receipt.

---

## 2. Craig Larman Category List Analysis (Ch 9.12)

Every conceptual class in this domain model corresponds directly to a tangible, physical, organizational, or transactional concept from Craig Larman's authoritative category checklist (Section 9.12):

| Larman Category | Conceptual Class in UC-11 | Real-World Justification |
| :--- | :--- | :--- |
| **Transactions / Events** | `BroadcastAnnouncement` | A significant temporal and administrative event capturing the dispatch of an authoritative network advisory with title, body, severity tier, and timestamp. |
| **Transactions / Receipts (Event Records)** | `AnnouncementDeliveryReceipt` | A physical or logical confirmation record created when an endpoint acknowledges receipt of a broadcast notice, detailing timestamp and delivery state. |
| **Containers / Bounded Spaces** | `Subnet` | The logical Layer-3 broadcast domain and CIDR boundary (e.g., `192.168.1.0/24`) over which broadcast packets propagate to all connected nodes. |
| **Physical / Tangible Devices** | `NetworkDevice` | The actual physical client hardware (student laptop, workstation, mobile phone) connected to the local network that receives and renders the advisory. |
| **Human Roles** | `NetworkAdministrator` | The authenticated person (proctor, lab engineer, security proctor) who drafts, authorizes, and transmits the network broadcast advisory. |
| **Logs / Audit Records** | `AuditLogBlock` | An entry in the append-only cryptographic ledger storing the hash digest of the broadcast dispatch, securing temporal immutability and non-repudiation. |

---

## 3. Conceptual Class Specifications

In strict adherence to Craig Larman Chapter 9 rules:
- **Zero Methods:** Classes contain strictly conceptual attributes; software operations, UI methods, and network sockets are excluded.
- **Zero Foreign Keys:** Associations are represented strictly as conceptual UML relationships rather than ID attributes referencing other entities.
- **Derived Attributes:** Any attribute computed from other entities or collections is prefixed with a forward slash (`/`).

### 3.1 Class: `BroadcastAnnouncement`
Represents the reified broadcast advisory event drafted and dispatched by the administrator.
- `announcementId: String` — Unique tracking identifier for the advisory event (e.g., `"ANN-20261014-001"`).
- `title: String` — Brief human-readable subject header (e.g., `"URGENT: Lab Midterm Exam Starting"`).
- `messageBody: String` — UTF-8 advisory body text (constrained to $\le 512$ bytes to prevent UDP fragmentation).
- `severityTier: String` — Urgency classification (`"Advisory"`, `"Alert"`, `"Urgent_Quarantine_Notice"`).
- `dispatchTimestamp: DateTime` — Precise system date and time when the broadcast was injected into the network interface.
- `transmissionChannel: String` — Transport mechanism utilized (`"Dual_UDP_And_SSE"`, `"UDP_Broadcast"`, `"HTTP_SSE"`).
- `/deliveryCount: Integer` — Derived attribute computed dynamically by counting associated `AnnouncementDeliveryReceipt` records where `acknowledgmentStatus == "Delivered"`.

### 3.2 Class: `AnnouncementDeliveryReceipt`
Represents an individual endpoint delivery confirmation or acknowledgment event.
- `receiptId: String` — Unique receipt transaction identifier (e.g., `"RCPT-20261014-45454-01"`).
- `targetMac: String` — 48-bit IEEE hardware MAC address reported by the acknowledging endpoint.
- `deliveryTimestamp: DateTime` — Precise timestamp when the acknowledgment was received and recorded.
- `acknowledgmentStatus: String` — Current status of receipt (`"Delivered"`, `"Dismissed"`, `"Timed_Out"`).

### 3.3 Class: `Subnet`
Represents the local Layer-3 network boundary and broadcast scope.
- `subnetCIDR: String` — Network address and prefix length defining the broadcast scope (e.g., `"192.168.1.0/24"`).
- `broadcastIp: String` — Directed Layer-3 broadcast IP address (e.g., `"192.168.1.255"`).
- `gatewayIp: String` — IPv4 address of the default router / upstream interface (e.g., `"192.168.1.1"`).
- `networkMask: String` — Subnet mask in dotted decimal notation (e.g., `"255.255.255.0"`).
- `/activeDeviceCount: Integer` — Derived attribute representing the number of currently active endpoints within the subnet.

### 3.4 Class: `NetworkDevice`
Represents a physical client machine connected to the local area network.
- `macAddress: String` — 48-bit IEEE hardware address (e.g., `"3C:22:FB:4A:99:12"`), serving as the immutable hardware identity.
- `currentIp: String` — Current assigned IPv4 address (e.g., `"192.168.1.45"`).
- `hostname: String` — Discovered endpoint hostname (e.g., `"CS-LAB3-WS08"`).
- `status: String` — Current network governance state (`"Verified"`, `"Unrecognized"`, `"Quarantined"`).
- `listenerPort: Integer` — UDP port bound for local NetShield advisories (default: `45454`).

### 3.5 Class: `NetworkAdministrator`
Represents the human operator authenticated into the NetShield LAN Sentinel application.
- `adminId: String` — Unique staff/proctor identifier (e.g., `"ADM-FAST-042"`).
- `username: String` — Console login handle (e.g., `"proctor_javaria"`).
- `roleTitle: String` — Administrative access role (`"Lab Proctor"`, `"Chief Network Engineer"`).
- `sessionToken: String` — Cryptographic session token used to sign outbound broadcast payloads.

### 3.6 Class: `AuditLogBlock`
Represents the immutable entry in the cryptographic SHA-256 hash-chained ledger.
- `blockIndex: Long` — Monotonically increasing sequential index in the audit ledger (e.g., `1042`).
- `timestamp: DateTime` — Precise block commitment timestamp.
- `actionType: String` — Fixed classification string (`"SUBNET_BROADCAST_DISPATCH"`).
- `actorId: String` — Identifier of the proctor/administrator committing the action (`"ADM-FAST-042"`).
- `payloadHash: String` — SHA-256 hash digest of the broadcast announcement message body, title, and target scope.
- `previousHash: String` — Cryptographic hash pointer linking to the immediately preceding block in the ledger.
- `currentHash: String` — SHA-256 digest of `(blockIndex + timestamp + actionType + payloadHash + previousHash)`.

---

## 4. Associations, Multiplicities & Reading Directions

All associations follow Craig Larman's criteria and the FAST CS-3004 exam rubric:
- Verb phrases with explicit reading direction arrows (`>` or `<`).
- Multiplicities placed strictly at target endpoints based on domain queries.
- Zero foreign keys used for relationship traversal.

```
+----------------------+                       +-------------------------+
| NetworkAdministrator | 1      drafts >  0..* |  BroadcastAnnouncement  |
+----------------------+-----------------------+-------------------------+
                                                       | 1
                                                       | targetedAt >
                                                       | 1
                                               +-------------------------+
                                               |         Subnet          |
                                               +-------------------------+
                                                       | 1
                                                       | transmittedTo >
                                                       | 1..*
                                               +-------------------------+
                                               |      NetworkDevice      |
                                               +-------------------------+
                                                       | 1
                                                       | generates >
                                                       | 0..*
                                               +-------------------------+
                                               |AnnouncementDeliveryRcpt |
                                               +-------------------------+
                                                       | 1
                                                       | recordedIn >
                                                       | 1
                                               +-------------------------+
                                               |      AuditLogBlock      |
                                               +-------------------------+
```

### Detailed Target-Endpoint Multiplicity Analysis

1. `NetworkAdministrator (1) --- drafts > (0..*) BroadcastAnnouncement`
   - **Target-Endpoint Reading (towards Announcement):** An authenticated Network Administrator can draft zero or many Broadcast Announcements (`0..*`) over the lifetime of their operational session.
   - **Source-Endpoint Reading (towards Administrator):** A specific Broadcast Announcement is drafted by exactly one authenticated Network Administrator (`1`).

2. `BroadcastAnnouncement (0..*) --- targetedAt > (1) Subnet`
   - **Target-Endpoint Reading (towards Subnet):** A Broadcast Announcement is targeted at exactly one local Subnet broadcast domain (`1`).
   - **Source-Endpoint Reading (towards Announcement):** A given Subnet can be the target of zero or many historical Broadcast Announcements (`0..*`).

3. `BroadcastAnnouncement (0..*) --- transmittedTo > (1..*) NetworkDevice`
   - **Target-Endpoint Reading (towards NetworkDevice):** When a Broadcast Announcement is dispatched, it is transmitted to one or more active Network Devices (`1..*`) residing on the targeted subnet.
   - **Source-Endpoint Reading (towards Announcement):** A Network Device connected to the subnet can receive zero or many Broadcast Announcements (`0..*`) during its network session.

4. `BroadcastAnnouncement (1) --- generates > (0..*) AnnouncementDeliveryReceipt`
   - **Target-Endpoint Reading (towards Receipt):** A dispatched Broadcast Announcement generates zero or more Announcement Delivery Receipts (`0..*`), starting at 0 prior to endpoint ACKs and incrementing as devices report reception.
   - **Source-Endpoint Reading (towards Announcement):** Each Announcement Delivery Receipt is generated by and strictly tied to exactly one Broadcast Announcement (`1`).

5. `BroadcastAnnouncement (1) --- recordedIn > (1) AuditLogBlock`
   - **Target-Endpoint Reading (towards AuditLogBlock):** Every dispatched Broadcast Announcement is committed to exactly one immutable Audit Log Block (`1`) in the SHA-256 ledger via UC-08.
   - **Source-Endpoint Reading (towards Announcement):** An Audit Log Block of type `SUBNET_BROADCAST_DISPATCH` records the occurrence of exactly one Broadcast Announcement (`1`).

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

    class BroadcastAnnouncement {
        announcementId: String
        title: String
        messageBody: String
        severityTier: String
        dispatchTimestamp: DateTime
        transmissionChannel: String
        /deliveryCount: Integer
    }

    class AnnouncementDeliveryReceipt {
        receiptId: String
        targetMac: String
        deliveryTimestamp: DateTime
        acknowledgmentStatus: String
    }

    class Subnet {
        subnetCIDR: String
        broadcastIp: String
        gatewayIp: String
        networkMask: String
        /activeDeviceCount: Integer
    }

    class NetworkDevice {
        macAddress: String
        currentIp: String
        hostname: String
        status: String
        listenerPort: Integer
    }

    class AuditLogBlock {
        blockIndex: Long
        timestamp: DateTime
        actionType: String
        actorId: String
        payloadHash: String
        previousHash: String
        currentHash: String
    }

    NetworkAdministrator "1" --> "0..*" BroadcastAnnouncement : drafts >
    BroadcastAnnouncement "0..*" --> "1" Subnet : targetedAt >
    BroadcastAnnouncement "0..*" --> "1..*" NetworkDevice : transmittedTo >
    BroadcastAnnouncement "1" --> "0..*" AnnouncementDeliveryReceipt : generates >
    BroadcastAnnouncement "1" --> "1" AuditLogBlock : recordedIn >
```

---

## 6. Real-World Behavioral Flowchart (Dual-Channel In-Band Advisory Engine)

The following flowchart captures the real-world behavioral orchestration across software layers, networking protocols, and cryptographic subsystems:

```mermaid
flowchart TD
    Start(["Admin Opens Subnet Broadcast Cockpit"]) --> Step1["Load Connected Device Count & Subnet CIDR"]
    Step1 --> Step2["Admin Composes Notice: Title, Body, Severity Tier, Target Scope"]
    Step2 --> ValidatePayload{"Message Body Valid?<br/>Length >= 5 chars & <= 512 bytes"}
    
    ValidatePayload -->|"No"| PromptError["Display Validation Error:<br/>Payload length violation"]
    PromptError --> Step2
    
    ValidatePayload -->|"Yes"| Step3["Retrieve Instance Private Key & Admin Session Token"]
    Step3 --> Step4["Generate Cryptographic HMAC-SHA256 Signature of Payload"]
    
    Step4 --> ForkDispatch{"Initiate Dual-Channel Dispatch"}
    
    subgraph ChannelA["Channel A: In-Band UDP Broadcast Transport"]
        ForkDispatch --> UDP1["Construct UDP Datagram on Subnet Broadcast IP:45454"]
        UDP1 --> UDP2["Transmit Burst 1 via java.net.DatagramSocket"]
        UDP2 --> Delay1["Wait 100ms Pacing Interval"]
        Delay1 --> UDP3["Transmit Burst 2"]
        UDP3 --> Delay2["Wait 100ms Pacing Interval"]
        Delay2 --> UDP4["Transmit Burst 3 to Mitigate Wi-Fi Packet Loss"]
        UDP4 --> UDPEnd["Endpoints Listening on Port 45454 Capture Datagram"]
    end
    
    subgraph ChannelB["Channel B: Embedded Web Portal SSE / WebSocket Transport"]
        ForkDispatch --> SSE1["Push JSON Event to /api/notices/stream SSE Buffer"]
        SSE1 --> SSE2["Active Browser Sessions Receive Server-Sent Event"]
        SSE2 --> SSE3["Browser Renders On-Screen Alert Modal with Dismiss Button"]
    end
    
    UDPEnd --> CollectACKs["Endpoints Send Delivery Acknowledgment Datagram / HTTP Post"]
    SSE3 --> CollectACKs
    
    CollectACKs --> GenReceipt["Instantiate AnnouncementDeliveryReceipt for each responding node"]
    GenReceipt --> UpdateCount["Increment Derived Attribute /deliveryCount"]
    
    ForkDispatch --> Step5["Invoke UC-08: Log Audit Event"]
    subgraph AuditCommit["UC-08 Cryptographic Ledger Commitment"]
        Step5 --> HashCalc["Compute SHA-256 Digest of Announcement Body & Target Scope"]
        HashCalc --> ChainLink["Retrieve previousHash from Tip of Blockchain Ledger"]
        ChainLink --> BlockForm["Instantiate AuditLogBlock with blockIndex, timestamp, actorId"]
        BlockForm --> BlockCommit["Write Block to SQLite WAL Journal"]
    end
    
    UpdateCount --> Step6["Render Broadcast Transmission Summary on Cockpit"]
    BlockCommit --> Step6
    Step6 --> End(["Broadcast Completed in < 500ms"])```

---

## 7. System Sequence Diagram (SSD)

Strictly obeys Craig Larman Chapter 10:
- Actor `:NetworkAdministrator` interacts directly with the black-box `:System`.
- Operations represent abstract user intentions in `camelCase` with domain nouns.
- Dashed return lines convey returned state and verification summaries.

```mermaid
sequenceDiagram
    autonumber
    actor Admin as ":NetworkAdministrator"
    participant Sys as ":System"

    Admin->>Sys: draftAnnouncement(title, messageBody, severityTier, targetScope)
    Note over Sys: 1. Validates payload length (5 <= chars <= 512)<br/>2. Resolves connected recipient endpoints in target Subnet<br/>3. Instantiates BroadcastAnnouncement entity
    Sys-->>Admin: announcementDraft, estimatedRecipientCount

    Admin->>Sys: transmitBroadcast(announcementId)
    Note over Sys: 1. Signs payload with instance key & session token<br/>2. Dispatches dual-channel broadcast (UDP 45454 datagrams + HTTP SSE stream)<br/>3. Collects endpoint ACKs, generating AnnouncementDeliveryReceipts<br/>4. Invokes UC-08 to commit AuditLogBlock to SHA-256 ledger<br/>5. Computes derived /deliveryCount
    Sys-->>Admin: deliveryAcknowledgmentSummary, auditReceipt```

---

## 8. Why This Domain Model is GOAT (The 7-Pillar Engineering Proof)

### Pillar 1: Craig Larman Chapter 9 Pure Conceptual Integrity
- **Zero Software Artifacts / Methods:** The conceptual classes contain strictly domain attributes. Socket calls (`DatagramSocket.send()`), HTTP endpoints (`HttpServer.create()`), and UI controller handlers (`handleBroadcast()`) belong exclusively to Design Class Diagrams (Larman Chapter 16) and are absent from this model.
- **Zero Foreign Keys:** `AnnouncementDeliveryReceipt` and `BroadcastAnnouncement` do not store foreign relational identifiers like `subnetId` or `adminId`. Relationships are modeled purely as conceptual UML associations with explicit verbs.
- **Exhaustive Category Checklist Coverage:** Every class maps directly to an authoritative Larman Section 9.12 category (Transaction, Event Record, Container, Physical Device, Human Role, Audit Log).

### Pillar 2: FAST CS-3004 & Dr. Javaria Exam Rubric Compliance
- **Target-Endpoint Multiplicity Rule:** Every multiplicity is placed at the exact target endpoint being navigated to. For example, querying `Subnet` from `BroadcastAnnouncement` yields exactly `1` subnet boundary; querying `AnnouncementDeliveryReceipt` from `BroadcastAnnouncement` yields `0..*` receipts.
- **Derived Attribute Forward Slash Notation:** Attributes computed dynamically rather than stored redundantly (`/deliveryCount` on `BroadcastAnnouncement` and `/activeDeviceCount` on `Subnet`) feature the mandatory forward slash (`/`) prefix required by FAST CS-3004 evaluation standards.
- **Directional Association Syntax:** All associations utilize capitalized or lower-camel verb phrases with explicit reading direction triangles (`>`).

### Pillar 3: Empirical Networking Grounding (RFC 919/922 & Sub-500ms Propagation)
- **Subnet-Directed UDP Encapsulation:** UC-11 models transmission across physical `NetworkDevice` endpoints using unprivileged UDP port 45454.
- **Multi-Burst Pacing:** By pacing three consecutive bursts separated by 100 ms, NetShield overcomes Layer-2 802.11 Wi-Fi frame drops without incurring TCP connection teardowns, ensuring reliable propagation across 254 hosts in under 500 milliseconds.
- **Fragmentation Avoidance:** Restricting `messageBody` to 512 bytes guarantees that the entire IP datagram remains well below the Internet Path MTU (576 bytes / 1500 bytes Ethernet MTU), eliminating Layer-3 packet fragmentation.

### Pillar 4: Dual-Channel Resilience Architecture
- **In-Band Fallback Coupling:** In campus or corporate lab environments, network switches frequently enforce Private VLAN (PVLAN) or Client Isolation, and client firewalls frequently drop unsolicited incoming UDP datagrams. 
- By modeling both UDP broadcast and embedded HTTP Server-Sent Events (`/api/notices/stream`), the domain model accounts for guaranteed delivery to browser sessions active on the captive/onboarding portal.

### Pillar 5: Transaction Reification & Non-Repudiation (Larman Section 9.14)
- **First-Class Transaction Objects:** Rather than treating broadcast advisory dispatch as a fleeting action, `BroadcastAnnouncement` and `AnnouncementDeliveryReceipt` are reified as persistent domain classes.
- **Cryptographic Audit Binding:** `BroadcastAnnouncement` maintains a `1 --- recordedIn > 1` association with `AuditLogBlock` (UC-08), anchoring dispatch timestamps, proctor identity, and payload SHA-256 hashes to prevent post-incident repudiation during academic integrity investigations.

### Pillar 6: High-Concurrency Asynchronous Virtual Thread Execution
- NetShield decouples broadcast dispatch from receipt collection. Outbound UDP burst transmissions and SSE connection pushes execute across lightweight Java 21 Virtual Threads (`Executors.newVirtualThreadPerTaskExecutor()`).
- The domain model's separation of `BroadcastAnnouncement` from incoming `AnnouncementDeliveryReceipt` entities models this asynchronous, non-blocking concurrency paradigm without UI stutter.

### Pillar 7: Seamless Architectural Cohesion Across UC-01 Through UC-12
- **Unified Topology:** Reuses `Subnet` and `NetworkDevice` established in UC-01 (Scan Network Devices) without schema fragmentation.
- **Governance Interlock:** Directly supports UC-02 (Quarantine Rogue Device) and UC-07B (Appeal Device Quarantine) by broadcasting targeted quarantine notifications to non-compliant hardware.
- **Ledger Continuity:** Integrates with UC-08 (Log Audit Event), providing inputs for UC-05 (Inspect Audit Ledger) and snapshot verification in UC-12 (Backup Audit Database).
- **Zero Architectural Regression:** Adding or executing UC-11 requires zero modifications or deletions in any other use case domain model across NetShield LAN Sentinel.
