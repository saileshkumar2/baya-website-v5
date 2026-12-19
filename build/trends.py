"""change 18 (18 Dec 2026, user): the industry-data pages behind the three trend cards on Home ("The numbers behind the bottleneck":
Complexity, Time to market, Risk). One page each, built in the zip's page shell by content.source(); every figure carries its source,
and each page ends with its reading list. Research notes and verification status: qa/TRENDS-SOURCES.md.

Data rules: only figures seen in a published source; estimates are labelled as estimates; no verbatim quotes (sources are
paraphrased and linked), so the pages never misquote anyone.
"""

ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'


def bars(title, tag, rows, unit, note, src, accent='var(--blue)', last='var(--rose)', scale=None):
    """A static horizontal bar chart (no JS): rows = [(label, value, shown)]; the last row takes the `last` colour."""
    top = scale or max(v for _, v, _ in rows)
    out = ''.join('<div class="tb-row"><span class="tb-l">%s</span><div class="tb-bar"><i style="width:%.1f%%;background:%s"></i></div>'
                  '<span class="tb-v">%s</span></div>' % (l, 100 * v / top, last if i == len(rows) - 1 and last else accent, s)
                  for i, (l, v, s) in enumerate(rows))
    return ('<div class="card pad rv"><span class="tag">%s</span><h3>%s</h3><div class="tbars" role="img" aria-label="%s">%s</div>'
            '%s<p class="src">%s</p></div>') % (tag, title, title, out, ('<p class="tb-note">%s</p>' % note) if note else '', src)


def stat(tag, big, text, src):
    return ('<div class="card pad rv"><span class="tag">%s</span><div class="big">%s</div><p>%s</p><p class="src">%s</p></div>'
            % (tag, big, text, src))


def stack(*cards):
    """Two stat cards stacked in one column, next to a chart."""
    return '<div class="tstack">%s</div>' % ''.join(cards)


def page(d, others):
    kpis = ''.join('<div class="rv d%d"><div class="n grad">%s</div><div class="l">%s</div></div>' % (i, n, l) for i, (n, l) in enumerate(d['kpis']))
    why = ''.join('<div class="card feat rv d%d"><span class="num">%02d</span><h3>%s</h3><p>%s</p></div>' % (i % 3, i + 1, h, p)
                  for i, (h, p) in enumerate(d['why']))
    help_ = ''.join('<a class="cell" href="%s"><span class="cell-n">%02d</span><h3>%s</h3><p>%s</p><span class="link">%s</span></a>'
                    % (href, i + 1, h, p, link) for i, (h, p, link, href) in enumerate(d['help']))
    srcs = ''.join('<li><a href="%s" rel="noopener" target="_blank">%s</a><span>%s</span></li>' % (u, t, pub) for t, pub, u in d['sources'])
    more = ''.join('<a href="%s.html" class="card prod rv d%d" style="padding:24px"><span class="tag">Industry data</span><h3 style="font-size:18px">%s</h3>'
                   '<p style="font-size:13.5px">%s</p><span class="link">See the data</span></a>' % (s, i, t, x) for i, (s, t, x) in enumerate(others))
    return f'''
<section class="hero centered"><canvas class="fx" data-fx="dots" aria-hidden="true"></canvas><div class="wrap"><div class="center" style="max-width:1120px;margin:0 auto"><div class="eyebrow rv">{d['eyebrow']}</div><h1 class="rv d1">{d['h1']}</h1><p class="lead rv d2">{d['lead']}</p><div class="ctas rv d3"><a href="contact.html" class="btn btn-primary">Talk to an expert{ARROW}</a><a href="#sources" class="btn btn-ghost">Sources</a></div></div></div></section><div class="kpis" style="--n:{len(d['kpis'])}">{kpis}</div>

<section id="data"><div class="wrap">
  <div class="split-head"><div class="sh-l"><div class="eyebrow rv">What the data shows</div><h2 class="rv d1">{d['data_h2']}</h2></div><div class="sh-r"><p class="lead rv d2">{d['data_lead']}</p></div></div>
  <div class="trend-grid mt">{d['charts']}</div>
</div></section>

<section id="why" style="padding-top:20px"><div class="wrap">
  <div class=""><div class="eyebrow rv">Why it is happening</div><h2 class="rv d1">{d['why_h2']}</h2></div>
  <div class="mt"><div class="g3">{why}</div></div>
</div></section>

<section id="baya" style="padding-top:20px"><div class="wrap">
  <div class="split-head"><div class="sh-l"><div class="eyebrow rv">What it means for your design</div><h2 class="rv d1">{d['help_h2']}</h2></div><div class="sh-r"><p class="lead rv d2">{d['help_lead']}</p></div></div>
  <div class="cell-grid card mt">{help_}</div>
</div></section>

<section id="sources" style="padding-top:20px"><div class="wrap">
  <div class=""><div class="eyebrow rv">Sources and further reading</div><h2 class="rv d1">Read the research.</h2></div>
  <ol class="srcs mt rv">{srcs}</ol>
  <p class="src" style="margin-top:16px">{d['disclaimer']}</p>
</div></section>

<section class="tight"><div class="wrap">
  <div class=""><div class="eyebrow rv">More industry data</div><h2 class="rv d1">The other trends behind the bottleneck.</h2></div>
  <div class="g2 mt" style="gap:14px">{more}</div>
</div></section>
<section class="cta-band"><div class="glow"></div><div class="wrap" style="position:relative">
<h2 class="rv">{d['cta_h2']}</h2><p class="lead rv d1" style="margin:22px auto 0">{d['cta_lead']}</p>
<div class="ctas rv d2"><a href="contact.html" class="btn btn-primary">Talk to an expert{ARROW}</a><a href="technology.html" class="btn btn-ghost">Explore the technology</a></div></div></section>
'''


