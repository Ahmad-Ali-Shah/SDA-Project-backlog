# NetShield UML Specifications, Formal Tests & Engineering Guide

**Course:** Software Design and Architecture (CS-3004), Section E  
**Institution:** FAST National University of Computer and Emerging Sciences, Islamabad  
**Team:** Ahmad Ali Shah (`25i-0817`) & Muhammad Osaid Zahid (`25i-0576`)  
**Textbook Reference:** Craig Larman, *Applying UML and Patterns (3rd Edition)*  

---

## 1. Actor Model & System Boundary

NetShield defines 4 distinct actors operating across the system boundary:

1. **`Network Administrator (Primary IT Operator / Proctor)`:** Real human desktop operator managing network sentinel policies, device authorization, rogue quarantine, exposed port audits, database backups, and broadcast notices.
2. **`User (Student / Lab Device Owner)`:** Client-side human operator utilizing self-service identity onboarding, submitting quarantine remediation appeals, and running multi-tier performance diagnostics.
3. **`OS Network System <<system>>`:** Secondary external operating system actor providing Layer-2 ARP cache tables, socket counters (`netstat`/`ss`), and process execution handles.
4. **`Security Kernel <<system>>`:** Autonomous internal subsystem enforcing SHA-256 cryptographic hash-chaining across all database transactions.

---

## 2. Craig Larman 3-Test Evaluation for All Use Cases

Every use case defined in NetShield passes all three of Craig Larman's rigor tests (*Applying UML and Patterns*, Chapter 6):

| UC ID | Use Case Name | The Boss Test | The EBP Test | Size / Granularity Test |
| :---: | :--- | :--- | :--- | :--- |
| **UC-01** | Scan Network Devices | **PASS:** Delivers immediate, quantifiable visibility of all active network endpoints. | **PASS:** Single operator action in one sitting leaving SQLite inventory updated. | **PASS:** 7 steps; neither a low-level button click nor a multi-day project. |
| **UC-02** | Quarantine Rogue Device | **PASS:** Protects intranet assets by neutralizing unauthorized devices. | **PASS:** Single decision event transitioning node to isolated state. | **PASS:** 6 steps with explicit extension branches. |
| **UC-03** | Profile and Authorize Device | **PASS:** Grants persistent access to verified student or faculty machines with smart hardware profile inspection. | **PASS:** Operator inspects profile, confirms identity, and updates whitelist registry. | **PASS:** 6 steps leaving data in consistent authorized state. |
| **UC-04** | Monitor Subnet Traffic | **PASS:** Autonomous defense detecting ARP spoofing and traffic floods. | **PASS:** Continuous background sentinel monitoring active session. | **PASS:** 6 steps; standard system-level daemon EBP. |
| **UC-05** | Inspect Audit Ledger | **PASS:** Confirms compliance integrity and detects unauthorized DB edits. | **PASS:** Discrete audit verification review. | **PASS:** 5 steps verifying mathematical chain validity. |
| **UC-06** | Export Compliance Report | **PASS:** Produces official forensic report for university administration. | **PASS:** Single export request resulting in signed file. | **PASS:** 5 steps with file I/O variations. |
| **UC-07** | Claim Device Identity | **PASS:** Reduces IT workload by allowing students to self-onboard hardware. | **PASS:** Student submits Roll No and MAC claim in one sitting. | **PASS:** 6 steps with registration validations. |
| **UC-07B**| Appeal Device Quarantine | **PASS:** Resolves false-positive bans while preventing fraudulent access. | **PASS:** Student submits remediation proof; system verifies. | **PASS:** 9 steps with critical proof-failure branches. |
| **UC-08** | Log Audit Event | **N/A:** Valid factored-out `<<subfunction>>` per Larman Chapter 25. | **N/A:** Mandatory subfunction called by security use cases. | **PASS:** 5 steps appending cryptographic block. |
| **UC-09** | Diagnose Network Performance | **PASS:** Isolates Wi-Fi lag, buffer bloat, and hogging application processes. | **PASS:** Single diagnostic test yielding actionable root cause. | **PASS:** 7 steps with multi-tier statistical calculations. |
| **UC-10** | Audit Exposed Ports | **PASS:** Uncovers unencrypted services (Telnet/SMB) creating security risks. | **PASS:** Single security audit event for a target host. | **PASS:** 7 steps with socket banner inspection. |
| **UC-11** | Broadcast Subnet Notice | **PASS:** Dispatches instant exam alerts or emergency instructions to all users. | **PASS:** Admin drafts and broadcasts message across LAN. | **PASS:** 7 steps with dual-channel delivery. |
| **UC-12** | Diagnose and Remediate Internet Uplink | **PASS:** Resolves 'Connected without Internet' by pinpointing the failing hop and executing automated self-healing remediation (DNS shift, DHCP renew, RFC 8952 captive bypass). | **PASS:** Discrete diagnostic and remediation event leaving network in verified operational state. | **PASS:** 8 steps with multi-hop isolation and automated recovery. |

