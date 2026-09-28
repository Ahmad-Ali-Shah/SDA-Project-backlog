# NetShield: Research Grounding, Niche Definition, and Feature Backlog

**FAST National University of Computer and Emerging Sciences**  
**Department of Computer Science, Islamabad Campus**  
**Course:** Software Design and Architecture (CS3004), Section E  
**Project Title:** NetShield: Local Area Network Governance and Anomaly Sentinel  
**Submitted By:** Ahmad Ali Shah (Roll Number 25i 0817) and Muhammad Osaid Zahid (Roll Number 25i 0576)  
**Date:** September 2026  

---

## 1. Executive Summary and The Niche Definition

NetShield is an agentless, self hosted desktop application for local area network access management, device discovery, and security governance. In modern homes, university labs, and small business offices, between five and fifty networked devices operate simultaneously. Current consumer routers do not provide searchable records, real time event alerts, or local communication tools. Instead, network administrators must deal with complex router configuration pages that fail to prevent unauthorized access.

NetShield solves this exact gap by combining three critical capabilities into a single JavaFX desktop cockpit:
* **Continuous Agentless Discovery:** Automatic discovery of every active smartphone, laptop, and smart appliance on the local subnet without installing software on client machines.
* **Hardware Identity Resolution and MAC Classification:** Distinguishing between physical factory hardware addresses and private randomized addresses used by modern mobile devices.
* **In Band Interaction and Tamper Evident Auditing:** Enabling administrators to verify device ownership directly across the local network while recording all events into an embedded SQLite database ledger.

---

## 2. Academic Research Grounding and Evidence

Following the research based requirement gathering methodology taught in our Software Design and Architecture curriculum, our requirements originate from peer reviewed scientific publications. Below is the detailed analysis of each research paper along with supporting diagrams.

### Paper 1: Securing the Connected Home (Mohmmed and Sultan, IJFMR 2024)

This publication investigates security risks within smart homes and small local networks. The authors demonstrate that external perimeter firewalls cannot protect against rogue devices operating inside the local subnet. Protection requires an independent service layer that performs continuous monitoring and audit recording.

![Figure 1: Smart Home Middleware Architecture and Service Placement](Images_Backlog/01_Paper1_SmartHome_Middleware_Architecture_HIGHLIGHTED.png)

**Analysis and Takeaway for NetShield:**  
As highlighted in Figure 1, the authors prove that security services must exist as a dedicated middleware layer positioned between local connected devices and permanent data storage. In NetShield, our Java application acts as this exact middleware layer. It operates locally on the administrator computer, scans the subnet, applies governance policies, and writes records directly to a local SQLite database without requiring modifications to router firmware.

![Figure 2: Global Growth Forecast of Connected Devices Between 2018 and 2028](Images_Backlog/03_Paper1_Fig1_1_IoT_Device_Growth.png)

**Analysis and Takeaway for NetShield:**  
Figure 2 shows the exponential rise of connected endpoints, surpassing twenty nine billion devices. Because users continuously bring new mobile phones, tablets, and smart appliances into private networks, manual verification is impossible. NetShield implements automated scheduled background scans to detect every newly joined device instantly.

![Figure 3: Comparative Evaluation of Security Technologies for Local Networks](Images_Backlog/02_Paper1_Table4_1_Security_Tech_Evaluation.png)

**Analysis and Takeaway for NetShield:**  
Figure 3 confirms that access control alone is incomplete without immutable audit trails and comprehensive activity logs. NetShield directly fulfills this requirement by establishing a relational SQLite database that maintains a permanent history of every device connection, IP address reassignment, and administrative decision.

---

### Papers 2 and 4: MAC Address Randomization and Analysis (Martin et al., 2017 and Fenske et al., 2021)

Modern mobile operating systems including Android, Apple iOS, and Microsoft Windows rotate hardware identifiers to protect user privacy. When a device joins a local network using a randomized address, traditional network tools fail because they misidentify the same physical smartphone as dozens of different intruder devices over time.