DISCLAIMER = ('Figures are from the publications listed, as published; estimates are marked as estimates. Third-party data is cited for '
              'industry context and does not describe Baya Systems products. Links open the original publication.')

PAGES = {}

PAGES['first-silicon-success'] = dict(
    title='First-Silicon Success: Industry Data | Baya Systems',
    desc='Only 5% of IC/ASIC projects reached first-silicon success in 2026, down from about 30% over two decades. The data, the causes and what it means for chip design.',
    card=('First-silicon success', 'Only 5% of IC/ASIC projects got silicon right first time in 2026.'),
    eyebrow='Industry data · Risk',
    h1='First-time-right silicon<br><span class="grad">is now the exception.</span>',
    lead='For two decades, about three in ten chip projects worked on first silicon. In 2026 it was one in twenty. Here is what the industry\'s '
         'longest-running verification study shows, what is driving it, and what it means when a respin at an advanced node costs months and tens of millions.',
    kpis=[('5%', 'of IC/ASIC projects achieved first-silicon success in 2026'), ('~30%', 'the long-run norm over two decades of studies'),
          ('~3 in 4', 'IC/ASIC and FPGA projects miss their original schedule'), ('$725M', 'estimated cost to design a 2 nm chip')],
    data_h2='Two decades of decline,<br><span class="grad">then a cliff.</span>',
    data_lead='The Wilson Research Group functional verification study, run with Siemens EDA every two years, has tracked first-silicon '
              'success since the early 2000s. The share of projects that work on first silicon has fallen in every study since 2016.',
    charts=bars('IC/ASIC projects achieving first-silicon success', 'Wilson Research Group / Siemens EDA',
                [('2016', 33, '33%'), ('2020', 32, '32%'), ('2022', 24, '24%'), ('2024', 14, '14%'), ('2026', 5, '5%')], '%',
                'The 2024 and 2026 studies recruited participants differently from earlier years, so compare across those years with care. '
                'The study reports the trend; it does not attribute it to any single factor.',
                'Sources: Wilson Research Group functional verification studies 2016-2026; H. Foster, Siemens Verification Horizons.', scale=40)
           + bars('Estimated cost to design a leading-edge chip', 'IBS estimates, by process node',
                  [('28 nm', 48, '$48M'), ('7 nm', 249, '$249M'), ('5 nm', 449, '$449M'), ('3 nm', 581, '$581M'), ('2 nm', 725, '$725M')], '$M',
                  'Total design cost, including software and verification. A 15-fold rise from 28 nm to 2 nm.',
                  'Source: International Business Strategies (IBS), as reported by Tom\'s Hardware, SemiWiki and CSIS.')
           + stat('Schedules', '~3 in 4', 'IC/ASIC and FPGA projects missed their original schedule in the 2026 study, up from 66% of IC/ASIC projects in 2022.',
                  'Source: 2026 and 2022 Wilson Research Group functional verification studies.')
           + stat('Effort', '~50%', 'of project time now goes to verification, and logic or functional flaws remain the leading cause of respins.',
                  'Source: 2026 and 2024 Wilson Research Group functional verification studies.'),
    why_h2='More to connect,<br><span class="grad">less room for error.</span>',
    why=[('Functional flaws lead', 'Logic and functional bugs remain the top cause of respins in every recent study, ahead of analog, power and clocking issues.'),
         ('Processors everywhere', 'In 2026, 97% of designs carried at least one embedded processor, and CPU, GPU and AI-accelerator-class designs made up more of the field.'),
         ('Multi-die integration', 'Advanced packaging, chiplet-based integration and high-speed protocols add failure modes that single-die flows never had to cover.'),
         ('Heavier customization', 'More custom silicon from system companies means more first-of-a-kind designs, with less reuse to lean on.'),
         ('Verification at its limit', 'Verification already takes about half of project time, and teams are still missing schedules.'),
         ('Cost of a miss', 'At 3 nm and 2 nm a respin means a new mask set, costing tens of millions, and months of delay in a market that moves every year.')],
    help_h2='Make the fabric<br><span class="grad">the part you can trust.</span>',
    help_lead='The on-chip fabric touches every block on the die, so it is the one piece of the design you most need to be right. '
              'Baya\'s fabric is built and delivered so you can depend on it.',
    help=[('Formally verified', 'Every key algorithm is formally verified, and deadlock freedom is guaranteed by construction.', 'Technology', 'technology.html#pillars'),
          ('Emulation-proven', 'Validated across emulation platforms, and every customer configuration runs with your traffic before silicon.', 'Reliability', 'technology.html#reliability'),
          ('Silicon-proven', 'Proven on customer silicon and test chips, with ISO 9001 quality and ISO 26262 development.', 'Quality', 'company.html#quality'),
          ('Experts behind you', 'A passionate team of architects and applications engineers customizes and supports your fabric from concept to tape-out.', 'Talk to an expert', 'contact.html')],
    sources=[('The 2026 Functional Verification Study: Evidence of a New Verification Operating State', 'H. Foster, Siemens Verification Horizons, Sept 2026',
              'https://blogs.sw.siemens.com/verificationhorizons/2026/09/08/the-2026-functional-verification-study/'),
             ('Are We Looking Beyond the Numbers in the 2026 Functional Verification Study?', 'H. Foster, Siemens Verification Horizons, Oct 2026',
              'https://blogs.sw.siemens.com/verificationhorizons/2026/10/28/are-we-looking-beyond-the-numbers-in-the-2026-functional-verification-study/'),
             ('Five Signals from the 2026 Functional Verification Study', 'Semiconductor Engineering',
              'https://semiengineering.com/five-signals-from-the-2026-functional-verification-study/'),
             ('2024 Wilson Research Group IC/ASIC Functional Verification Trend Report', 'Siemens EDA white paper',
              'https://resources.sw.siemens.com/en-US/white-paper-2024-wilson-research-group-ic-asic-functional-verification-trend-report/'),
             ('Why First-Silicon Success Is Getting Harder for System Companies', 'H. Foster, Siemens Verification Horizons, Sept 2025',
              'https://blogs.sw.siemens.com/verificationhorizons/2025/09/03/why-first-silicon-success-is-getting-harder-for-system-companies'),
             ('First-Time Silicon Success Plummets', 'Semiconductor Engineering', 'https://semiengineering.com/first-time-silicon-success-plummets/'),
             ('Part 2: The 2022 Wilson Research Group Functional Verification Study', 'H. Foster, Siemens Verification Horizons, Oct 2022',
              'https://blogs.sw.siemens.com/verificationhorizons/2022/10/24/part-2-the-2022-wilson-research-group-functional-verification-study/'),
             ('Conclusion: The 2016 Wilson Research Group Functional Verification Study', 'H. Foster, Siemens Verification Horizons, Jan 2017',
              'https://blogs.sw.siemens.com/verificationhorizons/2017/01/03/conclusion-the-2016-wilson-research-group-functional-verification-study/'),
             ('Firm Estimates a 2nm Chip Now Costs $725 Million to Design', 'Tom\'s Hardware',
              'https://www.tomshardware.com/news/firm-estimates-a-2nm-chip-now-costs-dollar725-million-to-design'),
             ('The Billion-Dollar Chip: Who Can Afford to Design the Future?', 'CSIS', 'https://www.csis.org/analysis/billion-dollar-chip-who-can-afford-design-future')],
    disclaimer=DISCLAIMER,
    cta_h2='Bet your tape-out on <span class="grad">a proven fabric.</span>',
    cta_lead='Tell us your protocols, scale and node. Our architects will show you WeaveIP on your design, emulated with your traffic.',
)


