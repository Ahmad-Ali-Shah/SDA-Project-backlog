# Graph Report - SDA-Project-backlog  (2026-10-24)

## Corpus Check
- Large corpus: 667 files · ~108,924 words. Semantic extraction will be expensive (many Claude tokens). Consider running on a subfolder.

## Summary
- 62 nodes · 95 edges · 6 communities (2 shown, 4 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 2,450 input · 1,120 output

## Community Hubs (Navigation)
- NetShield UML Domain & SSDs
- NetShield Architecture Cluster 1
- Part 3 Java OOP Polymorphism
- NetShield Architecture Cluster 3
- NetShield Architecture Cluster 4
- NetShield Architecture Cluster 5

## God Nodes (most connected - your core abstractions)
1. `NetShield Conceptual Domain Model (24 Conceptual Classes)` - 14 edges
2. `NetShield 12 System Sequence Diagrams (UC-01 to UC-12)` - 14 edges
3. `Employee` - 10 edges
4. `Staff` - 9 edges
5. `Faculty` - 8 edges
6. `ResearchAssistant` - 7 edges
7. `Deliverable 4 Master PDF (25i-0817_25i-0576_SectionE.pdf)` - 7 edges
8. `Employee Base Class (employee.Employee)` - 5 edges
9. `Harness2 Experience: Deliverable 4 Canva Retro PDF & Draw.io Deep Links` - 3 edges
10. `Main` - 2 edges

## Surprising Connections (you probably didn't know these)
- `NetShield LAN Sentinel System` --documented_in--> `Deliverable 4 Master PDF (25i-0817_25i-0576_SectionE.pdf)`  [EXTRACTED]
  README.md → Deliverable4/25i-0817_25i-0576_SectionE.pdf
- `Deliverable 4 Master PDF (25i-0817_25i-0576_SectionE.pdf)` --branded_with--> `Canva NetShield Pixel Shield Logo (DAHY7mwYuIw)`  [EXTRACTED]
  Deliverable4/25i-0817_25i-0576_SectionE.pdf → Deliverable4/canva_assets/netshield_canva_logo_transparent.png
- `Deliverable 4 Master PDF (25i-0817_25i-0576_SectionE.pdf)` --styled_by--> `Canva Retro Window Theme (#FBF9F5, #F8B830, #16301B, #47624B)`  [EXTRACTED]
  Deliverable4/25i-0817_25i-0576_SectionE.pdf → Deliverable4/canva_assets/cover_page.html
- `Deliverable 4 Master PDF (25i-0817_25i-0576_SectionE.pdf)` --embeds_part_1--> `NetShield Conceptual Domain Model (24 Conceptual Classes)`  [EXTRACTED]
  Deliverable4/25i-0817_25i-0576_SectionE.pdf → Deliverable4/NetShield_Domain_Model.drawio
- `Deliverable 4 Master PDF (25i-0817_25i-0576_SectionE.pdf)` --embeds_part_3--> `Part 3 Java OOP Payroll Hierarchy (@Override & Polymorphism)`  [EXTRACTED]
  Deliverable4/25i-0817_25i-0576_SectionE.pdf → Deliverable4/Part3_Code_Integration.md

## Import Cycles
- None detected.

## Communities (6 total, 4 thin omitted)

### Community 0 - "NetShield UML Domain & SSDs"
Cohesion: 0.24
Nodes (15): NetShield Conceptual Domain Model (24 Conceptual Classes), Draw.io Direct Editor Link (#G1RvNqpo5HQvuI67l3NtzMoTUfMNSAp3Ib), NetShield 12 System Sequence Diagrams (UC-01 to UC-12), UC-01 System Sequence Diagram & Domain Model, UC-02 System Sequence Diagram & Domain Model, UC-03 System Sequence Diagram & Domain Model, UC-04 System Sequence Diagram & Domain Model, UC-05 System Sequence Diagram & Domain Model (+7 more)

### Community 2 - "Part 3 Java OOP Polymorphism"
Cohesion: 0.18
Nodes (12): Canva NetShield Pixel Shield Logo (DAHY7mwYuIw), Canva Retro Window Theme (#FBF9F5, #F8B830, #16301B, #47624B), Deliverable 4 Master PDF (25i-0817_25i-0576_SectionE.pdf), Draw.io Direct Editor Link (#G1nRwCzrJhfgOZ1Y6eqKLwyh9LTZHH2wgM), Harness2 Experience: Deliverable 4 Canva Retro PDF & Draw.io Deep Links, Employee Base Class (employee.Employee), Faculty Subclass (Categories.Faculty), Main Polymorphic ArrayList Driver (Main.java) (+4 more)

## Knowledge Gaps
- **7 isolated node(s):** `NetShield LAN Sentinel System`, `Draw.io Direct Editor Link (#G1RvNqpo5HQvuI67l3NtzMoTUfMNSAp3Ib)`, `Canva Retro Window Theme (#FBF9F5, #F8B830, #16301B, #47624B)`, `Faculty Subclass (Categories.Faculty)`, `Staff Subclass (Categories.Staff)` (+2 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 18 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Employee` connect `NetShield Architecture Cluster 1` to `NetShield Architecture Cluster 3`, `NetShield Architecture Cluster 4`, `NetShield Architecture Cluster 5`?**
  _High betweenness centrality (0.103) - this node is a cross-community bridge._
- **What connects `NetShield LAN Sentinel System`, `Draw.io Direct Editor Link (#G1RvNqpo5HQvuI67l3NtzMoTUfMNSAp3Ib)`, `Canva Retro Window Theme (#FBF9F5, #F8B830, #16301B, #47624B)` to the rest of the system?**
  _7 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Deliverable 4 Master PDF (25i-0817_25i-0576_SectionE.pdf)` connect `Part 3 Java OOP Polymorphism` to `NetShield UML Domain & SSDs`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._
- **Why does `Staff` connect `NetShield Architecture Cluster 3` to `NetShield Architecture Cluster 1`, `NetShield Architecture Cluster 4`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._