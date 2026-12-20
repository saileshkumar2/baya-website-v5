"""change 18 (18 Dec 2026, user): content round from Sarmad Dahir's website feedback (17 Dec email).

  A  Broader markets: Infrastructure becomes "Networking & Telecom" (anchor #infrastructure kept, so old links and the
     /solutions/networking-infrastructure/ redirect still land on it), and a new segment: Graphics & Visual Computing
     (#graphics), six markets in all. Updated everywhere a market list appears: nav dropdown, footer, Home
     markets grid, the Markets page (hero, sub-nav, sections, meta description) and the Products segment table and rows.
  B  Stronger AI positioning: Baya as the enabler of next-generation AI architectures (moving data between compute,
     memory and accelerators), not an AI chip company. Home hero lead, a new Home section "AI runs on data movement",
     Markets > AI Acceleration lead, Technology hero lead.
  C  FabricStudio as an AI-assisted development environment (AI coding agents such as Claude Code in VS Code analyze a
     NoC configuration, find issues and propose fixes on FabricStudio's Python API).
  D  The Spec-to-Fabric workflow inside FabricStudio (specs, design docs and requirements in plain language -> AI with
     Baya skills -> FabricStudio Python -> verified NoC), with its own anchor #spec-to-fabric.

src/ stays the zip byte for byte: every edit here is an exact-match replacement that must match the expected number of
times, so a changed source fails loudly. Applied first in brand.build(), so the new copy goes through the same type, colour
and link passes as the zip's own. Styles for the new blocks: content.css. Switch: CONTENT in brand.py.
"""
import re

import os
import trends
import nochistory

SHELL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'technology.html')

ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'

# 24 px line icons in the zip's style (stroke by CSS: .feat .ico svg)
ICO = {
    'graphics': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12L4 7.5M12 12v9"/></svg>',
    'network': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21V11M8 21h8M7 7a7 7 0 0 1 10 0M9.5 9.5a3.5 3.5 0 0 1 5 0"/><circle cx="12" cy="11" r="1"/></svg>',
    'feed': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="8" width="8" height="8" rx="1.5"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/></svg>',
    'scale': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><path d="M10 6.5h4M10 17.5h4M6.5 10v4M17.5 10v4"/></svg>',
    'memory': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="7" width="18" height="10" rx="1.5"/><path d="M7 7v10M11 7v10M15 7v10M3 20h18M3 4h18"/></svg>',
    'spark': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/></svg>',
}


def rep(html, old, new, n=1, where=''):
    """Replace old by new; old must occur exactly n times (n=None: at least once, all replaced)."""
    c = html.count(old)
    if (n is None and c == 0) or (n is not None and c != n):
        raise SystemExit('content.py%s: expected %s match(es), found %d: %s' % (where, n or '>=1', c, old[:100]))
    return html.replace(old, new)


# ---------- A: markets, on every page (nav dropdown + footer) ----------
def nav_footer(html, page):
    w = ' [%s nav/footer]' % page
    # nav dropdown: new order Data Center, AI Acceleration, Graphics, Networking & Telecom, Automotive, IoT
    html = rep(html, '<a href="markets.html#ai-acceleration"><span class="mi">AI Acceleration</span></a>'
                     '<a href="markets.html#infrastructure"><span class="mi">Infrastructure</span></a>',
               '<a href="markets.html#ai-acceleration"><span class="mi">AI Acceleration</span></a>'
               '<a href="markets.html#graphics"><span class="mi">Graphics &amp; Visual Computing</span></a>'
               '<a href="markets.html#infrastructure"><span class="mi">Networking &amp; Telecom</span></a>', where=w)
    # footer Markets column (and the same links in the Markets sub-nav, handled in markets())
    foot = ('<h5>Markets</h5><a href="markets.html#data-center">Data Center</a><a href="markets.html#ai-acceleration">AI Acceleration</a>'
            '<a href="markets.html#infrastructure">Infrastructure</a><a href="markets.html#automotive">Automotive &amp; Physical AI</a>'
            '<a href="markets.html#iot">IoT &amp; Edge</a>')
    html = rep(html, foot, '<h5>Markets</h5>' + SUBNAV, where=w)
    # Technology dropdown: the industry-data pages behind the Home trend cards
    html = rep(html, '<a href="technology.html#reliability"><span class="mi">RAS, FuSa, security &amp; quality</span></a></div>',
               '<a href="technology.html#reliability"><span class="mi">RAS, FuSa, security &amp; quality</span></a>'
               '<h6 class="mega-sub">Industry data</h6>' + ''.join('<a href="%s.html"><span class="mi">%s</span></a>' % t for t in TRENDS) + '</div>', where=w)
    # The Baya Platform (19 Dec 2026, user): WeaveIP = best PPA + zero risk, WeaverPro = fastest TTM at AI speed
    html = rep(html, '<b style="font-family:var(--h);font-weight:600">Better together</b><p>WeaveIP delivers the best PPA, as soft IP or a hardened fabric solution. '
                     'WeaverPro delivers the fastest TTM, from spec to verified SoC.</p>',
               '<b style="font-family:var(--h);font-weight:600">The Baya Platform</b><p>WeaveIP delivers the best PPA with zero risk, as soft IP or a hardened '
               'fabric solution. WeaverPro delivers the fastest TTM at AI speed, from spec to verified SoC.</p>', where=w)
    html = rep(html, '<small>Silicon-proven system IP · best PPA</small>', '<small>Best PPA and zero risk</small>', where=w)
    html = rep(html, '<small>AI-first system software · fastest TTM</small>', '<small>Fastest TTM at AI speed</small>', where=w)
    # Products dropdown: FabricStudio's subline (C)
    html = rep(html, '<span class="mi">FabricStudio<small>Fabric architecture & design</small></span>',
               '<span class="mi">FabricStudio<small>AI-assisted fabric design</small></span>', where=w)
    return html


TRENDS = [('interconnect-complexity', 'Protocol complexity'), ('silicon-time-to-market', 'Silicon time to market'),
          ('first-silicon-success', 'First-silicon success')]
MARKETS = [('data-center', 'Data Center'), ('ai-acceleration', 'AI Acceleration'), ('graphics', 'Graphics &amp; Visual Computing'),
           ('infrastructure', 'Networking &amp; Telecom'), ('automotive', 'Automotive &amp; Physical AI'),
           ('iot', 'IoT &amp; Edge')]
LINKS = ''.join('<a href="markets.html#%s">%s</a>' % m for m in MARKETS)
# the sticky sub-nav holds six items on one line at desktop: short labels there (the sections carry the full names)
SHORT = {'graphics': 'Graphics', 'automotive': 'Automotive &amp; Physical AI'}
SUBNAV = ''.join('<a href="markets.html#%s">%s</a>' % (i, SHORT.get(i, n)) for i, n in MARKETS)


# ---------- A + B: Home ----------
# Home "Protocol complexity" card: the 17 releases of the interconnect-complexity page, grouped by family
PROTOCOL_CHIPS = ['AMBA AXI-L', 'CHI-H', 'CHI C2C-B', 'UCIe 3.0 · 4.0', 'PCIe 7.0', 'CXL 4.0', 'UALink 1.0 · 2.0',
                  'Ultra Ethernet 1.0 · 1.1', 'SUE · SUE-T', 'ESUN 1.0', 'IEEE 802.3dj', 'NVLink Fusion · 6', '+ custom']
HOME_CARD = ('<a href="markets.html#{id}" class="card prod rv {d}" style="padding:24px"><div class="feat" style="padding:0;overflow:visible">'
             '<div class="ico" style="margin-bottom:10px">{ico}</div></div><h3 style="font-size:18px">{name}</h3>'
             '<p style="font-size:13.5px">{text}</p></a>')

AI_CARD = ('<a href="{href}" class="cell rv {d}"><span class="cell-n">{n}</span><span class="cell-ico">{ico}</span><h3>{h}</h3><p>{p}</p>'
           '<span class="link">{link}</span></a>')

HOME_AI = ('<section id="ai" class="ai-band" style="padding-top:30px"><div class="wrap">\n'
           '  <div class="split-head"><div class="sh-l"><div class="eyebrow rv">Enabling next-generation AI</div>'
           '<h2 class="rv d1">AI runs on<br><span class="grad">data movement.</span></h2></div>'
           '<div class="sh-r"><p class="lead rv d2">Every AI system, from training clusters to the edge, is limited by how fast data moves between '
           'compute, memory and accelerators. Baya doesn\'t build AI chips. We build the fabric IP and AI-first software that let them '
           'run at full utilization.</p><a class="btn btn-ghost rv d3" href="markets.html#ai-acceleration">AI acceleration</a></div></div>\n'
           '  <div class="cell-grid card mt">'
           + AI_CARD.format(href='products.html#chiffon-ai', d='d0', n='01', ico=ICO['feed'], h='Keep accelerators fed',
                            p='Hardware multicast, deep virtual channels and weighted QoS sustain bandwidth through bursty collectives.', link='Chiffon-AI')
           + AI_CARD.format(href='products.html#neurascale', d='d1', n='02', ico=ICO['scale'], h='Scale up and out',
                            p='Non-blocking switching from 100 Tb/s to 1.6 Pb/s for scale-up pods and AI factories.', link='NeuraScale')
           + AI_CARD.format(href='products.html#cashmere', d='d2', n='03', ico=ICO['memory'], h='Close the memory gap',
                            p='Multi-level coherency and workload-driven cache design bring data closer to compute.', link='Cashmere')
           + AI_CARD.format(href='products.html#spec-to-fabric', d='d3', n='04', ico=ICO['spark'], h='Design with AI',
                            p='AI-assisted FabricStudio turns specs and requirements into verified fabric configurations.', link='Spec-to-Fabric')
           + '</div>\n'
           '  <div class="ai-std rv"><span class="tag">Built for AI interconnect standards</span><span class="chip">AXI</span><span class="chip">CHI</span>'
           '<span class="chip">CXL</span><span class="chip">UCIe</span><span class="chip">UALink</span><span class="chip">CHI C2C</span>'
           '<span class="chip">+ custom</span></div>\n'
           '</div></section>\n\n')


ASSURE = ('<div class="assure rv"><span class="tag">Why you can depend on it</span><ul>'
          '<li>Proven on customer silicon and test chips</li><li>Validated across emulation platforms</li><li>Key algorithms formally verified</li>'
          '<li>Generations of interconnect expertise</li><li>Experts with you from concept to tape-out</li>'
          '<li>ISO 9001 certified · ISO 26262 development</li></ul></div>')


# Why Baya, closing band: AI is the interface and the accelerator, never the engine (19 Dec 2026, user)
AI_LAYER = ('<div class="ai-layer mt-s">'
            '<div class="ai-layer-head rv"><div><h3>AI layer for accelerated<br><span class="grad">design and integration.</span></h3></div>'
            '<p>An AI layer runs across the Baya Platform: from a specification to a verified fabric in FabricStudio, then through '
            'integration with every system IP in AI-native SystemStudio, on Baya\'s proven fabric technology.</p></div>'
            '<div class="cell-grid card rv">'
            '<a class="cell" href="products.html#spec-to-fabric"><span class="cell-n">01</span><div class="cell-ico">' + ICO['spark'] + '</div>'
            '<h3>Spec to Python</h3><p>Describe your system in plain language. AI assistants, guided by Baya skills, write the FabricStudio Python.</p>'
            '<span class="link">Spec-to-Fabric</span></a>'
            '<a class="cell" href="products.html#fabricstudio"><span class="cell-n">02</span><div class="cell-ico">' + ICO['scale'] + '</div>'
            '<h3>Python to verified design</h3><p>FabricStudio\'s proven engines elaborate, check deadlock freedom and simulate every result. You review each step.</p>'
            '<span class="link">FabricStudio</span></a>'
            '<a class="cell" href="products.html#systemstudio"><span class="cell-n">03</span><div class="cell-ico">' + ICO['feed'] + '</div>'
            '<h3>Verified design to SoC integration</h3><p>AI-native SystemStudio integrates the fabric IP with all your system IP, through '
            'simulation, physical design, verification, system verification, emulation and signoff.</p>'
            '<span class="link">SystemStudio</span></a>'
            '</div></div>')


