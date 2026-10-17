<p align="center">
  <img src="../NetShield_Logo.svg" alt="NetShield Logo" width="440"/>
</p>

# NetShield Conceptual Domain Models & Behavioral Specifications

This directory contains the complete, rigorous Craig Larman (*Applying UML and Patterns*, 3rd Ed., Chapters 9 & 10) and FAST NUCES CS-3004 (Dr. Javaria Imtiaz) compliant Conceptual Domain Models and System Sequence Diagrams (SSDs) for all 12 NetShield Use Cases, alongside the consolidated [`NETSHIELD_MASTER_DOMAIN_SSD_DOSSIER.md`](NETSHIELD_MASTER_DOMAIN_SSD_DOSSIER.md).

---

## Master Architecture Navigation Index

| Use Case | Specification Document | Deliverable 3 Canonical Name & Business Purpose | Key Conceptual Classes | Status |
| :--- | :--- | :--- | :--- | :--- |
| **UC-01** | [UC1_DOMAINMODEL_1.md](UC1_DOMAINMODEL_1.md) | **Scan Network Devices** (Audit Subnet Endpoints) | `Subnet`, `NetworkDevice`, `DeviceSecurityProfile`, `SubnetScanSession`, `NetworkAdministrator` | Verified |
| **UC-02** | [UC2_DOMAINMODEL_2.md](UC2_DOMAINMODEL_2.md) | **Isolate Rogue Device** (`<<extend>>` UC-01, `<<include>>` UC-08) | `QuarantineTicket`, `NetworkDevice`, `QuarantinePolicyRule`, `AuditLogBlock`, `NetworkAdministrator` | Verified |
| **UC-03** | [UC3_DOMAINMODEL_3.md](UC3_DOMAINMODEL_3.md) | **Authorize Device** (`<<extend>>` UC-01) | `AuthorizationRecord`, `NetworkDevice`, `StudentIdentity`, `RolePolicyDescription`, `NetworkAdministrator`, `AuditLogBlock` | Verified |
| **UC-04** | [UC4_DOMAINMODEL_4.md](UC4_DOMAINMODEL_4.md) | **Detect Suspicious Activity** (Monitor Subnet Traffic) | `TrafficMonitoringSession`, `TrafficBaseline`, `NetworkDevice`, `SecurityAnomaly`, `AlertNotification`, `NetworkAdministrator` | Verified |
| **UC-05** | [UC5_DOMAINMODEL_5.md](UC5_DOMAINMODEL_5.md) | **Inspect Security History** (Inspect Audit Ledger) | `AuditLogBlock`, `IntegrityVerificationResult`, `LedgerFilterSpecification`, `NetworkAdministrator` | Verified |
| **UC-06** | [UC6_DOMAINMODEL_6.md](UC6_DOMAINMODEL_6.md) | **Generate Security Report** (`<<extend>>` UC-05) | `ComplianceReport`, `ReportConfiguration`, `AuditLogBlock`, `NetworkAdministrator` | Verified |
| **UC-07** | [UC7_DOMAINMODEL_7.md](UC7_DOMAINMODEL_7.md) | **Claim Device Identity** (Captive Portal Onboarding) | `CaptivePortalSession`, `StudentIdentity`, `DeviceClaimRecord`, `NetworkDevice`, `StudentUser`, `AcceptableUsePolicy` | Verified |
| **UC-08** | [UC8_DOMAINMODEL_8.md](UC8_DOMAINMODEL_8.md) | **Record Security Event** (`<<include>>` Shared Service) | `AuditLogBlock`, `AuditReceipt`, `AuditEventPayload`, `HashChainState`, `CallingSecurityKernel` | Verified |
| **UC-09** | [UC9_DOMAINMODEL_9.md](UC9_DOMAINMODEL_9.md) | **Check Connection Quality** (Diagnose Network Performance) | `QualityDiagnosticSession`, `LatencyMeasurement`, `ProcessBandwidthMetric`, `RootCauseAnalysisResult`, `StudentUser` | Verified |
| **UC-10** | [UC10_DOMAINMODEL_10.md](UC10_DOMAINMODEL_10.md) | **Inspect Device Security** (`<<extend>>` UC-01, `<<include>>` UC-08) | `PortScanInspection`, `DiscoveredService`, `SecurityRule`, `NetworkDevice`, `NetworkAdministrator`, `AuditLogBlock` | Verified |
| **UC-11** | [UC11_DOMAINMODEL_11.md](UC11_DOMAINMODEL_11.md) | **Send Network Announcement** (Broadcast Subnet Notice) | `BroadcastAnnouncement`, `AnnouncementDeliveryReceipt`, `Subnet`, `NetworkDevice`, `NetworkAdministrator`, `AuditLogBlock` | Verified |
| **UC-12** | [UC12_DOMAINMODEL_12.md](UC12_DOMAINMODEL_12.md) | **Restore Internet Access & Snapshot Recovery** (`<<include>>` UC-08) | `DatabaseBackupSnapshot`, `BackupConfiguration`, `DatabaseLedger`, `NetworkAdministrator`, `AuditLogBlock` | Verified |

---

## Architectural & Examination Invariants (Craig Larman Law)

Every specification file in this repository strictly enforces:
1. **Zero Software Methods:** No implementation methods (`sendPing()`, `getIp()`) in any domain class. Methods belong exclusively to Design Class Diagrams (Ch 16).
2. **Zero Foreign Keys:** Relational surrogate foreign keys are completely eliminated. All entity relationships are represented purely as conceptual UML associations.
3. **Dr. Javaria's Target-Endpoint Multiplicity Rule:** Every multiplicity is placed on the opposite endpoint being navigated to.
4. **Derived Attribute Forward Slash (`/`):** All derived/computed attributes start with a leading slash (`/activeDeviceCount`, `/discoveredCount`, etc.).
5. **Craig Larman Description Class Pattern (Section 9.13):** Modeled in `DeviceSecurityProfile`, `TrafficBaseline`, `SecurityRule`, `ReportConfiguration`, `BackupConfiguration`, `StudentIdentity`.
6. **Transaction Reification Pattern (Section 9.14):** Modeled in `SubnetScanSession`, `QuarantineTicket`, `AuthorizationRecord`, `ComplianceReport`, `CaptivePortalSession`, `DeviceClaimRecord`, `AuditLogBlock`, `QualityDiagnosticSession`, `PortScanInspection`, `BroadcastAnnouncement`, `DatabaseBackupSnapshot`.
7. **Black-Box System Sequence Diagrams (Chapter 10):** All SSDs use an external actor and a unified black-box lifeline `:System` with abstract camelCase operations and dashed return vectors.
8. **7-Pillar GOAT Engineering Proof:** Each document provides mathematical, networking, and UML justification.