![Figure 4: IEEE 802 Standard 48 Bit MAC Address Structure](Images_Backlog/04_Paper2_Fig1_MAC_48bit_Address_Structure_HIGHLIGHTED.png)

**Analysis and Mathematical Proof for NetShield:**  
Figure 4 illustrates the fundamental structure of an Ethernet and Wi-Fi hardware address. The first octet contains two control bits: bit zero defines unicast versus multicast, while bit one defines globally unique versus locally administered addresses. In NetShield, our Java classification engine inspects bit one programmatically:

$$\text{First Octet} \ \& \ \text{0x02} \neq 0 \implies \text{Randomized MAC (Private Wi-Fi)}$$

If bit one is zero, NetShield queries the IEEE Organizationally Unique Identifier database to display the physical brand name such as Apple, Samsung, or Intel. If bit one is one, NetShield flags the device as a Private Randomized Address and prompts the administrator to verify ownership by hostname, eliminating duplicate phantom records.

![Figure 5: Industry Wide Adoption of MAC Address Randomization in Android](Images_Backlog/11_Paper4_Fig3_Android_Randomization_Trends_HIGHLIGHTED.png)

**Analysis and Takeaway for NetShield:**  
As shown in Figure 5, modern operating systems have reached one hundred percent adoption of MAC address randomization. This empirical proof demonstrates that any network tool relying on static MAC address whitelists is obsolete. NetShield provides a dynamic identification model that tracks devices across randomized address rotations.

![Figure 6: IEEE 802.11 Wireless Association State Machine](Images_Backlog/05_Paper2_Fig3_80211_State_Diagram.png)

**Analysis and Takeaway for NetShield:**  
Figure 6 details the three states of wireless connectivity. Devices only receive an IP address and participate in ARP transactions once they reach State Three (Authenticated and Associated). This validates our architectural decision to perform active address resolution at Layer Two and Layer Three, capturing all devices currently interacting with the local subnet.

---

### Paper 3: SmartLens Rogue Device Detection (Halder et al., IEEE CNS 2023)

This research focuses on identifying rogue or unauthorized devices by evaluating network transmission behavior without installing client software agents.

![Figure 7: High Level Architecture of the SmartLens Rogue Device Detection System](Images_Backlog/07_Paper3_Fig1_SmartLens_Rogue_Detection_Architecture_HIGHLIGHTED.png)

**Analysis and Architectural Pipeline for NetShield:**  
Figure 7 demonstrates an agentless detection pipeline consisting of a Traffic Collector, a Feature Extractor, and a Decision Maker. NetShield mirrors this design in its internal architecture: our Subnet Prober collects network responses, the Device State Evaluator extracts identity metrics, and the Policy Engine flags rogue or anomalous endpoints.

![Figure 8: Experimental Rogue Detection Performance Across Hardware Models](Images_Backlog/08_Paper3_Table3_Rogue_Detection_Performance_HIGHLIGHTED.png)

**Analysis and Benchmark for NetShield:**  
Figure 8 confirms that behavioral baseline monitoring achieves over ninety eight point five percent detection accuracy with a false positive rate under four point eight percent. This benchmark justifies NetShield's traffic monitoring capability, allowing the system to flag sudden data spikes that resemble denial of service attacks.

---

## 3. User Frustrations and Comparative Analysis

To ensure NetShield meets practical user needs, we examined discussions on technical forums including Reddit (r/homelab, r/HomeNetworking, r/sysadmin) and compared existing tools:

| Existing Solution | Practical User Frustration (Reddit Findings) | NetShield Architectural Advantage |
| :--- | :--- | :--- |
| **NetAlertX (Pi.Alert)** | Requires Docker containers, Linux server setup, or dedicated hardware. Non technical home users cannot easily install or run it. | Provides a standalone JavaFX desktop application. Runs with a simple double click on Windows, macOS, or Linux with zero configuration. |
| **Fing Desktop** | Aggressive cloud subscription paywalls. Uploads local private network data to external cloud servers, violating user privacy. | One hundred percent private and offline. All audit data remains stored in a local SQLite database on the administrator machine. |
| **Angry IP Scanner** | Completely stateless tool without a database. Loses all scan history once the program window is closed. Zero alerting capability. | Maintains a permanent relational audit ledger recording every connection event, IP address change, and administrative action. |
| **LocalSend** | Designed solely for peer to peer file transfers. Completely lacks network visibility, device discovery history, and security policies. | Combines device governance with in band administrative messaging, allowing direct communication across the local network. |

---

## 4. The Complete NetShield Feature Backlog (65 Granular Features)

Below is the exhaustive catalogue of sixty five features planned for NetShield. These features synthesize all our research papers, user discussions, and architectural requirements into a unified product backlog.

### Module 1: Subnet Discovery and Active Probing
1. **Automatic Subnet Detection:** Automatically detects the active local network interface, subnet mask, and CIDR range on startup.
2. **Non Blocking Subnet Sweep:** Executes asynchronous multithreaded ICMP echo and UDP ping sweeps across the entire subnet without freezing the user interface.
3. **Configurable Sweep Interval:** Allows administrators to schedule automatic network sweeps at user defined intervals from one minute to twenty four hours.
4. **Manual Refresh Trigger:** Provides a one click manual refresh button to immediately trigger an on demand subnet re-scan.
5. **Host Latency Measurement:** Calculates and displays round trip ping latency in milliseconds for every responding network host.
6. **System ARP Cache Integration:** Interacts safely with the operating system ARP table using ProcessBuilder to retrieve validated Layer Two hardware addresses.
7. **Silent Host Discovery:** Employs direct broadcast pinging to elicit responses from non conversational network endpoints.
8. **Network Adapter Switching:** Enables administrators to toggle between multiple active network interfaces such as Wi-Fi and Ethernet.
9. **Gateway Health Watchdog:** Continuously monitors connection health to the default gateway router and alerts if the upstream link drops.

### Module 2: Device Identity and Hardware Classification
10. **IEEE OUI Manufacturer Resolution:** Resolves the first three octets of physical MAC addresses against an embedded IEEE vendor database.
11. **Bit Level MAC Randomization Classifier:** Mathematically evaluates bit one of the first MAC octet to classify addresses as global physical hardware or private randomized identifiers.
12. **Hostname Resolution via Reverse DNS:** Automatically resolves local device hostnames using reverse DNS lookups on the local subnet.
13. **Custom Device Nicknaming:** Allows administrators to assign persistent human friendly names such as Ahmad Personal Laptop or Living Room Smart TV.
14. **Device Icon and Category Assignment:** Categorizes detected devices into intuitive visual types including Workstation, Mobile Phone, Printer, Smart TV, and IoT Sensor.
15. **First Seen and Last Active Timestamps:** Tracks and displays the exact date and time a device was first observed and when it was last active.
16. **IP Address Change History:** Detects when a known MAC address receives a new DHCP IP address and records the transition in historical logs.
17. **Multi Homed Device Grouping:** Allows administrators to manually link multiple network interfaces belonging to the same physical computer.
18. **Offline Device Retention:** Preserves records and configuration of disconnected devices instead of deleting them upon departure.