def home(html):
    w = ' [index]'
    # The Baya Platform (was "Two pillars, one platform")
    html = rep(html, '<div class="eyebrow rv">Two pillars, one platform</div><h2 class="rv d1">WeaveIP for the best PPA.<br><span class="grad">WeaverPro for the fastest TTM.</span></h2>'
                     '<p class="lead rv d2">Silicon-proven fabric IP optimized for your workload, floorplan and node. AI-first software that takes you from spec to verified SoC in a fraction of the time. Use either, or both together.</p>',
               '<div class="eyebrow rv">The Baya Platform</div><h2 class="rv d1">WeaveIP for best PPA and zero risk.<br><span class="grad">WeaverPro for fastest TTM at AI speed.</span></h2>'
               '<p class="lead rv d2">Silicon-proven, formally verified fabric IP optimized for your workload, floorplan and node. System software with an AI layer '
               'that takes you from spec to verified SoC in a fraction of the time. Use either, or both together.</p>', where=w)
    html = rep(html, '<span class="pillar-badge ppa">Best PPA</span>', '<span class="pillar-badge ppa">Best PPA · Zero risk</span>', where=w)
    html = rep(html, '<span class="pillar-badge ttm">Fastest TTM</span>', '<span class="pillar-badge ttm">Fastest TTM · AI speed</span>', where=w)
    html = rep(html, '<h2 class="rv">Fastest TTM. Best PPA. <span class="grad">Reduced risk.</span></h2>',
               '<h2 class="rv">Fastest TTM. Best PPA.<br class="mbr"> <span class="grad">Zero risk.</span></h2>', where=w)
    # 30-second story: the film is about what Baya brings (problem, Baya, unify, scale, software, hardened IP, outcomes)
    html = rep(html, '<h2 class="rv d1">Data movement decides<br><span class="grad">what your silicon can do.</span></h2>',
               '<h2 class="rv d1">What Baya brings<br><span class="grad">to your silicon.</span></h2>', where=w)
    # NeuraScale band between Products and Markets removed (19 Dec 2026, user): no single product is singled out on Home
    a = html.index('<section style="padding-top:20px"><div class="wrap"><a href="products.html#neurascale" class="card rv"')
    b = html.index('</section>', a) + len('</section>')
    html = html[:a] + html[b:].lstrip('\n')
    # B: hero lead
    html = rep(html, 'Silicon-proven fabric IP and AI-first system software that take SoC and chiplet connectivity from concept to design to deployment.</p>',
               # r26 (site owner): one crisp claim; "every silicon" is in the h1 and support is in the technology strip
               'Silicon-proven fabric IP and AI-first system software that connect compute, memory and accelerators '
               'in any SoC or chiplet design.</p>', where=w)
    # E: Why Baya (vision, 19 Dec 2026): proven fabric for efficient, scalable data connectivity; generations of interconnect
    # expertise; proven on customer silicon, test chips and emulation, key algorithms formally verified; experts concept to tape-out
    html = rep(html, '<div class="center"><div class="eyebrow rv">Why Baya</div><h2 class="rv d1">One focus: connectivity.<br><span class="grad">End to end.</span></h2></div>',
               '<div class="center"><div class="eyebrow rv">Why Baya</div><h2 class="rv d1">Deep technology<br><span class="grad">you can depend on.</span></h2>'
               '<p class="lead rv d2" style="margin:22px auto 0;max-width:880px">Proven fabric solutions for the most efficient, scalable data connectivity, '
               'with deep, proprietary interconnect know-how built in by a team behind many generations of successful interconnects. Proven on '
               'customer silicon, test chips and emulation, every key algorithm formally verified, and backed by passionate experts from concept to tape-out.</p></div>', where=w)
    html = rep(html, '<h3>Fastest time to market</h3><p>Software-driven design and AI-first integration, with WeaveIP delivered as a hardened fabric solution.</p>',
               '<h3>Fastest time to market</h3><p>Software-driven design with an AI layer on top, and WeaveIP delivered as a hardened fabric solution.</p>', where=w)
    html = rep(html, '<h3>Reduced risk</h3><p>Proven in multiple tape-outs and test chips, and emulated with every customer design. Correct by construction and deadlock-free.</p></div></div></div>',
               '<h3>Proven, not promised</h3><p>Proven on customer silicon and test chips and across emulation platforms. Every key algorithm is '
               'formally verified, and the fabric is deadlock-free by construction.</p></div></div></div>' + ASSURE + AI_LAYER, where=w)
    # B: the AI section follows Why Baya, then the two pillars
    # (19 Dec 2026, user) no separate AI section: the AI angle lives inside Why Baya as an acceleration layer (AI_LAYER)
    # F: the trend cards, corrected to what the sources support (research 18 Dec, qa/TRENDS-SOURCES.md)
    # Protocol complexity (19 Dec 2026, user): every release named precisely; count and list in trends.py, sources there
    html = rep(html, '<span class="tag">Complexity</span>', '<span class="tag">Protocol complexity</span>', where=w)
    html = rep(html, '<h3>8 new interconnect specs in 11 months</h3>', '<h3>17 protocol releases in 20 months</h3>', where=w)
    html = rep(html, '<span class="chip" style="--i:0">AXI</span><span class="chip" style="--i:1">CHI</span><span class="chip" style="--i:2">PCIe 7</span>'
                     '<span class="chip" style="--i:3">CXL 4</span><span class="chip" style="--i:4">UCIe 3</span><span class="chip" style="--i:5">UALink</span>'
                     '<span class="chip" style="--i:6">Ultra Ethernet</span><span class="chip" style="--i:7">+ custom</span>',
               ''.join('<span class="chip proto" style="--i:%d">%s</span>' % (i, c) for i, c in enumerate(PROTOCOL_CHIPS)), where=w)
    html = rep(html, '<p class="src">More protocols and features, all connected correctly in one system. PCIe bandwidth doubles every 3 years; UCIe ships a new version yearly.</p>',
               '<p class="src">April 2025 to December 2026, open standards and NVLink. Every one must connect correctly in one system, '
               'and PCIe bandwidth doubles about every 3 years.</p>', where=w)
    html = rep(html, '<div class="t">What the market now expects</div>', '<div class="t">Fastest product cycles now, in some cases</div>', where=w)
    html = rep(html, '<p class="src">Every month saved in design is a month earlier in market.</p>',
               '<p class="src">Every month saved in design is a month earlier in market. Sources: SEMI, Dec 2026; Design &amp; Reuse.</p>', where=w)
    # E: the problem section's three trend cards link to their data pages (change 18 trend pages)
    for tag, slug in (('Protocol complexity', 'interconnect-complexity'), ('Time to market', 'silicon-time-to-market'), ('Risk', 'first-silicon-success')):
        a = html.index('<span class="tag">%s</span>' % tag); b = html.index('<p class="src">', a); c = html.index('</p>', b) + 4
        html = html[:c] + '<a class="link trend-link" href="%s.html">See the data</a>' % slug + html[c:]
    html = rep(html, 'WeaverPro + WeaveIP: the connectivity platform for every system, at every design step. Tell us what you\'re building.',
               'WeaverPro + WeaveIP: the connectivity platform for every system, at every design step, with our experts beside you from concept to tape-out. '
               'Tell us what you\'re building.', where=w)
    # C: Two pillars, FabricStudio card
    html = rep(html, '<p style="font-size:13.5px">Spec to WeaveIP, deadlock-free.</p>',
               '<p style="font-size:13.5px">AI-assisted, spec to deadlock-free WeaveIP.</p>', where=w)
    # A: markets grid. Lead names the breadth; six equal cards in three pairs (IoT drops its full-width row).
    html = rep(html, '<p class="lead rv d2">The same silicon-proven transport scales from the lowest-power edge SoC to rack-scale AI switching.</p>',
               '<p class="lead rv d2">The same silicon-proven transport scales from rack-scale AI switching to GPUs, telecom networks, '
               'vehicles and the lowest-power edge SoC.</p>', where=w)
    html = rep(html, '<a href="markets.html#infrastructure" class="card prod rv d2" style="padding:24px">',
               HOME_CARD.format(id='graphics', d='d2', ico=ICO['graphics'], name='Graphics &amp; Visual Computing',
                                text='GPUs, chiplet graphics and XR, fed on time.')
               + '<a href="markets.html#infrastructure" class="card prod rv d1" style="padding:24px">', where=w)
    html = rep(html, '<h3 style="font-size:18px">Infrastructure</h3><p style="font-size:13.5px">Networking, 5G and packet processing.</p></a>'
                     '<a href="markets.html#automotive" class="card prod rv d0" style="padding:24px">',
               '<h3 style="font-size:18px">Networking &amp; Telecom</h3><p style="font-size:13.5px">5G and 6G, switching, SmartNICs and packet processing.</p></a>'
               '<a href="markets.html#automotive" class="card prod rv d0" style="padding:24px">', where=w)
    html = rep(html, '<a href="markets.html#iot" class="card prod rv" style="padding:24px;grid-column:1/-1;flex-direction:row;align-items:center;gap:18px">'
                     '<div class="feat" style="padding:0;overflow:visible"><div class="ico" style="margin:0">',
               '<a href="markets.html#iot" class="card prod rv d1" style="padding:24px">'
               '<div class="feat" style="padding:0;overflow:visible"><div class="ico" style="margin-bottom:10px">', where=w)
    html = rep(html, '<div><h3 style="font-size:18px">IoT &amp; Edge</h3><p style="font-size:13.5px">Lowest power and area for intelligent devices.</p></div></a>',
               '<h3 style="font-size:18px">IoT &amp; Edge</h3><p style="font-size:13.5px">Lowest power and area for intelligent devices.</p></a>', where=w)
    return html


# ---------- A + B: Markets page ----------
def card_for(html, product, tag):
    """The zip's own 'Recommended products' card for a product (emblem SVG included), with its SVG ids made unique."""
    m = re.search(r'<a href="products\.html#%s" class="card hov".*?</a>' % re.escape(product), html, re.S)
    if not m:
        raise SystemExit('content.py [markets]: no recommended card for ' + product)
    return re.sub(r'\b(id="|url\(#|href="#)([\w-]+)', lambda q: q.group(1) + q.group(2) + '-' + tag, m.group(0))


WEAVERPRO_TOOLS = (('ic-fabric', 'Fabric', 'Studio'), ('ic-cache', 'Cache', 'Studio'), ('ic-system', 'System', 'Studio'))


def weaverpro_card(html, tag):
    """One card for the WeaverPro suite: FabricStudio's emblem, the WeaverPro wordmark and its three studios."""
    c = card_for(html, 'fabricstudio', tag + '-wp')
    head, body = c.split('<div><span class="lockup sm">', 1)
    head = head.replace('href="products.html#fabricstudio"', 'href="products.html#weaverpro"')
    tools = ''.join('<span class="lockup sm"><img src="assets/img/%s.webp" alt=""><span class="nm"><b>%s</b><span>%s</span></span></span>' % t
                    for t in WEAVERPRO_TOOLS)
    return (head + '<div><img class="wp-mark" src="assets/img/weaverpro.webp" alt="WeaverPro" width="700" height="117">'
            '<div class="wp-tools">' + tools + '</div></div></a>')


# The Markets page, redone clean: per market a headline, one short lead, three points and the products that fit.
# No chips, no six-point grids, no generic "benefits across every market" band.
MARKET_PAGE = [
    ('data-center', 'blue', 'Data Center', 'The fabric behind<br><span class="grad">the AI data center.</span>',
     "When CPUs, GPUs, memory and networking can't move data fast enough, expensive compute sits idle. "
     'Baya keeps it busy, from a server SoC to rack-scale AI.',
     [('Scale up and out', 'non-blocking switching from one chiplet to the rack.'),
      ('Coherent at scale', 'multi-level coherency across CPUs and accelerators.'),
      ('Predictable under load', 'QoS and congestion isolation bound tail latency.')],
     ['cashmere', 'calico', 'neurascale']),
    ('ai-acceleration', 'violet', 'AI Acceleration', 'Moving data<br><span class="grad">at the speed of AI.</span>',
     'Utilization, not peak FLOPS, sets AI performance, and utilization depends on moving data. '
     "Baya doesn't build AI chips: we remove the connectivity bottlenecks inside them.",
     [('Built for AI traffic', 'custom protocols, hardware multicast and deep virtual channels.'),
      ('Memory kept fed', 'channels from 8 to 2048 bits between compute, caches and HBM.'),
      ('Chiplet-ready', 'every protocol across dies over one UCIe link.')],
     ['chiffon-ai', 'neurascale', 'd2d-ip']),
    ('graphics', 'sky', 'Graphics &amp; Visual Computing', 'Every pixel,<br><span class="grad">fed on time.</span>',
     'GPUs and visual-computing SoCs stream textures, geometry and frames between shader cores, caches and memory. '
     'The fabric decides sustained frame rate and power.',
     [('Sustained bandwidth', 'shader cores and caches fed from high-bandwidth memory.'),
      ('Coherent CPU-GPU memory', 'for unified-memory graphics and compute.'),
      ('Real-time QoS', 'display and frame deadlines kept while compute runs.')],
     ['calico', 'cashmere', 'weaverpro']),
    ('infrastructure', 'cyan', 'Networking &amp; Telecom', 'Predictable latency,<br><span class="grad">packet after packet.</span>',
     'From 5G and 6G radio access to switches, SmartNICs and the core, network silicon must move huge volumes of data '
     'within tight power, latency and thermal budgets.',
     [('Line-rate bandwidth', 'high-radix switching that scales across dies.'),
      ('Deterministic latency', 'built-in QoS and congestion isolation.'),
      ('Lower power per bit', 'one shared transport and fewer hops.')],
     ['calico', 'neurascale', 'cashmere']),
    ('automotive', 'teal', 'Automotive &amp; Physical AI', 'Deterministic compute<br><span class="grad">for vehicles and robots.</span>',
     'Software-defined vehicles and robots centralize compute, AI perception and sensors. '
     'Data movement now governs responsiveness and safety.',
     [('Functional safety', 'ISO 26262 certified, with the safety-case evidence to match.'),
      ('Mixed criticality', 'isolated channels keep safety-critical traffic deterministic.'),
      ('Zonal to central', 'one fabric from zonal controllers to central compute.')],
     ['calico', 'cashmere', 'weaverpro']),
    ('iot', 'amber', 'IoT &amp; Edge', 'Big intelligence.<br><span class="grad">Tiny power budget.</span>',
     'Industrial, gateway and consumer devices process data near its source, in tight power, area and cost budgets. '
     'The same transport that scales up also scales down.',
     [('Power and area first', 'right-sized fabrics for constrained devices.'),
      ('Heterogeneous compute', 'CPUs, DSPs, NPUs and MCUs on one fabric.'),
      ('Real-time control', 'weighted QoS for deterministic loops.')],
     ['calico', 'cashmere', 'weaverpro']),
]


def market_sections(html):
    icons = {i: (ICO[i] if i in ICO else re.search(
        r'<section id="%s" class="psec".*?<div class="ico" style="width:54px;height:54px">(.*?)</div></div>' % i, html, re.S).group(1))
        for i, *_ in MARKET_PAGE}
    out = []
    for k, (id_, pc, kind, h2, lead, pts, prods) in enumerate(MARKET_PAGE):
        cards = ''.join(weaverpro_card(html, id_) if p == 'weaverpro' else card_for(html, p, id_) for p in prods)
        out.append(
            '<section id="%s" class="psec mk" style="--pc:var(--%s);--acc:var(--%s)"><div class="wrap">\n'
            '  <div class="phead%s">\n'
            '    <div><div class="feat rv" style="padding:0;overflow:visible"><div class="ico" style="width:54px;height:54px">%s</div></div>'
            '<span class="pkind rv">%s</span><h2 class="rv d1">%s</h2><p class="lead rv d2">%s</p>\n'
            '      <ul class="mk-pts rv d3">%s</ul></div>\n'
            '    <div class="mk-prods rv d2"><span class="tag">Recommended products</span>%s</div>\n'
            '  </div>\n</div></section>\n' % (
                id_, pc, pc, ' rev' if k % 2 else '', icons[id_], kind, h2, lead,
                ''.join('<li><b>%s</b> %s</li>' % (h if h.endswith('.') else h + ':', t) for h, t in pts), cards))
    return ''.join(out)


def markets(html):
    w = ' [markets]'
    html = rep(html, '<meta name="description" content="Baya Systems fabric IP and design software for data center, AI acceleration, infrastructure, automotive and physical AI, and IoT.">',
               '<meta name="description" content="Baya Systems fabric IP and AI-first design software for data center, AI acceleration, graphics, '
               'networking and telecom, automotive and physical AI, and IoT and edge.">', where=w)
    html = rep(html, 'becomes the defining design problem. Silicon-proven fabric IP and AI-first design software for every segment.</p>',
               'becomes the defining design problem. Silicon-proven fabric IP and AI-first design software for every segment, '
               'from the AI data center and telecom networks to vehicles and the edge.</p>', where=w)
    old = ('<a href="markets.html#data-center">Data Center</a><a href="markets.html#ai-acceleration">AI Acceleration</a>'
           '<a href="markets.html#infrastructure">Infrastructure</a><a href="markets.html#automotive">Automotive &amp; Physical AI</a>'
           '<a href="markets.html#iot">IoT &amp; Edge</a>')
    html = rep(html, '<span class="lbl">Markets</span>' + old, '<span class="lbl">Markets</span>' + SUBNAV, where=w)
    # every market section and the "Benefits across every market" band are replaced by the clean sections
    i = html.index('<section id="data-center" class="psec"')
    j = html.index('<section class="cta-band">')
    assert html[i:j].count('Benefits across every market') == 1, 'markets: benefits band moved'
    return html[:i] + market_sections(html) + html[j:]


# ---------- A + C + D: Products page ----------
SEG = {  # fabric -> Graphics entry for the segment table and rows
    'calico': 'High-bandwidth frame and texture traffic',
    'cashmere': 'Coherent CPU-GPU memory',
    'chiffon-ai': 'Multicast to shader cores',
    'neurascale': 'Multi-die GPU switching',
}

