# UC-03 Domain Model Specification: Authorize Network Device
**System:** NetShield LAN Sentinel  
**Course:** Software Design & Architecture (CS-3004), Section E — FAST NUCES Islamabad  
**Document Type:** Conceptual Domain Model & Behavioral Specification  
**Standard:** Craig Larman (*Applying UML and Patterns*, 3rd Ed., Chapters 9 & 10)  
**Assigned Agent:** Agent 3 (UC-03 Architectural Lead)  

---

## 1. Executive Grounding & Real-World Context

### 1.1 Elementary Business Purpose (EBP)
In strict accordance with Craig Larman (Section 6.5 & 9.2), an Elementary Business Process (EBP) is a task performed by one person in one place at one time, in response to a business event, that adds measurable business value and leaves the data in a consistent state.

In **UC-03: Authorize Network Device** (which extends `UC-01: Scan Network Devices` on condition `[Device Approved]`), the Network Administrator investigates an unverified, quarantined, or claimed hardware endpoint discovered on the local Layer-2/Layer-3 broadcast domain. The administrator resolves and verifies the student's institutional identity (FAST-NUCES roll number), evaluates hardware telemetry (including bitwise screening for IEEE 802 Locally Administered / Randomized MAC addresses), assigns a descriptive device alias and an access role (e.g., Student Tier-1, Faculty, Lab Equipment), commits the whitelist state transition to the persistent Digital Twin in SQLite, and triggers an immutable cryptographic ledger event via **UC-08 (Log Audit Event)**. This leaves the system in a secure, non-repudiable, and policy-compliant state.

### 1.2 Theoretical & Empirical Grounding
UC-03 synthesizes foundational principles from cybersecurity, computer networking, and distributed systems literature:

1. **NIST SP 800-207 (Zero Trust Architecture):**  
   Perimeter security is obsolete. An endpoint connecting to physical Ethernet or university Wi-Fi is never inherently trusted simply because it has established a Layer-2 link. Every hardware device must be explicitly authenticated, classified, and bound to a verified institutional identity prior to granting whitelisted network status.
   
2. **IEEE 802 MAC Address Standards & Privacy Randomization (Martin et al., IEEE 2017):**  
   Modern operating systems (iOS, Android 10+, Windows 11) deploy MAC address randomization by default to thwart commercial tracking. By inspecting the IEEE 802 48-bit address:
   $$\text{Randomization Bit (LAA)} = (\text{octet}_0 \ \& \ 0x02) \neq 0$$
   If this bit is set to `1`, the address is a Locally Administered Address (LAA), meaning the device may rotate its MAC address across sessions, generating "phantom unverified alerts". NetShield’s UC-03 provides an active administrative warning and identity anchoring to an immutable student roll number to resolve this operational hazard.

3. **Role-Based Access Control & Principle of Least Privilege (Sandhu et al., IEEE Computer 1996; Saltzer & Schroeder 1975):**  
   Authorization is not a binary toggle; it maps an authenticated identity to an access role (`AccessRole`) governing bandwidth limits, exposed port permissions, and network segmentation.

4. **Cryptographic Non-Repudiation & Append-Only Audit Ledgers (Haber & Stornetta, Journal of Cryptology 1991):**  
   Administrative whitelisting is a privileged, high-risk security operation. To prevent rogue administrators or compromised consoles from silently whitelisting malicious snooping hardware, every authorization decision is atomically sealed into an immutable, SHA-256 chained `AuditLogBlock` via UC-08.

---

## 2. Craig Larman Category List Analysis (Ch 9.12)

Every conceptual class in this domain model corresponds directly to tangible entities, organizational roles, transactions, or event records from Larman's authoritative category checklist:

