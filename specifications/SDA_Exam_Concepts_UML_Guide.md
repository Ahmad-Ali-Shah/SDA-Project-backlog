# SDA Core Exam Concept & UML Guide
**Course:** CS-3004 Software Design and Architecture  
**Textbook:** *Applying UML and Patterns (3rd Edition)* by Craig Larman  
**Authors:** Ahmad Ali Shah (25i-0817) & Muhammad Osaid Zahid (25i-0576)  <br>

---



## Question: Why do we link `<<extend>>` to the Use Case and NOT to the Actor?<br><br>This is one of the most frequently asked viva and midterm/final exam questions in Software Design and Architecture:<br><br>> *"In a Use Case Diagram, why is an extending use case (e.g., `Alert Rogue Device`) connected to another Use Case (`Scan Network Devices`) instead of the Primary Actor (`Network Administrator`)?"*<br>

### 1. The Actor Does NOT Initiate the Alert (Goal vs. Event)<br>* In Craig Larman's UML rules, a solid association line between an Actor and a Use Case means:<br>  $$\text{Actor} \longrightarrow \text{Use Case} \implies \text{"This actor consciously initiates and executes this goal on demand."}$$<br>* The Network Administrator wakes up and clicks **"Scan Network Devices"**. That is an Elementary Business Process (EBP) goal.<br>* The Administrator **never** wakes up and clicks a button saying "Alert Rogue Device". An alert is **not a manual user goal**; it is an **involuntary, conditional system event**.<br>

### 2. The Definition of `<<extend>>`<br>* The `<<extend>>` relationship represents **optional or conditional behavior** that is inserted into a base use case only when a specific trigger condition occurs:<br>  $$\text{Extension Use Case} \overset{<<extend>>}{-\!-\!-\!\longrightarrow} \text{Base Use Case} \quad [\text{Extension Point / Condition}]$$<br>* `Alert Rogue Device` has **no standalone existence** outside of a scan. It only executes if and only if:<br>  $$\text{Condition: } [\text{Unrecognized / Rogue MAC Address Discovered}]$$<br>

### 3. The Communication Channel is Already Open<br>* The Administrator is already actively connected to `Scan Network Devices`.<br>* When the base use case branches into `Alert Rogue Device`, the alert information is sent back to the Administrator along that **existing session channel**.<br>* Drawing a separate line from `Network Administrator` directly to `Alert Rogue Device` is redundant, confusing, and violates Craig Larman's modeling principles by falsely implying the user could invoke the alert independently.<br>

---



## Quick Reference Rules for UML Use Case Diagrams<br>
| Rule | Common Mistake ❌ | Correct Craig Larman Standard ✅ |
| :--- | :--- | :--- |
| **`<<extend>>` Direction** | Pointing from Base to Extension | **Points FROM Extension TO Base Use Case** |
| **`<<extend>>` Line Style** | Solid line with arrow | **Dashed line with open arrow** ($-\!-\!-\!\longrightarrow$) |
| **Keyword Spelling** | `<<extends>>` (plural) | **`<<extend>>` (singular)** |
| **Actor Placement** | Inside the system boundary box | **Strictly OUTSIDE the system boundary box** |
| **Naming Convention** | Noun only (e.g. "Network Scanner") | **Active Verb + Noun Phrase (e.g. "Scan Network Devices")** |
| **Internal Database** | Modeling local SQLite as an Actor | **Internal databases are NEVER actors** (they are inside the system) |
| **External OS / Network** | Ignoring the OS network stack | **External OS/Hardware is a Secondary Actor** on the right |<br>

---



## Craig Larman's 3 Tests: `Alert Rogue Device` vs `Quarantine Rogue Device`<br><br>*Reference: Craig Larman, "Applying UML and Patterns" (3rd Edition), Chapter 6 & Chapter 25/30.*<br>

### 1. The Boss Test (Page 64)<br>* *"Boss, what did you do all morning?"*<br>* If you say: *"I alerted a rogue device."* $\rightarrow$ The boss says: *"The computer just beeped and flashed a red box. What did YOU do?"* (Fails).<br>* If you say: *"I quarantined a rogue device and isolated it via the router firewall."* $\rightarrow$ The boss is delighted. Real business value was achieved (Passes).<br>