S2F = ('<div id="spec-to-fabric" class="s2f card pad rv">'
       '<div class="s2f-head"><div><span class="tag">New workflow · AI-assisted</span>'
       '<h3 class="t-h3">Spec-to-Fabric</h3>'
       '<p>Go from specifications, design documents and requirements to a verified NoC configuration in plain language. '
       'An AI coding agent such as Claude Code, guided by Baya skills, writes the FabricStudio Python for you. FabricStudio checks and '
       'simulates every result, and you review each step.</p></div>'
       '<ul class="ticks"><li><span><b>Baya skills</b> point the agent to reference designs and documentation</span></li>'
       '<li>The agent asks for what is missing when requirements are incomplete</li>'
       '<li>Every design follows Baya\'s recommended design practices</li></ul></div>'
       '<ol class="s2f-steps">'
       '<li><b>01</b><h4>Describe</h4><p>Share specs, design docs and requirements, or just describe the system in a prompt.</p></li>'
       '<li><b>02</b><h4>Clarify</h4><p>The agent asks for what is missing: bandwidth targets, protocols, clocks, floorplan.</p></li>'
       '<li><b>03</b><h4>Generate</h4><p>Baya skills guide it to FabricStudio Python built from reference designs and best practices.</p></li>'
       '<li><b>04</b><h4>Verify</h4><p>FabricStudio elaborates, checks deadlock freedom and simulates. Ask the agent to diagnose and fix.</p></li>'
       '<li><b>05</b><h4>Deploy</h4><p>Generate WeaveIP: RTL, SystemC, DEF and integration collateral, as before.</p></li></ol>'
       '<p class="src">Spec-to-Fabric extends FabricStudio\'s Python API and its AI integration available today. Baya skills roll out in phased releases.</p>'
       '</div>')

AI_WINDOW = ('<div class="card window rv"><div class="wbar"><i></i><i></i><i></i><span>VS Code · Claude Code · FabricStudio</span></div>'
             '<div class="code chat" data-type><span class="c">❯ Check Example_Cashmere_8core.py: 8 CHI-E cores at 2 GHz, 4 MB shared cache. Find issues and fix them.</span>\n\n'
             '<span class="k">●</span> Elaborated the fabric · deadlock-free ✓\n'
             '<span class="k">●</span> Static analysis: home agent ha is the bottleneck. <span class="s">64 contexts limit 8 cores below the 2 GHz target.</span>\n'
             '<span class="k">●</span> Proposed fix, following the Cashmere reference design:\n\n'
             'ha = fsl.<span class="f">define_home_agent</span>(\n'
             '  name=<span class="s">"ha"</span>,\n'
             '  size=(<span class="n">2</span>, <span class="n">2</span>),\n'
             '  cache_capacity=<span class="n">4</span>*fsl.MB,\n'
             '  cache_associativity=<span class="n">8</span>,\n'
             '  directory_capacity=<span class="n">1</span>*fsl.MB,\n'
             '  num_contexts=<span class="n">128</span>)\n\n'
             '<span class="c"># ✓ re-simulated · target bandwidth met · apply? (y/n)</span></div></div>')


def products(html):
    w = ' [products]'
    # The Baya Platform (was "Two pillars. One connectivity platform.")
    html = rep(html, '<h1 class="rv d1">Two pillars.<br><span class="grad">One connectivity platform.</span></h1><p class="lead rv d2">WeaveIP delivers the best PPA: '
                     'silicon-proven system IP. WeaverPro delivers the fastest TTM: AI-first system software. Use either on its own, or both, from concept to silicon.</p>',
               '<h1 class="rv d1">The Baya Platform.<br><span class="grad">Best PPA. Fastest TTM.</span></h1><p class="lead rv d2">WeaveIP delivers the best PPA with zero risk: '
               'silicon-proven, formally verified system IP. WeaverPro delivers the fastest TTM at AI speed: system software with an AI layer, from spec to verified SoC. '
               'Use either on its own, or both, from concept to silicon.</p>', where=w)
    html = rep(html, '<div class="eyebrow rv">System IP · best PPA</div>', '<div class="eyebrow rv">System IP · best PPA, zero risk</div>', where=w)
    html = rep(html, '<div class="eyebrow rv">System software · fastest TTM</div>', '<div class="eyebrow rv">System software · fastest TTM at AI speed</div>', where=w)
    # A: segment table: Infrastructure -> Networking & telecom; Graphics column
    html = rep(html, '<table class="spec fam" style="min-width:880px"><thead><tr><th>Fabric</th><th>Datacenter</th><th>AI acceleration</th>'
                     '<th>Infrastructure</th><th>Automotive</th><th>Edge IoT</th></tr></thead>',
               '<table class="spec fam" style="min-width:1030px"><thead><tr><th>Fabric</th><th>Datacenter</th><th>AI acceleration</th>'
               '<th>Graphics</th><th>Networking &amp; telecom</th><th>Automotive</th><th>Edge IoT</th></tr></thead>', where=w)
    a = html.index('<table class="spec fam"'); b = html.index('</table>', a)
    table = html[a:b]

    def row(m):
        cells = re.findall(r'<td>(.*?)</td>', m.group(2))
        g = SEG[m.group(1)]
        assert len(cells) == 5, 'segment row changed in src: ' + m.group(1)
        return m.group(0).replace(m.group(2), ''.join('<td>%s</td>' % c for c in cells[:2] + [g] + cells[2:]))
    table, n = re.subn(r'<tr><td><a href="products\.html#([a-z-]+)">.*?</div></td>((?:<td>.*?</td>){5})</tr>', row, table, flags=re.S)
    assert n == 4, 'content.py [products]: segment table rows: %d' % n
    html = html[:a] + table + html[b:]
    # A: the per-fabric segment rows (Calico, Cashmere and the third row) get the same six segments
    def segrow(m):
        sec = html.rfind('<section id="', 0, m.start()); fam = re.match(r'<section id="([a-z-]+)"', html[sec:]).group(1)
        items = re.findall(r'<div><span>(.*?)</span><b>(.*?)</b></div>', m.group(1))
        assert [i[0] for i in items] == ['Datacenter', 'AI acceleration', 'Infrastructure', 'Automotive', 'Edge IoT'], 'segrow changed in src'
        g = SEG.get(fam)
        items[2] = ('Networking &amp; telecom', items[2][1])
        if g:
            items = items[:2] + [('Graphics', g)] + items[2:]
        return '<div class="segrow rv' + (' seg6' if g else '') + '">' + ''.join('<div><span>%s</span><b>%s</b></div>' % i for i in items) + '</div>'
    html, n = re.subn(r'<div class="segrow rv">((?:<div><span>.*?</span><b>.*?</b></div>){5})</div>', segrow, html)
    assert n == 3, 'content.py [products]: segrows: %d' % n

    # C: WeaverPro chapter
    html = rep(html, '<span class="chip">Python API at every step</span><span class="chip">Workload-driven</span>',
               '<span class="chip">AI-assisted in your IDE</span><span class="chip">Python API at every step</span><span class="chip">Workload-driven</span>', where=w)
    html = rep(html, '<p>Turns the spec into a correct-by-construction, physically aware fabric.</p>',
               '<p>Turns the spec, in plain language or Python, into a correct-by-construction, physically aware fabric.</p>', where=w)
    # C: FabricStudio, positioned as an AI-assisted development environment
    html = rep(html, '<span class="pkind rv">Fabric architecture &amp; design</span><h2 class="rv d1">From spec<br><span class="grad">to WeaveIP.</span></h2>'
                     '<p class="lead rv d2">Python-first fabric design, now with a full web workspace. Explore topologies, analyze traffic statically, '
                     'simulate cycle-accurately and generate deadlock-free WeaveIP with RTL, SystemC, DEF and integration collateral.</p>',
               '<span class="pkind rv">AI-assisted fabric design</span><h2 class="rv d1">From spec to WeaveIP,<br><span class="grad">with AI at your side.</span></h2>'
               '<p class="lead rv d2">An AI-assisted development environment for fabric design. AI coding agents such as Claude Code work inside '
               'VS Code on FabricStudio\'s Python API: they analyze a NoC configuration, find issues and propose fixes. Explore topologies, '
               'analyze traffic statically, simulate cycle-accurately and generate deadlock-free WeaveIP with RTL, SystemC, DEF and integration collateral.</p>', where=w)
    html = rep(html, '<div><div class="n" style="color:var(--blue)">Python</div><div class="l">in, optimized fabric out</div></div>',
               '<div><div class="n" style="color:var(--blue)">AI</div><div class="l">analyzes, diagnoses and fixes in your IDE</div></div>', where=w)
    html = rep(html, '<h4><i></i>Capture</h4><p>Define fabrics in Python: CHI, AXI and VPS, parameterized and reusable.</p>',
               '<h4><i></i>Capture</h4><p>Describe the fabric in plain language or Python: CHI, AXI and VPS, parameterized and reusable.</p>', where=w)
    html = rep(html, '<h4><i></i>Analyze</h4><p>Flow, router and cost views pinpoint bottlenecks before RTL.</p>',
               '<h4><i></i>Analyze</h4><p>Flow, router and cost views pinpoint bottlenecks before RTL; the AI agent explains them and proposes fixes.</p>', where=w)
    # D: Spec-to-Fabric workflow, then the AI agent session next to the web workspace (replaces the plain notebook)
    a = html.index('<div class="g2 mt-s"><div class="card window rv"><div class="wbar"><i></i><i></i><i></i><span>Example_Cashmere_8core.ipynb</span>')
    b = html.index('<div class="card pad rv d1" style="display:flex;flex-direction:column;justify-content:center"><span class="tag">New web workspace</span>', a)
    html = html[:a] + S2F + '<div class="g2 mt-s">' + AI_WINDOW + html[b:]
    # E: what customers can depend on
    html = rep(html, 'connecting CPUs, accelerators, memory, I/O and chiplets, as soft IP or a hardened fabric solution.</p>',
               'connecting CPUs, accelerators, memory, I/O and chiplets, as soft IP or a hardened fabric solution. Proven on customer silicon and '
               'test chips, with key algorithms formally verified, customized to each design and supported by our engineers from concept to tape-out.</p>', where=w)
    html = rep(html, "Tell us your protocols, scale and node. We'll show you WeaveIP and WeaverPro on your architecture.",
               "Tell us your protocols, scale and node. We'll show you WeaveIP and WeaverPro on your architecture, and stay with you through tape-out.", where=w)
    html = rep(html, '<li>Design → Elaborate → Analyze → Simulate, blank canvas to RTL</li>',
               '<li>Design → Elaborate → Analyze → Simulate, blank canvas to RTL</li><li>AI agents and your IDE work on the same live design</li>', where=w)
    return html


# ---------- B + E: Technology ----------
STAND = ('<div class="mt-s rv"><span class="tag">How we stand behind every design</span></div>'
         '<div class="cell-grid card">'
         '<div class="cell"><span class="cell-n">01</span><h3>Formally verified</h3><p>Every key algorithm is formally verified, and deadlock freedom is guaranteed by construction.</p></div>'
         '<div class="cell"><span class="cell-n">02</span><h3>Emulation-proven</h3><p>Validated across emulation platforms, and every customer configuration runs with your traffic before silicon.</p></div>'
         '<div class="cell"><span class="cell-n">03</span><h3>Silicon-proven</h3><p>Proven on customer silicon and test chips, from AI accelerators to automotive.</p></div>'
         '<div class="cell"><span class="cell-n">04</span><h3>Experts on your team</h3><p>A passionate team with generations of interconnect technology behind it, with you from concept to tape-out.</p></div>'
         '</div>\n  ')

# The 7-row Challenge/Conventional/Baya table becomes one abstract matrix: the platform's three outcomes, before and after.
G_MANY = ('<svg class="sg" viewBox="0 0 60 36" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.2">'
          '<path d="M6 8L16 8L11 17Z"/><path d="M26 22L36 22L31 31Z"/><path d="M44 6L54 6L49 15Z"/></g>'
          '<g fill="currentColor"><circle cx="6" cy="8" r="2"/><circle cx="16" cy="8" r="2"/><circle cx="11" cy="17" r="2"/>'
          '<circle cx="26" cy="22" r="2"/><circle cx="36" cy="22" r="2"/><circle cx="31" cy="31" r="2"/>'
          '<circle cx="44" cy="6" r="2"/><circle cx="54" cy="6" r="2"/><circle cx="49" cy="15" r="2"/></g></svg>')
G_ONE = ('<svg class="sg" viewBox="0 0 60 36" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.2">'
         '<path d="M8 6H52M8 18H52M8 30H52M8 6V30M30 6V30M52 6V30"/></g><g fill="currentColor">'
         '<circle cx="8" cy="6" r="2.4"/><circle cx="30" cy="6" r="2.4"/><circle cx="52" cy="6" r="2.4"/>'
         '<circle cx="8" cy="18" r="2.4"/><circle cx="30" cy="18" r="2.4"/><circle cx="52" cy="18" r="2.4"/>'
         '<circle cx="8" cy="30" r="2.4"/><circle cx="30" cy="30" r="2.4"/><circle cx="52" cy="30" r="2.4"/></g></svg>')
SHIFT_COLS = [
    ('Best PPA', 'Duplicated wires, fragmented bandwidth, bridged hops',
     'Shared wires, direct paths', '2× higher performance per silicon area'),
    ('Zero risk', 'Deadlock analysis for every fabric, and again for every bridge',
     'Correct by construction', 'Deadlock-free · key algorithms formally verified'),
    ('Fastest TTM', 'An integration per fabric, and a new fabric per new standard',
     'One fabric, every protocol', 'One SystemStudio flow · floorplan-accurate · hardened option'),
]
SHIFT = ('<div class="card shift mt-s rv" aria-label="What one fabric changes">'
         '<div class="shift-col shift-key"><span class="tag">What one fabric changes</span>'
         '<div class="sk conv">' + G_MANY + '<b>Separate fabrics</b><small>one per traffic class and protocol</small></div>'
         '<div class="sk uni">' + G_ONE + '<b>One WeaveIP fabric</b><small>every traffic class, every protocol</small></div></div>'
         + ''.join('<div class="shift-col"><span class="tag">%s</span><p class="sc" data-l="Separate fabrics">%s</p>'
                   '<div class="su" data-l="One WeaveIP fabric"><b>%s</b><small>%s</small></div></div>' % c for c in SHIFT_COLS)
         + '</div>')


def technology(html):
    w = ' [technology]'
    html = rep(html, 'from a single die to 256 chiplets. Less guesswork, less risk, less silicon.',
               'from a single die to 256 chiplets: the data movement that next-generation AI architectures depend on. Less guesswork, less risk, less silicon.', where=w)
    html = rep(html, '<div class="g3 mt-s">\n    <div class="card pad rv"><span class="tag" style="color:var(--teal)">Achieved</span>',
               STAND + '<div class="g3 mt-s">\n    <div class="card pad rv"><span class="tag" style="color:var(--teal)">Achieved</span>', where=w)
    i = html.index('<div class="card mt-s rv tablewrap"><table class="cmp2">')
    j = html.index('</table></div>', i) + len('</table></div>')
    assert html.count('class="cmp2"') == 1 and 'Wire efficiency' in html[i:j]
    return html[:i] + SHIFT + html[j:]