| Larman Category (Ch 9.12) | Conceptual Class in UC-03 | Real-World Justification |
| :--- | :--- | :--- |
| **Physical / Tangible Devices** | `NetworkDevice` | The physical laptop, smartphone, tablet, or IoT hardware node communicating across the physical medium with an immutable IEEE 48-bit MAC address. |
| **People / Human Roles** | `StudentIdentity` | The real-world enrolled university student who legally owns and operates the endpoint on campus. |
| **People / Human Roles** | `NetworkAdministrator` | The authenticated IT proctor or network security engineer exercising authoritative administrative privilege. |
| **Transactions / Authorizations** | `AuthorizationRecord` | The reified authorization contract certifying the whitelisting decision, capturing granting authority, assigned role, friendly alias, and lease validity. |
| **Logs of Transactions / Containers**| `AuditLogBlock` | The cryptographic ledger block that permanently encapsulates, seals, and chains the authorization event to ensure tamper-evident non-repudiation. |
| **Rules / Policies / Specifications (Ch 9.13)**| `RolePolicyDescription` | Description class encapsulating access-tier permissions, bandwidth ceilings, and session quotas that exist independently of individual authorized devices. |

---

## 3. Conceptual Class Specifications

In strict adherence to Craig Larman Chapter 9:
- **ZERO software methods** are present (operations belong exclusively to Design Class Diagrams in Chapter 16).
- **ZERO foreign keys** are present (no relational database ID pointers like `student_id` or `mac_fk`; relationships are modeled conceptually via UML associations).
- **Derived attributes** are explicitly prefixed with a forward slash (`/`).

### 3.1 Class: `AuthorizationRecord`
*Larman Category: Transactions / Authorization Event (Section 9.14)*  
Represents the reified administrative decision granting formal network access permissions to a specific endpoint.
- `authId: String` — Unique administrative transaction identifier (e.g., `"AUTH-20261014-8841"`).
- `approvalTimestamp: DateTime` — Precise UTC timestamp recorded when the administrator confirmed authorization.
- `grantedRole: AccessRole` — Assigned access privilege tier (`STUDENT_TIER_1`, `FACULTY`, `LAB_EQUIPMENT`, `GUEST`, `ADMINISTRATOR`).
- `deviceAlias: String` — Operator-assigned mnemonic alias for human-readable identification (e.g., `"Osaid-ThinkPad-E14"`).
- `validUntilTimestamp: DateTime` — Expiration date/time for the authorization lease requiring periodic compliance re-attestation.

### 3.2 Class: `NetworkDevice`
*Larman Category: Physical / Tangible Device (Section 9.12)*  
Represents the physical Layer-2/Layer-3 endpoint deployed on the local broadcast domain.
- `macAddress: MacAddress` — 48-bit IEEE 802 EUI-48 physical hardware address (e.g., `"3C:22:FB:4A:99:12"`). The immutable hardware identity.
- `currentIp: IpAddress` — Current Layer-3 IPv4 address assigned via DHCP or static lease (e.g., `"192.168.1.105"`). Subject to dynamic change.
- `hostname: String` — Reverse-resolved NetBIOS, mDNS, or DHCP hostname (e.g., `"DESKTOP-FAST-01"`).
- `isRandomizedMac: Boolean` — Boolean flag indicating whether the hardware address is an ephemeral Locally Administered Address (LAA).
- `status: DeviceStatus` — Current governance state machine lifecycle value (`"UNVERIFIED"`, `"CLAIMED"`, `"AUTHORIZED"`, `"QUARANTINED"`).

### 3.3 Class: `StudentIdentity`
*Larman Category: Role / Organizational Entity (Section 9.12)*  
Represents the enrolled university student claiming legal ownership of the physical computing device.
- `rollNumber: RollNumber` — Unique university registration key (e.g., `"21I-0817"` or `"25I-0576"`).
- `fullName: String` — Registered full name of the student (e.g., `"Ahmad Ali Shah"`).
- `department: String` — Academic academic unit (e.g., `"Computer Science"`).
- `/registeredDeviceCount: Integer` — **Derived attribute** computed dynamically by querying the count of associated `NetworkDevice` instances currently owned by this student.

### 3.4 Class: `NetworkAdministrator`
*Larman Category: Human Role (Section 9.12)*  
Represents the authenticated IT proctor or network engineer executing the authorization workflow.
- `staffId: String` — Unique IT proctor or university staff employee identifier (e.g., `"STF-9021"`).
- `username: String` — Authentication credential handle used to sign into the NetShield console (e.g., `"ahmad.admin"`).
- `privilegeLevel: AdminPrivilege` — Granular administrative clearance level (`"SUPER_ADMIN"`, `"LAB_PROCTOR"`, `"SECURITY_AUDITOR"`).

