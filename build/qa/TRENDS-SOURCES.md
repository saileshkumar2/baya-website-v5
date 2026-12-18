# Trend pages: sources and verification (18 Dec 2026)

These are the research notes behind the three industry-data pages (`trends.py`) and the corrected Home trend cards (`content.py`, "F").

**How this was researched.** Web search on 18 Dec 2026. The session's network blocked direct fetches of several publisher hosts (siemens.com blogs, semiengineering.com, businesswire.com, tomshardware.com, nvidianews.nvidia.com). Figures were therefore confirmed from search-result excerpts of those pages, or from more than one outlet.

The pages paraphrase their sources and quote none of them verbatim.

**Before launch:** open each link in a browser, confirm it resolves and still says what we cite, and get sign-off from marketing and legal on third-party names (NVIDIA, AMD, Google, AWS, Microsoft, Meta, Apple, Claude Code).

## Home card corrections

| Card | Was | Now | Why |
|---|---|---|---|
| Complexity | "8 new interconnect specs in 11 months" (AXI, CHI, PCIe 7, CXL 4, UCIe 3, UALink, Ultra Ethernet, + custom) | "6 major interconnect specs in 8 months" (UALink 1.0, PCIe 7, Ultra Ethernet, UCIe 3, AXI-L, CXL 4, + custom) | The 8-in-11 window doesn't hold for the specs listed, and CHI's latest issue (H) has no findable release date. Apr–Nov 2025 holds six verified releases. |
| Time to market | "What the market now expects: 9 months" | "Fastest product cycles now, in some cases: 9 months" | No source says the market expects 9 months. SEMI (Taipei Times, 16 Dec 2026) says cycles have shrunk from 2–3 years "to as short as nine months in some cases". |
| Risk | 33 / 24 / 14 / 5 % (2016, 2022, 2024, 2026) | unchanged, plus a link to the data page | All four figures verified (Wilson Research Group / Siemens EDA). The ~30% norm is also from the 2022 study. |

## First-silicon success (`/first-silicon-success/`)

**Verified:**
- First-silicon success: 33% (2016), ~32% (2020), ~24% (2022), 14% (2024; 14.4% in the 2026 materials) and 5% (2026, 604 participants).
- About 3 in 4 projects missed schedule in 2026; 66% did in 2022. Logic and functional flaws are the leading cause of respins.
- 97% of designs embed a processor (2026). Verification takes about half of project time (2026).
- IBS design-cost estimates: 28 nm $48M, 7 nm $249M, 5 nm $449M, 3 nm $581M, 2 nm $725M.

**Caveats shown on the page:**
- 2024 and 2026 used different participant recruitment, so compare with earlier years carefully.
- The study does not attribute the decline to any single factor.

**Not used (unverified):**
- 2014 and 2018 overall figures.
- Mask-set cost at 3 nm, where estimates vary widely.
- Any "interconnect" respin category. None was found, so the page does not claim interconnect causes respins.

## Interconnect complexity (`/interconnect-complexity/`)

**Verified release dates:**

| Spec | Date |
|---|---|
| UALink 200G 1.0 | 8 Apr 2025 |
| JEDEC HBM4 | 16 Apr 2025 |
| PCIe 7.0 | 11 Jun 2025 |
| Ultra Ethernet 1.0 | 11 Jun 2025 |
| UCIe 3.0 | 5 Aug 2025 |
| AMBA AXI Issue L | 27 Aug 2025 |
| CXL 4.0 | 18 Nov 2025 |
| UALink 2.0 | 7 Apr 2026 |
| PCIe 8.0 draft 0.5 | ~May 2026 |
| UCIe 4.0 | 12 Nov 2026 |

**PCIe history:**
- 6.0 (Jan 2022) and 7.0 (Jun 2025) are verified. Earlier years come from secondary sources.
- PCI-SIG's goal is to double bandwidth every three years.

**Directional figure:** ~400 IP blocks per advanced multicore SoC (SHD Group data, via Semiconductor Engineering).