# ---------- E: Company ----------
def company(html):
    return rep(html, 'We make that connectivity fast to design, efficient in silicon and right the first time.</p>',
               'We make that connectivity fast to design, efficient in silicon and right the first time. Our team has built many generations '
               'of successful interconnect technology over decades, and every customer gets that team behind their design, from concept to tape-out.</p>', where=' [company]')


# ---------- F: the trend pages (data: trends.py) ----------
PAGES = [t[0] for t in TRENDS] + [nochistory.SLUG]
TRENDS_ONLY = [t[0] for t in TRENDS]


def noc_source():
    """r13: the history of network-on-chip, in the Resources page shell (nav with Resources active)."""
    shell = open(os.path.join(os.path.dirname(SHELL), 'resources.html')).read()
    a, b = shell.index('<main>') + 6, shell.index('</main>')
    html = shell[:a] + nochistory.page() + shell[b:]
    w = ' [%s]' % nochistory.SLUG
    html = rep(html, '<title>Resources | Baya Systems</title>', '<title>%s</title>' % nochistory.TITLE, where=w)
    html = re.sub(r'(<meta property="og:title" content=")[^"]*(">)', lambda m: m.group(1) + nochistory.TITLE + m.group(2), html)
    html = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*(">)', lambda m: m.group(1) + nochistory.DESC + m.group(2), html)
    return rep(html, '<body data-page="resources">', '<body data-page="%s">' % nochistory.SLUG, where=w)


def source(slug):
    """A trend page as the zip would have shipped it: the Technology page's shell (head, nav with Technology active, footer)
    around the page's own <main>, title and description."""
    if slug == nochistory.SLUG:
        return noc_source()
    shell = open(SHELL).read()
    d = trends.PAGES[slug]
    others = [(s, trends.PAGES[s]['card'][0], trends.PAGES[s]['card'][1]) for s in TRENDS_ONLY if s != slug]
    a, b = shell.index('<main>') + 6, shell.index('</main>')
    html = shell[:a] + trends.page(d, others) + shell[b:]
    html = rep(html, '<title>Technology: Unified Fabric | Baya Systems</title>', '<title>%s</title>' % d['title'], where=' [%s]' % slug)
    html = rep(html, '<meta property="og:title" content="Technology: Unified Fabric | Baya Systems">', '<meta property="og:title" content="%s">' % d['title'], where=' [%s]' % slug)
    old = 'Software-defined unified fabric technology: one transport for coherent, non-coherent and custom protocols, scaling to 256 chiplets with best-in-class PPA.'
    html = rep(html, 'content="%s"' % old, 'content="%s"' % d['desc'], n=2, where=' [%s]' % slug)
    return rep(html, '<body data-page="technology">', '<body data-page="%s">' % slug, where=' [%s]' % slug)


# ---------- E: vertical alignment (19 Dec 2026, user) ----------
# Every left/right pair centres vertically. The zip pins some of them to the top inline (Markets sections, Company and
# Careers splits, Contact); those inline values change here, and content.css centres the heading/lead pairs (.split-head).
def align(page, html):
    w = ' [%s align]' % page
    html = re.sub(r'(<div class="(?:split|phead)(?: rev)?" style="[^"]*?)align-items:start', r'\1align-items:center', html)
    # heading + button rows (Home: The Baya Platform, What's new): the button centres on the heading block
    html = html.replace('style="display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap"',
                        'style="display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap"')
    if page == 'contact':
        html = rep(html, '<div class="g2" style="grid-template-columns:1.25fr 1fr;align-items:start">',
                   '<div class="g2" style="grid-template-columns:1.25fr 1fr;align-items:center">', where=w)
    return html


# Technology > "Same SoC, two ways to connect it": the meter labels swap text with the toggle and wrapped to a different
# number of lines, so the box (and everything below it) jumped. Two invisible copies, one per wording, share the label's
# grid cell, so the box always takes the taller wording's height (19 Dec 2026, user).
def unify_steady(html):
    html, n = re.subn(r'(<div class="l" data-ml data-sep="([^"]*)" data-uni="([^"]*)">[^<]*</div>)',
                      r'\1<div class="l l-sz" aria-hidden="true">\2</div><div class="l l-sz" aria-hidden="true">\3</div>', html)
    assert n == 4, 'content.py [technology]: unify labels: %d' % n
    return html


def apply(page, html):
    html = nav_footer(html, page)
    fn = {'index': home, 'markets': markets, 'products': products, 'technology': technology, 'company': company}.get(page)
    html = align(page, fn(html) if fn else html)
    return unify_steady(html) if page == 'technology' else html


# ---------- The Baya Platform: the 30-second film ends on the same words as the closing banner ----------
def js(src):
    assert src.count("'Reduced risk.'") == 1, 'content.py [site.js]: film words changed in src'
    old = "words:['Fastest TTM.','Best PPA.','Reduced risk.']"
    assert src.count(old) == 1, 'content.js: film closing words moved'
    src = src.replace(old, "words:['Fastest TTM.','Best PPA.','Zero risk.']")   # the closing banner's words
    # r22 (site owner: labels ran off the frame on macOS): the film's mono is the brand mono, and its letter-spacing is drawn
    # letter by letter instead of with hair spaces, whose width depends on the fallback font (a full cell in SF Mono / Menlo);
    # every label is also kept inside the frame (4% margin), shrinking only if a label is wider than the frame
    old = "const HF='Poppins, system-ui, sans-serif',MF='\"JetBrains Mono\", ui-monospace, monospace';"
    assert src.count(old) == 1, 'content.js: film fonts moved'
    src = src.replace(old, "const HF='Poppins, system-ui, sans-serif',MF='\"IBM Plex Mono\", ui-monospace, monospace';")
    old = "function lab(c,s,x,y,size,col,align='left',a=1){c.save();c.globalAlpha*=a;c.font=`500 ${size}px ${MF}`;c.fillStyle=col;c.textAlign=align;c.fillText(s.toUpperCase().split('').join(String.fromCharCode(8202)),x,y);c.restore()}"
    assert src.count(old) == 1, 'content.js: film lab() moved'
    src = src.replace(old, "function lab(c,s,x,y,size,col,align='left',a=1,mw=1e9){if(!s||a<=0)return;c.save();c.globalAlpha*=a;s=s.toUpperCase();"
        "const CW=c.canvas.clientWidth,m=CW*.04,L=Math.min(CW-2*m,mw);c.font=`500 ${size}px ${MF}`;let ws=[...s].map(ch=>c.measureText(ch).width),tr=size*.12,w=ws.reduce((p,q)=>p+q,0)+tr*(ws.length-1);"
        "if(w>L){const k=L/w;size*=k;tr*=k;c.font=`500 ${size}px ${MF}`;ws=[...s].map(ch=>c.measureText(ch).width);w=ws.reduce((p,q)=>p+q,0)+tr*(ws.length-1)}"
        "let x0=align==='center'?x-w/2:align==='right'?x-w:x;x0=Math.max(m,Math.min(CW-m-w,x0));"
        "c.fillStyle=col;c.textAlign='left';[...s].forEach((ch,i)=>{c.fillText(ch,x0,y);x0+=ws[i]+tr});c.restore()}")
    for a, b in (("words:['One fabric.','+66% performance.','−33% area.']", "words:['One fabric.','2× performance','per silicon area.']"),
                 ("'D2D IP'", "'Unified D2D'"),
                 ("'Hardened fabric'", "'Hardened Fabric'"),
                 ("kt(c,'One transport. *Every protocol rides it.*'", "kt(c,'Unified *architecture.*'"),
                 ("kt(c,'Many fabrics, many protocols. *One unified fabric.*'", "kt(c,'Many endpoints, many protocols. *One unified fabric.*'")):
        assert src.count(a) == 1, 'content.js: ' + a
        src = src.replace(a, b)
    # r11: every film scene's chapter label and title share one centred layout (03 Energy was the only centred one)
    n0 = len(re.findall(r"lab\(c,'0\d · [^']*',W\*\.07,H\*\.13,13\*u,'#0086FF'\)", src))
    assert n0 == 4, 'content.js: film chapter labels moved (%d)' % n0
    src = re.sub(r"lab\(c,('0\d · [^']*'),W\*\.07,H\*\.13,13\*u,'#0086FF'\)", r"lab(c,\1,W*.5,H*.13,13*u,'#0086FF','center')", src)
    a = "lab(c,'03 · Energy',W*.5,H*.11,13*u,'#0086FF','center')"
    assert src.count(a) == 1, 'content.js: energy label moved'
    src = src.replace(a, "lab(c,'03 · Energy',W*.5,H*.13,13*u,'#0086FF','center')")
    a = "kt(c,'Moving data costs *more than computing on it.*',W*.5,H*.21,"
    assert src.count(a) == 1, 'content.js: energy title moved'
    src = src.replace(a, "kt(c,'Moving data costs *more than computing on it.*',W*.5,H*.24,")
    n1 = len(re.findall(r"kt\(c,('[^']*'),W\*\.07,(H\*\.\d+),(\d+\*u),(t-\.\d+),\{align:'left'\}\)", src))
    assert n1 == 6, 'content.js: left-aligned film titles moved (%d)' % n1
    src = re.sub(r"kt\(c,('[^']*'),W\*\.07,(H\*\.\d+),(\d+\*u),(t-\.\d+),\{align:'left'\}\)", r"kt(c,\1,W*.5,\2,\3,\4)", src)
    # r12: the Soft IP / Hardened panel keeps one height in both states: measure each state once, lock the tallest
    a = "  const schedule=()=>{clearTimeout(auto);"
    assert src.count(a) == 1, 'content.js: PPI schedule moved'
    src = src.replace(a, "  const lock=()=>{const best=$('[data-best]',w),ul=$('[data-list]',w);if(!best||!ul)return;const row=best.parentElement;"
                         "row.style.minHeight='';ul.style.minHeight='';const keep=[best.textContent,ul.innerHTML];let hr=0,hu=0;"
                         "Object.values(data).forEach(d=>{best.textContent=d.best;ul.innerHTML=d.list.map(x=>`<li>${x}</li>`).join('');"
                         "hr=Math.max(hr,Math.ceil(row.getBoundingClientRect().height));hu=Math.max(hu,Math.ceil(ul.getBoundingClientRect().height))});best.textContent=keep[0];ul.innerHTML=keep[1];"
                         "row.style.minHeight=hr+'px';ul.style.minHeight=hu+'px'};\n" + a, 1)
    a = "set('soft',true);"
    assert src.count(a) == 1, 'content.js: PPI first set moved'
    src = src.replace(a, "set('soft',true);lock();addEventListener('resize',lock);document.fonts&&document.fonts.ready.then(lock);", 1)
    old = "best:'Best for fastest time to market and best PPA, with your team focused on differentiating logic.'"
    assert src.count(old) == 1, 'content.js: hardened-fabric chooser text moved'
    src = src.replace(old, "best:'Best for a shorter schedule and signed-off PPA in the customer\\'s node, with customer engineers focused on differentiating logic.'")
    # r13: formal voice in the chooser lists, the who-does-what label and two film titles
    for o, n in [("'Everything in soft IP, plus a fully hardened fabric in your node and libraries'", "'Everything in soft IP, plus the entire fabric hardened in the target node and libraries'"),
                 ("'Customized to your process and backend flow, ready to integrate'", "'Delivered in the customer\\'s design flow and methodology, ready for tape-out'"),
                 ("f.textContent=b?'Baya':'Your team'", "f.textContent=b?'Baya':'Customer'"),
                 # r15 (site owner): a dedicated implementation team hardens the fabric through one proven recipe
                 ("'Hardened by the team that designed the micro-architecture'", "'Hardened by a dedicated implementation team through one proven recipe'"),
                 ("'Power grid, clock tree and scan inserted; placed, routed and timing-closed'", "'Power grid, clock tree and scan inserted; placed, routed, timing-closed and signed off'"),
                 ("'NeuraScale: *just add chiplets.*'", "'NeuraScale: *scales with every chiplet.*'"),
                 ("'WeaverPro: *Python in. Fabric out.*'", "'WeaverPro: *from Python to verified fabric.*'")]:
        assert src.count(o) == 1, 'content.js: %s moved' % o
        src = src.replace(o, n)
    # r23 (site owner): the original film stays; refined in place
    for o, n in [
            # smoother: half-second fades in and out of every scene instead of 0.2 s cuts
            ("const en=cl(lt/.2),ex=cl((sc.d/1000-lt)/.18);", "const en=cl(lt/.4),ex=cl((sc.d/1000-lt)/.35);"),
            ("c.globalAlpha=Math.min(1,ex);const z=1+(1-ex)*.04;", "c.globalAlpha=Math.min(1,ex,eo(en));const z=1+(1-ex)*.025;"),
            # NeuraScale keeps its 1 -> 16 chiplet steps (site owner), without a jolt between steps
            ("if(st.si!==si){st.si=si;st.shake=4*u}", "st.si=si;"),
            # r25 (site owner): the bandwidth gap is about data movement, not memory alone
            ("'Memory crawls. The gap widens *50% a year.*'", "'Data movement crawls. The gap widens *50% a year.*'"),
            # r26 (site owner): the chiplet paths scene grows from 4 to 16 chiplets, counted as chiplets like its title, and holds the result
            ("const n=Math.round(4*Math.pow(8,eio(cl((t-.2)/2.2)))),sh=n", "const n=Math.round(4*Math.pow(4,eio(cl((t-.2)/1.8)))),sh=n"),
            ("lab(c,n.toLocaleString()+' agents → paths to keep coherent'", "lab(c,n.toLocaleString()+' chiplets → paths to keep coherent'"),
            ("c.globalAlpha=Math.max(.1,Math.min(.55,8/sh));", "c.globalAlpha=Math.max(.06,Math.min(.55,6/sh));"),
            ("cx+R,['#0086FF','#09DEAB']);c.lineWidth=.8*u;c.beginPath();for(let i=0;i<sh;i++)", "cx+R,['#0086FF','#09DEAB']);c.lineWidth=(sh>32?.55:.8)*u;c.beginPath();for(let i=0;i<sh;i++)"),
            # WeaverPro: the code finishes typing by ~1.8 s and holds; the fabric and badge follow it
            ("let chars=Math.floor((t-.2)*95);", "let chars=Math.floor((t-.2)*165);"),
            # Hardened Fabric: the product name as everywhere else; tiles settle without a jolt
            ("'Hardened fabric solution. *Tape-out ready.*'", "'Hardened Fabric: *tape-out ready.*'"),
            ("if(i===nx*ny-1&&p>=1&&!st.sh){st.sh=1;st.shake=8*u}", ""),
        ]:
        assert src.count(o) == 1, 'content.js r23: %s' % o[:60]
        src = src.replace(o, n)
    # r20 (site owner): the 30-second overview film refinements and font preload (build/film.js)
    a = '\nfunction mountFilm(el){'
    assert src.count(a) == 1, 'content.js: film mount moved'
    src = src.replace(a, '\n' + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'film.js')).read() + a, 1)
    # r33 (site owner): the mobile layer (build/mobile.js): rail dots and hero parallax on phones
    src += open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mobile.js')).read()
    return src


