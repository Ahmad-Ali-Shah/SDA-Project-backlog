# NetShield Sprint Checklist

**Project:** NetShield, a Network Security and Access Management System
**Team:** Ahmad Ali Shah (Team Manager, Requirement Analyst, QA Manager), Muhammad Osaid Zahid (Developer, Designer)

This file is a plain checklist of everything needed to finish both Layer 1 and Layer 2, sprint by sprint, with each task assigned to a person. Use it to track progress and to set up the Trello board.

---

## What Is Needed Before Starting

* [ ] Java Development Kit installed on both machines
* [ ] JavaFX SDK installed and linked to the project
* [ ] Maven or Gradle chosen and set up
* [ ] SQLite JDBC driver added to the project
* [ ] Git repository created and both members added as collaborators
* [ ] A shared drawing tool chosen for diagrams, such as Draw.io or Lucidchart
* [ ] Trello board created with columns for Backlog, In Progress, Testing, Done

Owner: Osaid sets up the technical environment. Ahmad sets up the Trello board and repository access.

---

## Sprint 0, Setup

**Goal:** environment and design ready so real coding can start.

* [ ] Java and JavaFX project skeleton created, Osaid
* [ ] Git repo pushed with initial structure, Osaid
* [ ] SQLite schema designed for devices, admins, alerts, audit_log, Osaid and Ahmad together
* [ ] Use Case Diagram drawn from all fourteen use cases, Ahmad
* [ ] Class Diagram drawn showing all three tiers, Ahmad
* [ ] Wireframes sketched for Login, Dashboard, Device Table, Alerts, Audit Log, Osaid
* [ ] Deliverable 2 document written, Scope, Objectives, Problem Statement, Ahmad
* [ ] Both members review and approve all diagrams and wireframes together

---

## Sprint 1, Layer 1, Authentication and Device Detection

**Goal:** admin can log in, system can scan and list every device.

* [ ] Login screen built in JavaFX, Osaid
* [ ] Admin class created with hashed password storage, Osaid
* [ ] Login validation logic written, Osaid
* [ ] Session handling added, Osaid
* [ ] ARP scan function implemented using ProcessBuilder, Osaid
* [ ] Scan output parsed into Device objects, Osaid
* [ ] Devices saved to SQLite with IP, MAC, hostname, timestamp, Osaid
* [ ] Scheduled periodic scan set up with ScheduledExecutorService, Osaid
* [ ] Acceptance criteria written for login and scan, Ahmad
* [ ] Login flow tested end to end, Ahmad
* [ ] Scan flow tested end to end, Ahmad
* [ ] Sprint Review demo prepared, both

---

## Sprint 2, Layer 1, Access Control and Alerts

**Goal:** admin can approve or block devices, alerts appear the moment a new device is found.

* [ ] Approve device logic built, updates database status, Osaid
* [ ] Block device logic built, updates database status, Osaid
* [ ] Device list UI shows status badges, Osaid
* [ ] Rogue device comparison logic built, System checks scan results against known devices, Osaid
* [ ] Alert generation built, popup or panel on Dashboard, Osaid
* [ ] Alerts saved to database, Osaid
* [ ] Resolve Alert flow built, Approve, Block, Ignore, Osaid
* [ ] Test cases written for approve, block, and alert paths, Ahmad
* [ ] Full manual test of access control and alerts, Ahmad
* [ ] Sprint Review demo prepared, both

---

## Sprint 3, Layer 1, Audit Log and Dashboard, MVP Complete

**Goal:** every action logged, searchable, and summarized on one dashboard. Layer 1 is fully complete after this sprint.

* [ ] AuditLog class and database table built, Osaid
* [ ] Every admin action logged, Osaid
* [ ] Every system event logged, Osaid
* [ ] Audit Log screen built with search and filter, Osaid
* [ ] Dashboard overview built, device count, alert count, recent activity, Osaid
* [ ] CSV export built for device list and audit log, Osaid
* [ ] Search and filter added to device table, Osaid
* [ ] Full regression test across all of Layer 1, Ahmad
* [ ] UI polish pass, both
* [ ] Layer 1 demo fully rehearsed, both
* [ ] Sprint Review demo prepared, both

**Checkpoint:** if time runs out after this sprint, the project is still complete and gradeable on its own.

---

## Sprint 4, Layer 2, Traffic Spike Monitor, Stretch Goal

**Goal:** system flags abnormal traffic per device and reuses the existing alert flow. Only start this sprint if Sprint 3 is fully done and tested.

* [ ] Packet or connection count tracked per device IP over a rolling window, Osaid
* [ ] Threshold based spike detection logic written, Osaid
* [ ] Spike alerts connected into the existing Alert and Resolve flow, Osaid
* [ ] Optional auto block on spike built, Osaid
* [ ] Traffic Monitor page built in JavaFX, Osaid
* [ ] Spike detection tested with simulated traffic, Ahmad
* [ ] Full regression test across Layer 1 and Layer 2 together, Ahmad
* [ ] Final demo rehearsed for both layers, both

---

## Final Wrap Up

* [ ] All diagrams finalized and exported, Ahmad
* [ ] README and documentation finalized, both
* [ ] Deliverable 1 and Deliverable 2 documents finalized, Ahmad
* [ ] Final Sprint Retrospective held, both
* [ ] Repository cleaned up, unused branches removed, Osaid
* [ ] Final demo script written, Ahmad
* [ ] Practice run of the full demo, both

---

## Definition of Done, Applies to Every Task Above

A task is only checked off when:

* [ ] The code builds and runs without errors
* [ ] The feature matches the written acceptance criteria
* [ ] Ahmad has tested it and signed off as QA Manager
* [ ] The change is committed and pushed to the repository
