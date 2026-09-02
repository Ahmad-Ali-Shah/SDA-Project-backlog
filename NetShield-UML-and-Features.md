# NetShield UML and Feature Documentation

**Project:** NetShield, a Network Security and Access Management System  
**Company:** SecuraWorks, Building Trust Through Technology  
**Course:** Software Design and Architecture  
**Team:** Ahmad Ali Shah (Team Manager, Requirement Analyst, QA Manager), Muhammad Osaid Zahid (Developer, Designer)

This document covers the UML side of NetShield only. It explains the tier structure the system follows, every actor and what they can do, the end to end flow of data through the system for each major action, and a full page by page breakdown of the JavaFX application so anyone reading this knows exactly what a client sees and what a client can do on every screen.

---

## 1. Purpose of This Document

Before any code is written the team needs one shared picture of how NetShield is structured and how data moves through it. This file is that picture in plain English. It is meant to sit next to the actual UML diagrams (Use Case Diagram, Class Diagram, Sequence Diagrams, Component Diagram) and explain in words what those diagrams show, so that during review or demo day either team member can explain any part of the system without hesitation.

---

## 2. Tier Structure

NetShield follows a three tier architecture, the same pattern taught in the SDA course. Each tier has one job only and never reaches across into another tier directly.

### Tier 1, Presentation Layer

* Built entirely in JavaFX
* Contains every screen the Admin sees: Login, Dashboard, Device Table, Alerts Panel, Audit Log, Export dialog
* Its only job is to display data it is given and to collect input from the Admin
* It never talks to the database directly and never contains business rules
* Every button click, every table selection, every form submission is passed down to Tier 2

### Tier 2, Business Logic Layer

* Written in plain Java, organized into service and manager classes
* Contains the actual rules of the system: what counts as a rogue device, when an alert should fire, whether a login attempt is valid, what a traffic spike threshold is
* Talks to Tier 1 above it by returning simple objects and results
* Talks to Tier 3 below it to read and write data, but never touches SQL directly
* Key classes in this tier: AuthService, DeviceScanService, DeviceManager, AlertManager, AuditLogger, TrafficMonitorService

### Tier 3, Data Layer

* SQLite database accessed through JDBC
* A DatabaseManager or DatabaseManagerFacade class is the single door into the database, every other class goes through it
* Holds four main tables: devices, admins, alerts, audit_log, plus a traffic_log table if Layer 2 is built
* Its only job is to store and retrieve data exactly as asked, it contains no business rules of its own

### Why This Structure Matters

If the team ever swaps SQLite for a bigger database, only Tier 3 changes. If the team ever redesigns a screen, only Tier 1 changes. If a rule changes, for example the traffic spike threshold, only Tier 2 changes. Keeping these three tiers separate is what makes the Class Diagram clean and what makes the project easy to explain and defend during grading.

---

## 3. Actors

NetShield has exactly two actors.

### Actor 1, Admin

The Admin is a real human being who opens the JavaFX application, logs in, and manages the network from the Dashboard. The Admin is the only human role in the system, there is no separate operator or guest account in the current scope.

### Actor 2, System

The System is not a human, it is the background process inside NetShield that runs on its own schedule. It performs the network scan, compares results against known devices, raises alerts, and writes to the audit log without waiting for the Admin to click anything.

---

## 4. System Capabilities by Actor

This section lists exactly what each actor can trigger inside NetShield, the same way a capability diagram would show it.

### What the Admin Can Do

* Log in with a username and password
* View the live list of every device currently known to the system
* Approve a pending or unknown device so it is trusted going forward
* Block a device so it is flagged and denied going forward
* Open any device and see its full connection history and status changes
* See alerts the moment they appear on the Dashboard
* Click an alert and immediately Approve, Block, or Ignore it
* Open the Audit Log and read every action ever taken, by both Admin and System
* Search and filter the device table by status, name, or date
* Search and filter the audit log by date range or action type
* Export the device list or the audit log to a CSV file
* View a Dashboard summary showing total devices, active alerts, and recent activity
* If Layer 2 is built, view a live traffic panel showing per device connection counts and any flagged spikes

### What the System Does on Its Own

* Runs a scheduled ARP scan of the network at a fixed interval
* Compares every scan result against the devices table
* Inserts any unrecognized device as pending and marks it new
* Raises an alert the instant a new or rogue device is found
* Writes an audit log entry for every scan it runs, whether or not anything new was found
* Writes an audit log entry for every action the Admin performs
* If Layer 2 is built, tracks connection counts per device over a rolling time window and raises a spike alert if a threshold is crossed

---

## 5. End to End Execution Sequence Diagrams

Below are the major flows through NetShield described step by step, tier by tier, the same way a sequence diagram would lay them out left to right.

### Flow 1, Admin Login

