# Experience Entry: `2026-11-14_sda_deliverable5-class-diagram-grasp-multiplicities-and-12-sds`

- **Date**: 2026-11-14
- **Domain**: `sda`
- **Task**: `deliverable5-class-diagram-grasp-multiplicities-and-12-sds`
- **Target Component**: `C6_Skills + C7_Scripts + C3_Memory`
- **Confidence**: `high`

## Edit Attribution (`<edits>`)
```text
component: C6_Skills + C7_Scripts + C3_Memory
verdict: helped
```

## Transferable Lesson (`<experience>`)
```text
<experience>
cue: When compiling SDA Deliverable 5 PDFs (Design Class Diagram with GRASP Considerations + 12 Use-Case Design Sequence Diagrams) in Draw.io and Canva Retro FAST-NUCES template
lesson: 1) Clean Class Headers (Zero Inline GRASP Stereotype Clutter): Do not place inline GRASP stereotypes («Pure Fabrication», «Protected Variations», «Information Expert, Creator») or "High Cohesion / Low Coupling" inside UML class boxes; keep only standard UML stereotypes («interface», «abstract», «enumeration», «value object», «record»). 2) Simplified Legends & No Verbose Notes: Use a compact 'Legends' box showing only the 6 color-coded arrow types (Association, Realization, Generalization, Composition, Aggregation, Dependency) without parenthetical explanations, and omit verbose architectural note boxes from the diagram canvas. 3) No-Layers White Class Canvas with Color-Coded Relationship Arrows: Strip colored architectural layer swimlanes (b_pres, b_app, b_ports, b_infra, b_dom, e94, e95) for the primary submission while keeping colored relationship arrows for visual separation (and maintain a separate backup with colored layers). 4) Complete Lecture 10 Slide 46 / Larman Two-Ended Multiplicities: Place explicit source multiplicity, target role name, and target multiplicity across Domain, Presentation-Application, and Port associations (matching each label fontColor to its edge color); snap orthogonal bends so arrowheads enter at exact 90/180 deg, separate role names above/left and multiplicities below/right (or on opposite sides of vertical entries via identical x_rel), and use clean '1' port labels on high-fan-in interfaces (DeviceRepository, SecurityEventRecorder). 5) 100% Native Vector Zero-Lag PDF + Public Gist Draw.io Links: Embed 1-page vector PDFs via PyMuPDF.show_pdf_page (with garbage=4, deflate=True) instead of raster PNGs to achieve infinite zoom sharpness with zero scroll lag (~4.7 MB for 15 pages), and host .drawio files in a Public GitHub Gist (d119eb86eac50b9721ab342f3845d612) whenever the source GitHub repo is private. 6) Consistent Deliverable 4 -> Deliverable 5 Canva Retro OS Window Template: Reuse the exact Canva halftone cover/closing pages (canva_halftone.svg, canva_pin.svg, canva_cursor.svg, netshield_canva_logo_transparent.png, Ahmad Ali Shah 25i0817 & Muhammad Osaid Zahid 25i0576) and FAST-NUCES page headers/banners/footers across all Deliverable 5 pages.
evidence: Verified across 120-classifier / 136-edge NetShieldClassDiagram.drawio & NetShieldClassDiagram_No_Layers.drawio (0 floating classes, 88/88 associations with multiplicities, 0 non-MVP cycles), 12 Design Sequence Diagrams (UC-01 to UC-12), Public Gist d119eb86eac50b9721ab342f3845d612, 15-page 100%-vector 25i-0817_25i-0576_SectionE.pdf (4739 KB), Domain-to-Java implementation notes in Deliverable5/DOMAIN_TO_JAVA_IMPLEMENTATION_NOTES.md, and read-only audit of Osaid-zahid/NetSheild (127 Java files: 26 implemented across UC-01/02/03/08, 101 stubs/interfaces remaining) mapped into Final_Updated_One/PROJECT_BACKLOG.md
confidence: high
</experience>
```

---

# Experience Entry: `2026-11-15_sda_scrum-code-baseline-and-backlog-sync`