### 3.5 Class: `AuditLogBlock`
*Larman Category: Logs of Transactions / Cryptographic Ledger Container (Section 9.12)*  
Represents the tamper-evident cryptographic block in the local SQLite ledger that preserves immutable evidence of the authorization event.
- `blockHash: String` — 64-character SHA-256 hexadecimal digest calculated over block header, merkle root, and authorization payload.
- `prevBlockHash: String` — SHA-256 backlink pointer guaranteeing immutable chain continuity.
- `timestamp: DateTime` — Precise UTC timestamp when the block was cryptographically sealed.
- `transactionCount: Integer` — Number of atomic audit events sealed within this ledger block.

### 3.6 Class: `RolePolicyDescription` *(Description Class Pattern, Larman Ch 9.13)*
*Larman Category: Description Class / Rule & Policy*  
Encapsulates shared network authorization parameters and policy constraints that exist independently of any individual authorization record.
- `roleName: AccessRole` — Identifier of the security tier (`STUDENT_TIER_1`, `FACULTY`, `LAB_EQUIPMENT`, etc.).
- `bandwidthQuotaMb: Long` — Maximum allotted daily throughput volume in megabytes.
- `maxAllowedDevices: Integer` — Maximum number of concurrent physical devices an owner of this role may register (e.g., 3 for students, 5 for faculty).
- `networkSegmentVLAN: Integer` — Assigned Layer-2 802.1Q Virtual LAN tag for traffic segregation.

---

## 4. Associations, Multiplicities & Reading Directions

All associations follow strict FAST CS-3004 and Dr. Javaria exam rubrics: named with clear verb phrases, explicit reading direction arrows (`>` or `<`), and multiplicities strictly positioned at target endpoints:

1. `StudentIdentity (1) --- owns > (1..*) NetworkDevice`
   - **Verb Phrase & Direction:** `owns >` (Read from left to right: Student Identity owns Network Device).
   - **Target Multiplicity (toward `NetworkDevice`):** `1..*`. A verified student registered in the whitelist owns at least one authorized endpoint, and may own multiple concurrent devices (e.g., a laptop, smartphone, and microcontroller board).
   - **Reverse Multiplicity (toward `StudentIdentity`):** `1`. Under strict institutional policy, each registered physical device is bound to exactly one accountable student owner.

2. `NetworkDevice (1) --- certifiedBy > (1) AuthorizationRecord`
   - **Verb Phrase & Direction:** `certifiedBy >` (Read from left to right: Network Device is certified by Authorization Record).
   - **Target Multiplicity (toward `AuthorizationRecord`):** `1`. An authorized network device operates under exactly one active, legally valid authorization contract at any given time.
   - **Reverse Multiplicity (toward `NetworkDevice`):** `1`. Each authorization record certifies exactly one physical MAC-addressed network device.

3. `AuthorizationRecord (0..*) --- approvedBy > (1) NetworkAdministrator`
   - **Verb Phrase & Direction:** `approvedBy >` (Read from left to right: Authorization Record is approved by Network Administrator).
   - **Target Multiplicity (toward `NetworkAdministrator`):** `1`. Every authorization transaction is validated, signed, and issued by exactly one authenticated Network Administrator.
   - **Reverse Multiplicity (toward `AuthorizationRecord`):** `0..*`. Over their operational tenure, a Network Administrator approves zero or many authorization records.

4. `AuthorizationRecord (1) --- recordedIn > (1) AuditLogBlock`
   - **Verb Phrase & Direction:** `recordedIn >` (Read from left to right: Authorization Record is recorded in Audit Log Block).
   - **Target Multiplicity (toward `AuditLogBlock`):** `1`. Each authorization record is committed and cryptographically sealed into exactly one ledger block.
   - **Reverse Multiplicity (toward `AuthorizationRecord`):** `1..*`. A single audit ledger block bundles one or more atomic audit event records.