# ---------- r9: no eyebrows. The small label above each title goes; where it carried meaning, the title says it ----------
RETITLE = {
    'index': [
        ('<h2 class="rv d1">Explore the problem<br><span class="grad">we solve.</span></h2>',
         '<h2 class="rv d1">The numbers behind<br><span class="grad">the bottleneck.</span></h2>'),
        ('<h2 class="rv d1">WeaveIP for best PPA and zero risk.<br><span class="grad">WeaverPro for fastest TTM at AI speed.</span></h2><p class="lead rv d2">',
         '<h2 class="rv d1">The Baya <span class="grad">Platform.</span></h2><p class="lead rv d2">'
         '<b style="color:var(--text)">WeaveIP for best PPA and zero risk. WeaverPro for fastest TTM at AI speed.</b> '),
    ],
    'products': [
        ('<h2 class="rv d1">Silicon-proven<br>fabric IP. <span class="grad">Delivered your way.</span></h2>',
         '<h2 class="rv d1">Silicon-proven fabric IP.<br><span class="grad">Best PPA, zero risk.</span></h2>'),
        ('<h2 class="rv d1">One software platform.<br><span class="grad">Three design steps.</span></h2>',
         '<h2 class="rv d1">One software platform.<br><span class="grad">Fastest TTM at AI speed.</span></h2>'),
    ],
    'technology': [
        ('<h2 class="rv d1">System. Chiplet. Link.</h2>',
         '<h2 class="rv d1">Scalable in every dimension.<br><span class="grad">System. Chiplet. Link.</span></h2>'),
    ],
    'company': [
        ('<h2 class="rv d1">Taming the complexity of<br><span class="grad">next-generation design.</span></h2>',
         '<h2 class="rv d1">Our mission: taming the complexity<br><span class="grad">of next-generation design.</span></h2>'),
        ('<h2 class="rv d1">Guided by industry legends.</h2>', '<h2 class="rv d1">A board of industry legends.</h2>'),
    ],
    'careers': [
        ('<h2 class="rv d1">Simple, human,<br><span class="grad">and quick.</span></h2>',
         '<h2 class="rv d1">A hiring process that is<br><span class="grad">simple, human and quick.</span></h2>'),
    ],
    'news': [
        ('<h2 class="rv d1">Announcements.</h2>', '<h2 class="rv d1">Press releases.</h2>'),
        ('<h2 class="rv d1">Monthly momentum.</h2>', '<h2 class="rv d1">Monthly newsletters.</h2>'),
    ],
    'resources': [
        ('<h2 class="rv d1">Perspectives from the team.</h2>', '<h2 class="rv d1">Blog: perspectives from the team.</h2>'),
        ('<h2 class="rv d1">Deep dives, with the data.</h2>', '<h2 class="rv d1">White papers: deep dives, with the data.</h2>'),
        ('<h2 class="rv d1">Watch the engineers.</h2>', '<h2 class="rv d1">Webinars with our engineers.</h2>'),
        ('<h2 class="rv d1">The language of on-chip fabric.</h2>', '<h2 class="rv d1">A glossary of on-chip fabric.</h2>'),
    ],
}
EYEBROW = re.compile(r'<div class="eyebrow[^"]*">[^<]*</div>(?=\s*<h[12][\s>])')


def titles(page, html):
    """Final pass (after every other change): drop the eyebrow above each h1/h2, then retitle where it carried meaning."""
    for old, new in RETITLE.get(page, []):
        html = rep(html, old, new, where=' [titles:%s]' % page)
    return EYEBROW.sub('', html)


# ---------- r10: one neutral voice ----------
# Plain description of what the products are and do; no superlatives ("best", "fastest", "zero risk",
# "world-class", "industry-first", "perfect"), no slogans as section titles, no sales imperatives.
# Product and technology sections keep descriptive sentence titles; corporate and content sections
# (Company, Careers, News, Resources, Contact) use plain labels. Every closing band uses the same title.
# Matches whole elements by their visible text, after every other change.
_TAGS = re.compile(r'<(h1|h2|h3|h4|p|li|small|span|b)\b[^>]*>')


def _plain(x):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', x.replace('<br>', ' / '))).strip()


def retext(html, old, new, n=1, where=''):
    """Replace the inner HTML of every h1-h4/p/li/small/span/b whose visible text is exactly `old` (n of them)."""
    hits = []
    for m in _TAGS.finditer(html):
        end = html.find('</%s>' % m.group(1), m.end())
        if end > 0 and _plain(html[m.end():end]).replace(' / ', ' ') == old.replace(' / ', ' '):   # line breaks don't count
            hits.append((m.end(), end))
    if (n is None and not hits) or (n is not None and len(hits) != n):
        raise SystemExit('content.py [voice%s]: expected %s element(s) reading %r, found %d' % (where, n, old[:80], len(hits)))
    for a, b in reversed(hits):
        html = html[:a] + new + html[b:]
    return html


CLOSE_H2 = 'Discuss your design<br><span class="grad">with our engineers.</span>'
VOICE_ALL = [  # nav, mega menu and footer: on every page
]
VOICE_RAW = {'products': [('Best PPA and scale', 'PPA and scale')]}   # segment table cells
VOICE = {
    'index': [
        ('What Baya brings / to your silicon.', 'Our story,<br><span class="grad">in 30 seconds.</span>'),
        ('Deep technology / you can depend on.', 'Interconnect technology,<br><span class="grad">proven in silicon.</span>'),
        ('Proven fabric solutions for the most efficient, scalable data connectivity, with deep, proprietary interconnect know-how built in by a team behind many generations of successful interconnects. Proven on customer silicon, test chips and emulation, every key algorithm formally verified, and backed by passionate experts from concept to tape-out.',
         "Baya's fabric technology comes from a team that has designed many generations of on-chip interconnects. It is proven on "
         'customer silicon, test chips and emulation, its key algorithms are formally verified, and our engineers support each '
         'design from concept to tape-out.'),
        ('Fastest time to market', 'Shorter time to market'),
        ('Best-in-class PPA', 'Performance, power and area'),
        ('Proven, not promised', 'Verified and proven'),
        ('Why you can depend on it', 'How it is validated'),
        ('Generations of interconnect expertise', 'Generations of interconnect design'),
        ('Experts with you from concept to tape-out', 'Dedicated support from concept to deployment'),
        ('ISO 9001 certified · ISO 26262 development', 'ISO 9001 · ISO 26262 certified'),
        ('Bandwidth, energy, scale, schedule and risk now all hinge on how data moves. Drag the slider to watch the paths multiply.',
         'Data movement, not compute, now limits performance, power, schedule and first&#8209;silicon success.'),
        ('Datacenter to edge, / one fabric foundation.', 'From data center<br><span class="grad">to edge.</span>'),
    ],
    'products': [
        ('Industry-first multi-level coherency: coherent clusters nest inside a second coherency level, scaling across clusters, sockets and chiplets. CHI, AXI and ACE-Lite agents share one fabric with a built-in system-level cache, QoS, RAS and security. Arm CHI-E, CHI-F and CHI-G compatible.',
         'Multi-level coherency: coherent clusters nest inside a second coherency level, scaling across clusters, sockets and chiplets. '
         'CHI, AXI and ACE-Lite agents share one fabric with a built-in system-level cache, QoS, RAS and security. Arm CHI-E, CHI-F and CHI-G compatible.'),
        ('Non-blocking switch fabric IP for AI scale-up and scale-out. A distributed array of replicated, hardened tiles replaces the monolithic crossbar: low latency, mathematically proven non-blocking switching and perfect fairness, with UALink, Ultra Ethernet, UCIe and AMBA ports.',
         'Non-blocking switch fabric IP for AI scale-up and scale-out. A distributed array of replicated, hardened tiles replaces the '
         'monolithic crossbar: low latency, mathematically proven non-blocking switching and a fairness index of 1, with UALink, '
         'Ultra Ethernet, UCIe and AMBA ports.'),
        ('Tightest loaded latency', 'Low loaded latency'),
        ('Perfect fairness: index = 1', 'Fairness index = 1'),
        ('From spec to WeaveIP, / with AI at your side.', 'From spec to WeaveIP,<br><span class="grad">with AI assistance.</span>'),
        ('SoC integration / at AI speed.', 'SoC integration,<br><span class="grad">from the spec.</span>'),
        ('Turn specs and PRDs into verified SoCs fast, then drive verification, emulation, physical design and signoff. One executable model; every view generated. AI proposes, Python executes, and every change is validated continuously, with WeaveIP or any fabric.',
         'Turn specs and PRDs into a verified SoC, then drive verification, emulation, physical design and signoff. One executable '
         'model; every view generated. AI proposes, Python executes, and every change is validated continuously, with WeaveIP or any fabric.'),
        ('Build on proven silicon. Design at AI speed.', CLOSE_H2),
        ("Tell us your protocols, scale and node. We'll show you WeaveIP and WeaverPro on your architecture, and stay with you through tape-out.",
         'Tell us about your protocols, scale and process node, and we will walk through WeaveIP and WeaverPro on your architecture.'),
    ],
    'technology': [
        ('One software-defined fabric for coherent, non-coherent and custom traffic, from a single die to 256 chiplets: the data movement that next-generation AI architectures depend on. Less guesswork, less risk, less silicon.',
         'One software-defined fabric for coherent, non-coherent and custom traffic, from a single die to 256 chiplets.'),
        ('One transport. / Every protocol rides on it.', 'Unified <span class="grad">architecture.</span>'),
        ('Built for the hardest systems in silicon.', 'The technology behind the fabric.'),
        ('Software-based analysis and optimization guarantee performance on target workloads, with headroom for future ones.',
         'Software-based analysis and optimization check performance on target workloads, with headroom for future ones.'),
        ('Industry-first multi-level coherent fabric IP for UMA, NUMA or sub-NUMA systems.', 'Multi-level coherent fabric IP for UMA, NUMA or sub-NUMA systems.'),
        ('Experts on your team', 'Dedicated support'),
        ('A passionate team with generations of interconnect technology behind it, with you from concept to tape-out.',
         'Engineers with generations of interconnect design experience support each design from concept to deployment.'),
        ('See what one fabric can do for your system.', CLOSE_H2),
        ("Bring your workloads, protocols and floorplan. We'll show you the fabric.",
         'Share your workloads, protocols and floorplan, and we will walk through a fabric for them.'),
    ],
    'markets': [
        ('As SoCs and chiplet systems scale, efficient data movement across compute, memory, accelerators and I/O becomes the defining design problem. Silicon-proven fabric IP and AI-first design software for every segment, from the AI data center and telecom networks to vehicles and the edge.',
         'As SoCs and chiplet systems scale, data movement across compute, memory, accelerators and I/O becomes a central design '
         "problem. Baya's fabric IP and design software are used from the AI data center and telecom networks to vehicles and the edge."),
        ("When CPUs, GPUs, memory and networking can't move data fast enough, expensive compute sits idle. Baya keeps it busy, from a server SoC to rack-scale AI.",
         "When CPUs, GPUs, memory and networking can't move data fast enough, compute sits idle. Baya's fabrics connect it, from a server SoC to rack-scale AI."),
        ('Moving data / at the speed of AI.', 'Moving data<br><span class="grad">inside AI accelerators.</span>'),
        ("Utilization, not peak FLOPS, sets AI performance, and utilization depends on moving data. Baya doesn't build AI chips: we remove the connectivity bottlenecks inside them.",
         "Utilization, not peak FLOPS, sets AI performance, and utilization depends on moving data. Baya doesn't build AI chips; "
         'its fabrics connect the compute, memory and accelerators inside them.'),
        ('Every pixel, / fed on time.', 'Sustained bandwidth<br><span class="grad">for graphics.</span>'),
        ('Predictable latency, / packet after packet.', 'Predictable latency<br><span class="grad">for network silicon.</span>'),
        ('Big intelligence. / Tiny power budget.', 'Edge AI<br><span class="grad">in tight power budgets.</span>'),
    ],
    'company': [
        ('AI and HPC systems combine CPUs, GPUs, accelerators and memory, putting enormous pressure on scalability, data movement, power, cost and software. Chiplets enable modular reuse but bring new integration problems that demand intelligent, scalable fabric. We make that connectivity fast to design, efficient in silicon and right the first time. Our team has built many generations of successful interconnect technology over decades, and every customer gets that team behind their design, from concept to tape-out.',
         '<b style="color:var(--text)">Taming the complexity of next-generation design.</b> '
         'AI and HPC systems combine CPUs, GPUs, accelerators and memory, which puts pressure on scalability, data movement, power, '
         'cost and software. Chiplets enable modular reuse but bring new integration problems. We aim to make that connectivity '
         'fast to design, efficient in silicon and right the first time. Our team has designed many generations of interconnect '
         'technology and supports each customer design from concept to tape-out.'),
        ("Built by people who've built this before.", 'Leadership'),
        ('The team behind generations of industry-defining on-chip networks.', 'The team behind many generations of on-chip networks.'),
        ('Our mission: taming the complexity / of next-generation design.', 'Our mission'),
        ('A board of industry legends.', 'Board of directors'),
        ('Backed by top-tier venture and strategic investors.', 'Investors'),
        ('Built on open standards, with partners across the stack.', 'Partner ecosystem'),
        ('Solve the defining / problem in compute.', 'Careers'),
        ('Frontier semiconductor work, world-class peers, merit-based promotion.', 'Semiconductor work at the frontier, experienced colleagues and merit-based promotion.'),
        ('Four offices. Three continents.', 'Offices'),
        ('Quality, by design.', 'Quality'),
        ('Help weave the future of intelligent compute.', 'Work with us'),
        ('Join the team, or partner with us.', 'Join the team, or partner with Baya Systems.'),
    ],
    'careers': [
        ('Learn from engineers who have built generations of industry-defining interconnects.',
         'Learn from engineers who have built many generations of on-chip interconnects.'),
        ('Join the team building the connectivity platform behind the next generation of AI and compute silicon. Hard problems, world-class peers, and work that ships in real chips.',
         'Join the team developing connectivity technology for AI and compute silicon: hard technical problems, experienced '
         'colleagues and work that ships in production chips.'),
        ('Ambitious work. / Good people.', 'Life at Baya'),
        ('Do the best work / of your career.', 'Why join Baya'),
        ('The defining problem', 'A central problem'),
        ('World-class peers', 'Experienced colleagues'),
        ('World-class peers and mentors', 'Experienced colleagues and mentors'),
        ('Six values. / Every day.', 'Our values'),
        ('We take care / of our people.', 'Benefits and wellbeing'),
        ('Where great silicon / gets made.', 'Around the offices'),
        ('Find your place / on the team.', 'Teams'),
        ('A hiring process that is / simple, human and quick.', 'Hiring process'),
        ('Four offices. / Three continents.', 'Offices'),
        ('Ready to build what’s next?', 'Open roles'),
    ],
    'news': [
        ('Press releases.', 'Press releases'),
        ('Baya in the press.', 'In the news'),
        ('Monthly newsletters.', 'Newsletters'),
        ('Meet Baya around the world.', 'Events'),
        ('Recognized across the industry.', 'Awards and recognition'),
    ],
    'resources': [
        ('Blog: perspectives from the team.', 'Blog'),
        ('White papers: deep dives, with the data.', 'White papers'),
        ('Webinars with our engineers.', 'Webinars'),
        ('Watch Baya in motion.', 'Videos'),
        ('Tech Threads: / Weaving the Intelligent Future.', 'Podcast: Tech Threads'),
        ('A glossary of on-chip fabric.', 'Glossary'),
    ],
    'contact': [
        ("Let's build / something great.", 'Contact <span class="grad">Baya Systems.</span>'),
        ('Visit us.', 'Offices'),
    ],
    'customer-support': [
        ('Technical issues, integration troubleshooting, product feedback or information requests: our team responds promptly through the Baya support portal.',
         'Technical issues, integration troubleshooting, product feedback or information requests: our team responds through the Baya support portal.'),
    ],
    'first-silicon-success': [
        ('Make the fabric / the part you can trust.', 'Reducing risk<br><span class="grad">in the fabric.</span>'),
        ("The on-chip fabric touches every block on the die, so it is the one piece of the design you most need to be right. Baya's fabric is built and delivered so you can depend on it.",
         'The on-chip fabric touches every block on the die, so it is a part of the design that must be right. Here is how Baya builds and validates its fabric.'),
        ('Experts behind you', 'Dedicated support'),
        ('A passionate team of architects and applications engineers customizes and supports your fabric from concept to tape-out.',
         'Architects and applications engineers customize and support each fabric from concept to deployment.'),
        ('Bet your tape-out on a proven fabric.', CLOSE_H2),
        ('Tell us your protocols, scale and node. Our architects will show you WeaveIP on your design, emulated with your traffic.',
         'Tell us about your protocols, scale and process node, and our architects will walk through WeaveIP on your design, emulated with your traffic.'),
    ],
    'interconnect-complexity': [
        ("Bring your protocols. We'll bring the fabric.", CLOSE_H2),
        ('Tell us which standards your design must carry today and tomorrow. Our architects will show you one fabric for all of them.',
         'Tell us which standards your design must carry, now and in future versions, and our architects will walk through one fabric for all of them.'),
    ],
    'silicon-time-to-market': [
        ('Take months out / of every design step.', 'Shortening<br><span class="grad">each design step.</span>'),
        ('Ship on the yearly clock.', CLOSE_H2),
        ('Tell us your next tape-out date. Our architects will show you how WeaverPro and WeaveIP take months out of the schedule.',
         'Tell us your next tape-out date, and our architects will walk through where WeaverPro and WeaveIP can shorten the schedule.'),
    ],
}
TITLE_TAGS = {
}