- **Date**: 2026-11-15
- **Domain**: `sda-scrum-implementation`
- **Task**: `scrum-backlog-and-code-skeleton-audit`
- **Target Component**: `C3_Memory + C5_Graph + C7_Backlog`
- **Confidence**: `high`

## Transferable Lesson (`<experience>`)
```text
<experience>
cue: When transitioning from Deliverable 5 UML design into collaborative Scrum software implementation against an existing team code repository (Osaid-zahid/NetSheild)
lesson: 1) Audit the remote skeleton read-only first (`gh repo clone`, `git log`, stub-vs-implemented scan across all .java files) before writing or modifying any code. 2) Bind every Product Backlog Item (PBI) in PROJECT_BACKLOG.md to the 3 Scrum Artifacts & Commitments from Day2-SDA-Scrum (Product Backlog->Product Goal, Sprint Backlog->Sprint Goal, Increment->Definition of Done) with Fibonacci Story Points and MoSCoW priorities. 3) Verify 1:1 structural parity between the code packages (presentation, application, application.port, infrastructure, domain) and the Deliverable 5 Class Diagram so implementation sprints proceed cleanly without architectural drift.
evidence: Verified 100% package/class parity across 127 Java files in Osaid-zahid/NetSheild (HEAD e0fd334): UC-01, UC-02, UC-03, and UC-08 backends implemented (26 files), while UC-04/05/06/07/09/10/11/12, PassiveSnifferScanner, 11 *FxView UIs, and JUnit/Cucumber tests are cleanly tracked as [ ] TODOs in Final_Updated_One/PROJECT_BACKLOG.md.
confidence: high
</experience>
```

---

# Experience Entry: `2026-11-15_sda_netshield-ui-aceternity-audit-and-5-demo-pages`

- **Date**: 2026-11-15
- **Domain**: `sda-ui-figma-first`
- **Task**: `13-component-aceternity-audit-and-5-page-demo-suite`
- **Target Component**: `C6_Skills (impactful-css-thinking) + C3_Memory + C5_Graph`
- **Confidence**: `high`

## Transferable Lesson (`<experience>`)
```text
<experience>
cue: When finalizing a Figma-first Neo-Brutalist Retro OS UI system (NetShield) using Aceternity/WebGL/3D inspiration before coding JavaFX
lesson: 1) Visually audit every candidate UI component in headless Chrome before adopting it — adopt domain-fit components (`text-flipping-board`, `lines-gradient-shader` recolored #09005C->#1700D1->#C8FF2E, `premium-auth-split`, `text-hover-effect`, `encrypted-text`, `bento-grids`, `dot-distortion-shader`), use `liquid-glass` ONLY over high-contrast shaders (never flat white), and reject off-domain tropes (realistic Earth `3d-globe` with consumer avatars, landscape `chromatic-image`). 2) Enforce strict Black-Box copywriting + Least-Privilege RBAC across separate Student Self-Service (`UC-07/09/11`) and Admin Governance (`UC-01..06, 10..12`) views. 3) Render full-resolution 1440x900 HTML->PNG demo sheets for partner approval prior to Figma/JavaFX implementation.
evidence: Captured and visually verified all 13 Aceternity UI pages in `scratch/aceternity_audit/`, generated 5 finalized 1440x900 PNG pages (`demo_pages_png/netshield_demo_01_landing_hero.png` .. `05_admin_console.png`) + `NETSHIELD_DEMO_PAGES_GALLERY.md`, and updated `impactful-css-thinking/SKILL.md`, `NETSHIELD_TRANSITION_AND_LOADER_SPEC.md`, and both `GRAPH_REPORT.md` files.
confidence: high
</experience>
```

---

# Experience Entry: `2026-11-15_sda_real-hardware-hotspot-quarantine-and-benchmark-proof`

- **Date**: 2026-11-15
- **Domain**: `sda-hardware-verification-and-benchmark`
- **Task**: `real-hardware-hotspot-quarantine-fixes-temporary-push-and-benchmark-pdf`
- **Target Component**: `C3_Memory + C6_Skills (sd-sd) + C7_Benchmark`
- **Confidence**: `high`