### 2. The Elementary Business Process (EBP) Test (Page 65)<br>* An EBP is a task performed by one person in one place at one time, adding measurable business value and leaving data in a consistent state.<br>* `Alert Rogue Device` is a **System Response** (a step inside a use case), NOT an independent EBP.<br>* `Quarantine Rogue Device` commits permanent state changes to the SQLite ledger and updates upstream router firewall tables. It is a complete EBP.<br>

### 3. Craig Larman's Warning on `<<extend>>`<br>* Craig Larman explicitly advises: *"Be conservative with `<<extend>>`. Do not break off tiny UI notifications into separate ovals. Keep simple alerts in Section 5 (Extensions) of the written use case."*<br>* Therefore, the most academically sound diagram either:<br>  1. Replaces `Alert Rogue Device` with **`Quarantine Rogue Device`** extending `Scan Network Devices` under the condition `[Auto-Quarantine Enabled]`.<br>  2. OR shows `Quarantine Rogue Device` as its own primary use case initiated by the `Network Administrator` and interacting with the `Router Gateway`.<br>

---



## 4. Actor Representation: Stick Figure vs. Box Notation<br>*Reference: Craig Larman, "Applying UML and Patterns" (3rd Edition), Chapter 6, Page 63 & Chapter 25, Page 493.*<br>

### Can a machine or external hardware be drawn as a stick figure?<br>* **Yes!** In standard UML, the stick-figure icon is the universal default for **any Actor**, whether human, hardware, or external computer system.<br>* UML provides two equally valid notations:<br>  1. **Stick Figure:** Universally valid for human users as well as external devices/services (e.g. `Router Gateway`, `OS Network System`).<br>  2. **Class Box with Stereotype:** A rectangle labeled with `<<actor>>` or `<<system>>` (e.g., `<<actor>> Router Gateway`).<br>* Both notations are 100% correct in Craig Larman's standard.<br>

---



## 5. Left vs. Right Actor Positioning (The Standard Architectural Convention)<br>*Reference: Craig Larman, "Applying UML and Patterns" (3rd Edition), Chapter 6, Page 63.*<br><br>* **Primary Actors (Left Side):**<br>  * The human or entity who has user goals fulfilled through the system (e.g., `Network Administrator`).<br>  * Initiates the use cases.<br>* **Secondary / Supporting Actors (Right Side):**<br>  * Provides services or receives commands from our system (e.g., `OS Network System` providing ARP tables, `Router Gateway` receiving firewall rules).<br>  * Never initiate the primary workflow on their own; they respond when called upon.<br>  * **Rule:** Always place secondary / supporting actors on the **RIGHT** side outside the system boundary to visually communicate the flow of control and intent.<br>

---



## 6. UML Line Styles: Association vs. Dependency<br>*Reference: Craig Larman, "Applying UML and Patterns" (3rd Edition), Chapter 25.*<br><br>* **Solid Straight Line (Association):**<br>  * Used between an **Actor and a Use Case**.<br>  * Represents communication / participation in the use case.<br>  * No arrows are required for standard bidirectional interaction.<br>* **Dashed Arrow Line (Dependency):**<br>  * Used **strictly** for `<<extend>>` and `<<include>>` relationships between use cases.<br>  * `<<extend>>`: Dashed line with open arrow pointing **FROM the Extension Use Case TO the Base Use Case**.<br>  * `<<include>>`: Dashed line with open arrow pointing **FROM the Base Use Case TO the Included Sub-function**.<br>  * **Exam Warning:** Drawing an `<<extend>>` or `<<include>>` as a solid line is a formal UML syntax violation that instructors penalize. Always use **dashed** lines.<br>

---



## 7. Why `Authorize Network Device` is an Independent Use Case (The Opposite Postconditions & Lifecycle Rule)<br>*Reference: Craig Larman, "Applying UML and Patterns" (3rd Edition), Chapter 6, Pages 64–67.*<br>

### Question: Is `Authorize Network Device` part of `Scan Network Devices` or `Quarantine Rogue Device`?<br>* **Answer: NO.** It is an independent, user-goal level Elementary Business Process (EBP).<br>

### 1. Why it CANNOT be part of `Scan Network Devices`:<br>* `Scan Network Devices` only **discovers** endpoints and marks unknown hardware as `"Unverified"`.<br>* If a scan automatically authorized unknown devices, then **any hacker, intruder, or cheating device would be automatically trusted upon connection**, completely destroying zero-trust security.<br>* Authorization requires a deliberate, distinct administrative authorization decision.<br>