def timeline(title, tag, items, src, note=''):
    """items = [(date, name, detail, hot)]: a dated list; hot marks the releases inside the headline window."""
    rows = ''.join('<li class="%s"><span class="tl-d">%s</span><b>%s</b><span class="tl-x">%s</span></li>' % ('hot' if hot else '', dt, n, x)
                   for dt, n, x, hot in items)
    return ('<div class="card pad rv tl-card"><span class="tag">%s</span><h3>%s</h3><ol class="tline">%s</ol>%s<p class="src">%s</p></div>'
            % (tag, title, rows, ('<p class="tb-note">%s</p>' % note) if note else '', src))


def table(title, tag, head, rows, src):
    th = ''.join('<th>%s</th>' % h for h in head)
    tr = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)
    return ('<div class="card pad rv tl-card"><span class="tag">%s</span><h3>%s</h3><div class="tablewrap"><table class="spec" style="min-width:640px">'
            '<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div><p class="src">%s</p></div>' % (tag, title, th, tr, src))


PAGES['interconnect-complexity'] = dict(
    title='Protocol Complexity: Industry Data | Baya Systems',
    desc='17 protocol releases in 20 months, from AMBA AXI and CHI to UCIe, PCIe, CXL, UALink, Ultra Ethernet, scale-up Ethernet and NVLink: '
         'the data behind rising SoC and chiplet interconnect complexity.',
    card=('Protocol complexity', '17 protocol releases in 20 months, and the standards keep moving.'),
    eyebrow='Industry data · Protocol complexity',
    h1='The standards are moving<br><span class="grad">faster than chips are designed.</span>',
    lead='From April 2025 to December 2026 the industry published 17 protocol releases: Arm AMBA on-chip protocols, chiplet links, PCIe '
         'and CXL, AI scale-up and scale-out Ethernet, UALink and NVLink. Every one changes what an SoC or chiplet fabric has to carry. '
         'Here is the record, with sources.',
    kpis=[('17', 'protocol releases in 20 months (Apr 2025–Dec 2026)'), ('128 GT/s', 'per lane in PCIe 7.0 and CXL 4.0, double the last generation'),
          ('1,024', 'accelerators in a single UALink 1.0 pod'), ('~400', 'IP blocks in an advanced multicore SoC')],
    data_h2='17 releases in 20 months.<br><span class="grad">And counting.</span>',
    data_lead='Coherent and non-coherent on-chip protocols, chiplet links, memory, scale-up and scale-out interconnects are all being '
              'redefined at once, many of them on a yearly cycle. A fabric designed today has to absorb the versions released while it is still in design.',
    charts=timeline('Protocol releases, April 2025 to December 2026', 'Specification and protocol releases',
                    [('Apr 8, 2025', 'UALink 200G 1.0', 'AI scale-up: 200 Gb/s per lane, up to 1,024 accelerators per pod', 1),
                     ('May 18, 2025', 'NVLink Fusion', 'NVIDIA opens NVLink to third-party CPUs and accelerators', 1),
                     ('Jun 11, 2025', 'PCI Express 7.0', '128 GT/s per lane; 512 GB/s bidirectional over x16', 1),
                     ('Jun 11, 2025', 'Ultra Ethernet 1.0', 'Ethernet transport rebuilt for AI and HPC scale-out', 1),
                     ('Aug 5, 2025', 'UCIe 3.0', 'Chiplet links at 48 and 64 GT/s', 1),
                     ('Aug 27, 2025', 'AMBA AXI Issue L (AXI-L)', 'Adds a credited transport option to AXI5', 1),
                     ('Sep 5, 2025', 'Scale-Up Ethernet (SUE) 1.0', 'Ethernet load/store transport between XPUs, approved by OCP', 1),
                     ('Sep 22, 2025', 'AMBA CHI Issue H (CHI-H)', 'New issue of Arm\'s coherent hub interface', 1),
                     ('Nov 18, 2025', 'CXL 4.0', '128 GT/s on the PCIe 7.0 PHY; bundled ports', 1),
                     ('Jan 5, 2026', 'NVLink 6', 'Vera Rubin: 3.6 TB/s per GPU, double NVLink 5', 1),
                     ('Mar 2026', 'OCP ESUN 1.0', 'Ethernet for scale-up networking: base specification', 1),
                     ('Apr 7, 2026', 'UALink 2.0', 'Four specs: in-network collectives, chiplets, manageability, 200G', 1),
                     ('May 2026', 'PCIe 8.0 (draft 0.5)', 'Draft to members; 256 GT/s, final targeted by 2028', 0),
                     ('Jul 2026', 'AMBA CHI C2C Issue B', 'Chip-to-chip CHI adds multi-hop routing and multi-request', 1),
                     ('Oct 8, 2026', 'OCP SUE-T 1.0', 'Scale-up Ethernet transport specification', 1),
                     ('Oct 12, 2026', 'Ultra Ethernet 1.1', 'Adds scale-up optimizations and in-network collectives', 1),
                     ('Nov 12, 2026', 'UCIe 4.0', 'Adds a memory protocol, UCIe.mem', 1),
                     ('Dec 9, 2026', 'IEEE 802.3dj', '1.6 Tb/s Ethernet on 200 Gb/s lanes', 1)],
                    'Sources: Arm, UALink Consortium, PCI-SIG, Ultra Ethernet Consortium, UCIe Consortium, CXL Consortium, Open Compute Project, '
                    'NVIDIA and IEEE releases; The Register, HPCwire and TechRepublic.',
                    'Highlighted: the 17 releases counted. Not counted: the PCIe 8.0 draft and point updates such as Ultra Ethernet 1.0.1 to 1.0.3. '
                    'Memory interfaces move too: JEDEC published HBM4 on April 16, 2025.')
           + bars('PCIe per-lane data rate by generation', 'PCI-SIG',
                  [('3.0 · 2010', 8, '8 GT/s'), ('4.0 · 2017', 16, '16 GT/s'), ('5.0 · 2019', 32, '32 GT/s'), ('6.0 · 2022', 64, '64 GT/s'),
                   ('7.0 · 2025', 128, '128 GT/s'), ('8.0 · target 2028', 256, '256 GT/s')], 'GT/s',
                  'Doubling roughly every three years since 2017, PCI-SIG\'s stated cadence. 8.0 is a target; its draft went to members in 2026.',
                  'Sources: PCI-SIG specification releases (6.0, Jan 2022; 7.0, Jun 2025); The Register on PCIe 8.0.')
           + stack(stat('Chiplets', 'Yearly', 'UCIe has shipped a new major version every year: 2.0 in August 2024, 3.0 in August 2025 (64 GT/s) and 4.0 in November 2026, which adds a memory protocol.',
                  'Sources: UCIe Consortium releases; HPCwire, Nov 2026.')
           + stat('Memory', '2 TB/s', 'per HBM4 stack over a 2,048-bit interface. Every accelerator generation raises the bandwidth the on-chip fabric must deliver to compute.',
                  'Source: JEDEC JESD270-4 (HBM4) release, Apr 2025.')),
    why_h2='More protocols, more dies,<br><span class="grad">one system to get right.</span>',
    why=[('More protocols per die', 'Coherent CHI, AXI, CXL, PCIe and custom accelerator protocols now meet on one SoC, each with its own ordering and deadlock rules.'),
         ('Chiplets change yearly', 'Die-to-die standards are revised every year, so multi-die designs must plan for links that change during the design.'),
         ('AI scale-up and scale-out', 'UALink, Ultra Ethernet and Ethernet-based scale-up efforts redefine how accelerators connect, inside and beyond the package.'),
         ('Bandwidth doubles', 'Each I/O generation doubles the data rate, and the fabric behind it must sustain that bandwidth across the die.'),
         ('Hundreds of IP blocks', 'An advanced multicore SoC integrates around 400 IP blocks, all of which must be connected correctly.'),
         ('Hard choices', 'Interconnect selection has become a system-level implementation decision, not just a protocol choice.')],
    help_h2='One fabric for<br><span class="grad">every protocol, now and next.</span>',
    help_lead='Baya\'s fabric separates transport from protocol. New standards ride on the same proven transport instead of '
              'requiring a new fabric, and our team keeps your design current as the specifications move.',
    help=[('One transport, every protocol', 'Coherent, non-coherent and custom traffic share one transport and one design flow.', 'Unified fabric', 'technology.html#architecture'),
          ('Ready for what is next', 'Arm CHI-E/F/G compatible and ready for CXL, UALink and CHI C2C.', 'WeaveIP', 'products.html#weaveip'),
          ('Every protocol over UCIe', 'D2D IP carries every protocol over one UCIe link between chiplets.', 'D2D IP', 'products.html#d2d-ip'),
          ('Explore before RTL', 'AI-assisted FabricStudio models protocols and topologies with your traffic before you commit.', 'FabricStudio', 'products.html#fabricstudio')],
    sources=[('UALink Consortium Releases the Ultra Accelerator Link 200G 1.0 Specification', 'UALink Consortium, Apr 2025',
              'https://www.businesswire.com/news/home/20250408050548/en/UALink-Consortium-Releases-the-Ultra-Accelerator-Link-200G-1.0-Specification'),
             ('PCI-SIG releases the PCIe 7.0 specification', 'PCI-SIG, Jun 2025', 'https://www.businesswire.com/news/home/20250611299049/en'),
             ('UEC Launches Specification 1.0, Transforming Ethernet for AI and HPC at Scale', 'Linux Foundation, Jun 2025', 'https://www.linuxfoundation.org/press/uec-launches-spec-1.0'),
             ('UCIe Consortium Introduces the 3.0 Specification', 'UCIe Consortium, Aug 2025', 'https://www.businesswire.com/news/home/20250805909613/en'),
             ('CXL 4.0 specification release', 'CXL Consortium, Nov 2025', 'https://computeexpresslink.org/wp-content/uploads/2025/11/CXL_4.0-Specification-Release_FINAL_Website-Copy.pdf'),
             ('UALink 2.0 specifications release', 'UALink Consortium, Apr 2026', 'https://www.businesswire.com/news/home/20260407620696/en/'),
             ('UCIe Consortium Tackles the Memory Wall with New 4.0 Chiplet Spec', 'HPCwire, Nov 2026',
              'https://www.hpcwire.com/2026/11/12/ucie-consortium-tackles-the-memory-wall-with-new-4-0-chiplet-spec/'),
             ('JEDEC publishes the HBM4 standard', 'JEDEC, Apr 2025', 'https://www.businesswire.com/news/home/20250416843598/en'),
             ('Confusion Grows With More Interconnect Options And Tradeoffs', 'Semiconductor Engineering, May 2026',
              'https://semiengineering.com/confusion-grows-with-more-interconnect-options-and-tradeoffs/'),
             ('Design Complexity in the Golden Age of Semiconductors', 'Semiconductor Engineering',
              'https://semiengineering.com/design-complexity-in-the-golden-age-of-semiconductors'),
             ('UCI Express Cranks Up Chiplet Interconnect Speeds', 'The Next Platform, Aug 2025',
              'https://www.nextplatform.com/connect/2025/08/08/uci-express-cranks-up-chiplet-interconnect-speeds/1658920'),
             ('Ethernet Standards for Scale-Up AI: An Overview of ESUN, SUE, and UALink', 'Synopsys', 'https://www.synopsys.com/articles/ethernet-standards-scale-up-ai.html'),
             ('AMBA AXI Protocol Specification, Issue L', 'Arm, Aug 2025', 'https://documentation-service.arm.com/static/68b03beb01ae952d9559f9eb'),
             ('AMBA CHI Architecture Specification, Issue H', 'Arm, Sept 2025', 'https://support.arm.com/documentation/ihi0050/h'),
             ('Scaling and future-proofing chiplets with AMBA CHI C2C property negotiation (Issue B)', 'Arm, Jul 2026',
              'https://www.design-reuse.com/blog/56380-from-complexity-to-simplicity-scaling-and-future-proofing-chiplets-with-amba-chi-c2c-property-negotiation/'),
             ('Scale Up Ethernet (SUE) Specification 1.0.0', 'Open Compute Project, Sept 2025', 'https://www.opencompute.org/documents/ocp-sue-spec-final-pdf-1/'),
             ('The OCP ESUN 1.0 Specification has been released', 'Open Compute Project, Mar 2026', 'https://www.opencompute.org/news/the-ocp-esun-10-specification-has-been-released/'),
             ('Scale-Up Ethernet Transport (SUE-T) Base Specification 1.0.0', 'Open Compute Project, Oct 2026',
              'https://www.opencompute.org/wp-content/uploads/2026/10/Scale-Up-Ethernet-Transport-SUE-T-Base-Specification-v1.0.0.pdf'),
             ('Ultra Ethernet specification history (1.0 to 1.1)', 'Ultra Ethernet Consortium', 'https://ultraethernet.org/specification-history/'),
             ('NVIDIA Unveils NVLink Fusion for Industry to Build Semi-Custom AI Infrastructure', 'NVIDIA, May 2025',
              'https://nvidianews.nvidia.com/news/nvidia-nvlink-fusion-semi-custom-ai-infrastructure-partner-ecosystem'),
             ('Inside the NVIDIA Vera Rubin Platform: Six New Chips, One AI Supercomputer', 'NVIDIA Technical Blog, Jan 2026',
              'https://developer.nvidia.com/blog/inside-the-nvidia-rubin-platform-six-new-chips-one-ai-supercomputer/'),
             ('IEEE Approves 1.6 Tbps Ethernet Standard', 'TechRepublic, Dec 2026', 'https://www.techrepublic.com/article/news-ieee-1-6-tbps-ethernet-standard/')],
    disclaimer=DISCLAIMER,
    cta_h2='Bring your protocols. <span class="grad">We\'ll bring the fabric.</span>',
    cta_lead='Tell us which standards your design must carry today and tomorrow. Our architects will show you one fabric for all of them.',
)

