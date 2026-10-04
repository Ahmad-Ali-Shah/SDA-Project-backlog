# NetShield System — Master Deliverable & Architecture Reference Guide
**Course:** CS-3004: Software Design and Architecture (Section CS-E)  
**Institution:** FAST National University of Computer and Emerging Sciences, Islamabad Campus  
**Authors:**
- **Ahmad Ali** (`25i-0817`)
- **Muhammad Osaid Zahid** (`25i-0576`)

---

## 1. Master Deliverable 3 Files & Locations
- **Master TeX File:** [`Deliverable3_NetShield_Master.tex`](file:///home/ahmad-ali/Desktop/sdaBacklog/Deliverable3_NetShield_Master.tex)
- **Master Compiled PDF (27 Pages):** [`Deliverable3_NetShield_Master.pdf`](file:///home/ahmad-ali/Desktop/sdaBacklog/Deliverable3_NetShield_Master.pdf)
- **Official Submission Copies:**
  - [`i250817_i250576_SectionE_Deliverable3.pdf`](file:///home/ahmad-ali/Desktop/sdaBacklog/i250817_i250576_SectionE_Deliverable3.pdf)
  - [`i250817_i250576_E_Deliverable3.pdf`](file:///home/ahmad-ali/Desktop/sdaBacklog/i250817_i250576_E_Deliverable3.pdf)
  - Submission folder: [`NetShield_Deliverable3_Submission_Package/`](file:///home/ahmad-ali/Desktop/sdaBacklog/NetShield_Deliverable3_Submission_Package/)
- **Vector & High-Res UML Diagrams:**
  - Vector PDF: [`NetShield_Vector_Diagram.pdf`](file:///home/ahmad-ali/Desktop/sdaBacklog/NetShield_Vector_Diagram.pdf)
  - 300 DPI PNG: [`NetShield_Crisp_Diagram.png`](file:///home/ahmad-ali/Desktop/sdaBacklog/NetShield_Crisp_Diagram.png)
  - Generator script: [`generate_crisp_diagram.py`](file:///home/ahmad-ali/Desktop/sdaBacklog/generate_crisp_diagram.py)
- **Active GitHub Repository:**
  - Remote: `git@github.com:Ahmad-Ali-Shah/SDA-Project-backlog.git`
  - Active Branches: `final-one` and `final-updated-one` (both synchronized and pushed, zero python scripts).

---

## 2. Universal Visual & LaTeX Design System
Use this exact design specification for all future deliverables (Deliverable 4: Domain Model, SSDs, Sequence Diagrams, DCD, Activity Diagrams, State Machine Diagrams, Architecture Design):

```latex
% Geometry
\usepackage[margin=1.8cm,top=1.8cm,bottom=1.8cm,headheight=14pt]{geometry}

% Brand Colors
\definecolor{netshieldpurple}{HTML}{4A154B} % Royal Purple
\definecolor{lightgraybg}{HTML}{F8F9FA}     % Subtle alternating fill
\definecolor{bordergray}{HTML}{D1D5DB}

% Running Headers & Footers
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\textbf{FAST NUCES, Islamabad} \textbar\ CS3004 Software Design \& Architecture}
\fancyhead[R]{\small\textbf{NetShield Deliverable [N]}}
\fancyfoot[L]{\small\textbf{Ahmad Ali (25i-0817) \& Muhammad Osaid Zahid (25i-0576)}}
\fancyfoot[R]{\thepage}
\renewcommand{\headrulewidth}{0.6pt}
\renewcommand{\footrulewidth}{0.4pt}

% Section Headers & Step Numbering
% Numbering standard: 1), 2), 3) (Strictly parentheses, never hyphens "1-")
% Alternating Table Header:
\cellcolor{netshieldpurple}\hfil\textcolor{white}{\textbf{Actor Action}}\hfil & 
\cellcolor{netshieldpurple}\hfil\textcolor{white}{\textbf{System Response}}\hfil

% Final Page Sign-off
\clearpage
\thispagestyle{empty}
\vspace*{\fill}
\begin{center}
    {\Huge \textbf{Keep Smiling \smiley{}}}
\end{center}
\vspace*{\fill}
```

---

## 3. The 12 Canonical NetShield System Use Cases

| ID | Use Case Name | Primary Actor | Secondary / Internal | UML Relationship | Core Business Goal |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **UC-01** | **Scan Network Devices** | Network Administrator | OS Network System | Base Use Case | Discovers active hosts, device types, hardware addresses, and flags unknown devices. |
| **UC-02** | **Isolate Rogue Device** | Network Administrator | None | `<<extend>>` UC-01<br>`<<include>>` UC-08 | Enforces Layer-2 quarantine/redirect on unrecognized/malicious endpoints. |
| **UC-03** | **Authorize Device** | Network Administrator | None | `<<extend>>` UC-01 | Whitelists verified student/faculty devices and links to user identity records. |
| **UC-04** | **Detect Suspicious Activity**| Network Administrator | OS Network System | Standalone User-Goal | Monitors real-time traffic for identity spoofing, floods, and raises urgent alerts. |
| **UC-05** | **Inspect Security History** | Network Administrator | None | Base Use Case | Chronological timeline of events with automatic mathematical tamper verification. |
| **UC-06** | **Generate Security Report** | Network Administrator | None | `<<extend>>` UC-05 | Compiles formal university-branded audit reports (PDF/CSV) with verification seals. |
| **UC-07** | **Claim Device Identity** | User (Student / Faculty) | None | Standalone User-Goal | Onboarding captive portal allowing users to bind device MAC to their university roll number. |
| **UC-08** | **Record Security Event** | None (Automated Service) | None | `<<include>>` by UC-02, UC-10, UC-12 | Internal append-only tamper-evident audit logger calculating hash-linked verification codes. |
| **UC-09** | **Check Connection Quality** | User (Student / Faculty) | None | Standalone User-Goal | Lightweight self-diagnostic test measuring latency, loss, and top local data-consuming apps. |
| **UC-10** | **Inspect Device Security** | Network Administrator | None | `<<extend>>` UC-01<br>`<<include>>` UC-08 | Probes suspicious hosts for vulnerable open communication channels and scores threat level. |
| **UC-11** | **Send Network Announcement**| Network Administrator | None | Standalone User-Goal | Broadcasts high-priority campus notifications (exam notices, emergencies) to user screens. |
| **UC-12** | **Restore Internet Access** | Network Administrator & User| OS Network System | `<<include>>` UC-08 | Automated diagnosis and self-healing recovery switching to fallback lookup services. |

---

## 4. Craig Larman & FAST Grading Rubric Rules (Zero-Deduction Checklist)

When building all future UML diagrams, sequence diagrams, and specifications, strictly follow these rules:

1. **Pure Black-Box Phrasing:**
   - **Never mention UI buttons, widgets, windows, or frameworks:** Avoid `clicks button`, `from dashboard`, `opens browser`, `JavaFX`.
   - Instead write direct functional business intent: `Administrator requests a discovery scan`, `System presents the active device inventory`.
2. **Forbidden Vocabulary:**
   - ❌ `credential` $\rightarrow$ Use `identification details`, `student roll number`, or `account identity`.
   - ❌ `JavaFX` $\rightarrow$ Use `desktop application windows` or `standard desktop application interfaces`.
   - ❌ `gateway` $\rightarrow$ Use `network router` or `local router`.
   - ❌ `payload` $\rightarrow$ Use `event details` or `incident data`.
   - ❌ `ports` / `port checks` $\rightarrow$ Use `communication channels` or `device security checks`.
   - ❌ `quarantine` (when in general text) $\rightarrow$ Prefer `isolated` or `isolation restrictions`.
   - ❌ `if ...` clauses in use case body $\rightarrow$ Extensions handle branching cleanly without inline `if`.
3. **Use Case Granularity (EBP Standard):**
   - Every use case satisfies Craig Larman's **Elementary Business Process (EBP)**:
     * 1 Person, 1 Place, 1 Time.
     * Measurable Business Value.
     * Consistent Data State.
   - Subfunctions like "Enter Roll Number" or "Click Export" must **never** be separate use cases.
4. **Relationship Semantics:**
   - `<<extend>>` points from the extending use case to the base use case (`Extending -> Base`). Used strictly for optional/conditional flows.
   - `<<include>>` points from the base use case to the included subfunction (`Base -> Included`). Used strictly for common mandatory behavior (e.g. `UC-08: Record Security Event`).
