"""v4: the approved earlier pages (v2 bodies, kept verbatim) plus targeted refinements:
- AI Scale-up Networking market and a needs-at-a-glance matrix on Markets
- WeaveIP + WeaverPro shown as one flow (WeaveIP is configured in FabricStudio)
- links from the problem section to the sourced evidence page
- the glossary moves to Learn (expanded); Resources keeps a pointer
"""
import os, re
from common import *
import p_markets as M

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v2_bodies')
def body(slug): return open(os.path.join(D, slug + '.body.html')).read()

def rep(s, a, b, count=1):
    assert a in s, ('refine: text not found', a[:80])
    return s.replace(a, b, count)

def section_bounds(s, marker):
    i = s.index(marker); i = s.rfind('<section', 0, i + 1) if not marker.startswith('<section') else i
    j = s.index('</section>', i) + len('</section>')
    return i, j

def kpis(items):
    return '<div class="kpis kq" style="--n:4">' + ''.join(f'<div class="rv d{i}"><div class="k">{k}</div><div class="n grad">{n}</div><div class="l">{l}</div></div>' for i,(k,n,l) in enumerate(items)) + '</div>'

HOME_KPIS = kpis([('Up to','3×','faster time to market'),('Up to','2×','performance per silicon area'),('Up to','256','chiplet scalability'),('Silicon','Proven','tape-outs · test chips · emulation · formal')])

# ---------------- home ----------------
def home():
    s = body('index')
    a = s.index('<div class="kpis" style="--n:4">'); b = s.index('<section id="film">')
    s = s[:a] + HOME_KPIS + '\n' + s[b:]
    # one flow, not "use either"
    s = rep(s, 'Use either, or both together.', 'Every WeaveIP fabric is configured and generated in FabricStudio, so the two work as one flow from spec to tape-out.')
    s = rep(s, '<small>System IP</small>', '<small>System connectivity IP</small>')
    s = rep(s, '<small>System software</small>', '<small>System design software</small>')
    s = rep(s, 'Bandwidth, energy, scale, schedule and risk now all hinge on how data moves. Drag the slider to watch the paths multiply.',
            'Data movement is now the bottleneck. Compute outgrows memory bandwidth every year, moving a byte costs far more energy than computing on it, every block added multiplies the paths to connect, interconnect standards change yearly, and first-time-right silicon has become the exception.')
    s = rep(s, '<span class="pillar-badge ppa">Best PPA</span><span class="tag" style="margin:0">66% higher performance · 33% lower area · soft or hardened</span>',
            '<span class="pillar-badge ppa">Best PPA · Zero risk</span>')
    s = rep(s, '<span class="pillar-badge ttm">Fastest TTM</span><span class="tag" style="margin:0">Spec to verified SoC · minutes per iteration · three design steps</span>',
            '<span class="pillar-badge ttm">Fastest time to market</span>')
    wp = '<div style="display:flex;align-items:center;gap:16px;margin:44px 0 18px" class="rv"><img src="assets/img/weaverpro.webp"'
    s = rep(s, wp, '<p class="pillar-note rv">Delivered as soft IP or as a hardened fabric solution.</p>' + wp)
    s = s.replace('<div style="display:flex;align-items:center;gap:16px;margin:', '<div class="pillar-row" style="display:flex;align-items:center;gap:16px;margin:')
    # the extra NeuraScale feature under the product grid: the grid already lists NeuraScale
    i = s.index('<section style="padding-top:20px"><div class="wrap"><a href="products.html#neurascale" class="card rv"'); j = s.index('</section>', i) + 10
    s = s[:i] + s[j:]
    # credibility: point to the sources
    i, j = section_bounds(s, '<section id="problem"')
    sec = s[i:j]
    sec = sec[:sec.rindex('</div></section>')] + '<div class="rv" style="text-align:center;margin-top:26px"><a class="link" href="evidence.html">See the data and sources behind these numbers</a></div></div></section>'
    s = s[:i] + sec + s[j:]
    # markets: add AI Scale-up Networking, six even tiles
    i = s.index('Datacenter to edge'); i = s.rfind('<section', 0, i); j = s.index('</section>', i) + 10
    sec = s[i:j]
    icons = dict(re.findall(r'<a href="markets.html#([a-z-]+)"[^>]*>.*?<div class="ico"[^>]*>(<svg.*?</svg>)', sec, re.S))
    GFX = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12L4 7.5M12 12v9"/></svg>'
    tiles = [('ai-networking', 'AI Scale-up Networking', 'Switch silicon for UALink, ESUN and Ultra Ethernet pods.', ico('network')),
             ('data-center', 'Data Center', 'Coherent CPUs, memory and chiplets at scale.', icons['data-center']),
             ('ai-acceleration', 'AI Acceleration', 'Keep accelerators fed at any scale.', icons['ai-acceleration']),
             ('graphics', 'Graphics &amp; Visual Computing', 'Every pixel, fed on time.', GFX),
             ('infrastructure', 'Networking &amp; Telecom', '5G and 6G, switching, SmartNICs and packet processing.', icons['infrastructure']),
             ('automotive', 'Automotive &amp; Physical AI', 'Zonal compute, robotics, safety and security.', icons['automotive']),
             ('iot', 'IoT &amp; Edge', 'Lowest power and area for intelligent devices.', icons['iot'])]
    grid = '<div class="g2" style="gap:14px">' + ''.join(
        f'<a href="markets.html#{k}" class="card prod rv d{n%3}" style="padding:24px{";border-color:rgba(255,158,94,.45);grid-column:1/-1" if k=="ai-networking" else ""}"><div class="feat" style="padding:0;overflow:visible"><div class="ico" style="margin-bottom:10px">{sv}</div></div><h3 style="font-size:18px">{t}{" <span class=\"pill-new\">New</span>" if k=="ai-networking" else ""}</h3><p style="font-size:13.5px">{d}</p></a>'
        for n, (k, t, d, sv) in enumerate(tiles)) + '</div>'
    a = sec.index('<div class="g2" style="gap:14px">'); b = sec.rindex('</div>\n</div></div></section>')
    sec = sec[:a] + grid + sec[b + 6:]
    sec = sec.replace('rack-scale AI switching.', 'the switch at the centre of an AI pod.')
    s = s[:i] + sec + s[j:]
    return ('index', 'Home', 'Baya Systems builds network-on-chip and chiplet fabric IP (WeaveIP) and AI-first design software (WeaverPro) that move data between CPUs, accelerators, memory and I/O in SoCs and multi-die systems.', 'home', s)