### 2. Why it CANNOT be part of `Quarantine Rogue Device`:<br>* **Diametrically Opposite Postconditions:**<br>  * `Quarantine Rogue Device` $\implies$ Intent is **PUNISH / BLOCK / ISOLATE**. Device status transitions to `"QUARANTINED"` (RED badge), and packet-dropping firewall rules are dispatched to the `Router Gateway`.<br>  * `Authorize Network Device` $\implies$ Intent is **TRUST / ENROLL / WHITELIST**. Device status transitions to `"AUTHORIZED"` (GREEN badge), and the record is bound to a verified student roll number / employee identity.<br>* You cannot execute a "Quarantine" use case to *whitelist* a legitimate user. In UML, a use case encapsulates a single coherent goal, not contradictory opposites.<br>

### 3. Distinct External Actors Involved:<br>* `Quarantine Rogue Device` interacts with the **`Router Gateway`** (secondary actor) to apply firewall ACLs.<br>* `Authorize Network Device` interacts with the **`Target Endpoint`** / local student identity database to validate roll numbers and challenge responses.<br>* By Craig Larman's Distinct Actor rule, processes that communicate with different external actors to achieve distinct postconditions **must be modeled as separate use cases**.<br>

---



## 8. Why `Router Gateway` is NOT an Actor in NetShield (The Agentless / Zero-Privilege Sentinel Principle)<br>*Reference: Craig Larman, "Applying UML and Patterns" (3rd Edition), Chapter 6, Page 63.*<br>

### The Core Architectural Dilemma:<br>* Craig Larman's Rule: An external system or device is **ONLY an Actor if there is a direct, live programmatic software interface (API, SSH, socket)** connecting your system to that entity during runtime.<br>* In real-world environments (university exam halls, campus labs, enterprise guest Wi-Fi), an invigilator or department manager **never has root administrative passwords to the building's core Cisco/Aruba router**.<br>

### Why Excluding the Router Protects the Project & GOAT Slogan:<br>1. **The Plug-and-Play Promise:**<br>   * NetShield's core value proposition is that it is an **agentless, zero-privilege desktop sentinel**.<br>   * It requires ZERO router passwords and zero network infrastructure configuration. A user simply double-clicks the application on any standard laptop, connects to any Wi-Fi, and immediately gains full visibility and anomaly tracking.<br>   * If NetShield demanded the root password to the building router, it would fail in 95% of real-world scenarios.<br>2. **Separation of Policy and Mechanism:**<br>   * **NetShield is the Policy & Intelligence Brain:** It performs multithreaded active discovery, mathematically classifies randomized MAC addresses, logs tamper-evident SHA-256 evidence in SQLite, sounds alarms, and displays high-priority visual warnings.<br>   * **Remediation via Rule Export:** NetShield automatically generates the exact 1-line firewall script (`iptables`, `MikroTik`, `OpenWRT`) with a copy-to-clipboard button. The administrator can provide this rule to the network team or execute it manually, but NetShield itself remains clean, unprivileged, and self-contained.<br>3. **The Killer Viva Defense:**<br>   > *"Sir, NetShield is intentionally engineered as an unprivileged, agentless desktop sentinel. In a real exam hall, an invigilator does not have administrative access to the campus core router. Therefore, NetShield performs autonomous monitoring, evidence logging, and policy isolation entirely within user-space without creating an unrealistic dependency on proprietary router hardware."*<br>

---



## 9. The Mandatory Pre-Flight Use Case Checklist (Skill: Inter-Use-Case Relationship Protocol)<br>*Rule established during project architecture review: Every proposed Use Case MUST be systematically evaluated against this 4-step checklist BEFORE being drawn or written.*<br><br>```text<br>               +-------------------------------------------------------------+<br>               |        STEP 1: THE INDEPENDENT GOAL (EBP) TEST              |<br>               | Can the user sit down and achieve this as a standalone goal?|<br>               | (Passes Boss Test, EBP Test, and Size Test?)                |<br>               +------------------------------+------------------------------+<br>                                              |<br>                                              ▼<br>               +-------------------------------------------------------------+<br>               |        STEP 2: THE EXTENSION TEST (<<extend>>)              |<br>               | Is this an optional, conditional, or exceptional branch of   |<br>               | another use case? If YES: Identify Extension Point & arrow.  |<br>               +------------------------------+------------------------------+<br>                                              |<br>                                              ▼<br>               +-------------------------------------------------------------+<br>               |        STEP 3: THE INCLUSION TEST (<<include>>)             |<br>               | Does this share mandatory, repeating sub-functionality with  |<br>               | other use cases that must be factored out for clean reuse?   |<br>               +------------------------------+------------------------------+<br>                                              |<br>                                              ▼<br>               +-------------------------------------------------------------+<br>               |        STEP 4: THE EXTERNAL ACTOR INTERACTION TEST          |<br>               | Does it talk to an external system/hardware outside our code?|<br>               | YES -> Secondary Actor on Right. NO -> Right side is EMPTY! |<br>               +-------------------------------------------------------------+<br>```<br>

