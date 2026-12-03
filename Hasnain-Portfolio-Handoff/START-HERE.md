# Hasnain Heryani · Motor Test Bench

## Preview the design

Extract the entire ZIP, then open **index.html** in a browser. The 25 responsive pages, project figures and Motor 1 recording run from the extracted folder. External project materials require internet access. Open **handoff/frames/index.html** for the 50 full-length design frames and **handoff/Design-and-copy.md** for the full editorial and interaction brief. Each SVG can be dragged into Figma. The HTML is the reference for working interactions and precise reflow.

## Publish with GitHub Pages

In the GitHub repository, set **Settings → Pages → Build and deployment → Source** to **GitHub Actions**. The **Deploy portfolio to GitHub Pages** workflow runs on pushes to `main` and can also be run from the **Actions** tab. It publishes the public HTML and assets at **https://hasi-7.github.io/portfolio/**, excluding the handoff materials.

## Paste this into the build agent

Build Hasnain Heryani’s personal engineering portfolio from this package. Start at index.html and follow the work index through all 20 entries. Use handoff/routes.json for routing, handoff/content.json for structured project copy and assets/portfolio.css for design tokens and responsive layouts. Each reference HTML page is authoritative for its hierarchy and final visible content. Preserve the approved Motor Test Bench homepage, the spacecraft baseline-to-validation sequence and CognitiveSense in the hackathon index. Use the supplied real images and audio, keep individual and team contributions distinct, and preserve work-in-progress and draft labels. Implement using the repository’s stack, accessible semantic HTML and direct-loadable routes. Verify internal navigation, keyboard access, audio controls, 320 px layouts and résumé printing. Return a working preview for review before publishing.

## Files

| File | Use |
| --- | --- |
| index.html | Clickable homepage and entry point |
| work/index.html | Complete, grouped work index |
| about/index.html | Personal introduction, racing interests and contact |
| resume/index.html | Typeset résumé with a print layout |
| handoff/frames/index.html | Editable SVG designs of all pages at 1440 px and 390 px |
| handoff/Design-and-copy.md | Written design system, interactions, labels and page copy |
| handoff/routes.json | Clean production routes mapped to offline HTML files |
| handoff/content.json | Structured project records, source links and homepage copy |
| handoff/Evidence-and-coverage.md | Career-master reconciliation and media provenance |
| handoff/approved-direction.svg | Original approved homepage and index, importable into Figma |
| handoff/build_reference.py | Rebuild the HTML from its structured content with Python 3 |

## Build acceptance

- Every one of the 20 index rows leads to a distinct page with Hasnain’s contribution. Education, the three award records and technical skills are present.
- Interns and professors can reach the résumé, find a case-study source and contact Hasnain without searching a menu. CognitiveSense is visible in the first hackathon slot.
- Motor audio starts only after an explicit play action. Collapsing the panel pauses it. The recording has a nearby text description and original-source link.
- The spacecraft results show separation **and** relative speed with units, including the poor velocity outcome and the limited seven-case validation.
- Mobile pages retain credit, method, outcome, evidence links and contact. Text can reflow at 320 px. Check 200% zoom, focus order, headings and colour contrast.
- On the deployed 404, use root-relative links and assets. Keep the offline reference’s relative URLs only when running from disk. Serve a real 404 status for a missing URL.
- Publish only the public site directories and assets needed by them. The handoff folder is builder material. Test external destinations signed out before launch. Set the canonical origin and social preview metadata after the domain is known.