def voice(page, html):
    for old, new in VOICE_ALL:
        html = retext(html, old, new, n=None, where=':all')
    for old, new in VOICE.get(page, []):
        html = retext(html, old, new, where=':' + page)
    for old, new in VOICE_RAW.get(page, []):
        html = rep(html, old, new, n=None, where=' [voice:raw]')
    html = html.replace('Talk to an expert', 'Contact us')
    if page in TITLE_TAGS:
        html = rep(html, *TITLE_TAGS[page], n=None, where=' [voice:title]')
    return html


# ---------- r11: Unified D2D, one performance claim, the four proofs ----------
PERF_N = re.compile(r'<div class="n([^"]*)"( style="[^"]*")?>66% · 33%</div><div class="l">higher performance, lower area vs\. standard designs</div>')
FINAL_RAW = [  # every page, in order; each must match at least once somewhere (checked in final_check)
    ('<b>D2D</b><span> IP</span>', '<b>Unified</b><span> D2D</span>'),
    ('D2D IP', 'Unified D2D'),
    ('66% higher performance · 33% lower area · soft or hardened', '2× higher performance per silicon area · soft or hardened'),
    # r12 (site owner): ISO 26262 certified everywhere; "many endpoints, many protocols, one unified fabric"; emulation, tightened
    ('ISO 26262 development with TÜV Rheinland:', 'ISO 26262 certified with TÜV Rheinland:'),
    ('Proven on customer silicon and test chips, with ISO 9001 quality and ISO 26262 development.',
     'Proven on customer silicon and test chips, ISO 9001 and ISO 26262 certified.'),
    (' Use either, or both together.', ''),
    # r12 (site owner): "physically aware" means a floorplan-accurate design flow, then tiling and hierarchy
    ('<h4><i></i>Physically aware</h4><p>Advanced tiling, hierarchical generation, RAS, security, debug, trace and performance monitoring.</p>',
     '<h4><i></i>Physically aware</h4><p>Floorplan-accurate design flow, with advanced tiling and hierarchical generation.</p>'),
    ('<h4><i></i>Physically aware from day one</h4><p>A tile-based, floorplan-aware fabric, built to be hardened.</p>',
     '<h4><i></i>Physically aware from day one</h4><p>Floorplan-accurate design flow and tile-based hierarchy, built to be hardened.</p>'),
    ('into a correct-by-construction, physically aware fabric.', 'into a correct-by-construction fabric, through a floorplan-accurate design flow.'),
    ('Physically aware tiling and modular components simplify implementation, integration and signoff.',
     'A floorplan-accurate design flow, with tiling and modular components that simplify implementation, integration and signoff.'),
    ('>Modular, physically aware<', '>Floorplan-accurate, modular<'),
    ('PD-aware tiling', 'Floorplan-accurate tiling'),
    ('<small>Many fabrics, one transport</small>', '<small>Many endpoints, many protocols, one unified fabric</small>'),
    ('<h2 class="rv d1">Many fabrics. Many protocols.<br><span class="grad">One unified fabric.</span></h2>',
     '<h2 class="rv d1">Many endpoints, many protocols.<br><span class="grad">One unified fabric.</span></h2>'),
    ('Validated across emulation platforms, and every customer configuration runs with your traffic before silicon.',
     'The core technology is fully proven in emulation. Every customer configuration is also emulated before tape-out.'),
]
# r13 (site owner): formal, third-person website voice; not a tutorial
FORMAL = [
 # index
 ('and our engineers support each design from concept to tape-out.', 'and each design receives dedicated support from concept to deployment.'),
 ('Fabric optimized for your workload, floorplan and protocols, then hardened for your node.', 'Fabric optimized for each workload, floorplan and protocol set, then hardened for the target node.'),
 ('Describe your system in plain language. AI assistants, guided by Baya skills, write the FabricStudio Python.', 'Systems are described in plain language; AI assistants, guided by Baya skills, generate the FabricStudio Python.'),
 ("FabricStudio's proven engines elaborate, check deadlock freedom and simulate every result. You review each step.", "FabricStudio's proven engines elaborate the design, check deadlock freedom and simulate every result, with each step open to engineering review."),
 ('with all your system IP,', 'with all system IP,'),
 ('optimized for your workload, floorplan and node. System software with an AI layer that takes you from spec to verified SoC in a fraction of the time.', 'optimized for each workload, floorplan and node. System software with an AI layer that shortens the path from specification to verified SoC.'),
 ('Your protocol, AI multicast built in.', 'Custom protocols, with AI multicast built in.'),
 ('Hardened in your node and flow.', "Hardened in the customer's node and flow."),
 ("WeaverPro + WeaveIP: the connectivity platform for every system, at every design step, with our experts beside you from concept to tape-out. Tell us what you're building.",
  'WeaverPro and WeaveIP: the connectivity platform for every system and every design step, with dedicated support from concept to deployment.'),
 # products
 ('against your traffic and floorplan', 'against the target traffic and floorplan'),
 ('<h2 class="rv d1">Your protocol.<br><span class="grad">Our fabric.</span></h2>', '<h2 class="rv d1">Custom protocols.<br><span class="grad">One fabric.</span></h2>'),
 ('Define your own message-passing protocol, with its own interface and ordering semantics, and run it on the same transport',
  'Custom message-passing protocols, each with its own interface and ordering semantics, run on the same transport'),
 ('You define header, payload and response channels, widths and VCs per interface.', 'Header, payload and response channels, widths and VCs are defined per interface.'),
 ('The hardened fabric solution is how WeaveIP ships hard IP. The team that designed the fabric implements it in your process node and backend flow, through a productized flow with the same proven steps and deliverables on every engagement, ready for tape-out.',
  "The hardened fabric solution delivers WeaveIP as hard IP. A dedicated implementation team, with dozens of tape-outs and signoffs of "
  "high-performance designs at advanced nodes, hardens the entire fabric for each customer through Baya's proven recipe: consistent steps, "
  "consistent results, signed off and ready for tape-out in the customer's process node, design flow and methodology."),
 ('PPA uplift, customized to your process', 'PPA uplift, customized to the target process'),
 ('<h4><i></i>Your node</h4>', '<h4><i></i>Process node</h4>'),
 ('<h4><i></i>Your flow</h4><p>Synthesis, floorplan, power, clock, DFT and place-route-timing in your backend flow.</p>',
  "<h4><i></i>Customer flow</h4><p>Synthesis through place-route-timing and signoff, in the customer's design flow and methodology.</p>"),
 ('<h4><i></i>Frees your PD team</h4><p>Focus your engineers on the logic that differentiates.</p>',
  '<h4><i></i>Faster TTM, better PPA</h4><p>The expert recipe has demonstrated higher utilization, smaller area, better timing and faster design closure.</p>'),
 ('<h4 style="margin-bottom:12px">You get</h4>', '<h4 style="margin-bottom:12px">Deliverables</h4>'),
 ('</i>Your physical-design team</span>', '</i>Customer physical-design team</span>'),
 ('AI-assisted in your IDE', 'AI-assisted in the IDE'),
 ('Fits your EDA flow', 'Fits existing EDA flows'),
 ('HANDS OFF → Your EDA flow:', 'HANDS OFF → Existing EDA flow:'),
 ('fixes in your IDE', 'fixes in the IDE'),
 ('Go from specifications, design documents and requirements to a verified NoC configuration in plain language. An AI coding agent such as Claude Code, guided by Baya skills, writes the FabricStudio Python for you. FabricStudio checks and simulates every result, and you review each step.',
  'Specifications, design documents and requirements become a verified NoC configuration, described in plain language. An AI coding agent such as Claude Code, guided by Baya skills, writes the FabricStudio Python. FabricStudio checks and simulates every result, and every step remains open to engineering review.'),
 ('A design studio in your browser.', 'A design studio in the browser.'),
 ('AI agents and your IDE', 'AI agents and the IDE'),
 ('fabric: WeaveIP or your own', 'fabric: WeaveIP or third-party'),
 ('Connect interfaces and maps, validated as you edit.', 'Interfaces and maps connected and validated continuously.'),
 ('<h4><i></i>Your AI, on-premise</h4><p>Your models, approval levels and undo; no data leaves.</p>',
  '<h4><i></i>On-premise AI</h4><p>Customer-selected models, approval levels and undo; no data leaves the site.</p>'),
 ('with your own models.', 'with customer-selected models.'),
 ('Final signoff runs in your existing EDA tools.', 'Final signoff runs in existing EDA tools.'),
 ('Architect the hierarchy in CacheStudio; hand bandwidth needs straight to Cashmere.', 'The cache hierarchy is architected in CacheStudio, with bandwidth requirements passed directly to Cashmere.'),
 ('Turn specs and PRDs into a verified SoC, then drive verification,', 'Specs and PRDs become a verified SoC that then drives verification,'),
 ('find issues and propose fixes. Explore topologies, analyze traffic statically, simulate cycle-accurately and generate deadlock-free WeaveIP',
  'find issues and propose fixes. FabricStudio explores topologies, analyzes traffic statically, simulates cycle-accurately and generates deadlock-free WeaveIP'),
 ('Capture and qualify every IP once; reuse everywhere.', 'Every IP is captured and qualified once, then reused everywhere.'),
 ('Describe the fabric in plain language or Python:', 'Fabrics are described in plain language or Python:'),
 ('Describe the fabric in plain language. AI-assisted FabricStudio produces a verified configuration.', 'The fabric is described in plain language; AI-assisted FabricStudio produces a verified configuration.'),
 ('Vary topologies and channels; token, Poisson or trace-driven injection.', 'Topology and channel sweeps, with token, Poisson or trace-driven injection.'),
 # technology
 ('Any topology fitted to your floorplan,', 'Any topology fitted to the floorplan,'),
 ('<span class="tag">How we stand behind every design</span>', '<span class="tag">How every design is validated</span>'),
 ('That is what delivers higher performance', 'This delivers higher performance'),
 # trend pages
 ('and our team keeps your design current as the specifications move.', 'and Baya keeps each design current as the specifications evolve.'),
 ('models protocols and topologies with your traffic before you commit.', 'models protocols and topologies with representative traffic before design commitment.'),
 ('and proven IP that you do not have to re-verify from scratch.', 'and proven IP that does not need to be re-verified from scratch.'),
 ('WeaverPro takes you from spec to verified SoC', 'WeaverPro goes from spec to verified SoC'),
 ('as a hardened fabric solution in your node and flow.', "as a hardened fabric solution in the customer's node and flow."),
 # resources / news / company
 ('Our films play inline as you scroll.', 'Films play inline while scrolling.'),
 ('Quality management for our software-defined unified fabric.', "Quality management for Baya's software-defined unified fabric."),
 # CTA leads
 ('Share your workloads, protocols and floorplan, and we will walk through a fabric for them.', "Baya's architects can review workloads, protocols and floorplans and present a fabric tailored to them."),
 ('Tell us about your protocols, scale and process node, and we will walk through WeaveIP and WeaverPro on your architecture.', "Baya's architects can review protocol, scale and process-node requirements and present WeaveIP and WeaverPro on a specific architecture."),
 ('Tell us about your protocols, scale and process node, and our architects will walk through WeaveIP on your design, emulated with your traffic.', "Baya's architects can review protocol, scale and process-node requirements and present WeaveIP on a specific design, emulated with representative traffic."),
 ('Tell us which standards your design must carry, now and in future versions, and our architects will walk through one fabric for all of them.', "Baya's architects can review the standards a design must carry, now and in future versions, and present one fabric for all of them."),
 ('Tell us your next tape-out date, and our architects will walk through where WeaverPro and WeaveIP can shorten the schedule.', "Baya's architects can review a tape-out schedule and identify where WeaverPro and WeaveIP shorten it."),
]
FORMAL += [
 ('Keep accelerators fed at any scale.', 'Sustained data flow to accelerators at any scale.'),
 ('Share specs, design docs and requirements, or just describe the system in a prompt.', 'Specs, design documents and requirements are supplied, or the system is described in a prompt.'),
 ('simulates. Ask the agent to diagnose and fix.', 'simulates; the agent diagnoses and resolves any findings.'),
 ('Generate WeaveIP: RTL, SystemC, DEF and integration collateral, as before.', 'WeaveIP is generated: RTL, SystemC, DEF and integration collateral, as before.'),
 ('Define custom protocols; multiple protocol domains', 'Custom protocols supported; multiple protocol domains'),
 ('Model, simulate and optimize cache hierarchies and memory systems with real workloads and chiplet-aware exploration. Define systems in Python, simulate at millions of instructions per second, and read results drawn on the structure of the system.',
  'CacheStudio models, simulates and optimizes cache hierarchies and memory systems with real workloads and chiplet-aware exploration. Systems are defined in Python and simulated at millions of instructions per second, with results drawn on the structure of the system.'),
]
FINAL_RAW += FORMAL
# r15 (site owner): the hardened fabric solution, restated everywhere: a dedicated implementation team with dozens of tape-outs
# hardens the entire fabric through one proven recipe and delivers signed-off, tape-out-ready hard IP in the customer's node and flow
FINAL_RAW += [
    ('<h2 class="rv d1">Every hardening step,<br><span class="grad">productized.</span></h2>',
     '<h2 class="rv d1">One proven recipe.<br><span class="grad">Tape-out-ready hard IP.</span></h2>'),
    ('<h4><i></i>Hardened by the designers</h4><p>The team that built the micro-architecture closes its timing.</p>',
     '<h4><i></i>Dedicated team</h4><p>A seasoned implementation team, with dozens of tape-outs and signoffs at advanced nodes.</p>'),
    ('<h4><i></i>Productized, not bespoke</h4><p>The same proven steps and deliverables on every engagement.</p>',
     '<h4><i></i>One proven recipe</h4><p>Consistent steps and consistent results on every engagement.</p>'),
    ('letter-spacing:.06em;text-transform:uppercase">07</b>Tape-out ready</div>', 'letter-spacing:.06em;text-transform:uppercase">07</b>Signoff + tape-out</div>'),
    ('Baya · FabricStudio + WeaveIP + hardened fabric</span>', 'Baya · FabricStudio, WeaveIP and dedicated implementation team</span>'),
    ("<p style=\"font-size:14px\">Hardened in the customer's node and flow.</p>", '<p style="font-size:14px">Signed-off hard IP, ready for tape-out.</p>'),
    ("<h3>Hardened, ready to place</h3><p>WeaveIP delivered as a hardened fabric solution in the customer's node and flow.</p>",
     "<h3>Hardened, ready for tape-out</h3><p>A dedicated implementation team hardens WeaveIP through a proven recipe, signed off in the customer's node and flow.</p>"),
    ("<dd>WeaveIP delivered as hard IP: hardened by Baya in the customer's process node and backend flow, ready for tape-out.</dd>",
     "<dd>WeaveIP delivered as hard IP: the entire fabric hardened by a dedicated Baya implementation team through a proven recipe, signed off and ready for tape-out in the customer's process node and design flow.</dd>"),
]
WEAVE_SVG = '<defs><linearGradient id="wh" gradientUnits="userSpaceOnUse" x1="40" y1="0" x2="360" y2="0"><stop offset="0" stop-color="#0086FF"/><stop offset="1" stop-color="#09DEAB"/></linearGradient><linearGradient id="wvv" gradientUnits="userSpaceOnUse" x1="0" y1="40" x2="0" y2="360"><stop offset="0" stop-color="#ffc531"/><stop offset="1" stop-color="#9b7dff"/></linearGradient><radialGradient id="wfade"><stop offset=".62" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><mask id="wmask"><circle cx="200" cy="200" r="178" fill="url(#wfade)"/></mask></defs><g mask="url(#wmask)" transform="rotate(-45 200 200)" fill="none" stroke-linecap="round"><path d="M10 50.0H390" stroke="url(#wh)" stroke-width="9" opacity=".95"/><path d="M10 100.0H390" stroke="url(#wh)" stroke-width="9" opacity=".95"/><path d="M10 150.0H390" stroke="url(#wh)" stroke-width="9" opacity=".95"/><path d="M10 200.0H390" stroke="url(#wh)" stroke-width="9" opacity=".95"/><path d="M10 250.0H390" stroke="url(#wh)" stroke-width="9" opacity=".95"/><path d="M10 300.0H390" stroke="url(#wh)" stroke-width="9" opacity=".95"/><path d="M10 350.0H390" stroke="url(#wh)" stroke-width="9" opacity=".95"/><path d="M50.0 10V390" stroke="#07122b" stroke-width="15"/><path d="M50.0 10V390" stroke="url(#wvv)" stroke-width="9" opacity=".95"/><path d="M100.0 10V390" stroke="#07122b" stroke-width="15"/><path d="M100.0 10V390" stroke="url(#wvv)" stroke-width="9" opacity=".95"/><path d="M150.0 10V390" stroke="#07122b" stroke-width="15"/><path d="M150.0 10V390" stroke="url(#wvv)" stroke-width="9" opacity=".95"/><path d="M200.0 10V390" stroke="#07122b" stroke-width="15"/><path d="M200.0 10V390" stroke="url(#wvv)" stroke-width="9" opacity=".95"/><path d="M250.0 10V390" stroke="#07122b" stroke-width="15"/><path d="M250.0 10V390" stroke="url(#wvv)" stroke-width="9" opacity=".95"/><path d="M300.0 10V390" stroke="#07122b" stroke-width="15"/><path d="M300.0 10V390" stroke="url(#wvv)" stroke-width="9" opacity=".95"/><path d="M350.0 10V390" stroke="#07122b" stroke-width="15"/><path d="M350.0 10V390" stroke="url(#wvv)" stroke-width="9" opacity=".95"/><path d="M29.0 50.0H71.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M29.0 50.0H71.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M129.0 50.0H171.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M129.0 50.0H171.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M229.0 50.0H271.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M229.0 50.0H271.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M329.0 50.0H371.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M329.0 50.0H371.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M79.0 100.0H121.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M79.0 100.0H121.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M179.0 100.0H221.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M179.0 100.0H221.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M279.0 100.0H321.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M279.0 100.0H321.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M29.0 150.0H71.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M29.0 150.0H71.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M129.0 150.0H171.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M129.0 150.0H171.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M229.0 150.0H271.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M229.0 150.0H271.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M329.0 150.0H371.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M329.0 150.0H371.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M79.0 200.0H121.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M79.0 200.0H121.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M179.0 200.0H221.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M179.0 200.0H221.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M279.0 200.0H321.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M279.0 200.0H321.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M29.0 250.0H71.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M29.0 250.0H71.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M129.0 250.0H171.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M129.0 250.0H171.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M229.0 250.0H271.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M229.0 250.0H271.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M329.0 250.0H371.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M329.0 250.0H371.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M79.0 300.0H121.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M79.0 300.0H121.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M179.0 300.0H221.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M179.0 300.0H221.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M279.0 300.0H321.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M279.0 300.0H321.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M29.0 350.0H71.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M29.0 350.0H71.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M129.0 350.0H171.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M129.0 350.0H171.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M229.0 350.0H271.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M229.0 350.0H271.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/><path d="M329.0 350.0H371.0" stroke="#07122b" stroke-width="15" stroke-linecap="butt"/><path d="M329.0 350.0H371.0" stroke="url(#wh)" stroke-width="9" stroke-linecap="butt"/></g></svg>'