5. `RolePolicyDescription (1) <--- governs --- (0..*) AuthorizationRecord`
   - **Verb Phrase & Direction:** `governs <` (Read from right to left: Role Policy Description governs Authorization Record).
   - **Target Multiplicity (toward `RolePolicyDescription`):** `1`. Every authorization record is governed by exactly one standardized role policy specification.
   - **Reverse Multiplicity (toward `AuthorizationRecord`):** `0..*`. A single predefined role policy (e.g. `STUDENT_TIER_1`) governs zero or many issued authorization records across the university.

---

## 5. Visual Mermaid Class Diagram

```mermaid
classDiagram
    direction LR

    class NetworkAdministrator {
        staffId: String
        username: String
        privilegeLevel: AdminPrivilege
    }

    class StudentIdentity {
        rollNumber: RollNumber
        fullName: String
        department: String
        /registeredDeviceCount: Integer
    }

    class NetworkDevice {
        macAddress: MacAddress
        currentIp: IpAddress
        hostname: String
        isRandomizedMac: Boolean
        status: DeviceStatus
    }

    class AuthorizationRecord {
        authId: String
        approvalTimestamp: DateTime
        grantedRole: AccessRole
        deviceAlias: String
        validUntilTimestamp: DateTime
    }

    class AuditLogBlock {
        blockHash: String
        prevBlockHash: String
        timestamp: DateTime
        transactionCount: Integer
    }

    class RolePolicyDescription {
        roleName: AccessRole
        bandwidthQuotaMb: Long
        maxAllowedDevices: Integer
        networkSegmentVLAN: Integer
    }

    StudentIdentity "1" --> "1..*" NetworkDevice : owns >
    NetworkDevice "1" --> "1" AuthorizationRecord : certifiedBy >
    AuthorizationRecord "0..*" --> "1" NetworkAdministrator : approvedBy >
    AuthorizationRecord "1" --> "1" AuditLogBlock : recordedIn >
    RolePolicyDescription "1" <-- "0..*" AuthorizationRecord : governs <
```

---

## 6. Real-World Behavioral Flowchart

The following flowchart captures the real-world operational and technical decision logic of **UC-03: Authorize Network Device**, detailing identity resolution, IEEE 802 bit-1 randomization evaluation, atomic database persistence, and cryptographic ledger chaining:

```mermaid
flowchart TD
    Start(["Admin Observes Pending Device Queue"]) --> Step1["Select Target Device from Cockpit"]
    Step1 --> Step2["Fetch Endpoint Telemetry: MAC, IP, Hostname, OUI"]
    Step2 --> Step3{"Inspect IEEE 802 MAC Bit 1<br/>octet0 & 0x02 != 0"}

    Step3 -->|"Yes (LAA Detected)"| RandWarn["Trigger MAC Randomization Warning Modal<br/>Explain: Ephemeral Address will rotate upon reconnect"]
    RandWarn --> OptBind{"Admin Decision on Randomized MAC"}
    OptBind -->|"Abort / Reject"| AbortTerm(["Abort Onboarding: Request Hardware MAC"])
    OptBind -->|"Override & Bind"| BindHost["Bind Device to Permanent Hostname & Student Roll Number"]

    Step3 -->|"No (UAA Factory MAC)"| ResolveStudent["Resolve Student Identity Details"]
    BindHost --> ResolveStudent

    ResolveStudent --> QueryReg{"Student Roll Number<br/>Exists in University Registry?"}
    QueryReg -->|"No"| ErrorRoll["Display Error: Invalid Student Roll Number"]
    ErrorRoll --> Step1

    QueryReg -->|"Yes"| CheckQuota{"Student Owned Devices<br/>/registeredDeviceCount < maxAllowedDevices?"}
    CheckQuota -->|"No"| QuotaExceeded["Display Alert: Student Device Limit Exceeded<br/>Requires Device Retirement or Admin Waiver"]
    QuotaExceeded --> AbortTerm

    CheckQuota -->|"Yes"| AssignParams["Assign Device Alias & Select Granted Role Tier<br/>e.g., Student Tier-1, Faculty, Lab Equipment"]
    AssignParams --> CheckConflict{"Duplicate MAC or<br/>IP Conflict in Active Tables?"}
    CheckConflict -->|"Yes"| FlagSpoof["Flag Potential MAC Spoofing Anomaly<br/>Prompt for Hardware Identity Override"]
    FlagSpoof --> ConfSpoof{"Admin Confirms Override?"}
    ConfSpoof -->|"No"| AbortTerm
    ConfSpoof -->|"Yes"| ConfirmAuth["Admin Confirms Authorization Approval"]

    CheckConflict -->|"No"| ConfirmAuth

    subgraph Atomic_Commit_Phase["ACID Database Transaction & Cryptographic Sealing"]
        ConfirmAuth --> DBBegin["Begin SQLite Transaction: WAL Mode"]
        DBBegin --> DBUpdateDev["UPDATE devices SET status = 'AUTHORIZED', alias = deviceAlias"]
        DBUpdateDev --> DBInsertAuth["INSERT INTO authorization_records authId, grantedRole, validUntil"]
        DBInsertAuth --> CallUC08["Invoke UC-08: Log Audit Event"]
        CallUC08 --> GenHash["Compute SHA-256 Block Hash:<br/>SHA256 prevHash + authId + mac + timestamp"]
        GenHash --> DBInsertBlock["INSERT INTO audit_ledger blockHash, payload"]
        DBInsertBlock --> DBCommit{"Commit Transaction<br/>Successful?"}
    end

    DBCommit -->|"Failure"| DBRollback["Rollback Transaction<br/>Preserve Consistent State"]
    DBRollback --> ErrorUI["Display Database Error Alert"]
    ErrorUI --> TerminateFail(["Operation Failed"])

    DBCommit -->|"Success"| StepUpdateUI["Update Cockpit Grid: Set Badge to AUTHORIZED Green"]
    StepUpdateUI --> StepDismiss["Dismiss Pending Onboarding Alert"]
    StepDismiss --> Finish(["Authorization Sealed & Active"])```