def technology():
    return ('technology', 'Technology: Unified Fabric', 'Software-defined unified fabric technology: one transport for coherent, non-coherent and custom protocols, scaling to 256 chiplets with best-in-class PPA.', 'technology', body('technology'))

def products():
    import json
    JSONLD['products'] = [json.dumps({'@context':'https://schema.org','@type':'Product','name':n,'brand':{'@type':'Brand','name':'Baya Systems'},'description':d,'category':'Semiconductor IP'}) for n,d in [('WeaveIP','Network-on-chip and chiplet fabric IP: Calico, Cashmere, Chiffon-AI, NeuraScale and Unified D2D, as soft IP or a hardened fabric solution, configured in FabricStudio.'),('WeaverPro','AI-first system design software for SoC and chiplet connectivity: CacheStudio, FabricStudio and SystemStudio.')]]
    s = body('products')
    a = s.index('<div class="kpis" style="--n:4">'); b = s.index('</div></div></div></div>', a) + len('</div></div></div></div>') - 6
    s = s[:a] + kpis([('WeaveIP','5','IP families, one transport'),('Up to','256','chiplets, one fabric'),('Up to','2×','performance per silicon area'),('Delivered','2','ways: soft or hardened')]) + s[b:]
    s = rep(s, 'Use either on its own, or both, from concept to silicon.', 'Every WeaveIP fabric is configured and generated in FabricStudio, so IP and software work as one flow from concept to silicon.')
    # segment table and per-fabric rows: Graphics added, Infrastructure -> Networking & telecom (17 Dec content round)
    SEG = {'calico': 'High-bandwidth frame and texture traffic', 'cashmere': 'Coherent CPU-GPU memory',
           'chiffon-ai': 'Multicast to shader cores', 'neurascale': 'Multi-die GPU switching'}
    s = rep(s, '<table class="spec fam" style="min-width:880px"><thead><tr><th>Fabric</th><th>Datacenter</th><th>AI acceleration</th><th>Infrastructure</th><th>Automotive</th><th>Edge IoT</th></tr></thead>',
            '<table class="spec fam" style="min-width:1030px"><thead><tr><th>Fabric</th><th>Datacenter</th><th>AI acceleration</th><th>Graphics</th><th>Networking &amp; telecom</th><th>Automotive</th><th>Edge IoT</th></tr></thead>')
    a = s.index('<table class="spec fam"'); b = s.index('</table>', a); table = s[a:b]
    def row(m):
        cells = re.findall(r'<td>(.*?)</td>', m.group(2)); assert len(cells) == 5
        return m.group(0).replace(m.group(2), ''.join('<td>%s</td>' % c for c in cells[:2] + [SEG[m.group(1)]] + cells[2:]))
    table, n = re.subn(r'<tr><td><a href="products\.html#([a-z0-9-]+)">.*?</div></td>((?:<td>.*?</td>){5})</tr>', row, table, flags=re.S)
    assert n == 4, n
    s = s[:a] + table + s[b:]
    def segrow(m):
        sec = s.rfind('<section id="', 0, m.start()); fam = re.match(r'<section id="([a-z0-9-]+)"', s[sec:]).group(1)
        items = re.findall(r'<div><span>(.*?)</span><b>(.*?)</b></div>', m.group(1))
        items[2] = ('Networking &amp; telecom', items[2][1])
        if fam in SEG: items = items[:2] + [('Graphics', SEG[fam])] + items[2:]
        return '<div class="segrow rv' + (' seg6' if fam in SEG else '') + '">' + ''.join('<div><span>%s</span><b>%s</b></div>' % i for i in items) + '</div>'
    s, n = re.subn(r'<div class="segrow rv">((?:<div><span>.*?</span><b>.*?</b></div>){5})</div>', segrow, s)
    assert n == 3, n
    return ('products', 'Products: WeaveIP and WeaverPro', 'WeaveIP system IP (Calico, Cashmere, Chiffon-AI, NeuraScale, Unified D2D, hardened fabric solution) and WeaverPro system software (FabricStudio, CacheStudio, SystemStudio).', 'products', s)

