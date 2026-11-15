# Graph Report - SDA-Project-backlog  (2026-11-09)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 155 nodes · 344 edges · 15 communities (4 shown, 11 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3ce386f0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- final-updated-one/Deliverable4/Overleaf_Deliverable4/code/Main.java
- NetShield Conceptual Domain Model (24 Conceptual Classes)
- Employee
- Employee
- Staff
- Staff
- Staff
- Staff
- Faculty
- Faculty
- ResearchAssistant
- Faculty
- ResearchAssistant
- ResearchAssistant
- Employee Base Class (employee.Employee)

## God Nodes (most connected - your core abstractions)
1. `Employee` - 31 edges
2. `Employee` - 19 edges
3. `Employee` - 19 edges
4. `Employee` - 19 edges
5. `NetShield Conceptual Domain Model (24 Conceptual Classes)` - 14 edges
6. `NetShield 12 System Sequence Diagrams (UC-01 to UC-12)` - 14 edges
7. `Staff` - 12 edges
8. `Staff` - 12 edges
9. `Staff` - 12 edges
10. `Staff` - 12 edges

## Surprising Connections (you probably didn't know these)
- `NetShield LAN Sentinel System` --documented_in--> `Deliverable 4 Master PDF (25i-0817_25i-0576_SectionE.pdf)`  [EXTRACTED]
  README.md → Deliverable4/25i-0817_25i-0576_SectionE.pdf
- `Deliverable 4 Master PDF (25i-0817_25i-0576_SectionE.pdf)` --embeds_part_3--> `Part 3 Java OOP Payroll Hierarchy (@Override & Polymorphism)`  [EXTRACTED]
  Deliverable4/25i-0817_25i-0576_SectionE.pdf → Deliverable4/Part3_Code_Integration.md
- `ResearchAssistant` --inherits--> `Employee`  [EXTRACTED]
  branches/main/Deliverable4/Overleaf_Deliverable4/code/ResearchAssistant.java → Deliverable4/Overleaf_Deliverable4/code/Employee.java
- `ResearchAssistant` --inherits--> `Employee`  [EXTRACTED]
  Final_Updated_One/Deliverable4/Overleaf_Deliverable4/code/ResearchAssistant.java → Deliverable4/Overleaf_Deliverable4/code/Employee.java
- `ResearchAssistant` --inherits--> `Employee`  [EXTRACTED]
  branches/final-updated-one/Deliverable4/Overleaf_Deliverable4/code/ResearchAssistant.java → Deliverable4/Overleaf_Deliverable4/code/Employee.java

## Import Cycles
- None detected.

## Communities (15 total, 11 thin omitted)

### Community 0 - "final-updated-one/Deliverable4/Overleaf_Deliverable4/code/Main.java"
Cohesion: 0.16
Nodes (5): Main, Main, Main, ResearchAssistant, Main

