# NetShield: Academic Research Synthesis & Automated Network Remediation
## Deep Study of NetPrints (USENIX NSDI) & RFC 8952 (IETF Standards) for Self-Healing Network Sentinel
**Software Design & Architecture (CS-3004) — FAST NUCES, Islamabad**  
**Authors:** Ahmad Ali Shah (`25i-0817`) & Muhammad Osaid Zahid (`25i-0576`)  
**Target Use Case:** `UC-12: Diagnose and Remediate Internet Uplink`  
**Date:** September 2026  

---

## 1. Executive Summary & The Vision: Beyond Diagnosis to "Self-Healing"

In Deliverable 3, our empirical user survey and academic grounding proved the necessity of multi-hop fault isolation. However, diagnosis alone is only half the battle. When a student or enterprise worker encounters a network failure, **they do not just want to be told they are disconnected—they want the problem automatically solved**.

To transform NetShield from a passive diagnostic tool into an active, **self-healing network sentinel**, we synthesized two additional landmark technical foundations:
1. **Paper 1 (The Remediation Benchmark):** *"NetPrints: Diagnosing Home Network Misconfigurations Using Shared Knowledge"* — Bhavish Aggarwal, Ranjita Bhagwan, Tathagata Das, Siddharth Eswaran, Venkata N. Padmanabhan, Geoffrey M. Voelker (Microsoft Research & UCSD), *USENIX Symposium on Networked Systems Design and Implementation (NSDI) 2009*.
2. **Paper 2 (The Industry Standard):** *"RFC 8952: Captive Portal Architecture"* — K. Larose, D. Dolson, H. Liu (IETF Standards Track, November 2020).

This document establishes the theoretical boundary of **how much can be automated (100% for software, protocol, and configuration failures)** vs. physical external constraints (cable cuts), and models **"The Ahmad Self-Healing Engine"** inside `UC-12`.

---

## 2. In-Depth Study: NetPrints (Aggarwal et al., USENIX NSDI)

### 2.1 Core Problem & Architectural Philosophy
Home and campus networks suffer from brittle configurations: port forwarding conflicts, misconfigured DNS, MTU mismatch, and DHCP exhaustion. Users are non-experts and cannot manually navigate routing tables or adapter properties.

NetPrints introduced a revolutionary paradigm: **Transforming network diagnosis into automated configuration mutation (Change Trees).**

![NetPrints Overview](Images_Backlog/NetPrints_RFC8952/Fig1_NetPrints_Overview.png)  
*Figure 1: NetPrints Conceptual Architecture — Client diagnostic agents querying a shared repository of working state configurations.*

### 2.2 Key Findings Across All 16 Pages

1. **Taxonomy of Real-World Failures (Table 1, Page 4):**
   * NetPrints audited hundreds of real network support threads across routers (Linksys WRT54G, Netgear WGR614, D-Link).
   * **Finding:** Over **75% of failures** were not physical hardware defects; they were configuration mismatches:
     * Problem #10: Default IP/subnet collision.
     * Problem #12: Path MTU too high causing packet blackholes.
     * Problem #14: DNS requests not resolving while IP connectivity is alive.
     * Problem #20: DHCP lease renewal and camera drops.

![NetPrints Failure Taxonomy](Images_Backlog/NetPrints_RFC8952/Table1_NetPrints_Failure_Taxonomy.png)  
*Table 1: Empirical Taxonomy of Network Configuration Failures audited by NetPrints.*

2. **Decision Trees & Change Trees (Section 5 & 7, Figures 3 & 5):**
   * NetPrints formalizes configuration repair as finding the minimum-cost transition from an unhealthy state vector $S_{	ext{bad}}$ to a healthy state vector $S_{	ext{good}}$.
   * **The Change Tree:** Instead of resetting the entire operating system, NetPrints applies isolated micro-fixes (e.g. mutate DNS address, flush ARP cache, reset socket interface).

![NetPrints Decision Tree](Images_Backlog/NetPrints_RFC8952/Fig3_NetPrints_Decision_Tree.png)  
*Figure 3: NetPrints Decision Tree classifying network working states vs failure states.*

![NetPrints Change Tree](Images_Backlog/NetPrints_RFC8952/Fig5_NetPrints_Change_Tree.png)  
*Figure 5: NetPrints Change Tree — Minimal mutation path to repair broken connectivity.*

---

## 3. In-Depth Study: RFC 8952 (Captive Portal Architecture)

### 3.1 The Problem: The Modern Captive Portal Trap
Modern web browsers enforce **HSTS (HTTP Strict Transport Security)** and encrypted DNS. When an unauthenticated student connects to campus Wi-Fi, the router intercepts their HTTPS request. The browser flags this as a **Man-in-the-Middle attack** and displays a scary security warning (`NET::ERR_CERT_AUTHORITY_INVALID`), completely blocking the login page from appearing.

RFC 8952 standardizes an official architecture where the client operating system directly interacts with the captive portal via a dedicated API, decoupling network authentication from browser security traps.

![RFC 8952 Architecture](Images_Backlog/NetPrints_RFC8952/Fig1_RFC8952_Captive_Portal_Architecture.png)  
*Figure 1: RFC 8952 Captive Portal Architecture Component Diagram (User Equipment, Provisioning Service, API, and Enforcement Point).*

