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
cue: When compiling SDA Deliverable 4 PDFs with Canva retro templates, Draw.io diagram links, mixed portrait/landscape pages, and Java OOP code integration
lesson: 1) Direct Draw.io Editor Deep-Linking: Never link raw Google Drive /file/d/<ID>/view URLs for .drawio.xml files (which open raw XML text in browser); always transform Google Drive file IDs into https://app.diagrams.net/#G<FILE_ID> so clicking opens directly inside the Draw.io editor. 2) Canva MCP Quota-Resilient Logo Creation: When Canva AI credit quota is exceeded on create-design/generate-image, clone a square Canva design via copy-design, upload high-res SVG/PNG bytes via create-upload-url, apply update_fill + update_title in perform-editing-operations, commit-editing-transaction, export via export-design, and strip outer white pixels via border flood-fill so interior white shapes stay intact. 3) Mixed Portrait/Landscape Upright Diagrams: Use CSS named page rule @page land { size: A4 landscape; margin: 0; } (.a4-landscape-page { page: land; }) for wide Domain Models (3872x2541) so they remain 100% upright and zoomable without rotating sideways or adding cropped split pages. 4) Minimalist Academic Headers: Keep section headers centered with zero marks/points, zero line-number ranges, zero hyphens, and bold key lead-in phrases in OOP Override/Polymorphism answers.
evidence: Verified across 22-page 25i-0817_25i-0576_SectionE.pdf, Canva design DAHY7mwYuIw, Draw.io deep links #G1nRwCzrJhfgOZ1Y6eqKLwyh9LTZHH2wgM & #G1RvNqpo5HQvuI67l3NtzMoTUfMNSAp3Ib, and Deliverable4Java exit code 0
confidence: high
</experience>
```