# r21 (site owner): one formal, third-person voice on the company, markets, news and products pages (careers, contact and
# support keep the reader-facing voice of a form or a hiring page), and "concept to deployment" for support everywhere
FINAL_RAW += [
    ('<h2 class="rv d1">Our mission</h2>', '<h2 class="rv d1">Mission</h2>'),
    ('We aim to make that connectivity fast to design, efficient in silicon and right the first time. Our team has designed many '
     'generations of interconnect technology and supports each customer design from concept to tape-out.',
     'Baya makes that connectivity fast to design, efficient in silicon and right the first time. Its team has designed many '
     'generations of interconnect technology and supports each customer design from concept to deployment.'),
    ('<span class="tag">Our inspiration</span>', '<span class="tag">Inspiration</span>'),
    ("That's what we build in silicon.", 'Baya builds the same qualities into silicon.'),
    ('<span class="tag">How we work</span>', '<span class="tag">Values</span>'),
    ('supported directly and through our channel partner AdoreSys.', 'supported directly and through channel partner AdoreSys.'),
    ('>We work with CPU and accelerator providers,', '>Baya works with CPU and accelerator providers,'),
    ('<h3>Our 2027 calendar is coming soon.</h3>', '<h3>The 2027 events calendar is coming soon.</h3>'),
    ("Want to meet at an upcoming show? We'll set up time with our architects.", "Meetings with Baya's architects can be arranged at upcoming shows."),
    ('supported by our engineers from concept to tape-out.', 'supported by Baya engineers from concept to deployment.'),
    ('class="btn btn-primary" >Talk to us<', 'class="btn btn-primary" >Contact us<'),    # the source page ships the company weave illustration empty and unclosed: draw the woven threads and close it
    ('<g fill="none" stroke-width="7" stroke-linecap="round"></div>', WEAVE_SVG + '</div>'),
    # one spelling of the product name, as on its product card and in the menu
    ('>Hardened fabric</a>', '>Hardened Fabric</a>'),
    # r30 (site owner): the product marks under the Home and Products heroes read System Fabric IP and Design Software
    ('alt="WeaveIP"><small>System IP</small>', 'alt="WeaveIP"><small>System Fabric IP</small>'),
    ('alt="WeaverPro"><small>System software</small>', 'alt="WeaverPro"><small>Design Software</small>'),
    # one label for the partner call to action (Markets says "Become a partner")
    ('contact.html">Partner with us<', 'contact.html">Become a partner<'),
    # one line per partner name in the ecosystem grid
    ('<span class="wm">UCIe Consortium</span></div><small>Chiplets</small>', '<span class="wm">UCIe</span></div><small>Chiplet consortium</small>'),
    ('<span class="wm">UALink Consortium</span></div><small>Scale-up</small>', '<span class="wm">UALink</span></div><small>Scale-up consortium</small>'),
]

FINAL_PAGE = {'products': [
    ('<p class="lead rv d2">WeaveIP delivers the best PPA with zero risk: silicon-proven, formally verified system IP. WeaverPro delivers '
     'the fastest TTM at AI speed: system software with an AI layer, from spec to verified SoC. Use either on its own, or both, from concept to silicon.</p>',
     '<p class="lead rv d2" style="max-width:900px;margin-left:auto;margin-right:auto"><b style="color:var(--text)">WeaveIP:</b> best PPA, zero risk. Silicon-proven, formally verified system IP.<br>'
     '<b style="color:var(--text)">WeaverPro:</b> fastest TTM at AI speed. AI-native system software, from spec to verified SoC.</p>'),
], 'technology': [
    ('<h2 class="rv d1">Defined once.<br><span class="grad">Repeated anywhere.</span></h2><p class="lead rv d2">Physical design is built in from day one. '
     'Define a tile once, then repeat and rotate it across the fabric: simpler implementation, full control over RTL hierarchy, '
     'and floorplan guidance straight from FabricStudio.</p>',
     '<h2 class="rv d1">Built for rapid<br><span class="grad">physical design.</span></h2><p class="lead rv d2">The fabric is composed '
     'of a few common design tiles. Each is defined once, then repeated and rotated across the floorplan: simpler implementation, '
     'faster closure, full control over RTL hierarchy, and floorplan guidance straight from FabricStudio.</p>'),
], 'index': [
    ('<li>Validated across emulation platforms</li>', '<li>Fully proven in emulation</li>'),
    ('<div class="l">chiplets on one coherent fabric</div>', '<div class="l">chiplet scalability</div>'),
    ('<div class="l">in tape-outs, test chips and emulation of every customer design</div>',
     '<div class="l">tape-outs · test chips<br>emulation · formal</div>'),
]}
# r13 (site owner): every page hero centred like Technology/Products/Markets; only Home stays left-aligned
for _p in ('resources', 'news', 'customer-support', 'contact'):
    FINAL_PAGE.setdefault(_p, []).append(('<section class="hero short"><canvas class="fx" data-fx="dots" aria-hidden="true"></canvas><div class="wrap"><div style="max-width:880px">',
        '<section class="hero short centered"><canvas class="fx" data-fx="dots" aria-hidden="true"></canvas><div class="wrap"><div class="center" style="max-width:880px;margin:0 auto">'))
FINAL_PAGE.setdefault('careers', []).append(('<section class="hero photo-hero" data-heroshow>', '<section class="hero photo-hero centered" data-heroshow>'))
FINAL_PAGE['careers'].append(('<div class="ph-shade"></div><div class="wrap"><div style="max-width:860px">',
                              '<div class="ph-shade"></div><div class="wrap"><div class="center" style="max-width:860px;margin:0 auto">'))
# r13 (site owner): Resources, before the Glossary: a short history of network-on-chip, with "Read more" to the full page
FINAL_PAGE['resources'].append(('<section id="glossary" class="psec">', nochistory.teaser() + '<section id="glossary" class="psec">'))
FINAL_PAGE['resources'].append(('<a href="resources.html#podcasts">Podcasts</a><a href="resources.html#glossary">Glossary</a>',
                                '<a href="resources.html#podcasts">Podcasts</a><a href="resources.html#noc-history">NoC history</a><a href="resources.html#glossary">Glossary</a>', 2))
# the Resources dropdown on every page links the new page
FINAL_RAW.append(('<a href="resources.html#glossary"><span class="mi">Glossary</span></a>',
                  '<a href="noc-history.html"><span class="mi">History of NoC</span></a><a href="resources.html#glossary"><span class="mi">Glossary</span></a>'))
