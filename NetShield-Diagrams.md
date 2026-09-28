# NetShield Architecture & System Diagrams

This document contains the complete diagrammatic model of the **NetShield** system rendered natively using GitHub Flavored Markdown (Mermaid) alongside the primary high-resolution UML Deliverable 3 diagram.

---

## 1. Deliverable 3 Use Case Diagram (Official Model)

![NetShield Deliverable 3 Pristine Use Case Diagram](diagrams/NetShield_Deliverable3_Use_Case_Diagram.png)

*The raw editable XML modeling file is located at:* [`diagrams/NetShield_Deliverable3_Diagram.drawio.xml`](diagrams/NetShield_Deliverable3_Diagram.drawio.xml)

---

## 2. Clean Layered Architecture Diagram

```mermaid
flowchart TB
    subgraph T1["Tier 1: Presentation Layer - JavaFX"]
        UI_Dash["Admin Cockpit View"]
        UI_Scan["Subnet Scanner Table"]
        UI_Modal["Device Inspector Modal"]
        UI_Diag["Diagnostic Chart & Heatmap"]
        UI_Audit["Tamper-Evident Ledger View"]
        UI_Portal["Student Onboarding Web Portal"]
    end

    subgraph T2["Tier 2: Business Logic & Sentinel Layer"]
        C_Gov["Device Governance Controller"]
        C_Diag["Performance Diagnostic Service"]
        C_Audit["Audit Ledger Orchestrator"]
        C_Appeal["Quarantine Appeal Coordinator"]
        
        subgraph CoreEngines["Core Sentinel Engines"]
            E_Scan["ArpScanEngine"]
            E_Class["MacAddressClassifier - Bit-1 OUI"]
            E_Port["PortAuditor - Non-blocking SocketChannels"]
            E_Jitter["LatencyJitterEngine - Variance Calculator"]
            E_Socket["ProcessSocketAttributor - ProcessHandle API"]
            E_Hash["CryptographicHashChainKernel - SHA-256"]
        end
    end

    subgraph T3["Tier 3: Infrastructure & Persistence Layer"]
        I_SQL[("SQLite Database via JDBC WAL Mode")]
        I_OS["ProcessBuilder OS Bridge - arp, ss, netstat"]
        I_HTTP["Embedded Java HttpServer - Portal & SSE"]
        I_UDP["UdpDatagramSocket Broadcast Engine"]
        I_Crypt["AesGcmCipherEngine - PBKDF2"]
    end

    T1 --> T2
    T2 --> CoreEngines
    CoreEngines --> T3
```

---

## 3. Actor Capability Matrix Diagram

```mermaid
flowchart LR
    Admin["Network Administrator"]
    User["User - Student / Device Owner"]
    OS["OS Network System (System)"]
    Sec["Security Kernel (System)"]

    subgraph SystemBoundary["NetShield LAN Sentinel Boundary"]
        UC1(["UC-01: Scan Network Devices"])
        UC2(["UC-02: Quarantine Rogue Device"])
        UC3(["UC-03: Profile and Authorize Device"])
        UC4(["UC-04: Monitor Subnet Traffic"])
        UC5(["UC-05: Inspect Audit Ledger"])
        UC6(["UC-06: Export Compliance Report"])
        UC7(["UC-07: Claim Device Identity"])
        UC7B(["UC-07B: Appeal Device Quarantine"])
        UC8(["UC-08: Log Audit Event"])
        UC9(["UC-09: Diagnose Network Performance"])
        UC10(["UC-10: Audit Exposed Ports"])
        UC11(["UC-11: Broadcast Subnet Notice"])
        UC12(["UC-12: Diagnose and Remediate Internet Uplink"])
    end

    Admin --> UC1
    Admin --> UC4
    Admin --> UC5
    Admin --> UC11
    Admin --> UC12

    User --> UC7
    User --> UC7B
    User --> UC9
    User --> UC12

    OS --> UC4
    OS --> UC1

    Sec --> UC8

    UC2 -.->|extend| UC1
    UC3 -.->|extend| UC1
    UC10 -.->|extend| UC1
    UC6 -.->|extend| UC5
    UC7B -.->|extend| UC2

    UC2 -.->|include| UC8
    UC10 -.->|include| UC8
    UC12 -.->|include| UC8
    UC7B -.->|include| UC8
```