# ---------------- markets ----------------
def ai_networking():
    sig = ''.join(f'<div class="sig rv d{i}"><b>{n}</b><p>{t}</p><span>{src}</span></div>' for i, (n, t, src) in enumerate(M.SIGNALS))
    nm = ''.join(f'<li class="rv d{i%3}"><div class="nm-need"><b>{a}</b><span>{b}</span></div><i aria-hidden="true"></i><a class="nm-ans" href="{PRODUCTS[p][4]}"><span>{c}</span>{lockup(p,"sm")}</a></li>' for i, (a, b, c, p) in enumerate(M.NEEDS_MAP))
    return f'''<section id="ai-networking" class="psec feat-mk" style="--pc:var(--orange);--acc:var(--orange)"><div class="wrap">
  <div class="mk-intro">
    <div><span class="pkind rv">AI Scale-up Networking · new</span><h2 class="rv d1">The switch inside<br><span class="grad">every AI pod.</span></h2>
      <p class="lead rv d2">Scale-up networks connect accelerators so they share memory and work as one large processor. Until recently that meant a proprietary fabric. UALink, ESUN and Ultra Ethernet now give chip builders open alternatives, and every one of them needs switch silicon.</p>
      <p class="rv d3" style="margin-top:14px">This is where the fabric problem is hardest and the value is largest: radix, latency, fairness and time to market decide who wins the socket. NeuraScale, Unified D2D and the hardened fabric solution were built for exactly this.</p></div>
    <div class="card pod rv d2">{M.pod_svg()}</div>
  </div>
  <div class="sigs mt">{sig}</div>
  <div class="mnm mt">
    <div class="nm-h rv"><span>What the switch must deliver</span><span>How Baya delivers it</span></div>
    <ul>{nm}</ul>
  </div>
  <div class="mk-foot mt-s rv"><div><span class="tag" style="margin:0 0 8px">Who builds these chips</span><div class="chips"><span class="chip">Switch silicon vendors</span><span class="chip">Hyperscaler custom silicon teams</span><span class="chip">Accelerator makers adding scale-up ports</span><span class="chip">Networking OEMs</span></div></div>
    <div class="ctas" style="margin:0"><a class="btn btn-primary" href="reference-designs.html#scale-up-switch">See the reference design{ARROW}</a><a class="btn btn-ghost" href="products.html#neurascale">Explore NeuraScale</a></div></div>
</div></section>'''

