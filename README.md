# MySheetBloom 11 — expanded learning platform

## Preview now
Extract the ZIP. Open `site/index.html` in a browser to use the tools locally; preserve the folders. The `site` source pages use explicit index.html links for local navigation. They carry noindex while in development. `dist` is configured for the proposed domain https://mysheetbloom.com. It uses directory URLs. Do not publish until you control the domain and confirm brand rights.

## Production deployment (static, no AI charges)
1. Confirm domain availability and brand rights, register the chosen domain, and configure HTTPS.
2. Install Python 3, open a terminal in this project folder, and run `python build.py --origin https://mysheetbloom.com` (only after confirming ownership of this domain). The build uses no third-party packages. It recreates `dist` and generates canonical URLs, robots.txt and sitemap.xml using the chosen origin. Do not submit a placeholder URL.
3. Upload ONLY `dist/` to a static host supporting directory index routes, not the source tree or local AI server. Ensure HTTP and alternative hostnames redirect to the canonical HTTPS origin; configure redirects from explicit `/index.html` URLs to directory URLs, and from URLs without a trailing slash to the corresponding directory URL. Verify the hosting platform serves the correct content types and proper 404 responses. AI custom generation remains unavailable; demo samples are free. The demo URL is noindex and excluded from the sitemap until live AI is ready. Do not enable the local AI server publicly.
4. Test navigation, generator interactions and printing on real devices, run Lighthouse/PageSpeed, and confirm canonicals, robots and sitemap on the deployed website. Register the actual domain as a Search Console Domain property, verify DNS ownership, submit `sitemap.xml`, and inspect the key URLs.
5. Publish a privacy notice that identifies the real operator, contact details, hosting logs and applicable data practices before launch. The public tools do not require accounts. Do not collect student personal data. Add analytics only after the measurement ID, appropriate consent/notice and applicable requirements are configured. No tracking script is installed by default.

## Suggested GA4 measurement plan (not yet implemented)
Track `worksheet_generated` (successful generation), `print_clicked` (click on Print / Save PDF; not proof of PDF download), and `tool_selected` (tool navigation), with `tool_type`, `activity_type`, and `paper_size` where relevant. Never send names, custom words, worksheet text or AI topics. Mark successful generation as a key event if useful; do not treat print clicks as confirmed downloads. Avoid sending any personal information to analytics. Use GA4 Realtime/DebugView to verify events after consent integration.

## SEO mapping
Home: worksheet generator; spelling page: spelling worksheet generator; math and reading hubs: broad category terms; each individual generator: its distinct task. Preserve existing topic-specific content. AI page remains preview-only. There are 42 HTML pages total, 41 intended for indexing when the real domain is configured. Domain registration and ownership have not been verified, no Search Console property is connected, and no indexing is guaranteed.

Local AI server details: see `site/README.md` (development only). The static deployment excludes server-side code.

## Design update
The homepage now follows the approved clean mint/green mockup with worksheet illustrations, real category links, popular tools, benefits, full tool directory and FAQs. All pages share the compact logo lockup, responsive navigation and green interface palette. Registration, paid plans and undeveloped categories are deliberately omitted. The original worksheet generation scripts are unchanged. Static `dist` is preconfigured for the proposed domain, but do not publish until domain ownership and legal details are confirmed. Local layout checks used Chromium with inline assets because direct file navigation was blocked by the test environment.

## Version 11 expansion
- 13 new browser-only generators: name tracing, counting, maze, dot-to-dot, color-by-number, analog time, fractions, flashcards, reward chart, chore chart, routine chart, certificates and learning packs. Existing 10 generators and AI preview remain.
- Nine grade landing pages, each with a downloadable five-activity sample PDF. Ages are approximate and the packs provide foundational practice, not comprehensive grade-level curricula. Preschool and Pre-K use the same generator level but have different resource recommendations and sample packs.
- Worksheet library, searchable home tool directory and four original learning guides plus guide hub.
- The 13 new generators support direct PDF generation in the browser, optional answer keys where applicable, A4/US Letter, seven header themes and ink-saving headers. The original generators continue using their existing print/save workflow. PDF images are embedded at 1200 px width, not selectable text. Theme icons change the header decoration, not every exercise.
- No tracking or API fees for the new features; real AI remains disabled. No payment system or domain publication has been performed.
- QA: Chromium rendered 42 pages with inlined local assets at 320, 390 and 1366 px, checked static links/anchors, checked PDF blobs from 13 new generators using PyMuPDF and created 9 sample packs. Browser navigation and native downloads were blocked by the test environment; generated file contents were captured directly. Real-host tests, educational review and indexing remain pending.