## Edit Attribution (`<edits>`)
```text
component: C3_Memory + C6_Skills (sd-sd) + C7_Benchmark
verdict: helped
```

## Transferable Lesson (`<experience>`)
```text
<experience>
cue: When verifying a Linux LAN security tool (NetShield) on real hardware with a teammate's backend and building a visual proof benchmark.pdf
lesson: 1) Generic Hardware AP Detection (Never Hardcode IPs): Do not rely solely on `ap*` interface names or `10.42.0.1` for hotspot detection; query `iw dev` (`type AP`) to dynamically detect active wireless access-point interfaces on any Linux distro/driver, and auto-detect the active LAN subnet when the scan input field is left blank (`ScanNetworkFxView`). 2) Inline Gateway Topology & Docker Coexistence: `iptables` `FORWARD`-chain isolation (`DROP`) and byte counters only intercept client traffic when the NetShield host is literally the inline gateway/hotspot; also inspect `iptables -L FORWARD` for Docker rules that may interact with forwarding policies. 3) Teammate-Safe Git & Formatting Discipline: Preserve teammate lines via explicit explanatory comments rather than silent deletion, format ONLY your own assigned files (`Main.java`, `*FxView.java`, `presentation/components/*`), run `mvn test` after final edits, and push to an isolated `temporary` branch (`origin/temporary`) leaving `origin/main` untouched until partner review. 4) Chronological Cause-and-Effect Benchmark PDFs: Pair each desktop control action directly beside the physical client-device proof photo in exact time order (Setup & Scan -> Active Stream -> NetShield Isolate -> Frozen Stream / No-Internet `!` -> NetShield Release -> Stream Resumed) using Neo-Brutalist brand fonts (`Silkscreen`, `Space Grotesk`, `JetBrains Mono`), headless Chrome `--print-to-pdf`, and `pdftoppm` visual page inspection.
evidence: Verified `mvn test` (`15/15` passing) and pushed `8c2b550` + `163fb05` to `origin/temporary`; physically verified hotspot (`10.42.0.1/24`) + Infinix phone (`10.42.0.43`, `92:d7:07:e1:90:a9`) YouTube freeze (`443` pkts dropped) -> `No internet` (`10:18 PM`) -> release -> stream resumed (`212 K/s` at `10:20 PM`); generated and visually verified 7-page `/home/ahmad-ali/Downloads/sdaAll/benchmark.pdf` (`2.7 MB`).
confidence: high
</experience>
```

---

# Experience Entry: `2026-11-16_sda_ahmad-design-blackbox-earth-and-html-first-gate`

- **Date**: 2026-11-16
- **Domain**: `sda-ui-html-first-design`
- **Task**: `ahmad-design-blackbox-real-earth-login-and-html-first-javafx-gate`
- **Target Component**: `C6_Skills (sd-sd) + C3_Memory + C5_Graph + ahmad_design/`
- **Confidence**: `high`

## Edit Attribution (`<edits>`)
```text
component: C6_Skills (sd-sd) + C3_Memory + C5_Graph + ahmad_design/
verdict: helped
```

## Transferable Lesson (`<experience>`)
```text
<experience>
cue: When designing any new JavaFX screen or login/landing experience for NetShield (Ahmad Design Standard)
lesson: 1) HTML-First Interactive Prototype Gate: Before writing any JavaFX UI code, build and polish the full interactive HTML/Canvas/CSS prototype first, verify animations and proportions in Chrome, and obtain explicit user approval before JavaFX implementation begins. 2) Strict Black-Box Copy & Zero Congested Text: Never leak internal OS commands, firewall chains, hash algorithms, or subnet internals (`iw dev`, `iptables`, `SHA-256`, `10.42.0.1`) on user-facing login/hero screens; keep copy simple, generic, and spacious so first-time users immediately grasp what the product does without seeing how it works. 3) Strip Header/Pill Clutter: Remove unnecessary top-bar mode buttons (`EARTH/DISCOVER/...`), `AUTO: ON/OFF` toggles, and redundant header badges (`CAMPUS GUARD`), using a clean shield emblem + wordmark at top-left and subtle footer progress bars for silent auto-cycling. 4) Real 3D Dot-Matrix Earth & True 1:1 Canvas Aspect Ratio: Always sync `<canvas>` pixel dimensions (`width = clientWidth`, `height = clientHeight`) and compute `R = Math.min(w, h) * 0.43` so 3D globes never stretch into ovals; replace messy crossing arc lines with concentric beacon ripples, cursor magnetic highlight, and drag-to-spin tilt. 5) 7-Scene Black-Box Auto-Showcase + Right-Side Motion: Silently cycle across 7 product stories (Real 3D Earth Perimeter, Device Discovery Radar, Dual-Ring Forcefield Containment, Traffic Health Wave, Audit Trail, Self-Diagnostics Gauge, Selective Access Policy) paired with a cursor-reactive cobalt/lime dot-matrix right panel, sliding role switch, and full-screen transition curtain.
evidence: Saved approved prototype and 1920x1080 verified render to `/home/ahmad-ali/Downloads/sdaAll/ahmad_design/login_blackbox_earth.html` and `ahmad_design/login_blackbox_earth.png`; updated `sd-sd/SKILL.md` and `graphify-out/GRAPH_REPORT.md`.
confidence: high
</experience>
```

---

# Experience Entry: `2026-11-16_sda_ai-training-rules-official-svg-privacy-and-landing-plan`

- **Date**: 2026-11-16
- **Domain**: `sda-ai-training-playbook`
- **Task**: `consolidate-do-and-do-not-rules-for-official-svg-privacy-and-landing`
- **Target Component**: `C6_Skills (sd-sd) + C3_Memory + C5_Graph + ahmad_design/`
- **Confidence**: `high`

## AI Training Rules (`DO` vs `DO NOT`)
```text
DO:
1. Always use the official animated `Final_Updated_One/NetShield_Logo.svg` emblem (never invent placeholder shield SVGs).
2. Always enforce the HTML-First Interactive Prototype Gate in `ahmad_design/` and obtain explicit user approval before writing JavaFX code.
3. Keep all user-facing screens (Landing, Login, Privacy) 100% Black-Box in plain English (explain WHAT NetShield does, never HOW it works internally).
4. Format Privacy/Policy pages as clean, readable single-column prose with bold and `#C8FF2E` lime-highlighted key commitments.
5. Sync `<canvas>` pixel dimensions to `clientWidth`/`clientHeight` so 3D Earth globes remain 1:1 circular spheres at every resolution.
6. Preserve teammate lines via explanatory comments, format only Ahmad's assigned files (`Main.java`, `*FxView.java`, `presentation/components/*`), and push work to `temporary` rather than `main`.

DO NOT:
1. Do NOT write JavaFX UI code for new screens before the HTML prototype is visually verified and approved.
2. Do NOT leak internal OS commands, firewall rules, hash names, or subnet internals (`iw dev`, `iptables`, `SHA-256`, `10.42.0.1`) on public/login/landing/privacy pages.
3. Do NOT clutter headers with extra mode buttons (`EARTH/DISCOVER/...`), `AUTO: ON/OFF` toggles, or redundant badges (`CAMPUS GUARD`).
4. Do NOT leave heavy card grids on legal/privacy pages when simple highlighted prose is cleaner and faster to read.
5. Do NOT overwrite `origin/main` or auto-format a teammate's backend files.
```

## Current Design & Backlog Status (`2026-11-16`)
- **Approved HTML Prototypes (`ahmad_design/`):** `login_blackbox_earth.html` (Login Gate with Real 3D Earth + 7-Scene Auto-Showcase), `privacy_policy.html` (Simple Plain-English Privacy Policy).
- **Next Session Target:** Upgrade `ahmad_design/landing_combinations.html` (make the Landing Page even more magnetic & interactive) before implementing Landing -> Login -> Privacy -> Role Dashboards in JavaFX.
- **Git Checkpoint:** `origin/temporary` at `163fb05` (`15/15` Maven tests passing); `benchmark.pdf` (`2.7 MB`, 7 chronological pages) finalized in `sdaAll/`.
