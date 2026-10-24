# Experience Entry: `2026-10-24_sda_deliverable4-canva-retro-pdf-drawio-deeplink-and-oop`

- **Date**: 2026-10-24
- **Domain**: `sda`
- **Task**: `deliverable4-canva-retro-pdf-drawio-deeplink-and-oop`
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
cue: When compiling SDA Deliverable 4 PDFs, creating Canva animated retro graphics, Draw.io diagram deep links, and publishing GitHub portfolio READMEs
lesson: 1) SVG XML Well-Formedness & GitHub Camo Proxy Sanitation: Never include unescaped '&' characters in SVG text elements (e.g. always escape '&' as '&amp;'); GitHub's image proxy (Camo) strictly parses XML and fails silently to render broken image placeholders when unescaped ampersands exist. Always run automated ElementTree XML validation across all repository SVGs before committing. 2) Portfolio Presentation vs Academic Submission Separation: For public GitHub repositories serving as software engineering portfolios, strip all student roll numbers, instructor metadata, course section codes, and submission grade markings from the root README and public banners; relocate detailed academic deliverables into a dedicated subdirectory (e.g., Deliverable4/README.md) while the root README focuses on zero-trust architecture, performance benchmarks, and core systems engineering. 3) Direct Draw.io Editor Deep-Linking: Never link raw Google Drive /file/d/<ID>/view URLs for .drawio.xml files (which open raw XML text in browser); always transform Google Drive file IDs into https://app.diagrams.net/#G<FILE_ID> so clicking opens directly inside the Draw.io editor. 4) Canva MCP Quota-Resilient Logo Creation: When Canva AI credit quota is exceeded on create-design/generate-image, clone a square Canva design via copy-design, upload high-res SVG/PNG bytes via create-upload-url, apply update_fill + update_title in perform-editing-operations, commit-editing-transaction, export via export-design, and strip outer white pixels via border flood-fill so interior white shapes stay intact. 5) Mixed Portrait/Landscape Upright Diagrams: Use CSS named page rule @page land { size: A4 landscape; margin: 0; } (.a4-landscape-page { page: land; }) for wide Domain Models (3872x2541) so they remain 100% upright and zoomable without rotating sideways or adding cropped split pages.
evidence: Verified across 22-page 25i-0817_25i-0576_SectionE.pdf, Canva design DAHY7mwYuIw, Draw.io deep links #G1nRwCzrJhfgOZ1Y6eqKLwyh9LTZHH2wgM & #G1RvNqpo5HQvuI67l3NtzMoTUfMNSAp3Ib, 25 valid XML SVGs in SDA-Project-backlog, and GitHub commit 76904fd
confidence: high
</experience>
```