### Module 3: Security Policies, Rogue Detection, and Quarantine
19. **Three Tier Trust Classification:** Categorizes every discovered device into one of three explicit states: Authorized, Guest, or Quarantined.
20. **Instant Rogue Device Alerting:** Dispatches immediate visual and sound notifications whenever an unknown MAC address connects to the subnet.
21. **MAC Spoofing Detection:** Alerts administrators if a single IP address is claimed by multiple distinct MAC addresses within a short timeframe.
22. **Traffic Anomaly Spike Detection:** Analyzes per device packet rates and flags abnormal spikes indicative of denial of service attacks or unauthorized downloads.
23. **Open Port Vulnerability Audit:** Conducts lightweight background port scans against selected internal devices to identify exposed management ports.
24. **Quarantine Policy Enforcement:** Moves unauthorized or suspicious devices into an isolated state, triggering visual security warnings.
25. **Router ACL Command Generator:** Generates copy and paste access control commands for popular router operating systems such as OpenWRT, MikroTik, and DD-WRT.
26. **Unverified Identity Flagging:** Highlights devices utilizing randomized MAC addresses and prompts administrators to perform verification.
27. **Automated Security Posture Score:** Computes an overall network security score based on authorized ratios, rogue alerts, and open vulnerabilities.

### Module 4: In Band LAN Communication and Local Peer Exchange
28. **Direct Peer Verification Ping:** Sends a lightweight verification challenge packet across the local network to confirm endpoint presence.
29. **Administrative Subnet Announcement:** Broadcasts administrative text alerts across the local area network to inform users of scheduled maintenance.
30. **Two Way Local Messaging:** Enables direct text communication between the administrator console and cooperating endpoints on the same Wi-Fi.
31. **Zero Cloud LAN File Sharing:** Transfers files directly between devices on the local subnet using local sockets without routing data through external cloud servers.
32. **Endpoint Identification Request:** Allows administrators to request user identity details directly from an unclassified laptop or smartphone.
33. **Broadcast Warning Dispatch:** Emits an immediate warning notification to a specific endpoint informing the user of bandwidth overuse.
34. **Encrypted Peer Channel:** Secures all in band peer messages and file transfers using local symmetric key encryption.
35. **Peer Availability Handshake:** Verifies whether a destination device is active and willing to accept a file payload before transmission begins.

### Module 5: Tamper Evident SQLite Audit Ledger
36. **Relational SQLite Persistence:** Stores all device entities, network profiles, and security policies in a local embedded SQLite database via JDBC.
37. **Permanent Event Auditing:** Logs all administrative actions, device arrivals, status modifications, and alerts with millisecond timestamps.
38. **Cryptographic Audit Checksumming:** Computes cryptographic hash chains across historical audit entries to guarantee record immutability.
39. **Full Text Audit Search:** Allows administrators to search historical logs using keywords, IP addresses, MAC fragments, or event types.
40. **Date and Time Range Filtering:** Filters system audit entries by custom calendar dates and time windows for targeted review.
41. **Severity Level Tagging:** Tags each audit record with standardized severity levels including Information, Warning, Error, and Critical Security.
42. **Automatic Database Optimization:** Executes automatic SQLite vacuuming and index maintenance during scheduled idle hours.
43. **One Click Database Backup:** Enables administrators to export and restore complete encrypted database backup snapshots.

### Module 6: JavaFX Presentation Layer and Visual Cockpit
44. **Interactive Device Card Grid:** Displays all network endpoints as responsive visual cards featuring vendor logos, IP coordinates, and status badges.
45. **Topology Network Map View:** Renders an interactive node graph illustrating the relationships between the gateway router and connected endpoints.
46. **Real Time Network Vital Signs:** Displays live status meters for total connected devices, authorized counts, guest numbers, and rogue alerts.
47. **Slide Out Device Inspector:** Opens an inspector panel upon card selection, revealing complete historical timelines and action controls.
48. **Live Activity Stream:** Features a scrolling real time event ticker showing network events as they occur.
49. **Modern Dark and Light Themes:** Provides polished visual themes designed in JavaFX CSS for comfortable day and night monitoring.
50. **Responsive Layout Scaling:** Automatically adapts user interface components across standard laptop screens and high resolution desktop monitors.
51. **Quick Search and Filter Bar:** Instantly filters visible device cards by typing partial IP addresses, hostnames, or vendor names.

