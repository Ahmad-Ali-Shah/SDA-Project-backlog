# 🏛️ NetShield LAN Sentinel: Master Domain Modeling & SSD Architecture Dossier
**Course:** CS-3004 Software Design & Architecture — FAST NUCES Islamabad  
**Engineers:** Ahmad Ali Shah (25i-0817) & Muhammad Osaid Zahid (25i-0576) | **Section:** CS-E  
**Corpus Audited:** Craig Larman (3rd Edition, Chapters 9–16), Dr. Javaria Imtiaz's 16 Lecture Decks, FAST Mid 1/Mid 2/Finals, NetShield Deliverables 1–3, and 12 Research Backlog Papers.

---

## 📑 Executive Overview & Road Map

This master dossier synthesizes every requirement, rule, heuristic, and diagram needed to construct the **100% textbook-grade Conceptual Domain Model** and **System Sequence Diagrams (SSDs)** for all 12 use cases of **NetShield LAN Sentinel**.

```
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                        THE 4-PILLAR ARCHITECTURAL FRAMEWORK                           │
├──────────────────────────┬──────────────────────────┬─────────────────────────────────┤
│ PILLAR 1: CRAIG LARMAN   │ PILLAR 2: FAST EXAM      │ PILLAR 3: NETSHIELD             │
│ CHAPTERS 9–16 LAWS       │ DOs & DON'Ts             │ RESEARCH & USE CASES            │
│ • Category List (9.5)    │ • Strict Negative Filters│ • 12 Fully Dressed EBPs         │
│ • Description Class(9.13)│ • Parameter Syntax       │ • IEEE Bit-b1 MAC Randomization │
│ • Need-to-Remember (9.14)│ • Black-Box Lifelines    │ • ARP Sweeping & Socket Probing │
│ • No Foreign Keys (9.14) │ • UML 2 Interaction Box  │ • SHA-256 Chained Audit Trail   │
└──────────────────────────┴──────────────────────────┴─────────────────────────────────┘
                                           │
                                           ▼
┌───────────────────────────────────────────────────────────────────────────────────────┐
│ PILLAR 4: THE 12 USE CASES TO DOMAIN & SSD MAPPING BLUEPRINT                          │
│ • UC-01 to UC-12: Classes, Attributes, Multiplicities, SSD Signatures, & Returns      │
└───────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 📚 PILLAR 1: Craig Larman's Chapters 9–16 Architectural Audit

### 1. Chapter 9: Domain Models (Conceptual Classes & Relationships)
* **What it IS (Larman 9.2):** A visual dictionary of real-world conceptual classes, associations, and attributes in the problem space. Lowers the *representational gap* between reality and software.
* **What it is NOT (Larman 9.2):** It is NOT software code. It has **NO methods**, **NO database foreign keys**, and **NO UI widgets**.
* **The 10 Conceptual Class Categories (Larman Table 9.1):**
  1. *Business Transactions:* `QuarantineAction`, `IdentityClaim`, `DiagnosticSession`, `AnnouncementDispatch`.
  2. *Transaction Line Items:* `InspectedPortEntry`, `DiscoveredDeviceRecord`.
  3. *Product/Service Specifications:* `DeviceSecurityProfile` (describes manufacturer, VLAN, policy tier).
  4. *Physical Objects:* `NetworkDevice` (physical MAC, network interface).
  5. *Roles of People:* `NetworkAdministrator`, `StudentUser`.
  6. *Places:* `SubnetArea`, `ComputerLab`.
  7. *Catalogs:* `OUIHardwareCatalog` (IEEE MAC prefix database).
  8. *Containers:* `LocalSubnet`, `QuarantinePool`.
  9. *Policies / Rules:* `AccessPolicy`, `BandwidthThresholdRule`.
  10. *Records / Financial / Work Logs:* `AuditLogBlock` (cryptographic record).
* **The Description Class Pattern (Larman 9.13):**
  - **Mandatory When:**
    1. There needs to be metadata about an item independent of whether physical copies exist.
    2. Deleting a physical instance would erase critical policy/catalog information.
    3. It avoids duplicating identical text/pricing/policies across hundreds of physical items.
  - **Applied to NetShield:**  
    `DeviceSecurityProfile (1) <--- describes --- (0..*) NetworkDevice`.  
    A lab has 40 identical HP laptops. If 39 disconnect, the system must not duplicate 40 identical policy rules, nor should disconnecting devices delete the security policy.
* **The "Need-to-Remember" Association Rule (Larman 9.14):**
  - Only show an association if the system must maintain long-term memory of the relationship.
  - A transient ping packet crossing a wire is NOT an association. A committed quarantine ticket linked to a device IS an association.
* **No Foreign Keys Rule (Larman 9.14 / Figure 9.25):**
  - Conceptual classes relate **strictly via association lines**, never via foreign key attributes (e.g. `deviceMAC` inside `StudentUser` is forbidden; draw a line between `StudentUser` and `NetworkDevice`).
* **Report Objects Rule (Larman 9.9):**
  - Exclude temporary UI summaries unless they confer legal/compliance standing. In NetShield, `ComplianceReport` is retained because it serves as an immutable compliance artifact for university audits.

### 2. Chapter 10: System Sequence Diagrams (SSDs)
* **Black-Box Principle (Larman 10.2):** The entire system is represented as a single black box: `:System` (or `:NetShieldSystem`). Internal components (`:DB`, `:ARPScanner`, `:UI`) are strictly forbidden.
* **System Event vs System Operation (Larman 10.6):**
  - *System Event:* An external input generated by an actor.
  - *System Operation:* The public interface method offered by `:System` to handle the event.
  - *Naming Grammar:* camelCase, active verb, abstract domain intent (`scanSubnet(subnetCIDR)`, not `clickScanButton()`).
* **Inter-System Collaborations (Larman 10.7):** Secondary supporting actors (`:OSNetworkSystem`) appear on the right side of `:System`.

### 3. Chapter 11: Operation Contracts
* **The 4 Postcondition Categories (Larman 11.4):**
  1. *Instance Creation & Deletion:* `A QuarantineTicket qt was created.`
  2. *Association Formed / Broken:* `qt was associated with NetworkDevice.`
  3. *Attribute Modification:* `NetworkDevice.status became ISOLATED.`
* **Rule:** Always expressed in **declarative past tense**!

### 4. Chapter 13 & 14: Logical Architecture & Model-View Separation
* **Model-View Separation Principle (Larman 13.7):**
  - Domain objects (e.g. `NetworkDevice`, `MacClassifier`) have zero knowledge of JavaFX or UI widgets.
  - Non-domain objects (UI, CLI) do not execute business logic; they delegate to GRASP controllers.

### 5. Chapter 15 & 16: UML Interaction & Design Class Diagrams
* **Interaction Frames (Larman 15.4):**
  - `loop [guard]`: Iterative repetition across collections.
  - `alt [guard] / [else]`: Mutually exclusive conditional pathways.
  - `opt [guard]`: Optional execution.

---

## ⚖️ PILLAR 2: The FAST Exam "DOs & DON'Ts" Master Rulebook

| Area | ❌ STRICTLY FORBIDDEN (Instant Marks Deduction) | ✅ THE FAST 100% MASTER MOVE (Full Marks) |
|---|---|---|
| **Domain Model: Methods** | Writing operations in classes: `scan()`, `isolate()`. | Keep 3rd compartment completely blank or omit it. |
| **Domain Model: Foreign Keys** | Putting IDs inside related classes: `macAddress` in `Student`. | Draw an association line labeled `owns >` with multiplicities. |
| **Domain Model: UI / Hardware** | Adding `Screen`, `Database`, `Scanner`, `Router`, `Lobby`. | Model domain entities: `NetworkDevice`, `QuarantineTicket`, `AuditLog`. |
| **Domain Model: State Trap** | Creating classes for temporary states: `Isolated`, `OnLeave`. | Model as an attribute (`status : DeviceState`) or multiplicity `0..*`. |
| **Domain Model: Derived Values** | Writing `total` or `riskScore` without a slash. | Add a leading slash: `/riskScore : Integer`, `/activeCount : Integer`. |
| **SSD: System Boundary** | Showing `:Scanner`, `:Controller`, `:DB`, `:Window`. | Single black box on right: `:NetShieldSystem` (or `:System`). |
| **SSD: Event Naming** | Hardware/UI button clicks: `clickScan()`, `typeMAC()`. | Abstract domain intent: `scanSubnet(cidr)`, `isolateDevice(mac)`. |
| **SSD: Parameters** | Passing GUI widgets: `enterMAC(macField.getText())`. | Pure domain data: `enterDevice(macAddress, hostname)`. |
| **SSD: Return Lines** | Drawing dashed arrows for every single method call. | Draw dashed arrows **only** when text explicitly states data is displayed. |
| **Multiplicity Placement** | Writing the number next to the class you are looking at. | Write the count on the **OPPOSITE / TARGET** class end! |

---

## 🔬 PILLAR 3: NetShield Project Research & Use Case Architecture

### 1. The Core Scientific Grounding (From our 12 Research Papers)
* **IEEE 802.11 MAC Randomization Evasion (Martin et al. / Three Years Later):**
  - Mobile OSs (iOS 14+, Android 10+, Windows 11) rotate MAC addresses to prevent tracking.
  - **The Math:** Bit-$b_1$ of the first octet determines address authority:
    $$\text{Bit } b_1 = (\text{octet}_0 \ \& \ 0x02)$$
    - If $(\text{octet}_0 \ \& \ 0x02) == 0 \implies \mathbf{Globally\ Unique\ (Burned\text{-}in\ Hardware\ MAC)}$.
    - If $(\text{octet}_0 \ \& \ 0x02) == 2 \implies \mathbf{Locally\ Administered\ (Randomized\ Private\ MAC)}$.
  - NetShield flags randomized MACs as untrusted and requires Roll Number binding via Captive Portal (`UC-07`).
* **Active ARP Sweeping & Non-Blocking Socket Probes (SmartLens / Netalyzr):**
  - Passive ARP sniffing is blind to silent endpoints. NetShield sweeps the `/24` subnet using multithreaded ICMP echo and unprivileged UDP probes to force ARP cache population.
* **Cryptographic Tamper-Evident Audit Trail (RFC 8952 / Blockchain Hash-Chaining):**
  - Every administrative action is sealed into an immutable linked list:
    $$\text{Hash}_n = \text{SHA-256}(\text{Hash}_{n-1} \parallel \text{Timestamp} \parallel \text{DeviceMAC} \parallel \text{ActionDetails})$$
  - Modifying any SQLite record offline breaks the mathematical chain, generating a red tamper alert (`UC-05`).

---

## 🗺️ PILLAR 4: Complete 12 Use Case Mapping to Domain Model & SSDs

Below is the definitive mapping of all 12 NetShield use cases into their conceptual classes, attributes, multiplicities, and SSD operation signatures:

---

### 📡 UC-01: Scan Network Devices
* **Elementary Business Purpose:** Active sweep of local subnet to discover connected endpoints, resolve IEEE OUIs, and classify MAC randomization.
* **Conceptual Classes Involved:**
  - `NetworkAdministrator` (Role)
  - `Subnet` (`cidrBlock`, `gatewayIp`, `netmask`)
  - `NetworkDevice` (`macAddress`, `currentIp`, `hostname`, `discoveryTimestamp`, `isRandomizedMac`, `status`)
  - `DeviceSecurityProfile` (`vendorOUI`, `deviceCategory`, `policyTier`)
* **Associations & Multiplicities:**
  - `NetworkAdministrator (1) --- initiates ---> (0..*) Subnet`
  - `Subnet (1) --- contains ---> (0..254) NetworkDevice`
  - `DeviceSecurityProfile (1) <--- describes --- (0..*) NetworkDevice`
* **SSD System Events & Responses:**
  ```
  :NetworkAdmin                                               :NetShieldSystem
     │                                                               │
     │ 1. requestSubnetScan(subnetCIDR)                              │
     ├──────────────────────────────────────────────────────────────>│
     │                                                               │
     │    activeDeviceList, totalDiscoveredCount                     │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
  ```

---

### 🚫 UC-02: Isolate Rogue Device (`<<extend>>` UC-01)
* **Elementary Business Purpose:** Isolates an unauthorized or suspicious device from communicating on the subnet via Layer-2 redirection and firewall rules.
* **Conceptual Classes Involved:**
  - `NetworkDevice`
  - `QuarantineTicket` (`ticketId`, `isolationTimestamp`, `quarantineMode`, `reason`, `isActive`)
  - `AuditLogBlock` (`blockIndex`, `previousHash`, `currentHash`, `timestamp`, `eventPayload`)
* **Associations & Multiplicities:**
  - `NetworkDevice (1) <--- targetedBy --- (0..*) QuarantineTicket`
  - `QuarantineTicket (1) --- recordedIn ---> (1) AuditLogBlock`
* **SSD System Events & Responses:**
  ```
  :NetworkAdmin                                               :NetShieldSystem
     │                                                               │
     │ 1. selectDevice(targetMAC)                                    │
     ├──────────────────────────────────────────────────────────────>│
     │    deviceDetails, securityRiskLevel                           │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
     │                                                               │
     │ 2. isolateDevice(targetMAC, isolationMode, reason)            │
     ├──────────────────────────────────────────────────────────────>│
     │    quarantineTicketId, auditHash, statusNotice                │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
  ```

---

### ✅ UC-03: Authorize Device (`<<extend>>` UC-01)
* **Elementary Business Purpose:** Upgrades an unverified or pending device to trusted status and binds it to a verified student roll number or faculty identity.
* **Conceptual Classes Involved:**
  - `NetworkDevice`
  - `StudentIdentity` (`rollNumber`, `fullName`, `department`, `registeredDeviceCount`)
  - `AuthorizationRecord` (`authId`, `grantTimestamp`, `deviceAlias`, `validUntil`)
* **Associations & Multiplicities:**
  - `StudentIdentity (1) --- owns ---> (1..*) NetworkDevice`
  - `NetworkDevice (1) --- certifiedBy ---> (1) AuthorizationRecord`
* **SSD System Events & Responses:**
  ```
  :NetworkAdmin                                               :NetShieldSystem
     │                                                               │
     │ 1. authorizeDevice(targetMAC, rollNumber, deviceAlias)        │
     ├──────────────────────────────────────────────────────────────>│
     │    trustedBadge, updatedInventoryNotice                       │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
  ```

---

### 🚨 UC-04: Detect Suspicious Activity
* **Elementary Business Purpose:** Continuously monitors packet rates and ARP responses; detects volume spikes, unauthorized port sweeps, or duplicate MAC spoofing.
* **Conceptual Classes Involved:**
  - `TrafficBaseline` (`baselineId`, `avgPacketRate`, `maxBurstThreshold`)
  - `SecurityAnomaly` (`anomalyId`, `detectedTimestamp`, `threatCategory`, `severityLevel`, `offendingMAC`)
  - `AlertNotification` (`alertId`, `dispatchTime`, `isAcknowledged`)
* **Associations & Multiplicities:**
  - `NetworkDevice (1) --- evaluatedAgainst ---> (1) TrafficBaseline`
  - `NetworkDevice (1) --- triggers ---> (0..*) SecurityAnomaly`
  - `SecurityAnomaly (1) --- produces ---> (1) AlertNotification`
* **SSD System Events & Responses:**
  ```
  :NetworkAdmin                                               :NetShieldSystem
     │                                                               │
     │ 1. startContinuousMonitoring(monitoringInterval)              │
     ├──────────────────────────────────────────────────────────────>│
     │                                                               │
     │┌── opt [anomaly detected] ───────────────────────────────────┐│
     ││   urgentThreatAlert(offendingMAC, threatCategory, severity) ││
     ││<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤│
     │└── ──────────────────────────────────────────────────────────┘│
     │                                                               │
     │ 2. acknowledgeAlert(alertId, protectiveAction)                │
     ├──────────────────────────────────────────────────────────────>│
     │    actionReceipt                                              │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
  ```

---

### 📜 UC-05: Inspect Security History
* **Elementary Business Purpose:** Reviews chronological incident logs and automatically validates the SHA-256 cryptographic chain to detect offline tampering.
* **Conceptual Classes Involved:**
  - `AuditLogBlock` (`blockIndex`, `previousHash`, `currentHash`, `eventTimestamp`, `eventPayload`, `tamperStatus`)
  - `IntegrityVerificationResult` (`isTampered`, `brokenBlockIndex`, `inspectedRecordCount`)
* **Associations & Multiplicities:**
  - `AuditLogBlock (0..1) <--- chainsTo --- (1) AuditLogBlock` (Self-referential recursive chain!)
  - `AuditLogBlock (*) --- verifiedBy ---> (1) IntegrityVerificationResult`
* **SSD System Events & Responses:**
  ```
  :NetworkAdmin                                               :NetShieldSystem
     │                                                               │
     │ 1. requestSecurityHistory()                                   │
     ├──────────────────────────────────────────────────────────────>│
     │    chronologicalEventList, integritySealStatus                │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
     │                                                               │
     │ 2. filterHistory(eventType, dateRange, targetMAC)             │
     ├──────────────────────────────────────────────────────────────>│
     │    filteredEventList                                          │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
  ```

---

### 📄 UC-06: Generate Security Report (`<<extend>>` UC-05)
* **Elementary Business Purpose:** Compiles verified historical events and device statistics into an executive-ready PDF/CSV report with official university branding.
* **Conceptual Classes Involved:**
  - `ComplianceReport` (`reportId`, `generationTimestamp`, `dateRangeCovered`, `/totalIncidents`, `/quarantinedDeviceCount`, `digitalVerificationSeal`)
  - `AuditLogBlock`
* **Associations & Multiplicities:**
  - `ComplianceReport (1) --- aggregates ---> (1..*) AuditLogBlock`
* **SSD System Events & Responses:**
  ```
  :NetworkAdmin                                               :NetShieldSystem
     │                                                               │
     │ 1. configureReport(scope, dateRange, includeDeviceInventory)  │
     ├──────────────────────────────────────────────────────────────>│
     │    reportPreviewSummary                                       │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
     │                                                               │
     │ 2. exportReport(exportFormat, destinationPath)                │
     ├──────────────────────────────────────────────────────────────>│
     │    exportedDocumentFile, exportStatusNotice                   │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
  ```

---

### 📱 UC-07: Claim Device Identity (Captive Portal Onboarding)
* **Elementary Business Purpose:** Student connects personal device; captive portal intercepts HTTP and binds Roll Number and Name to physical hardware MAC.
* **Conceptual Classes Involved:**
  - `StudentUser` (Role)
  - `NetworkDevice`
  - `CaptivePortalSession` (`sessionId`, `clientIp`, `clientMac`, `authStage`, `sessionExpiry`)
  - `StudentIdentity` (`rollNumber`, `fullName`, `department`)
* **Associations & Multiplicities:**
  - `StudentUser (1) --- operates ---> (1) NetworkDevice`
  - `NetworkDevice (1) --- initiates ---> (1) CaptivePortalSession`
  - `CaptivePortalSession (1) --- binds ---> (1) StudentIdentity`
* **SSD System Events & Responses:**
  ```
  :StudentUser                                                :NetShieldSystem
     │                                                               │
     │ 1. initiateOnboarding(studentRollNo, deviceMAC)               │
     ├──────────────────────────────────────────────────────────────>│
     │    studentName, department, registeredDeviceCount             │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
     │                                                               │
     │ 2. submitDeviceCredentials(deviceName, osType)                │
     ├──────────────────────────────────────────────────────────────>│
     │    captiveToken, statusNotice                                 │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
     │                                                               │
     │ 3. confirmAcceptancePolicy(agreementAccepted)                 │
     ├──────────────────────────────────────────────────────────────>│
     │    allocatedIP, leaseDuration, accessPass                     │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
  ```

---

### ⛓️ UC-08: Record Security Event (`<<include>>` Shared Service)
* **Elementary Business Purpose:** Automated internal service computing SHA-256 hash-chain block and committing immutable audit record for calling use cases.
* **Conceptual Classes Involved:**
  - `AuditLogBlock` (`blockIndex`, `previousHash`, `currentHash`, `eventTimestamp`, `eventPayload`)
* **Associations & Multiplicities:**
  - `AuditLogBlock (0..1) <--- chainsTo --- (1) AuditLogBlock`
* **Operation Contract Postconditions:**
  - An `AuditLogBlock` instance `alb` was created (`instance creation`).
  - `alb.previousHash` became previous head hash (`attribute modification`).
  - `alb.currentHash` became `SHA-256(previousHash + payload)` (`attribute modification`).
  - `alb` was appended to the immutable event store (`association formed`).

---

### ⚡ UC-09: Check Connection Quality (Self-Diagnostics)
* **Elementary Business Purpose:** Student runs diagnostic to test latency, jitter, packet loss to gateway, and inspects local processes consuming high bandwidth.
* **Conceptual Classes Involved:**
  - `StudentUser`
  - `QualityDiagnosticSession` (`sessionId`, `roundTripLatencyMs`, `packetLossPercent`, `jitterRating`, `overallScore`)
  - `ProcessMetric` (`processName`, `processPid`, `bandwidthConsumedBytes`)
* **Associations & Multiplicities:**
  - `StudentUser (1) --- initiates ---> (0..*) QualityDiagnosticSession`
  - `QualityDiagnosticSession (1) --- identifies ---> (0..*) ProcessMetric`
* **SSD System Events & Responses:**
  ```
  :StudentUser                                                :NetShieldSystem
     │                                                               │
     │ 1. runConnectionDiagnostic()                                  │
     ├──────────────────────────────────────────────────────────────>│
     │    latencyMs, packetLossPercent, qualityRating, topAppList    │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
  ```

---

### 🔍 UC-10: Inspect Device Security (`<<extend>>` UC-01)
* **Elementary Business Purpose:** Probes a specific target endpoint for open high-risk TCP/UDP ports (e.g. Telnet 23, SMB 445, plaintext HTTP 80).
* **Conceptual Classes Involved:**
  - `NetworkDevice`
  - `PortScanInspection` (`inspectionId`, `targetIp`, `targetMac`, `inspectionTimestamp`, `/vulnerabilityScore`)
  - `DiscoveredService` (`portNumber`, `protocol`, `serviceName`, `riskLevel`)
* **Associations & Multiplicities:**
  - `NetworkDevice (1) <--- assessedBy --- (0..*) PortScanInspection`
  - `PortScanInspection (1) --- reveals ---> (0..*) DiscoveredService`
* **SSD System Events & Responses:**
  ```
  :NetworkAdmin                                               :NetShieldSystem
     │                                                               │
     │ 1. inspectDeviceSecurity(targetMAC)                           │
     ├──────────────────────────────────────────────────────────────>│
     │    vulnerabilityScore, openPortList, recommendations          │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
  ```

---

### 📢 UC-11: Send Network Announcement
* **Elementary Business Purpose:** Administrator broadcasts urgent exam reminders or lab closing alerts directly to all active browser sessions and captive windows.
* **Conceptual Classes Involved:**
  - `NetworkAdministrator`
  - `BroadcastAnnouncement` (`announcementId`, `title`, `messageBody`, `priorityTier`, `dispatchTimestamp`, `/deliveredCount`)
  - `NetworkDevice`
* **Associations & Multiplicities:**
  - `NetworkAdministrator (1) --- drafts ---> (0..*) BroadcastAnnouncement`
  - `BroadcastAnnouncement (1) --- transmittedTo ---> (1..*) NetworkDevice`
* **SSD System Events & Responses:**
  ```
  :NetworkAdmin                                               :NetShieldSystem
     │                                                               │
     │ 1. composeAnnouncement(title, messageBody, priorityTier)      │
     ├──────────────────────────────────────────────────────────────>│
     │    announcementPreview                                        │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
     │                                                               │
     │ 2. confirmDispatch(announcementId)                            │
     ├──────────────────────────────────────────────────────────────>│
     │    deliveredRecipientCount, confirmationStatus                │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
  ```

---

### 🌐 UC-12: Restore Internet Access (Self-Healing Outage Recovery)
* **Elementary Business Purpose:** Automatic diagnostic detecting upstream DNS resolver failure during exams and failing over to secondary verified resolvers.
* **Conceptual Classes Involved:**
  - `NetworkAdministrator`
  - `OutageDiagnostic` (`diagnosticId`, `testedGatewayReachability`, `testedDnsResolution`, `outageOrigin`)
  - `DnsResolverConfig` (`primaryResolver`, `fallbackResolver`, `isActive`)
* **Associations & Multiplicities:**
  - `NetworkAdministrator (1) --- triggers ---> (0..*) OutageDiagnostic`
  - `OutageDiagnostic (1) --- updates ---> (1) DnsResolverConfig`
* **SSD System Events & Responses:**
  ```
  :NetworkAdmin                                               :NetShieldSystem
     │                                                               │
     │ 1. diagnoseConnectivityOutage()                               │
     ├──────────────────────────────────────────────────────────────>│
     │    outageOrigin, rootCauseAnalysis                            │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
     │                                                               │
     │ 2. applySelfHealingRecovery(selectedResolver)                 │
     ├──────────────────────────────────────────────────────────────>│
     │    restorationNotice, newLatencyMs, reachabilityConfirmed     │
     │<- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ┤
  ```

---

## 🏆 Summary Checklist for Next Phase

We have completed the exhaustive research and extraction:
- [x] Craig Larman Chapters 9–16 concepts verified and diagram rules cataloged.
- [x] FAST Exam DOs & DON'Ts consolidated.
- [x] All 12 NetShield use cases extracted and mapped to domain entities, attributes, and SSD operations.
- [x] Description Class pattern and cryptographic hash-chaining formalized.

We are 100% prepared to execute the next phase: **generating the complete, pristine Domain Model Diagram and full set of SSDs for our project!**