### Questions to Ask for Every Single Use Case:<br>1. **Goal Independence:** Is it a primary goal (e.g. `Scan Network Devices`), or an alternative outcome (e.g. `Quarantine Rogue Device` on threat vs. `Authorize Network Device` on whitelist)?<br>2. **`<<extend>>` Relationship:**<br>   - Does it execute *only when a specific condition occurs* in another use case?<br>   - Arrow direction: Points **FROM the Extension TO the Base Use Case** with a **dashed line** and `[condition note]`.<br>3. **`<<include>>` Relationship:**<br>   - Is it a mandatory step that *every* use case must call (e.g., `Log Audit Event`)?<br>   - Arrow direction: Points **FROM the Base Use Case TO the Included Sub-Function** with a **dashed line**.<br>4. **Secondary Actor Validity:**<br>   - Does it send bytes over a network socket to a third-party server or OS kernel?<br>   - If it only modifies the local SQLite database, **do NOT add a fake secondary actor**.<br>

---



## 10. Master Architecture Decision Record (ADR) Log<br>
| ADR # | Decision Title | Decision Rationale & Academic Grounding | Status |
| :---: | :--- | :--- | :---: |
| **ADR-01** | **Agentless, Zero-Privilege Sentinel** | NetShield executes completely in user-space without kernel drivers (WinPcap/Npcap), Docker containers, or root permissions. Works out-of-the-box on any standard Windows/Linux/macOS laptop. | **LOCKED** ✅ |
| **ADR-02** | **Exclusion of `Router Gateway` as an Actor** | In real exam halls and campus labs, invigilators never have root passwords to Cisco/Aruba routers. NetShield does not communicate via live router APIs. Claiming the router is an actor creates an indefensible trap in vivas. Remediation is handled via exportable rule scripts. | **LOCKED** ✅ |
| **ADR-03** | **Target Endpoint is a Domain Entity, NOT an Actor** | Passive connected endpoints (student laptops, phones) do not interact with NetShield to fulfill user goals. They are domain entities stored and tracked in SQLite. They belong in the Class Diagram / Domain Model, not as actors on the Use Case Diagram. | **LOCKED** ✅ |
| **ADR-04** | **`OS Network System` as the Sole Secondary Actor for Probing** | The host OS network stack is the only external service NetShield communicates with during sweeps (issuing ICMP/socket probes and reading ARP tables via `arp -a` / `ip neigh`). It sits on the RIGHT side. | **LOCKED** ✅ |
| **ADR-05** | **The Twin Extension Pattern for Discovered Devices** | When `Scan Network Devices` encounters an unknown device, it branches into two mutually exclusive paths:<br>1. Threat / Violation $\implies$ `Quarantine Rogue Device` (`<<extend>>` `[UnRecognized Devices Detected]`)<br>2. Approval / Student $\implies$ `Authorize Network Device` (`<<extend>>` `[Device Provided Access]`) | **LOCKED** ✅ |
| **ADR-06** | **Strict Craig Larman UML Metamodel Compliance** | • `<<extend>>` lines **must be dashed** ($-\!-\!-\!\longrightarrow$) with open arrow pointing FROM extension TO base.<br>• Association lines to actors are solid lines without arrows.<br>• Stereotypes use standard singular spelling: `<<extend>>` (no 's'). | **LOCKED** ✅ |
| **ADR-07** | **Separation of Policy and Mechanism** | NetShield serves as the **Policy Decision Point (PDP)** (identifying threats, mathematical MAC analysis, SHA-256 evidence logging). External firewalls / routers serve as the **Policy Enforcement Point (PEP)** via staged script generation. | **LOCKED** ✅ |
| **ADR-08** | **Mandatory Pre-Flight Relationship Protocol** | Every future use case (UC-04 through UC-06) must be vetted against the 4-step checklist (EBP Test, Extension Test, Inclusion Test, External Actor Test) before implementation. | **LOCKED** ✅ |
| **ADR-09** | **Decoupled Traffic Monitoring (Anti-Spaghetti Principle)** | `Monitor Subnet Traffic` remains decoupled from `Quarantine Rogue Device` on the diagram. Craig Larman explicitly advises against drawing criss-crossing arrows between every use case that could trigger another. The Primary Actor already has direct association lines to both goals. | **LOCKED** ✅ |<br>

