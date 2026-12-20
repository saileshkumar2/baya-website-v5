# Baya Systems website v5 (WordPress)

> **This is the latest version of the v5 site.** Treat `main` as the single source of truth and don't keep separate copies.
>
> | | |
> |---|---|
> | Latest build | 18 Dec 2026 (changes 1–18) |
> | Staging | https://v4baya.wpenginepowered.com/ (WP Engine v4) |
> | On staging | Changes 1–12. Changes 13–18 (split section head, radar isolate, partner logos, footer type, floorplan trial, content round) are in this repo and go live with the next upload. After uploading change 18, run Tools → Baya v5 setup → Apply once: it creates the three new industry-data pages. |
>
> Update this box with every deploy.

## What's here
- `theme/baya-systems/`: the WordPress theme exactly as deployed. Upload this folder to `wp-content/themes/` (SFTP, Overwrite), then clear the WP Engine cache.
- `build/`: the build pipeline that produces the theme.
  - The agency proposal (`src/`, never edited) plus our changes: `brand.py`, `changes.css`, `changes.js`, `type.css`, `header.css` and `floorplan-problem.css`.
  - The deploy scripts are `wp.py` and `deploy-local.py`.
  - The QA scripts and the release checklist are in `qa/` (see `qa/CHECKLIST.md`).
  - Note: `brand.py` also reads brand fonts, logos and the radar from the wider Baya 4.0 project folder, so a full rebuild runs on the build machine.

## Switches (for quick reverts)
These are at the top of `build/brand.py`. Set one to `False`, rebuild and redeploy to undo that change on its own.
- `RECOLOR`: brand colours (#0086FF, #09DEAB, #EE5023) in place of the zip's colours.
- `FLOORPLAN_PROBLEM`: the floorplan grid trial on Home "The numbers behind the bottleneck".
- `CONTENT`: change 18, the content round from the 17 Dec website feedback (`content.py`, `content.css`, `trends.py`):
  - **Markets:** Graphics & Visual Computing added (six markets); Infrastructure renamed Networking & Telecom (anchor `#infrastructure` kept). Updated in the nav, footer, Home grid, Markets page and the Products segment table.
  - **AI positioning:** the Home hero, a new Home section "AI runs on data movement", Markets › AI Acceleration and the Technology hero.
  - **FabricStudio:** repositioned as an AI-assisted development environment, with the new Spec-to-Fabric workflow (`/products/#spec-to-fabric`).
  - **Dependability messaging:** Home "Why Baya" and its assurance strip, Technology "How we stand behind every design", Products and Company.
  - **Three industry-data pages:** `/interconnect-complexity/`, `/silicon-time-to-market/` and `/first-silicon-success/`, linked from the Home trend cards and the Technology dropdown. Sources and verification: `build/qa/TRENDS-SOURCES.md`.
  - **History of network-on-chip:** `/noc-history/` (`build/nochistory.py`), an educational page linked from Resources (era rail before the Glossary, "Read more") and the Resources dropdown. Sources and verification: `build/qa/NOC-HISTORY-SOURCES.md`.
  - **30-second film:** the Home and Resources overview film is written in `build/film.js` (scenes drawn on canvas); `content.js()` injects it into `site.js`. Edit the scenes and timings there, then rebuild.
  - **Light theme:** `LIGHT = True` in `build/brand.py` appends `build/light.css` after every other stylesheet and `build/light.js` to `site.js`, and swaps in an ink-coloured copy of the Baya logo (`baya-logo-ink.svg`). Pages are paper white with ink text and Baya blue as the accent. Diagrams, product art and the films stay on deep-navy panels. Set `LIGHT = False` to bring back the dark site.
  - **Phones (≤640 px):** the mobile layout lives in `build/mobile.css`, which `brand.py` appends last to `baya-v5.css` so it wins over every other rule (type scale, spacing, full-width swipe rails, the problem section as plain cards), plus `build/mobile.js`, which `content.js()` appends to `site.js`. The script turns card groups into full-width slides that advance on their own every 6.5 s while on screen (pausing 12 s after a touch), adds tappable progress dots, lines up the parts of every slide (heading, picture, text, link), and adds the hero parallax, folding footer, glossary letter tabs, NoC history era tabs and "Show all" for long lists. Desktop and tablet are unaffected.

## How to contribute
- **Comments and requests:** open an Issue. Include the page, the section, the screen width and a screenshot.
- **Changes:** work on a branch, then open a Pull Request against `main`. Describe what changed and attach before/after screenshots. Run `qa/CHECKLIST.md` before asking for review.
- **Merging and deploying:** only the site owner merges to `main` and uploads to staging. Update the box at the top when you do.

## Rules
- Brand: Baya Visual Identity v2.1, plus the type sheet. Use Poppins 600 for headings, Manrope for body, eyebrows and buttons, and IBM Plex Mono only for technical values. Use one blue only, #0086FF.
- Never commit passwords, SFTP details or `.env` files.

## `static-site/` (separate from the WordPress theme)
A static HTML build of the redesigned site (new messaging, Learn pages, AI Scale-up Networking market). It is not part of the theme upload. Open `static-site/index.html` to view it; `static-site/README.md` explains the pages, the claims to confirm before launch and how to rebuild (`python3 static-site/_build/build.py`).