1. Admin opens the app and sees the Login screen (Tier 1)
2. Admin types a username and password and clicks Login
3. Login screen calls AuthService.validateLogin with the entered credentials (Tier 1 to Tier 2)
4. AuthService asks DatabaseManager to fetch the stored hashed password for that username (Tier 2 to Tier 3)
5. DatabaseManager queries the admins table and returns the stored hash (Tier 3 to Tier 2)
6. AuthService compares the entered password hash against the stored hash
7. If they match, AuthService starts a session and returns success (Tier 2 to Tier 1)
8. If they do not match, AuthService returns failure and the Login screen shows an error message and allows another attempt
9. On success, the Dashboard screen loads and AuditLogger records a login event (Tier 2 to Tier 3)

### Flow 2, Scheduled Device Scan

1. A ScheduledExecutorService inside DeviceScanService fires on its timer, no Admin action needed
2. DeviceScanService runs ProcessBuilder to execute the system arp command
3. DeviceScanService parses the raw output into a list of Device objects containing IP, MAC, and hostname
4. DeviceScanService asks DeviceManager to compare each parsed device against the devices table (Tier 2 to Tier 3)
5. For every device already known, DatabaseManager updates its last seen timestamp
6. For every device not already known, DatabaseManager inserts it with status pending
7. DeviceManager tells AlertManager that a new device was found
8. AlertManager writes a new row into the alerts table and marks it unresolved (Tier 2 to Tier 3)
9. AlertManager pushes a notification up to the Dashboard so the Admin sees a popup or a badge the next time the screen refreshes (Tier 2 to Tier 1)
10. AuditLogger records that a scan ran and what it found (Tier 2 to Tier 3)

### Flow 3, Approve or Block a Device

1. Admin opens the Device Table page and selects a device row (Tier 1)
2. Admin clicks Approve or Block
3. Device Table calls DeviceManager.updateStatus with the device id and the new status (Tier 1 to Tier 2)
4. DeviceManager asks DatabaseManager to update the status column for that device (Tier 2 to Tier 3)
5. DatabaseManager confirms the write back to DeviceManager (Tier 3 to Tier 2)
6. DeviceManager tells AuditLogger to record the action, including which Admin did it and when (Tier 2 to Tier 3)
7. DeviceManager returns success to the Device Table (Tier 2 to Tier 1)
8. Device Table refreshes the row so the status badge updates immediately without a full page reload

### Flow 4, Resolve an Alert

1. Admin sees an alert on the Dashboard and clicks it (Tier 1)
2. Dashboard calls AlertManager.getAlertDetails with the alert id (Tier 1 to Tier 2)
3. AlertManager fetches the alert and its linked device from DatabaseManager (Tier 2 to Tier 3)
4. Alert detail view opens showing the device information and three choices, Approve, Block, Ignore
5. Admin picks one, the view calls AlertManager.resolveAlert with the choice (Tier 1 to Tier 2)
6. AlertManager updates the device status if Approve or Block was chosen, using the same path as Flow 3
7. AlertManager marks the alert row as resolved in the alerts table (Tier 2 to Tier 3)
8. AuditLogger records the resolution (Tier 2 to Tier 3)
9. Dashboard removes the alert from the active list and updates the alert count

### Flow 5, View Audit Log

1. Admin opens the Audit Log page (Tier 1)
2. Audit Log page calls AuditLogger.getEntries with any filter the Admin has set, such as date range or action type (Tier 1 to Tier 2)
3. AuditLogger asks DatabaseManager to query the audit_log table with those filters (Tier 2 to Tier 3)
4. DatabaseManager returns the matching rows (Tier 3 to Tier 2)
5. AuditLogger returns the list to the page (Tier 2 to Tier 1)
6. Page renders the rows in a table sorted newest first

### Flow 6, Export to CSV

1. Admin is on either the Device Table page or the Audit Log page and clicks Export (Tier 1)
2. Page calls ExportService.exportToCsv with the currently visible filtered data (Tier 1 to Tier 2)
3. ExportService formats the rows into CSV text
4. ExportService writes the file to disk using standard Java file writing
5. ExportService returns the saved file path (Tier 2 to Tier 1)
6. Page shows a confirmation message with the file location

### Flow 7, Traffic Spike Detection, Layer 2 Stretch

1. System continuously counts packets or connections per device IP inside TrafficMonitorService, running in the background
2. At the end of each rolling time window, TrafficMonitorService compares each device count against a fixed threshold
3. If a device crosses the threshold, TrafficMonitorService calls AlertManager the same way Flow 2 does, reusing the exact alert and resolve flow already built
4. Optionally, if auto block is turned on, TrafficMonitorService calls DeviceManager.updateStatus directly to block the device without waiting for the Admin
5. AuditLogger records the automatic action so the Admin can see exactly what happened and when

---

## 6. Page by Page Breakdown

This section describes every screen in the JavaFX application, what is on it, and exactly what the client, meaning the Admin using the app, can do there.

### Page 1, Login Screen

**What is on the page**