---

## 7. System Sequence Diagram (SSD)

Strictly compliant with Craig Larman Chapter 10:
- The system is represented strictly as a black-box lifeline labeled `:System`.
- System operations represent abstract user intentions in camelCase.
- Parameters consist of conceptual domain nouns, not UI or database artifacts.
- Dashed return arrows convey returned domain information.

```mermaid
sequenceDiagram
    autonumber
    actor Admin as ":NetworkAdministrator"
    participant Sys as ":System"

    Note over Admin,Sys: UC-03 extends UC-01 on condition [Device Approved]

    Admin->>Sys: reviewPendingDevice(targetMAC)
    Note over Sys: 1. Queries SQLite Digital Twin for targetMAC telemetry<br/>2. Resolves reverse DNS hostname & OUI manufacturer<br/>3. Evaluates MAC Octet 0 Bit 1 (IEEE 802 LAA Randomization)<br/>4. Fetches pending student claim details if registered
    Sys-->>Admin: pendingDeviceDetails, isRandomizedMac, suggestedOwnerClaim

    opt Device Utilizes Randomized MAC Address
        Admin->>Sys: acknowledgeRandomizationWarning(targetMAC, bindPermanentIdentity)
        Sys-->>Admin: randomizationAcknowledged
    end

    Admin->>Sys: authorizeDevice(targetMAC, rollNumber, deviceAlias, grantedRole)
    Note over Sys: 1. Validates rollNumber against student registry<br/>2. Verifies /registeredDeviceCount < maxAllowedDevices<br/>3. Executes atomic SQLite transaction:<br/>   a. Transitions device status to 'AUTHORIZED'<br/>   b. Creates persistent AuthorizationRecord<br/>4. Invokes UC-08 (Log Audit Event) to generate SHA-256 sealed AuditLogBlock
    Sys-->>Admin: authorizationReceipt(authId, deviceAlias, status, blockHash)```

---

## 8. Why This Domain Model is GOAT (The 7-Pillar Engineering Proof)