---



## 11. Complete System Use Case Roadmap (Total: Exactly 7 Core EBPs)<br>*Reference: Craig Larman (Chapter 6, Page 67) recommends 5–10 Elementary Business Processes for a desktop governance system.*<br><br>1. **`UC-01: Scan Network Devices`** *(Admin)* — Active ICMP/UDP sweep, MAC randomization bit $b_1$ classification, ARP harvest.<br>2. **`UC-02: Quarantine Rogue Device`** *(Admin)* — Isolate untrusted endpoint, status transition, staged firewall rule.<br>3. **`UC-03: Authorize Network Device`** *(Admin)* — Whitelist legitimate student device, bind roll number, update ledger.<br>4. **`UC-04: Monitor Subnet Traffic`** *(Admin)* — SmartLens telemetry, bandwidth surge and ARP flood detection.<br>5. **`UC-05: Inspect Audit Ledger`** *(Admin)* — Review immutable historical events, verify SHA-256 cryptographic chain, search by MAC/date.<br>6. **`UC-06: Export Compliance Report`** *(Admin)* — Generate formal PDF audit certificate with integrity hashes for proctors/administrators.<br>7. **`UC-07: Claim Device Identity`** *(Connected User)* — In-browser local portal self-onboarding, identity attribution, credential binding.<br>

---



## 12. Actor Generalization Hierarchy (`System User` as Base)<br>*Reference: Craig Larman, "Applying UML and Patterns" (3rd Edition), Chapter 25, Page 493.*<br>

### The Architectural Hierarchy:<br>* **`System User` (Base / Parent Actor):**<br>  * An abstract human role representing anyone who interacts with NetShield interfaces (console or local HTTP portal).<br>* **`Network Administrator` (Child Actor — Specialization):**<br>  * Inherits all general permissions, but adds full operational authority: sweeps subnet, enforces quarantines, authorises devices, monitors live traffic, and exports forensic compliance reports.<br>* **`Connected User` (Child Actor — Specialization):**<br>  * Represents the everyday network participant (student, office employee, family member, or guest).<br>  * Interacts via the lightweight, unprivileged local HTTP portal (`http://netshield.local:8080`) to claim their hardware identity and monitor their personal connection status.<br>

---



## 13. Why Internal Databases (SQLite) are NEVER Secondary Actors<br>*Reference: Craig Larman, "Applying UML and Patterns" (3rd Edition), Chapter 6, Page 64.*<br><br>* **The Core Rule:** An **Actor** must exist **OUTSIDE the System Boundary**.<br>* **The System Boundary Definition:** NetShield Desktop System encapsulates the application logic, user interface, and the **embedded SQLite persistence engine**.<br>* **The Examiner Trap:** Drawing SQLite as an actor is a severe modeling error because internal data stores do not possess autonomous behavioral agency outside our system. The system queries its own internal storage as part of executing use case logic.<br>* **Valid Secondary Actors:** Only external systems that exist across an external network or OS boundary (e.g., `OS Network System` for raw socket/ARP telemetry) qualify as true Secondary Actors.<br>

---



## 14. User-Facing Use Case: `Claim Device Identity` (Larman 3-Test Audit)<br>*Grounded in the self-service network onboarding paradigm.*<br>

### 1. The Boss Test (Page 64):<br>* *"Student Ali tells the Proctor: 'I connected my new laptop, opened the NetShield portal, and claimed my device with Roll # 25i-0817; it was instantly verified without disrupting the lab.'"*<br>* **Result:** Real measurable value achieved. Eliminates IT bottlenecks. **PASSED ✅**<br>

### 2. The Elementary Business Process (EBP) Test (Page 65):<br>* Executed by one person (the connected user), on their own mobile/laptop browser, in one session (< 30 seconds).<br>* Leaves the system state consistent: creates or links a verified owner identity to the device record in SQLite. **PASSED ✅**<br>

### 3. The Size / Granularity Test:<br>* Not a trivial button click; a complete self-onboarding transaction (browser navigation, form submission, hardware fingerprint matching, clearance token acknowledgment). **PASSED ✅**<br><br><br><br><br><br><br><br><br>