### Module 7: Reporting, Analysis, and Data Export
52. **PDF Audit Report Generation:** Generates formal, publication quality PDF network audit reports suitable for organizational compliance.
53. **CSV and JSON Data Export:** Exports device rosters, scan snapshots, and event logs into standard CSV and JSON formats for spreadsheet analysis.
54. **Daily Network Summary Report:** Produces an automated daily executive summary detailing peak device counts and security incidents.
55. **Device Uptime Statistics:** Generates graphical percentage charts tracking availability and uptime records for critical network assets.
56. **Historical Bandwidth Utilization Graph:** Plots historical traffic transmission patterns per device to visualize usage trends over time.
57. **Audit Log Purging with Archive:** Allows archiving of historical logs older than user defined retention thresholds to preserve disk storage.
58. **Compliance Certificate Generator:** Generates a signed local compliance summary certifying that all active devices are authorized.

### Module 8: System Administration, Extensibility, and Security
59. **Administrator Authentication:** Secures application access using hashed and salted password credentials.
60. **Session Timeout Lock:** Automatically locks the graphical dashboard after a configurable period of administrative inactivity.
61. **System Tray Minimization:** Minimizes the application to the operating system system tray while continuing continuous background sweeps.
62. **Native Desktop Notification Dispatch:** Sends native operating system notifications when critical security events occur while minimized.
63. **External Webhook Integrations:** Dispatches formatted JSON alerts to external messaging webhooks such as Discord, Telegram, or Slack.
64. **Self Contained Portable Execution:** Packages as a standalone executable JAR bundle requiring zero external database installations or cloud setup.
65. **Comprehensive Unit and Cucumber Test Suite:** Enforces class level JUnit tests and human readable Cucumber acceptance scenarios for all core services.


---

## 4. Empirical User Survey Grounding (September 2026 Responses)

To ground NetShield's software design in real-world empirical requirements alongside academic literature, an empirical Google Form survey was conducted. The resulting dataset (`Resulting Resposes.xlsx`) yielded three critical operational insights that directly drive the Use Case model:

### 1. The "Cryptic Device & Whole Info" Problem (Survey Responses 2 & 3)
* **Survey Telemetry:** Users reported extreme frustration with cryptic, unhelpful names such as `"ESP_4920"` or `"Unknown-01"`. Furthermore, Response 2 explicitly demanded:
  > *"I want a feature made in Wi-Fi in which I can easily see the whole info about any device connected to my Wi-Fi without needing slow, ugly router passwords."*
* **NetShield Architectural Solution (`UC-03: Profile and Authorize Device`):**
  NetShield enhances standard authorization with **Smart Device Recognition & Profile Inspection**. It inspects IEEE OUI manufacturer tables, mDNS/NetBIOS names, and DHCP fingerprints to convert cryptic IoT controllers and unnamed phones into clear hardware profiles with complete specs (vendor, randomized MAC status, open ports, first/last seen timestamps).

### 2. The "Connected Without Internet" Uplink Blackhole (Survey Response 3)
* **Survey Telemetry:** Response 3 (from a 50+ device institutional/office network) reported their #1 real-world headache:
  > *"1. Wi-Fi is connected but there's no internet.
2. Shared and institutional Wi-Fi."*
* **NetShield Architectural Solution (`UC-12: Diagnose Internet Uplink & Gateway Health`):**
  NetShield replaces generic database backup with an advanced client-side **4-Hop Uplink Trace Engine** (Local NIC $ightarrow$ Gateway Router $ightarrow$ DNS Resolver $ightarrow$ Global WAN Uplink). It diagnoses in under 1.5 seconds whether a failure is caused by local Wi-Fi association, an unauthenticated captive portal blackhole, DNS server failure, or upstream ISP fiber disconnection—**with zero router admin passwords required**.