### Community 1 - "NetShield Conceptual Domain Model (24 Conceptual Classes)"
Cohesion: 0.16
Nodes (21): Canva NetShield Pixel Shield Logo (DAHY7mwYuIw), Canva Retro Window Theme (#FBF9F5, #F8B830, #16301B, #47624B), Deliverable 4 Master PDF (25i-0817_25i-0576_SectionE.pdf), NetShield Conceptual Domain Model (24 Conceptual Classes), Draw.io Direct Editor Link (#G1nRwCzrJhfgOZ1Y6eqKLwyh9LTZHH2wgM), Draw.io Direct Editor Link (#G1RvNqpo5HQvuI67l3NtzMoTUfMNSAp3Ib), Harness2 Experience: Deliverable 4 Canva Retro PDF & Draw.io Deep Links, NetShield LAN Sentinel System (+13 more)

### Community 2 - "Employee"
Cohesion: 0.17
Nodes (3): Employee, Employee, Employee

### Community 14 - "Employee Base Class (employee.Employee)"
Cohesion: 0.33
Nodes (6): Employee Base Class (employee.Employee), Faculty Subclass (Categories.Faculty), Main Polymorphic ArrayList Driver (Main.java), Part 3 Java OOP Payroll Hierarchy (@Override & Polymorphism), ResearchAssistant Subclass (Categories.ResearchAssistant), Staff Subclass (Categories.Staff)

## Knowledge Gaps
- **7 isolated node(s):** `Canva Retro Window Theme (#FBF9F5, #F8B830, #16301B, #47624B)`, `Draw.io Direct Editor Link (#G1RvNqpo5HQvuI67l3NtzMoTUfMNSAp3Ib)`, `NetShield LAN Sentinel System`, `Faculty Subclass (Categories.Faculty)`, `Main Polymorphic ArrayList Driver (Main.java)` (+2 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 38 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Employee` connect `Employee` to `final-updated-one/Deliverable4/Overleaf_Deliverable4/code/Main.java`, `Employee`, `Staff`, `Staff`, `Staff`, `Staff`, `Faculty`, `Faculty`, `ResearchAssistant`, `Faculty`, `ResearchAssistant`, `ResearchAssistant`?**
  _High betweenness centrality (0.156) - this node is a cross-community bridge._
- **What connects `Canva Retro Window Theme (#FBF9F5, #F8B830, #16301B, #47624B)`, `Draw.io Direct Editor Link (#G1RvNqpo5HQvuI67l3NtzMoTUfMNSAp3Ib)`, `NetShield LAN Sentinel System` to the rest of the system?**
  _7 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Staff` connect `Staff` to `final-updated-one/Deliverable4/Overleaf_Deliverable4/code/Main.java`, `Employee`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._

## Latest Sprint, Hardware & Ahmad Design Nodes (`2026-11-16`)
- `Ahmad Design: Black-Box Real-Earth Login Prototype` (`ahmad_design/login_blackbox_earth.html`, `login_blackbox_earth.png`) --gates_javafx--> `LoginFxView (PBI-UI-03)` [EXTRACTED]
- `Ahmad Design: Approved Privacy & AUP Page` (`ahmad_design/privacy_policy.html`, `privacy_preview.png`) --uses_emblem--> `NetShield_Logo.svg` [EXTRACTED]
- `Ahmad Design: Landing Page Draft (Next Upgrade Target)` (`ahmad_design/landing_combinations.html`, `landing_preview.png`) --routes_to--> `ahmad_design/login_blackbox_earth.html` [EXTRACTED]
- `Live Hardware Verification & Chronological Proof` (`benchmark.pdf`, 7 pages, `origin/temporary @ 163fb05`) --extends--> `NetSheild_Osaid` [EXTRACTED]
- `Harness2 Experience & AI Training Rules (DO / DO NOT)` --recorded_in--> `Deliverable4/HARNESS_EXPERIENCE_DELIVERABLE5.md` [EXTRACTED]
- **Why does `Staff` connect `Staff` to `final-updated-one/Deliverable4/Overleaf_Deliverable4/code/Main.java`, `Employee`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._

## Latest Sprint, Hardware & Ahmad Design Nodes (`2026-11-16`)
- `Ahmad Design: Black-Box Real-Earth Login Prototype` (`ahmad_design/login_blackbox_earth.html`, `login_blackbox_earth.png`) --gates_javafx--> `LoginFxView (PBI-UI-03)` [EXTRACTED]
- `Ahmad Design: Approved Privacy & AUP Page` (`ahmad_design/privacy_policy.html`, `privacy_preview.png`) --uses_emblem--> `NetShield_Logo.svg` [EXTRACTED]
- `Ahmad Design: Landing Page Draft (Next Upgrade Target)` (`ahmad_design/landing_combinations.html`, `landing_preview.png`) --routes_to--> `ahmad_design/login_blackbox_earth.html` [EXTRACTED]
- `Live Hardware Verification & Chronological Proof` (`benchmark.pdf`, 7 pages, `origin/temporary @ 163fb05`) --extends--> `NetSheild_Osaid` [EXTRACTED]
- `Harness2 Experience & AI Training Rules (DO / DO NOT)` --recorded_in--> `Deliverable4/HARNESS_EXPERIENCE_DELIVERABLE5.md` [EXTRACTED]