def markets():
    import p_mk
    s = body('markets')
    s = rep(s, 'becomes the defining design problem. Silicon-proven fabric IP and AI-first design software for every segment.</p>',
            'becomes the defining design problem. Silicon-proven fabric IP and AI-first design software for every segment, from AI pods and telecom networks to vehicles and the edge.</p>')
    old = ('<a href="markets.html#data-center">Data Center</a><a href="markets.html#ai-acceleration">AI Acceleration</a>'
           '<a href="markets.html#infrastructure">Infrastructure</a><a href="markets.html#automotive">Automotive &amp; Physical AI</a>'
           '<a href="markets.html#iot">IoT &amp; Edge</a>')
    s = rep(s, '<span class="lbl">Markets</span>' + old,
            '<span class="lbl">Markets</span><a href="markets.html#overview">At a glance</a><a href="markets.html#ai-networking">AI Scale-up Networking</a>'
            '<a href="markets.html#data-center">Data Center</a><a href="markets.html#ai-acceleration">AI Acceleration</a><a href="markets.html#graphics">Graphics</a>'
            '<a href="markets.html#infrastructure">Networking &amp; Telecom</a><a href="markets.html#automotive">Automotive &amp; Physical AI</a><a href="markets.html#iot">IoT &amp; Edge</a>')
    overview = ('<section id="overview" style="padding-bottom:20px"><div class="wrap">\n  '
                + section_head('At a glance', 'Seven markets.<br><span class="grad">What each needs from the fabric.</span>', 'Six requirements across seven markets. Select a market to jump to it.')
                + '\n  <div class="mt-m">' + M.matrix() + '</div>\n</div></section>')
    i = s.index('<section id="data-center"'); j = s.index('<section class="cta-band">')
    s = s[:i] + overview + ai_networking() + p_mk.sections(body('index')) + s[j:]
    return ('markets', 'Markets: AI Scale-up Networking, Data Center, AI Acceleration, Graphics, Networking and Telecom, Automotive, IoT',
            'Baya Systems fabric IP and design software for AI scale-up networking, data center, AI acceleration, graphics and visual computing, networking and telecom, automotive and physical AI, and IoT and edge.', 'markets', s)

# ---------------- resources ----------------
def resources():
    s = body('resources')
    i = s.index('<section id="glossary"'); j = s.index('</section>', i) + 10
    gl = f'''<section id="glossary" class="psec"><div class="wrap">
  {section_head('Glossary', 'The language<br><span class="grad">of on-chip fabric.</span>', 'The glossary now lives in Learn, with 80 terms alongside NoC fundamentals, a history of on-chip connectivity and five reference designs.')}
  <div class="ctas rv" style="margin-top:28px"><a class="btn btn-primary" href="learn.html#glossary">Open the glossary{ARROW}</a><a class="btn btn-ghost" href="learn.html#fundamentals">NoC fundamentals</a></div>
</div></section>'''
    s = s[:i] + gl + s[j:]
    return ('resources', 'Resources: Blog, White Papers, Webinars, Videos, Podcasts and Glossary', 'Blog posts, white papers, webinars, videos and the Tech Threads podcast from Baya Systems on SoC and chiplet data movement.', 'resources', s)

def news():    return ('news', 'News', 'Baya Systems press releases, media coverage, newsletters, events and awards.', 'news', body('news'))
def company(): return ('company', 'Company', 'About Baya Systems: mission, leadership, board, investors, partners, careers, offices and quality.', 'company', body('company'))
def support(): return ('customer-support', 'Customer Support', 'Baya Systems customer support portal, tickets and documentation.', 'support', body('customer-support'))
def contact(): return ('contact', 'Contact', 'Contact Baya Systems for product inquiries, partnerships, sales, press and support.', 'contact', body('contact'))
def careers(): return ('careers', 'Careers', 'Careers at Baya Systems: build the connectivity platform for intelligent compute in Santa Clara, Austin, Cambridge and Bengaluru.', 'company', body('careers'))

PAGES = [home, technology, products, markets, resources, news, company, support, contact, careers]
