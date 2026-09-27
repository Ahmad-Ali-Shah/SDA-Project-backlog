# NetShield Sprint Execution Checklist

**Course:** Software Design and Architecture (CS-3004), Section E  
**Institution:** FAST National University of Computer and Emerging Sciences, Islamabad  
**Team Members:**
- **Ahmad Ali Shah** (`25i-0817`) · *Product Owner, Lead Architect, QA Manager*
- **Muhammad Osaid Zahid** (`25i-0576`) · *Scrum Master, Lead Developer, UI Designer*

---

## Pre-Sprint Setup & Infrastructure

- [x] Java 21 OpenJDK and OpenJFX 21 SDK installed on development workstations
- [x] SQLite JDBC driver (`org.sqlite.JDBC`) integrated
- [x] Git repository configured with SSH keys and branching model
- [x] Official Deliverable 3 Use Case Diagram created with FAST NUCES metadata box
- [x] Scrum Product Backlog sized and prioritized with 16 PBIs

---

## Sprint 1: Foundation, Discovery & Tamper-Evident Core (19 SP)

**Sprint Goal:** Deliver a working desktop application that discovers active subnet hosts, classifies randomized MACs, and writes immutable SHA-256 audit blocks to SQLite.

### Tasks:
- [ ] **PBI-01 (5 SP):** Implement `SubnetAuditService` with virtual threads executing asynchronous ICMP sweeps (*Assigned: Osaid*)
- [ ] **PBI-01 (QA):** Write JUnit tests verifying subnet sweep parsing of `/proc/net/arp` and Windows `arp -a` (*Assigned: Ahmad*)
- [ ] **PBI-02 (3 SP):** Build `MacAddressClassifier` evaluating Bit-1 of first octet for Randomized vs. Physical hardware (*Assigned: Osaid*)
- [ ] **PBI-04 (3 SP):** Implement `DeviceManager` with whitelist persistence and status transitions (*Assigned: Osaid*)
- [ ] **PBI-13 (5 SP):** Create `CryptographicHashChainKernel` computing SHA-256 hash chaining on all database writes (*Assigned: Osaid*)
- [ ] **PBI-14 (3 SP):** Build `AuditLedgerView` in JavaFX with tamper verification indicator (*Assigned: Osaid*)
- [ ] **Sprint Review & QA:** Validate zero UI lag (60 FPS) during active sweep; verify hash chain breaks on manual DB tampering (*Assigned: Ahmad*)

---

## Sprint 2: Access Governance, Portal Onboarding & Quarantine Disputes (29 SP)

**Sprint Goal:** Implement Layer-2 rogue device quarantine, embedded student onboarding web portal, self-service identity claims, and automated quarantine appeal verification.

### Tasks:
- [ ] **PBI-03 (8 SP):** Implement Layer-2 rogue quarantine gateway redirect and isolation (*Assigned: Osaid*)
- [ ] **PBI-05 (5 SP):** Build non-blocking `PortAuditor` using `SocketChannel` inspecting ports 21, 22, 23, 80, 443, 445, 3389 (*Assigned: Osaid*)
- [ ] **PBI-06 (5 SP):** Deploy embedded Java `HttpServer` serving lightweight student onboarding portal (*Assigned: Osaid*)
- [ ] **PBI-07 (8 SP):** Implement `AppealVerificationCoordinator` allowing quarantined students to dispute bans (*Assigned: Osaid*)
- [ ] **PBI-08 (5 SP):** Build automated re-verification probe; implement strict blacklist escalation upon proof failure (*Assigned: Osaid*)
- [ ] **PBI-15 (3 SP):** Build CSV / PDF compliance export engine (*Assigned: Osaid*)
- [ ] **Sprint Review & QA:** Execute test dispute: verify port 445 closure restores access; verify active port 445 triggers strict blacklist and logs fraud alert (*Assigned: Ahmad*)

---

## Sprint 3: Performance Sentinel, Diagnostics & System Resiliency (31 SP)

**Sprint Goal:** Implement continuous traffic anomaly sentinel, multi-tier Wi-Fi ping/jitter diagnostics with OS process attribution, in-band subnet broadcasting, and encrypted backups.

### Tasks:
- [ ] **PBI-09 (5 SP):** Implement `LatencyJitterEngine` computing gateway vs. upstream DNS ping, jitter variance, and packet loss (*Assigned: Osaid*)
- [ ] **PBI-10 (8 SP):** Build `ProcessSocketAttributor` parsing OS socket tables and mapping high bandwidth to PIDs via Java 9+ `ProcessHandle` (*Assigned: Osaid*)
- [ ] **PBI-11 (8 SP):** Implement background `TrafficSentinel` detecting ARP spoofing and traffic floods (*Assigned: Osaid*)
- [ ] **PBI-12 (5 SP):** Implement in-band `BroadcastNoticeEngine` pushing alerts via UDP broadcast and Server-Sent Events (*Assigned: Osaid*)
- [ ] **PBI-16 (5 SP):** Build cryptographic database backup (`.nsbak`) via SQLite `VACUUM INTO` and AES-256-GCM (*Assigned: Osaid*)
- [ ] **Final End-to-End Regression & Demo:** Full system test rehearsing live lab demo scenario (*Assigned: Ahmad & Osaid*)

---

## Definition of Done (DoD) Sign-Off Criteria

1. Code builds with zero compilation errors and warnings under Java 21.
2. JUnit test coverage $\ge 85\%$ across all sentinel and diagnostic modules.
3. Every state-altering action writes a verified SHA-256 chained block to SQLite.
4. Ahmad Ali Shah signs off as QA Manager and Product Owner.
5. Muhammad Osaid Zahid verifies UI stability and code integration.