**Not used:**
- CHI Issue H date and CHI C2C Issue B date.
- Interconnect share of die area, for which there is no reliable public figure.
- The Ultra Ethernet 1.1 date, which is only partly verified.

## Silicon time to market (`/silicon-time-to-market/`)

**Verified roadmaps and launches:**

| Company | What is verified | When |
|---|---|---|
| NVIDIA | "One-year rhythm" | Computex, 2 Jun 2024 |
| NVIDIA | Roadmap | GTC, 18 Mar 2025 |
| NVIDIA | Vera Rubin in full production | CES, Jan 2026 |
| AMD | Annual Instinct cadence | Jun 2024 and Jun 2025 |
| Google | TPU v5p, Trillium and Ironwood | — |
| AWS | Trainium3 GA | Dec 2025 |
| Microsoft | Maia 200 | Jan 2026 |
| Meta | MTIA target of "six months or less" (a stated target) | Mar 2026 |
| Apple | A19 | Sep 2025 |

**Design cycles:**
- 24–36-month traditional cycle (Design & Reuse, Jun 2025).
- AI processor refresh down from 18–24 to 12 months (Synopsys, Jun 2024).
- "As short as nine months in some cases" (SEMI via Taipei Times, Dec 2026).

**Other figures:**
- More than 80% of IC projects are late, with an average overrun of about 30% (McKinsey).
- More than 1M additional workers are needed by 2030 (Deloitte). 67k US jobs are at risk of going unfilled (SIA, 2023).

**Cited as "a widely cited McKinsey study":** six months late costs ~33% of after-tax profit. It is Reinertsen-era work, and no primary McKinsey page was found.

**Not used:** Musk's 9-month Tesla AI chip target, and AI-EDA speed-up claims from Synopsys and Cadence (vendor marketing).

### Update 19 Dec 2026: "Protocol complexity" (card and page renamed; slug kept)

Card now reads **17 protocol releases in 20 months** (Apr 8, 2025 to Dec 9, 2026). Counted, each with its source in `trends.py`:

| Date | Release | Source |
|---|---|---|
| Apr 8, 2025 | UALink 200G 1.0 | UALink Consortium (Business Wire) |
| May 18, 2025 | NVLink Fusion | NVIDIA newsroom |
| Jun 11, 2025 | PCI Express 7.0 | PCI-SIG (Business Wire) |
| Jun 11, 2025 | Ultra Ethernet 1.0 | Linux Foundation / UEC spec history |
| Aug 5, 2025 | UCIe 3.0 | UCIe Consortium (Business Wire) |
| Aug 27, 2025 | AMBA AXI Issue L (AXI-L) | Arm IHI 0022L release history |
| Sep 5, 2025 | Scale-Up Ethernet (SUE) 1.0.0 | OCP (approved date) |
| Sep 22, 2025 | AMBA CHI Issue H | Arm IHI 0050H (datePublished) |
| Nov 18, 2025 | CXL 4.0 | CXL Consortium |
| Jan 5, 2026 | NVLink 6 (Vera Rubin, CES) | NVIDIA Technical Blog; TechCrunch |
| Mar 2026 | OCP ESUN 1.0 | OCP news (Broadcom says Feb 2026) |
| Apr 7, 2026 | UALink 2.0 (four specs) | UALink Consortium (Business Wire) |
| Jul 2026 | AMBA CHI C2C Issue B | Arm Community blog, republished Design & Reuse Jul 16, 2026 ("recently published") |
| Oct 8, 2026 | OCP SUE-T 1.0.0 | OCP (effective date) |
| Oct 12, 2026 | Ultra Ethernet 1.1 | UEC specification history |
| Nov 12, 2026 | UCIe 4.0 | HPCwire; UCIe Consortium |
| Dec 9, 2026 | IEEE 802.3dj (1.6 TbE) | TechRepublic; IEEE SA Standards Board approval |

Not counted: PCIe 8.0 draft 0.5 (May 2026), point releases (UEC 1.0.1–1.0.3, CHI G.b), HBM4 (memory, noted separately).
Check before launch: the CHI C2C Issue B month and the ESUN 1.0 month are the least certain dates.
