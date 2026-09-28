# NetShield: Professional Requirement Survey (Google Form Blueprint)
**Course:** Software Design & Architecture (CS-3004) — FAST NUCES, Islamabad  
**Researchers:** Ahmad Ali Shah (25i-0817) & Muhammad Osaid Zahid (25i-0576)  
**Target Audience:** Network Administrators, University Lab Engineers, IT Practitioners, and Home-Lab Enthusiasts  
**Estimated Time:** 3 to 4 Minutes  

---

## Form Title & Introduction (Copy into Google Forms Header)

### Form Title:
**Local Area Network (LAN) Device Discovery & Governance Survey**

### Form Description:
> Dear Participant,  
> 
> We are undergraduate computer science students conducting a requirements engineering and architecture study at FAST NUCES, Islamabad. This brief survey investigates real-world challenges in **Local Area Network (LAN) device discovery, rogue endpoint detection, and access governance** in small office, lab, and home environments.
> 
> Your professional insights will directly shape the architectural specifications of **NetShield**, our open-source, self-hosted network governance sentinel.  
> 
> This survey takes **3 to 4 minutes** to complete. All responses are anonymous unless you choose to provide your email. Thank you sincerely for your time!

---

## Section 1: Demographics & Network Scale

### Question 1: What best describes your primary network environment?
*Type: Multiple Choice (Single Select)*
* [ ] Home Lab / Advanced Personal Network
* [ ] University Computer Lab / Academic Department Network
* [ ] Small Business / Startup Office (Under 50 active devices)
* [ ] Medium Enterprise Subnet (50 to 250 active devices)
* [ ] Large Enterprise / Data Center Subnet (250+ devices)

### Question 2: On average, how many devices operate simultaneously on your local subnet?
*Type: Multiple Choice (Single Select)*
* [ ] 1 to 10 devices
* [ ] 11 to 25 devices
* [ ] 26 to 50 devices
* [ ] 51 to 100 devices
* [ ] More than 100 devices

---

## Section 2: Real-World Frustrations & Blindspots

### Question 3: What is your biggest daily frustration when monitoring devices on your LAN?
*Type: Checkboxes (Select all that apply)*
* [ ] **Unknown / Obscure Hostnames:** Devices showing as `ESP_4920`, `android-948f`, or blank names.
* [ ] **Randomized MAC Addresses:** Mobile devices using "Private Wi-Fi" creating phantom duplicate intruder records.
* [ ] **Clunky Router Web Interface:** Logging into `192.168.1.1` is slow, clunky, or restricted by admin passwords.
* [ ] **Zero Historical Retention:** No audit log of who joined, disconnected, or changed IPs yesterday.
* [ ] **Bandwidth Hogs:** Sudden network slowdowns with no easy way to identify which endpoint is responsible.
* [ ] **No In-Band Communication:** Inability to contact or alert a device owner without asking around the room.
* [ ] Other (Please specify): ________________________________________

### Question 4: When an unknown or unauthorized device connects to your Wi-Fi/LAN, how are you currently alerted?
*Type: Multiple Choice (Single Select)*
* [ ] I receive an immediate automated push or desktop notification.
* [ ] I only find out if I manually log into the router or run a manual IP scan.
* [ ] I only notice when bandwidth slows down or an IP conflict occurs.
* [ ] I currently have no way of knowing when an unauthorized device connects.

---

## Section 3: Tool Evaluation & Current Gaps

### Question 5: Which tools have you used for local network scanning or device auditing?
*Type: Checkboxes (Select all that apply)*
* [ ] Standard Router Web Portal (192.168.1.1)
* [ ] Advanced IP Scanner / Angry IP Scanner
* [ ] Fing (Mobile or Desktop App)
* [ ] Pi-hole / AdGuard Home
* [ ] NetAlertX / Pi.Alert
* [ ] Nmap / Zenmap
* [ ] SoftPerfect Network Scanner
* [ ] None of the above

### Question 6: If you have used existing tools, what is their single biggest drawback?
*Type: Multiple Choice (Single Select)*
* [ ] **Deployment Barrier:** Too complicated; requires Docker, dedicated Linux servers, or Raspberry Pi.
* [ ] **Zero Persistence:** Closes and forgets everything; no database history or audit log.
* [ ] **Subscription Paywalls & Cloud Privacy:** Demands paid cloud subscriptions or uploads LAN data to the cloud.
* [ ] **False Positives:** Gets flagged as a "Hacktool" or "PUA" by corporate antivirus/endpoint protection.
* [ ] Not Applicable / I have not used these tools.

---

## Section 4: Validation of Proposed NetShield Features

*Please rate how valuable each feature would be in your daily network management (1 = Not Useful, 5 = Extremely Critical):*

### Question 7: Standalone Zero-Configuration Desktop Cockpit
> A lightweight desktop app (JavaFX) that runs on your PC with zero cloud dependency and an embedded SQLite database that permanently logs all device lifecycles.
*Type: Linear Scale (1 to 5)*
* `1` (Not Useful) — `2` — `3` — `4` — `5` (Extremely Critical)

### Question 8: Bit-Level MAC Randomization Detection
> Automatically distinguishing between physical factory hardware (Apple, Intel, Samsung) and private randomized MAC addresses, preventing duplicate phantom records.
*Type: Linear Scale (1 to 5)*
* `1` (Not Useful) — `2` — `3` — `4` — `5` (Extremely Critical)

### Question 9: In-Band Administrative Messaging & Peer Ping
> The ability for the network admin to broadcast an alert (e.g. "Maintenance in 5 mins") or send a verification challenge across the LAN to identify an unknown laptop or phone.
*Type: Linear Scale (1 to 5)*
* `1` (Not Useful) — `2` — `3` — `4` — `5` (Extremely Critical)

### Question 10: One-Click Compliance PDF Export & Router ACL Generation
> Generating publication-ready PDF network audit reports and copy-paste firewall rules for routers (OpenWRT, MikroTik).
*Type: Linear Scale (1 to 5)*
* `1` (Not Useful) — `2` — `3` — `4` — `5` (Extremely Critical)

---

## Section 5: The "Magic Wand" Question & Follow-Up

### Question 11: If you could wave a magic wand, what single feature should an ideal LAN management tool have that no current tool gets right?
*Type: Paragraph (Long Answer)*
* [ Open Text Response ]

### Question 12: (Optional) If you are willing to participate in a brief 5-minute follow-up or test our prototype, please share your Email or LinkedIn:
*Type: Short Answer*
* [ Text Response ]