### 3.2 Key RFC 8952 State Machine & Workflow (Section 4)

1. **Step 1 (Provisioning):** Client joins Wi-Fi and learns the Captive Portal API URI via DHCP Option 114 or IPv6 RA Option 38.
2. **Step 2 (API Query):** Client sends an HTTP GET to the Captive API, receiving a JSON object:
   ```json
   {
     "captive": true,
     "user-portal-url": "https://portal.nu.edu.pk/login",
     "seconds-remaining": 0
   }
   ```
3. **Step 3 (Automated Redirection):** The system launches the authenticated user portal cleanly without triggering browser SSL intercept warnings.
4. **Step 4 (Validation & Re-Check):** Upon successful authentication, the API returns `"captive": false`, and the network enforcement point instantly lifts firewall restrictions.

---

## 4. The Engineering Verdict: "To What Extent Can We Solve It?"

When presenting to instructors or engineers, we must provide an exact, technically honest boundary: **Can software solve 100% of network failures automatically?**

```
                       THE REMEDIATION AUTOMATION SPECTRUM
   ┌────────────────────────────────────────────────────────┐
   │ TIER 1: 100% AUTOMATED SOFTWARE CURE (Zero Human)     │
   │ • Dead ISP DNS       ──> Auto-Switch to 1.1.1.1 / 8.8.8.8  │
   │ • Stale DHCP Lease   ──> Auto-Renew Socket / Re-bind Adapter│
   │ • Captive Trap       ──> RFC 8952 Direct Portal Launch   │
   │ • ARP Cache Clutter  ──> Auto-Flush Local OS ARP Table   │
   └────────────────────────────────────────────────────────┘
                               │
                               ▼
   ┌────────────────────────────────────────────────────────┐
   │ TIER 2: ASSISTED / PHYSICAL FAILURES (Software Guided) │
   │ • Router NAT Hang    ──> UPnP/TR-064 Soft Reboot Alert   │
   │ • Physical Cable Cut ──> Auto-Failover to Backup Tether   │
   │ • External ISP Down  ──> Auto-Ticket Dispatch to Proctor │
   └────────────────────────────────────────────────────────┘
```

### 1. Tier 1: 100% Fully Automatable by NetShield (No Human Required)
* **Local DNS Resolver Crash:** 100% solvable. NetShield automatically mutates local adapter settings to Cloudflare (`1.1.1.1`) or Google (`8.8.8.8`) and flushes local DNS cache.
* **Stale / Conflicting DHCP Lease:** 100% solvable. NetShield releases and re-acquires a fresh DHCP lease via OS socket commands (`ipconfig /renew` or netlink DHCP request).
* **Captive Portal Lockout:** 100% solvable. NetShield captures the HTTP 302/RFC 8952 API URI and opens the sign-in portal directly (or performs headless login if university student credentials are saved in SQLite).
* **Local Routing Table Glitch:** 100% solvable. NetShield flushes stale host routing entries and re-establishes the default gateway route.

### 2. Tier 2: Physical & External Constraints (Software-Guided Automation)
* **Can software fix a severed fiber optic cable under the road?** No software on Earth can physically weld a cut glass wire.
* **Can software turn on a router whose power plug was physically pulled?** No.
* **What NetShield DOES instead:**
  1. **Automated Secondary Failover:** If a mobile hotspot or secondary Wi-Fi adapter is present, NetShield automatically shifts route metrics to restore immediate connectivity.
  2. **Automated Proctor Telemetry Dispatch:** NetShield bundles the exact failure proof into an automated incident ticket transmitted via `UC-11: Broadcast Subnet Notice` to the lab administrator.
  3. **Human Error Prevention:** Prevents users from wasting hours rebooting their computers or messing up driver settings when the fault is purely external.

---

## 5. Architectural Upgrade: `UC-12: Diagnose and Remediate Internet Uplink`

We upgrade `UC-12` from a passive observer into an **Active Self-Healing Sentinel**:

### 5.1 The 4 Self-Healing Remediation Actions:
1. **`AutoFix-DNS` (NetPrints Change Tree):**
   * *Trigger:* Hop 2 (Gateway) is OK, but Hop 3 (DNS) fails.
   * *Remediation:* NetShield executes an automated local DNS shift to `1.1.1.1` and flushes OS resolver cache.
2. **`AutoFix-Lease` (DHCP Socket Refresh):**
   * *Trigger:* Hop 1 detects APIPA (`169.254.x.x`) or IP lease timeout.
   * *Remediation:* NetShield executes an automated adapter release and DHCP re-acquisition.
3. **`AutoFix-Captive` (RFC 8952 Portal Intercept):**
   * *Trigger:* Hop 4 receives HTTP 302/307 redirect.
   * *Remediation:* NetShield bypasses HSTS traps, extracts redirect location, and launches a secure authentication session.
4. **`AutoFix-ProctorAlert` (External Outage Quarantine):**
   * *Trigger:* Hops 1, 2, and 3 pass, but Hop 4 WAN fails completely.
   * *Remediation:* NetShield logs an immutable outage block to SQLite (`UC-08`) and broadcasts a verified outage advisory to the lab proctor (`UC-11`).