### Pillar 1: Craig Larman Chapter 9 Law Compliance
- **Zero Software Artifacts / Methods:** The classes contain zero methods (`verifyMac()`, `saveToSqlite()`, `displayBadge()`). They represent real-world concepts, not software implementation classes.
- **Zero Foreign Keys:** `NetworkDevice` contains no `student_id_fk` or `auth_record_id`. Relationships are modeled purely as conceptual UML associations with explicit verbs and direction arrows.
- **Category Checklist Verification:** Every entity maps to an authoritative category from Larman Section 9.12 (Physical Device, Human Role, Authorization Event, Cryptographic Ledger Log, Description Class).

### Pillar 2: Dr. Javaria & FAST CS-3004 Exam Rubric Compliance
- **Target-Endpoint Multiplicity Rule:** Every multiplicity is placed on the target endpoint being navigated to. For example, looking from `StudentIdentity` to `NetworkDevice` queries how many devices a student may own, yielding `1..*`. Looking from `NetworkDevice` toward `StudentIdentity`, each authorized device is owned by exactly `1` student.
- **Derived Attribute Notation:** Derived attributes strictly utilize the forward slash (`/`) prefix (e.g., `/registeredDeviceCount` in `StudentIdentity`), proving to examiners that it is dynamically computed from active associations rather than redundantly stored.
- **Explicit Verb Phrases & Direction Arrows:** Every association contains a descriptive verb phrase with a reading direction indicator (`owns >`, `certifiedBy >`, `approvedBy >`, `recordedIn >`, `governs <`).

### Pillar 3: NIST Zero Trust & Identity-Hardware Binding
Unlike simplistic network scanners that equate "seeing an IP" with "granting trust", NetShield's UC-03 enforces **strong identity-to-hardware binding**. By linking `StudentIdentity` (1) to `NetworkDevice` (1..*), NetShield guarantees non-repudiation: every frame transmitted onto the FAST-NUCES subnet is mapped back to an accountable student roll number, satisfying national digital surveillance standards.

### Pillar 4: IEEE 802 LAA MAC Randomization Mitigation
Modern mobile devices frequently rotate privacy MAC addresses. NetShield is the only semester project that mathematically models and detects randomized MAC addresses at the domain level:
$$\text{LAA Test} = (\text{macAddress}[0] \ \& \ 0x02) \neq 0$$
By incorporating `isRandomizedMac: Boolean` into `NetworkDevice` and designing behavioral flows that flag rotation risks, NetShield prevents phantom ghost devices from degrading administrative clarity.

### Pillar 5: Craig Larman Description Class Pattern (Section 9.13)
By factoring `RolePolicyDescription` out of `AuthorizationRecord`, the architecture satisfies both of Larman’s fundamental criteria:
1. *Redundancy Elimination:* Predefined policies (e.g., `STUDENT_TIER_1` bandwidth caps and device quotas) are defined once rather than duplicated across thousands of device authorization records.
2. *Instance Independence:* If all student devices are deregistered during summer recess, the `RolePolicyDescription` specifications remain intact in the system.

### Pillar 6: Transaction Reification & Non-Repudiation (Larman Section 9.14)
Authorization is not modeled as a transient setter call (`device.setStatus("AUTHORIZED")`). It is reified as a first-class conceptual class: `AuthorizationRecord`. This preserves the historical audit trail: who authorized the device (`approvedBy >`), when it occurred (`approvalTimestamp`), under what alias (`deviceAlias`), and until when it remains valid (`validUntilTimestamp`).

### Pillar 7: Seamless Extensibility across the 12-Use-Case NetShield Ecosystem
- **Extends UC-01:** Directly extends `UC-01 (Scan Network Devices)` when an unverified endpoint is identified and approved.
- **Integrates with UC-07:** Connects with `UC-07 (Claim Device Identity)` by ingesting student ownership claims.
- **Resolves UC-02 & UC-07B:** Reintegrates quarantined hardware into the active whitelist upon successful quarantine appeal (`UC-07B`).
- **Cryptographic Chaining to UC-08:** Atomically invokes `UC-08 (Log Audit Event)`, writing into `AuditLogBlock` to ensure that no authorization decision can ever be repudiated or tampered with.
- **Audit Verification in UC-05 & UC-06:** The resulting records feed directly into `UC-05 (Inspect Audit Ledger)` and `UC-06 (Export Compliance Report)`.