# r14 (site owner): glossary terms the latest architecture specifications use often, merged into the A-Z (public-safe wording)
GLOSSARY_ADD = [
    # transport and packet fabric
    ('Arbitration', 'How a router or other shared resource selects which of several competing requesters uses an output in a given cycle, according to priority and fairness rules.'),
    ('Credit-based flow control', 'A flow-control method in which a sender transmits only while it holds credits for free buffer space at the receiver; the receiver returns credits as space frees.'),
    ('Header', 'The control portion of a packet, carrying routing and identification information that fabric components use to forward it.'),
    ('Payload', 'The data portion of a packet, which the fabric transports without interpreting its contents.'),
    ('Route', 'The sequence of routers and links a packet traverses from its source to its destination.'),
    ('Source routing', 'A routing method in which the route is decided where a packet enters the fabric and carried with it; each router follows that information.'),
    ('Ingress / Egress', 'The points at which traffic enters (ingress) and leaves (egress) the fabric through a bridge.'),
    ('Wormhole switching', 'A forwarding technique in which a router passes a packet’s flits onward as they arrive, without waiting for the whole packet.'),
    ('Store-and-forward', 'A buffering mode in which a component holds a packet, or part of it, before forwarding it, trading latency for a gap-free flit stream.'),
    ('VOQ (Virtual output queue)', 'An input-buffer organization with a separate queue per output, so a blocked output does not stall traffic headed elsewhere (head-of-line blocking).'),
    ('Width conversion', 'Changing the data width between fabric components by combining narrow flits into wide ones, or splitting wide flits into narrow ones.'),
    ('Load balancing', 'Distributing traffic across parallel links or paths between the same points, to increase usable bandwidth and reduce congestion.'),
    ('Ordering', 'The rules that determine whether transactions or packets arrive in the order they were sent; fabrics typically guarantee order within a defined channel or class.'),
    ('Die-to-die (D2D)', 'A connection between separate dies in one package, used to extend an on-chip fabric across chiplets over an interface such as UCIe.'),
    ('Chiplet', 'A die designed to be combined with other dies in one package so that together they act as a single larger system.'),
    # AMBA memory-mapped traffic
    ('Initiator', 'A component that starts transactions by sending requests into the fabric, such as a processor, accelerator or DMA engine.'),
    ('Target', 'A component that receives requests from the fabric and returns responses, such as a memory controller or peripheral.'),
    ('Manager / Subordinate', 'AMBA terms for the two sides of an interface: the manager issues requests and the subordinate responds.'),
    ('Transaction', 'A complete exchange between an initiator and a target, made up of a request and its response, such as a read or a write.'),
    ('Outstanding transaction', 'A transaction that has been issued but has not yet received its response; supporting many at once hides latency and sustains bandwidth.'),
    ('Burst', 'An AXI transaction that moves several consecutive data beats from a single address request.'),
    ('Address map', 'The set of address ranges, with their attributes and destinations, that the fabric uses to decide where each request goes.'),
    ('Address interleaving', 'Spreading one address range across several targets, such as memory channels, using a function of the address, to balance load and bandwidth.'),
    ('APB', 'Advanced Peripheral Bus: a simple, low-power AMBA protocol for low-bandwidth peripherals and configuration registers.'),
    ('AXI-Lite', 'A reduced subset of AXI for single-beat transfers, typically used for register access.'),
    ('ACE-Lite', 'AXI Coherency Extensions Lite: an AMBA protocol that lets a component without a snooped cache read and write shared memory coherently.'),
    # coherency
    ('Cache coherency', 'The guarantee that all agents sharing memory observe one consistent value for each address, even when copies are held in several caches.'),
    ('Cache line', 'The fixed-size block of memory that caches store and coherency protocols track as a single unit.'),
    ('Snoop', 'A request from a home node to a caching agent to query, return or invalidate its copy of a cache line, keeping caches coherent.'),
    ('Snoop filter', 'A directory, usually at the home node, that records which agents may hold a cache line, so snoops are sent only where needed.'),
    ('Point of coherency', 'The point in a system, usually a home node, where all accesses to an address are ordered and every agent sees the same data.'),
    ('IO coherency', 'One-way coherency in which an agent without its own coherent cache, such as an accelerator or I/O device, sees data coherent with processor caches.'),
    ('SLC (System level cache)', 'A shared cache in the interconnect, in front of memory, that serves all requesters and reduces memory traffic and latency.'),
    ('Subordinate node', 'In CHI, a node that completes requests from a home node, typically a memory controller or other memory-mapped target.'),
    ('DVM (Distributed virtual memory)', 'AMBA messages that broadcast translation and cache maintenance operations to all processors and system MMUs sharing virtual memory.'),
    ('CHI C2C', 'An Arm AMBA specification that carries CHI coherent traffic between chips or chiplets over a chip-to-chip or die-to-die link.'),
    ('Retry', 'A CHI flow-control mechanism in which a busy completer declines a request and later grants a credit that allows the requester to resend it.'),
    # reliability and safety
    ('Parity', 'Check bits added to data or control signals so hardware can detect corruption during transport or storage.'),
    ('ECC (Error-correcting code)', 'Redundant check bits that let hardware detect and correct errors in stored or transported data.'),
    ('Poison', 'A marker carried with data known to be corrupt, so the consumer can detect and contain the error instead of using bad data.'),
    ('Interrupt', 'A signal raised by a fabric component to notify system software of an event, such as an error or a counter overflow.'),
    ('FuSa (Functional safety)', 'The discipline of designing hardware so that faults are detected and handled to keep a system safe, commonly in line with ISO 26262.'),
]


def glossary(html):
    """Merge GLOSSARY_ADD into the Resources glossary: one sorted A-Z, letter index rebuilt, no duplicate terms."""
    a = html.index('<div class="az">')
    b = html.index('</section>', a)
    body = html[a:b]
    terms = re.findall(r'<dl><dt>(.*?)</dt><dd>(.*?)</dd></dl>', body)
    have = {t.lower() for t, _ in terms}
    for t, d in GLOSSARY_ADD:
        assert t.lower() not in have, 'content.py [glossary]: %s already defined' % t
        have.add(t.lower())
    terms = sorted(terms + list(GLOSSARY_ADD), key=lambda x: re.sub(r'[^a-z0-9]', '', x[0].lower()))
    letters = []
    for t, d in terms:
        L = t[0].upper()
        if not letters or letters[-1][0] != L:
            letters.append((L, []))
        letters[-1][1].append((t, d))
    az = '<div class="az">%s</div>' % ''.join('<a href="#g-%s">%s</a>' % (L, L) for L, _ in letters)
    blocks = ''.join('<div id="g-%s" style="font-family:var(--h);font-size:30px;font-weight:600;color:var(--cyan);margin:30px 0 0">%s</div>'
                     '<div class="gloss">%s</div>' % (L, L, ''.join('<dl><dt>%s</dt><dd>%s</dd></dl>' % x for x in items)) for L, items in letters)
    # the section ends: ...last gloss</div></div>(wrap)
    end = body.rindex('</div>')            # closes .wrap
    return html[:a] + az + blocks + body[end:] + html[b:]


_seen = set()


def home_order(html):
    """r17 (site owner): Home order is The Baya Platform, then "Interconnect technology, proven in silicon." with the AI layer,
    then "From data center to edge."."""
    w = ' [index order]'
    head = '<h2 class="rv d1">Interconnect technology,<br><span class="grad">proven in silicon.</span></h2>'
    assert html.count(head) == 1, 'content.py%s: technology heading moved' % w
    i = html.index(head)
    a = html.rindex('<section', 0, i)
    b = html.index('</section>', i) + len('</section>')
    block = html[a:b]
    assert 'ai-layer-head' in block, 'content.py%s: AI layer no longer inside the technology section' % w
    html = html[:a] + html[b:].lstrip('\n')
    dest = html.index('From data center')
    d = html.rindex('<section', 0, dest)
    assert html.index('id="products"') < d, 'content.py%s: platform section not before markets' % w
    block = block.replace('<section style="padding-top:30px">', '<section id="technology">', 1)
    return html[:d] + block + '\n\n' + html[d:]


# r18 (site owner): Home #problem states the problem Baya solves instead of "the numbers behind the bottleneck": a claim,
# the three performance limits, a bridge, the three program risks; The Baya Platform then answers both halves
PROBLEM_H2 = ('<h2 class="rv d1">The numbers behind<br><span class="grad">the bottleneck.</span></h2>',
              '<h2 class="rv d1">Compute is no longer the limit.<br><span class="grad">Data movement is.</span></h2>')
PROBLEM_LEAD = ('<p class="lead rv d2">Data movement, not compute, now limits performance, power, schedule and first&#8209;silicon success.</p>',
                '<p class="lead rv d2">The fabric that connects compute, memory and chiplets now determines performance, power, schedule '
                'and first&#8209;silicon success.</p>')
PROBLEM_BRIDGE = ('<div class="prob-bridge rv"><h3>And the fabric is harder to get right:<br>'
                  '<span class="grad">more protocols, less time, less room for error.</span></h3></div>\n')
# The Platform lead that follows answers the two halves in the problem's own words (performance and power; protocols, time, risk)
PLATFORM_LEAD = ('Silicon-proven, formally verified fabric IP optimized for each workload, floorplan and node. System software with an AI layer '
                 'that shortens the path from specification to verified SoC.',
                 'Fabric IP that moves data at the best performance and lowest area across every protocol and chiplet, silicon-proven and formally '
                 'verified. System software with an AI layer that takes each design from specification to verified SoC in a fraction of the time.')


def home_problem(html):
    w = ' [index problem]'
    for o, n in (PROBLEM_H2, PROBLEM_LEAD,
                 ('<span class="tag">Widening data-movement gap</span>', '<span class="tag">The memory wall</span>'),
                 ('<h3>The paths to connect grow with the square</h3>', '<h3>Every chiplet multiplies the paths to connect</h3>'),
                 ('<div class="prob3 mt-s">', PROBLEM_BRIDGE + '<div class="prob3">')):
        html = rep(html, o, n, where=w)
    return rep(html, *PLATFORM_LEAD, where=w)


# r19 (site owner): the technology section states why the platform can be trusted: technology built over decades by the
# most experienced interconnect architects, and proven. Its four cards answer the problem section in order (experience, the
# chiplet and protocol paths, data-movement PPA, the protocol clock); the strip lists the four proofs; the AI layer then sits on top
TECH = (
    ('<h2 class="rv d1">Interconnect technology,<br><span class="grad">proven in silicon.</span></h2>',
     # r24 (site owner): the expertise is decades deep; the heading no longer reads as a product decades in the making
     '<h2 class="rv d1">Deep technology, built on decades of expertise.<br><span class="grad">Proven in silicon.</span></h2>'),
    ("Baya's fabric technology comes from a team that has designed many generations of on-chip interconnects. It is proven on customer "
     "silicon, test chips and emulation, its key algorithms are formally verified, and each design receives dedicated support from "
     "concept to deployment.",
     "Know-how from generations of interconnect in leading SoCs, proven in customer silicon."),
    # r24 (site owner): four short cards, in the site owner's words; no "proprietary" (it can read as non-standard)
    ('<h3>End-to-end connectivity</h3><p>WeaverPro software and WeaveIP system IP on one platform, for any scale, protocol and topology.</p>',
     '<h3>End-to-end connectivity</h3><p>WeaverPro software and WeaveIP system IP on one platform, for any scale, protocol and topology.</p>'),
    ('<h3>Shorter time to market</h3><p>Software-driven design with an AI layer on top, and WeaveIP delivered as a hardened fabric solution.</p>',
     '<h3>Fastest time to market</h3><p>Software-driven design and AI-first integration, with WeaveIP delivered as a hardened fabric solution.</p>'),
    ('<h3>Performance, power and area</h3><p>Fabric optimized for each workload, floorplan and protocol set, then hardened for the target node.</p>',
     '<h3>Best-in-class PPA</h3><p>Fabric optimized for your workload, floorplan and protocols, then hardened for your node.</p>'),
    ('<h3>Verified and proven</h3><p>Proven on customer silicon and test chips and across emulation platforms. Every key algorithm is '
     'formally verified, and the fabric is deadlock-free by construction.</p>',
     '<h3>Reduced risk</h3><p>Proven in multiple tape-outs and test chips. Correct by construction design flow and deadlock-free.</p>'),
    ('<span class="tag">How it is validated</span><ul><li>Proven on customer silicon and test chips</li><li>Fully proven in emulation</li>'
     '<li>Key algorithms formally verified</li><li>Generations of interconnect design</li>',
     # r24: tape-outs, test chips and emulation are in the Reduced risk card; the strip keeps what the cards do not say
     '<span class="tag">Backed by</span><ul><li>Formal verification of key algorithms</li>'),
    ("<p>An AI layer runs across the Baya Platform: from a specification to a verified fabric in FabricStudio, then through integration "
     "with every system IP in AI-native SystemStudio, on Baya's proven fabric technology.</p>",
     "<p>An AI layer runs across the Baya Platform: from a specification to a verified fabric in FabricStudio, then "
     "through integration with every system IP in AI-native SystemStudio.</p>"),
    # r25 (site owner): the strip adds emulation signoff and says each item in fewer words
    ('<span class="tag">Backed by</span><ul><li>Formal verification of key algorithms</li><li>Dedicated support from concept to deployment</li>'
     '<li>ISO 9001 · ISO 26262 certified</li></ul>',
     '<span class="tag">Backed by</span><ul><li>Emulation signoff of every design</li><li>Formally verified key algorithms</li>'
     '<li>Dedicated support, concept to deployment</li><li>ISO 9001 · ISO 26262 certified</li></ul>'),
    # r27 (site owner): the hero lead restarted as four short lines: the problem, Baya's answer, then each product in its own line
    ('<p class="lead rv d2"><b style="color:var(--text);font-weight:500">Any requirement. One platform.</b> Silicon-proven fabric IP and '
     'AI-first system software that connect compute, memory and accelerators in any SoC or chiplet design.</p>',
     # r28 (site owner): no product names (the WeaveIP and WeaverPro marks sit right below); the essence of the solution
     # r29 (site owner): depth of the technology, its architecture, how it is built, and the proof
     '<p class="lead hero-lines rv d2"><b>The most advanced fabric technology, from decades of interconnect expertise.</b>'
     '<span>Unified for any protocol, scalable to many chiplets, with the best PPA.</span>'
     '<span>Software-defined, AI-accelerated and correct by construction.</span>'
     '<span>Proven in customer silicon and test chips.</span></p>'),
    # r20 (site owner): the markets section names market segments and the adoption by leading teams in each
    ('<h2 class="rv d1">From data center<br><span class="grad">to edge.</span></h2><p class="lead rv d2">The same silicon-proven transport '
     'scales from rack-scale AI switching to GPUs, telecom networks, vehicles and the lowest-power edge SoC.</p>',
     # r31 (site owner): the same message in three short sentences, without repeating the segment list
     '<h2 class="rv d1">Adopted by leaders<br><span class="grad">in every market.</span></h2><p class="lead rv d2">Leading silicon '
     # r32 (site owner): deployed by leaders in each market, with the features each segment needs and the performance and efficiency to match
     "teams in each of these markets have deployed Baya's fabric. It brings the features each segment demands, from high-radix "
     'switching to functional safety and the lowest power at the edge, with the performance and efficiency to match.</p>'),
)


def home_technology(html):
    for o, n in TECH:
        html = rep(html, o, n, where=' [index technology]')
    return html


def final(page, html):
    """Last pass: product name and headline claims."""
    html = PERF_N.sub(lambda m: '<div class="n%s"%s data-count="2" data-suffix="×">2×</div><div class="l">higher performance per silicon area</div>'
                      % (m.group(1), m.group(2) or ''), html)
    for old, new in FINAL_RAW:
        if old in html:
            _seen.add(old)
        html = html.replace(old, new)
    if page == 'index':
        html = home_order(html)
        html = home_problem(html)
    if page == 'resources' and GLOSSARY_ADD:
        html = glossary(html)
    for t in FINAL_PAGE.get(page, []):   # (old, new) or (old, new, count)
        html = rep(html, t[0], t[1], n=t[2] if len(t) > 2 else 1, where=' [final:%s]' % page)
    if page == 'index':
        html = home_technology(html)   # r19: after FINAL_PAGE, which settles the strip wording
    return html


def final_check():
    missing = [o for o, _ in FINAL_RAW if o not in _seen]
    if missing:
        raise SystemExit('content.py [final]: never matched: %s' % missing)
