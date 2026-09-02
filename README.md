# NetShield: A Network Security and Access Management System

**Company:** SecuraWorks · *Building Trust Through Technology*  
**Course:** Software Design and Architecture (SDA)

**Team**

* Ahmad Ali Shah (25I 0817) · Team Manager, Requirement Analyst, QA Manager
* Muhammad Osaid Zahid (25I 0576) · Developer, Designer

---

## 1. What This Project Does

NetShield is a desktop admin system that watches every device on a network, lets an admin approve or block them, detects unknown or rogue devices on its own and raises alerts, and keeps a full audit log of everything that happens. A stretch layer adds traffic spike detection for DDoS style behavior.

**Tech stack**

* Java for core logic
* JavaFX for the desktop admin UI
* SQLite via JDBC for local storage
* ARP network scanning via ProcessBuilder calling system arp a

**Architecture:** three tier

* Presentation = JavaFX UI
* Business logic = Java service and manager classes
* Data = SQLite via JDBC

---

## 2. Deliverables

### Deliverable 1

* [ ] Company name finalized (SecuraWorks)
* [ ] Company logo designed and exported
* [ ] Team member list finalized

### Deliverable 2

* [ ] Project title finalized (NetShield)
* [ ] Scope written
* [ ] Objectives written
* [ ] Problem statement and description written

---

## 3. Actors and Use Cases

**Actors:** Admin, System

1. Admin Login
2. View Connected Devices
3. Approve Device
4. Block Device
5. View Device History and Logs
6. System Detects Rogue Device and Alerts Admin
7. Alert Notification
8. Resolve Alert
9. View Audit Log
10. Search and Filter Devices
11. Export Logs or Report
12. Monitor Traffic per Device (stretch)
13. Detect Traffic Spike (stretch)
14. Auto Throttle or Block on Spike (stretch)

---

## 4. Sprint Plan

Each sprint runs one week. Every sprint ends with a short demo (Sprint Review) and a quick retrospective on what to improve.

### Sprint 0: Setup (2 to 3 days)

**Goal:** environment and design ready so real coding can start.

How it is done:

* Osaid creates the Java and JavaFX project skeleton and sets up the Git repo
* Osaid and Ahmad together design the SQLite schema for devices, admins, alerts, and audit log tables
* Ahmad draws the Use Case Diagram and Class Diagram from the fourteen use cases above
* Osaid sketches wireframes for Login, Dashboard, Device Table, Alerts, and Audit Log screens
* Ahmad writes the Deliverable 2 document

Checklist:

* [ ] Repo created and builds successfully
* [ ] Database schema created
* [ ] Use Case Diagram approved
* [ ] Class Diagram approved
* [ ] Wireframes approved by both team members
* [ ] Deliverable 2 document drafted

---

### Sprint 1: Auth and Device Detection

**Sprint Goal:** an admin can log in, and the system can scan and list every device on the network.

How it is done:

* Osaid builds the Login screen in JavaFX
* Osaid creates the Admin class with hashed password storage
* Osaid writes login validation logic and basic session handling
* Osaid implements the ARP scan function and parses the results
* Osaid builds the Device object model and saves it to SQLite
* Osaid sets up a scheduled periodic scan using ScheduledExecutorService
* Ahmad writes acceptance criteria and tests the login and scan flow

Checklist:

* [ ] Login screen built
* [ ] Password hashing implemented
* [ ] Login validation working
* [ ] ARP scan working and parsing results
* [ ] Devices saved to database with IP, MAC, hostname, timestamp
* [ ] Periodic scan scheduled
* [ ] QA sign off on login and scan flow

---

### Sprint 2: Access Control and Alerts

**Sprint Goal:** admin can approve or block devices, and gets alerted the moment a new device appears.

How it is done:

* Osaid implements Approve and Block logic that updates device status in the database
* Osaid builds the device list UI with status badges for approved, blocked, and pending
* Osaid compares each scan result against known devices to catch new or rogue ones
* Osaid builds alert generation with a popup or panel on the Dashboard
* Osaid builds the Resolve Alert flow so an alert can be approved, blocked, or ignored
* Ahmad tests every approve, block, and alert path and writes test cases

Checklist:

* [ ] Approve device working
* [ ] Block device working
* [ ] Status badges shown correctly in device table
* [ ] Rogue device detection working
* [ ] Alert popup or panel working
* [ ] Resolve Alert flow working end to end
* [ ] QA sign off on access control and alerts

---

### Sprint 3: Audit Log and Dashboard

**Sprint Goal:** every action is logged, searchable, and summarized on one dashboard. This sprint completes the main target (Layer 1).

How it is done:

* Osaid builds the AuditLog class and database table, and logs every admin action and system event
* Osaid builds the Audit Log screen with search and filter
* Osaid builds the Dashboard overview showing device count, active alerts, and recent activity
* Osaid adds CSV export for logs and device lists
* Osaid adds search and filter to the device table
* Ahmad runs full regression testing across all of Layer 1 and helps polish the UI

Checklist:

* [ ] Every admin action logged
* [ ] Every system event logged
* [ ] Audit Log search and filter working
* [ ] Dashboard overview complete
* [ ] CSV export working
* [ ] Device table search and filter working
* [ ] Full regression pass completed
* [ ] Layer 1 demo ready

---

### Sprint 4: Traffic Spike Monitor (stretch, only if time remains)

**Sprint Goal:** the system flags abnormal traffic per device and reuses the existing alert flow.

How it is done:

* Osaid tracks packet or connection count per IP over a rolling time window
* Osaid implements threshold based spike detection
* Osaid connects spike alerts into the existing Alert and Resolve flow
* Osaid optionally adds auto block on spike
* Ahmad tests spike detection using simulated traffic

Checklist:

* [ ] Traffic count tracked per device
* [ ] Spike threshold logic working
* [ ] Spike alerts reuse existing alert flow
* [ ] Auto block on spike working (optional)
* [ ] QA sign off on traffic monitor

---

## 5. Why This Project Stands Out

* Real Scrum structure, not just a task list. Every sprint has a clear Sprint Goal, a Sprint Backlog, and a Definition of Done
* MVP first. Layer 1 alone is a complete, demoable product by the end of Sprint 3
* Layer 2 is genuine bonus value, not something the grade depends on
* Small two person team fully covers development, design, requirements, and QA with no gaps
* Strong pitch line for the final demo: "not just who is on the network, but what they are doing on it"

---

## 6. Definition of Done (applies to every sprint)

A task is only marked done when:

* [ ] The code builds and runs without errors
* [ ] The feature matches the acceptance criteria written by Ahmad
* [ ] Ahmad has tested it and signed off
* [ ] The change is committed and pushed to this repo