---

## 3. Java Technical Implementation Proofs

### 1. Agentless Layer-2 ARP Harvesting (`UC-01`)
Probing hosts forces the OS kernel to cache ARP mappings. NetShield reads the ARP cache without raw packet drivers:
- **Linux:** Reads `/proc/net/arp` directly via `java.nio.file.Files.readAllLines()`.
- **Windows:** Parses `arp -a` via `java.lang.ProcessBuilder`.
- **MAC Randomization:** Bit-1 of the first octet indicates address type:
  ```java
  public boolean isRandomized(String macAddress) {
      byte firstByte = (byte) Integer.parseInt(macAddress.substring(0, 2), 16);
      return (firstByte & 0x02) != 0; // Bit-1 set = Locally Administered / Randomized
  }
  ```

### 2. Multi-Tier Latency & Process Attribution (`UC-09`)
- Computes standard statistical jitter: `Jitter = (1 / (N - 1)) * Σ |RTT_{i+1} - RTT_i|`
- Differentiates Gateway Hop vs. WAN Resolver (1.1.1.1).
- Extracts local socket table via `ss -tupn` (Linux) or `netstat -ano` (Windows), counts sockets per PID, and queries executable metadata via `ProcessHandle.of(pid).get().info().command()`.

### 3. Automated Quarantine Dispute Verification (`UC-07B`)
- NetShield intercepts quarantined HTTP traffic via embedded `com.sun.net.httpserver.HttpServer`.
- Upon appeal submission, NetShield triggers an automated non-blocking `SocketChannel` probe against the student's IP:
  ```java
  public boolean verifyRemediation(InetAddress ip, int port) {
      try (SocketChannel channel = SocketChannel.open()) {
          channel.configureBlocking(false);
          channel.connect(new InetSocketAddress(ip, port));
          long deadline = System.currentTimeMillis() + 1000;
          while (!channel.finishConnect()) {
              if (System.currentTimeMillis() > deadline) return true; // Timed out -> Port closed / filtered!
              Thread.sleep(20);
          }
          return false; // Connection succeeded -> Port STILL OPEN! Verification FAILS!
      } catch (IOException e) {
          return true; // Connection refused -> Port is closed! Remediation succeeded!
      }
  }
  ```
- **If connection succeeds (Proof Fails):** Device is permanently locked into `STRICT_BLACKLIST` and a fraudulent appeal violation is committed to the SHA-256 ledger.

### 4. Tamper-Evident SHA-256 Audit Ledger (`UC-08`)
- Implements cryptographic block hashing:
  ```java
  public String computeBlockHash(int blockId, String prevHash, String eventType, String actor, String payload) {
      String raw = blockId + prevHash + eventType + actor + payload;
      MessageDigest md = MessageDigest.getInstance("SHA-256");
      byte[] digest = md.digest(raw.getBytes(StandardCharsets.UTF_8));
      return HexFormat.of().formatHex(digest);
  }
  ```