PAGES['silicon-time-to-market'] = dict(
    title='Silicon Time to Market: Industry Data | Baya Systems',
    desc='AI silicon now ships on a yearly clock. NVIDIA, AMD and hyperscaler roadmaps, shrinking design cycles and the cost of being late: the data behind chip time to market.',
    card=('Silicon time to market', 'AI silicon now ships every year; design cycles have to keep up.'),
    eyebrow='Industry data · Time to market',
    h1='Silicon now runs<br><span class="grad">on a yearly clock.</span>',
    lead='The leaders in AI silicon have moved to annual product cadences, and some teams now aim for nine months. Traditional design cycles '
         'of two to three years no longer fit. Here are the roadmaps, the design-cycle data and the cost of being late.',
    kpis=[('1 year', 'NVIDIA\'s stated product rhythm for data-center AI'), ('12 months', 'AI processor refresh cycle, down from 18–24'),
          ('9 months', 'the shortest product cycles now, in some cases'), ('33%', 'of after-tax profit lost when a product ships six months late')],
    data_h2='Every leader is<br><span class="grad">on an annual cadence.</span>',
    data_lead='NVIDIA set a one-year rhythm in 2024, AMD followed with an annual Instinct roadmap, and hyperscalers now ship custom '
              'accelerators generation after generation. Some product cycles have fallen to nine months.',
    charts=table('Announced AI silicon cadences', 'Company roadmaps and launches',
                 ['Company', 'Cadence', 'Recent and planned generations'],
                 [['NVIDIA', 'One-year rhythm (Computex 2024)', 'Blackwell Ultra 2H 2025 · Vera Rubin 2026 · Rubin Ultra 2H 2027 · Feynman 2028'],
                  ['AMD', 'Annual Instinct roadmap', 'MI325X Q4 2024 · MI350 2025 · MI400 2026 · MI500 previewed for 2027'],
                  ['Google', 'TPU generation every ~12 months', 'TPU v5p Dec 2023 · Trillium May 2024 · Ironwood Apr 2025'],
                  ['AWS', 'Trainium generations', 'Trainium3 GA Dec 2025, its first 3 nm AI chip · Trainium4 previewed'],
                  ['Microsoft', 'Maia generations', 'Maia 100 2023 · Maia 200 (3 nm) Jan 2026 · Maia 300 in design'],
                  ['Meta', 'Target: six months or less', 'MTIA 300, 400, 450 and 500 announced for 2026-27'],
                  ['Apple', 'Every September', 'A18 2024 · A19 Sep 2025']],
                 'Sources: NVIDIA (Computex 2024, GTC 2025, CES 2026), AMD investor relations (Jun 2024, Jun 2025), Google, AWS, Microsoft and Meta announcements, MacRumors.')
           + bars('Chip design and product cycles', 'Months',
                  [('Traditional development cycle', 36, '24–36'), ('AI processor refresh, before', 24, '18–24'),
                   ('AI processor refresh, now', 12, '12'), ('Fastest product cycles, some cases', 9, '9')], 'months',
                  'Ranges shown at their upper bound.',
                  'Sources: Design &amp; Reuse, Jun 2025; Synopsys, Jun 2024; SEMI as reported by Taipei Times, Dec 2026.')
           + stack(stat('Schedules', '80%+', 'of IC projects run late, with an average schedule overrun of about 30%.', 'Source: McKinsey &amp; Company.')
           + stat('Talent', '1M+', 'additional skilled semiconductor workers needed worldwide by 2030. In the US alone, 67,000 new jobs risk going unfilled.',
                  'Sources: Deloitte; Semiconductor Industry Association, Jul 2023.')),
    why_h2='Faster cadences,<br><span class="grad">harder designs.</span>',
    why=[('AI sets the pace', 'Accelerator vendors refresh every year, and everyone competing with them or building on them has to match it.'),
         ('Custom silicon everywhere', 'Hyperscalers and system companies now design their own accelerators, generation after generation.'),
         ('Late costs more than over budget', 'A widely cited McKinsey study found six months late costs about 33% of after-tax profit, against 3.5% for a 50% overspend.'),
         ('Complexity keeps rising', 'More protocols, chiplets and IP blocks per design add work to every schedule.'),
         ('Not enough engineers', 'Demand for design and verification engineers far outpaces supply through 2030.'),
         ('Verification and respins', 'About three in four projects miss their schedule, and a respin adds months more.')],
    help_h2='Take months out<br><span class="grad">of every design step.</span>',
    help_lead='Baya\'s platform is built to cut design time without adding risk: software that goes from spec to verified fabric fast, '
              'and proven IP that you do not have to re-verify from scratch.',
    help=[('Spec-to-Fabric', 'Describe the fabric in plain language. AI-assisted FabricStudio produces a verified configuration.', 'Spec-to-Fabric', 'products.html#spec-to-fabric'),
          ('Minutes per iteration', 'WeaverPro takes you from spec to verified SoC with every step handed to the next.', 'WeaverPro', 'products.html#weaverpro'),
          ('Hardened, ready to place', 'WeaveIP delivered as a hardened fabric solution in your node and flow.', 'Hardened Fabric', 'products.html#hardened'),
          ('Derivatives in days', 'SystemStudio builds derivatives as deltas, not from scratch.', 'SystemStudio', 'products.html#systemstudio')],
    sources=[('\u2018Accelerate Everything,\u2019 NVIDIA CEO Says Ahead of COMPUTEX', 'NVIDIA Blog, Jun 2024', 'https://blogs.nvidia.com/blog/temp-computex-2024-jensen-huang/'),
             ('Nvidia announces new GPUs at GTC 2025, including Rubin', 'TechCrunch, Mar 2025', 'https://techcrunch.com/2025/03/18/nvidia-announces-new-gpus-at-gtc-2025-including-rubin'),
             ('Nvidia launches powerful new Rubin chip architecture', 'TechCrunch, Jan 2026', 'https://www.techcrunch.com/2026/01/05/nvidia-launches-powerful-new-rubin-chip-architecture/'),
             ('AMD Accelerates Pace of Data Center AI Innovation', 'AMD, Jun 2024', 'https://ir.amd.com/news-events/press-releases/detail/1201/amd-accelerates-pace-of-data-center-ai-innovation-and'),
             ('AMD Unveils Vision for an Open AI Ecosystem', 'AMD, Jun 2025', 'https://ir.amd.com/news-events/press-releases/detail/1255/amd-unveils-vision-for-an-open-ai-ecosystem-detailing-new-silicon-software-and-systems'),
             ('Expanding Meta\'s Custom Silicon to Power Our AI Workloads', 'Meta, Mar 2026', 'https://about.fb.com/news/2026/03/expanding-metas-custom-silicon-to-power-our-ai-workloads/'),
             ('Taipei Times: product cycles shrink to as short as nine months (SEMI)', 'Taipei Times, Dec 2026', 'https://www.taipeitimes.com/News/biz/archives/2026/12/16/2003869531'),
             ('AI chip design at DAC 2024', 'Synopsys, Jun 2024', 'https://synopsys.com/blogs/chip-design/ai-chip-design-dac-2024.html'),
             ('How chip startups are changing the way chips are designed', 'Design &amp; Reuse, Jun 2025', 'https://www.design-reuse.com/news/202528991-how-chip-startups-are-changing-the-way-chips-are-designed/'),
             ('How predictive analytics can boost product development', 'McKinsey &amp; Company', 'https://www.mckinsey.com/industries/high-tech/our-insights/how-predictive-analytics-can-boost-product-development'),
             ('The global semiconductor talent shortage', 'Deloitte', 'https://www.deloitte.com/us/en/Industries/tmt/articles/global-semiconductor-talent-shortage.html'),
             ('Firm Estimates a 2nm Chip Now Costs $725 Million to Design', 'Tom\'s Hardware', 'https://www.tomshardware.com/news/firm-estimates-a-2nm-chip-now-costs-dollar725-million-to-design')],
    disclaimer=DISCLAIMER,
    cta_h2='Ship on the <span class="grad">yearly clock.</span>',
    cta_lead='Tell us your next tape-out date. Our architects will show you how WeaverPro and WeaveIP take months out of the schedule.',
)