* NetShield logo and title at the top
* Username input field
* Password input field, masked
* Login button
* Error message area, hidden until a failed attempt happens

**What the Admin can do**

* Enter credentials and attempt to log in
* See a clear error and retry if the login fails
* Nothing else is available from this screen, it is intentionally minimal so it cannot be misused before authentication

### Page 2, Dashboard

**What is on the page**

* Top summary cards showing total devices, pending devices, active alerts, and last scan time
* A recent activity feed showing the last several audit log entries
* An active alerts panel listing every unresolved alert with a short description
* Navigation to Device Table, Audit Log, and, if built, Traffic Monitor

**What the Admin can do**

* Get an instant read on the state of the whole network without digging into any other page
* Click any alert in the panel to jump straight into the Resolve Alert flow
* Click any summary card to jump to the related page, for example clicking Pending Devices opens the Device Table already filtered to pending

### Page 3, Device Table

**What is on the page**

* A table listing every known device with columns for IP address, MAC address, hostname, status, and last seen time
* Color coded status badges, for example green for approved, red for blocked, yellow for pending
* A search box and status filter dropdown above the table
* Approve and Block buttons on each row, or on a selected row through a details panel
* An Export button
* A row click opens the Device History view

**What the Admin can do**

* Scan the whole network at a glance
* Search by IP, MAC, or hostname
* Filter by status so only pending devices show, for quick triage
* Approve or Block any device in one click
* Export the current filtered view to CSV
* Click into any device to see its full history

### Page 4, Device History View

**What is on the page**

* Device details at the top, IP, MAC, hostname
* A chronological list of every status change and every time the device was seen on a scan

**What the Admin can do**

* Understand the full story of one device before deciding to approve or block it
* Confirm whether a device has been flip flopping between statuses, which is itself a signal worth noticing

### Page 5, Alerts Panel or Alert Detail View

**What is on the page**

* A list of unresolved alerts, newest first
* Each alert shows what triggered it, for example new device found or traffic spike
* Clicking an alert opens a detail view with the linked device and three action buttons, Approve, Block, Ignore

**What the Admin can do**

* React quickly to anything the System has flagged
* Resolve an alert in a single click chain, from seeing it to approving or blocking the device behind it
* Ignore an alert if it is a false positive, without changing the device status

### Page 6, Audit Log

**What is on the page**

* A table of every recorded event, both Admin actions and System events
* Columns for timestamp, actor, action type, and details
* A date range filter and an action type filter
* An Export button

**What the Admin can do**

* Review the complete history of the system for accountability
* Filter down to a specific window, for example everything that happened yesterday
* Export the filtered log to CSV for reporting

### Page 7, Traffic Monitor, Layer 2 Stretch

**What is on the page**

* A live or near live table of connection counts per device over the current window
* A visual indicator, such as a bar or a color change, when a device is approaching or has crossed the threshold
* A settings area to view or adjust the spike threshold

**What the Admin can do**

* Watch for early signs of a DDoS style event
* See exactly which device is responsible for a spike
* Jump straight into resolving the resulting alert the same way as any other alert

---

## 7. UML Diagrams the Project Needs

To fully document NetShield the following diagrams should exist alongside this file.

* Use Case Diagram showing Admin and System against all fourteen use cases
* Class Diagram showing the three tiers and every major class listed in Section 2, with their key fields and methods
* Sequence Diagram for Flow 1, Admin Login
* Sequence Diagram for Flow 2, Scheduled Device Scan
* Sequence Diagram for Flow 3, Approve or Block a Device
* Sequence Diagram for Flow 4, Resolve an Alert
* Component Diagram showing the three tiers as boxes with arrows showing allowed direction of communication, matching Section 2 exactly
* Entity Relationship Diagram for the database showing devices, admins, alerts, and audit_log, plus traffic_log if Layer 2 is built

---

## 8. Feature Summary Table

| Feature | Tier Involved | Actor | Layer |
|---|---|---|---|
| Login | 1, 2, 3 | Admin | 1 |
| Device scan | 2, 3 | System | 1 |
| View devices | 1, 2, 3 | Admin | 1 |
| Approve or block device | 1, 2, 3 | Admin | 1 |
| Device history | 1, 2, 3 | Admin | 1 |
| Rogue device alert | 2, 3 | System | 1 |
| Resolve alert | 1, 2, 3 | Admin | 1 |
| Audit log | 1, 2, 3 | Admin, System | 1 |
| Search and filter | 1, 2, 3 | Admin | 1 |
| Export CSV | 1, 2 | Admin | 1 |
| Traffic monitor | 2, 3 | System | 2 |
| Spike detection and alert | 2, 3 | System | 2 |
| Auto block on spike | 2, 3 | System | 2 |

---

## 9. Closing Note

This document, together with the Use Case Diagram, Class Diagram, and Sequence Diagrams described above, gives a complete picture of NetShield without needing to open a single Java file. Anyone reading it should be able to explain what the system does, how data moves through it, and what any given screen is for.