---

## 4. Device Governance State Machine Diagram

```mermaid
stateDiagram-v2
    [*] --> Discovered: Asynchronous Subnet Sweep (UC-01)
    
    Discovered --> Pending: Device Not in Whitelist
    Discovered --> Authorized: MAC Matches Authorized Whitelist
    
    Pending --> Authorized: Admin Approves (UC-03) or Student Claims (UC-07)
    Pending --> SoftQuarantine: Recognized Policy Violation or Rogue Endpoint (UC-02)
    
    state SoftQuarantine {
        [*] --> CaptivePortalIntercept
        CaptivePortalIntercept --> AppealSubmitted: Student Submits Proof (UC-07B)
        AppealSubmitted --> AutomatedProbe: NetShield Runs Re-Verification Probe
        
        AutomatedProbe --> ProofVerified: Offending Port Closed & Traffic Normal
        AutomatedProbe --> ProofFailed: Port 445 Open / Traffic Spikes Continue
    }

    ProofVerified --> Authorized: Ban Lifted, SHA-256 Logged
    ProofFailed --> StrictBlacklist: Fraudulent Appeal Escalation

    state StrictBlacklist {
        [*] --> Layer2DropAllPackets
        Layer2DropAllPackets --> DisciplinaryEscalation: Incident Pushed to Proctor Cockpit
    }

    Authorized --> SoftQuarantine: Real-Time Anomaly Flagged (UC-04 / UC-10)
    Authorized --> [*]: Device Leaves Subnet
```

---

## 5. Sequence Diagram: Subnet Device Audit (`UC-01`)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Network Administrator
    participant UI as NetShield Cockpit [JavaFX]
    participant ScanService as SubnetAuditService
    participant OS as OS Kernel and ARP Cache
    participant DB as SQLite Registry

    Admin->>UI: Selects Scan Subnet and Confirms CIDR [192.168.1.0/24]
    UI->>ScanService: executeSubnetSweep(cidr)
    activate ScanService
    ScanService->>OS: Dispatches parallel ICMP/UDP probes across 254 hosts
    OS-->>ScanService: Populates OS ARP table with responding MACs
    ScanService->>OS: Reads ARP table from /proc/net/arp or arp -a
    OS-->>ScanService: Returns IP and MAC address pairs
    ScanService->>ScanService: Evaluates Bit-1 of first MAC octet (Randomized vs Physical)
    ScanService->>DB: Upserts discovered records into devices table
    ScanService-->>UI: Emits DiscoveredDeviceList to ObservableList
    deactivate ScanService
    UI-->>Admin: Renders active device roster, highlights rogue and randomized endpoints
```

---

## 6. Entity-Relationship (ER) Diagram (SQLite Schema)

```mermaid
erDiagram
    DEVICES ||--o{ DEVICE_PORTS : has
    DEVICES ||--o{ AUDIT_LOG : references
    DEVICES ||--o{ APPEALS : submits
    ADMINS ||--o{ AUDIT_LOG : executes
    ADMINS ||--o{ BROADCASTS : transmits

    DEVICES {
        string mac_address PK
        string ip_address
        string hostname
        string vendor_oui
        boolean is_randomized_mac
        string status
        string claimed_roll_no
        datetime first_seen
        datetime last_seen
    }

    DEVICE_PORTS {
        int id PK
        string mac_address FK
        int port_number
        string protocol
        string service_banner
        string risk_level
        datetime audited_at
    }

    AUDIT_LOG {
        int block_id PK
        string prev_hash
        string current_hash
        datetime timestamp
        string event_type
        string actor
        string payload_json
    }

    APPEALS {
        int appeal_id PK
        string mac_address FK
        string roll_number
        string student_name
        string status
        string violation_reason
        boolean proof_verified
        datetime submitted_at
    }

    ADMINS {
        int admin_id PK
        string username
        string password_hash
        string role
    }

    BROADCASTS {
        int broadcast_id PK
        string title
        string message_body
        string severity
        datetime dispatched_at
    }
```
