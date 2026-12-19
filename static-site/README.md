# Baya Systems website (new messaging)

A static site with one page per top-level menu item. Every sub-menu item jumps to a section on that page, and each long page has a sticky section bar that highlights where you are. There's no framework or build step: open `index.html` directly, or serve the folder from any host or CMS theme.

## What changed in this version
The approved design and copy are unchanged. On top of them:
- **New market: AI Scale-up Networking.** The switch silicon at the centre of an AI pod (UALink, Ethernet/ESUN, Ultra Ethernet). On the Markets page it comes with a pod diagram, four sourced market signals and a "what the switch must deliver / how Baya delivers it" map, after a new at-a-glance matrix of what each market needs from the fabric. It is also on the home page, in the nav and in the footer.
- **IP and software as one flow.** "Use either, or both" is gone: the copy now says every WeaveIP fabric is configured and generated in FabricStudio.
- **Learn pages under Resources** (for engineers and AI search): NoC history, 12 fundamentals chapters, FAQ, an 80-term glossary, five reference designs and an evidence page with sources. The home-page problem section links to the evidence page.
- **One header per section.** No label, icon or number above headings. Every heading follows one pattern: a plain first part and a gradient finish, at one size across the site. Sections that a menu item jumps to (markets, library, news, company) name themselves in the first part, for example "Data Center. Coherent at any scale." The rules and wording live in `_build/headers.py`.
- **The home-page film** is titled "Our story in 30 seconds".
- **Seven markets:** AI Scale-up Networking (new), Data Center, AI Acceleration, Graphics & Visual Computing, Networking & Telecom (anchor `#infrastructure` kept), Automotive & Physical AI and IoT & Edge. Each market has three points and its recommended products (`_build/p_mk.py`). The Products segment table has Graphics and Networking & telecom columns.
- **Unified D2D** is the new name for D2D IP (anchor `#d2d-ip` kept).
- **Real post artwork and award logos** from the v5 repo on news, library and award cards (`_build/media.py`). The "2025 was the year…" newsletter image is left out because it shows funding and win counts.
- **Films** play once when scrolled into view, with a replay button, instead of looping.
- **Search and AI discovery:** structured data on every page, `llms.txt`, `robots.txt` and an updated `sitemap.xml`.

## Pages and sections
| Page | Sections (anchors) |
|---|---|
| `index.html` | Home: story film, the problem (with a link to the sources), why Baya, two pillars (WeaveIP for the best PPA, WeaverPro for the fastest TTM), NeuraScale, six markets, news, ecosystem |
| `technology.html` | `#architecture` · `#benefits` (separate vs. unified fabric, the *Benefits of Baya's solutions* radar, benefits table) · `#pillars` · `#scale` · `#physical` · `#reliability` |
| `products.html` | `#weaveip` · `#calico` · `#cashmere` · `#chiffon-ai` · `#neurascale` · `#d2d-ip` · `#hardened` · `#weaverpro` · `#fabricstudio` · `#cachestudio` · `#systemstudio`. |
| `markets.html` | `#overview` (needs matrix) · `#ai-networking` (new) · `#data-center` · `#ai-acceleration` · `#infrastructure` · `#automotive` · `#iot` |
| `learn.html` | `#history` · `#fundamentals` · `#faq` · `#glossary` |
| `reference-designs.html` | `#ai-accelerator` · `#scale-up-switch` · `#coherent-cpu` · `#cxl-memory` · `#automotive-adas`. Independent examples built from public architectures, not customer designs. |
| `evidence.html` | `#memory-wall` · `#energy` · `#first-silicon` · `#cost` · `#standards` · `#our-numbers` (the basis for each Baya claim) |
| `resources.html` | `#blog` · `#whitepapers` · `#webinars` · `#videos` · `#podcasts` · `#glossary` (points to Learn) |
| `news.html` | `#press` · `#coverage` · `#newsletters` · `#events` · `#awards` |
| `company.html` | `#about` · `#leadership` · `#board` · `#investors` · `#partners` · `#careers` · `#offices` · `#quality` |
| `careers.html` | Photo hero, reel, why Baya, values, benefits, gallery, teams, hiring process, offices |
| `customer-support.html`, `contact.html` | Standalone pages |

**Old URLs:** 23 small redirect pages (for example `neurascale.html` → `products.html#neurascale`, `glossary.html` → `learn.html#glossary`) keep existing links working. On the live server, replace these with real 301 redirects.

## Key claims on the site
Please review these before launch; they appear in several places.
- Home and Products number tiles: up to 3× faster time to market; up to 2× performance per silicon area; up to 256 chiplets on one fabric; silicon proven (tape-outs, emulation, formal)
- The 2× comes from 66% higher performance and 33% lower area vs. standard designs (about 2.5× per unit area, rounded down). Technology and the evidence page keep the 66% / 33% detail.
- Proven in tape-outs, test chips and emulation of every customer design
- Up to 256 chiplets on one coherent fabric; Cashmere: 1 GB SLC, 256 home-node slices, Arm CHI-E/F/G compatible
- ISO 9001 certified; ASIL-B targeted Q1 2027, ASIL-D Q2 2027
- Benefits radar figures, with the disclaimer: "Figures shown are internal benchmark results from Baya Systems' internal audit, provided for illustrative comparison only."
- **Needs confirmation:** the evidence page (`#our-numbers`) states a basis for each claim. Two are drafted and must be checked: the 3× TTM basis ("fabric design, integration and closure with WeaverPro and the hardened fabric solution, compared with a conventional flow, in Baya engagements") and the scale figures ("architectural limits of the product configurations, not measured system throughput"). Edit them in `_build/p_learn.py`.
- Industry figures cite their sources next to the figure (Gholami et al., IEEE Micro 2024; Horowitz, ISSCC 2014; Siemens / Wilson Research Group; IBS; Dell'Oro; LightCounting; Omdia; UALink, ESUN, PCI-SIG, UCIe, CXL and UEC announcements). Market forecasts are dated; refresh them each year.

## Before launch
- **Customer names:** the press archive includes the "Kandou AI selects Baya Systems" release carried over from the current site. Remove it if customer names should not appear.
- **Benefits radar:** it shows the published aggregate results. To cycle through the 10 individual designs, add the per-design table to the `[data-bnf]` block in `site.js`.
- **Careers photos** come from the Baya Media and office photo folders in SharePoint. Confirm everyone pictured is happy to appear on the public site.
- **Forms** only check input in the browser and show a thank-you message. Connect them in `wireForms()` in `site.js`.
- **Headshots** for Alex Palus and Amal Bommireddy: save square photos as `assets/img/p-alex-palus.webp` and `assets/img/p-amal-bommireddy.webp`, then rebuild.
- **Reference designs** are drawn from public architectures. Have an architect check that none resembles a customer design too closely.
- **`llms.txt` and `sitemap.xml`** use https://bayasystems.com URLs. Keep the page names, or update both files.

## Editing
Edit any page's HTML directly. Alternatively, edit the page bodies in `_build/v2_bodies/` (new sections are in `_build/p_v2.py` and `_build/p_learn.py`) and run `python3 _build/build.py` to regenerate every page from the Python sources, including the nav, footer, emblems, covers, sitemap, `llms.txt` and `robots.txt`. Rebuilding overwrites direct HTML edits.
