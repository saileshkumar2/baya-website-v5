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
    # credibility: point to the sources
    i, j = section_bounds(s, '<section id="problem"')
    sec = s[i:j]
    sec = sec[:sec.rindex('</div></section>')] + '<div class="rv" style="text-align:center;margin-top:26px"><a class="link" href="evidence.html">See the data and sources behind these numbers</a></div></div></section>'
    s = s[:i] + sec + s[j:]
    # markets: add AI Scale-up Networking, six even tiles
    i = s.index('Datacenter to edge'); i = s.rfind('<section', 0, i); j = s.index('</section>', i) + 10
    sec = s[i:j]
    icons = dict(re.findall(r'<a href="markets.html#([a-z-]+)"[^>]*>.*?<div class="ico"[^>]*>(<svg.*?</svg>)', sec, re.S))
    tiles = [('ai-networking', 'AI Scale-up Networking', 'Switch silicon for UALink, ESUN and Ultra Ethernet pods.', ico('network')),
             ('ai-acceleration', 'AI Acceleration', 'Keep accelerators fed at any scale.', icons['ai-acceleration']),
             ('data-center', 'Data Center', 'Coherent CPUs, DPUs and memory at scale.', icons['data-center']),
             ('infrastructure', 'Infrastructure', 'Networking, 5G and packet processing.', icons['infrastructure']),
             ('automotive', 'Automotive &amp; Physical AI', 'Zonal compute, robotics and functional safety.', icons['automotive']),
             ('iot', 'IoT &amp; Edge', 'Lowest power and area for intelligent devices.', icons['iot'])]
    grid = '<div class="g2" style="gap:14px">' + ''.join(
        f'<a href="markets.html#{k}" class="card prod rv d{n%3}" style="padding:24px{";border-color:rgba(255,158,94,.45)" if k=="ai-networking" else ""}"><div class="feat" style="padding:0;overflow:visible"><div class="ico" style="margin-bottom:10px">{sv}</div></div><h3 style="font-size:18px">{t}{" <span class=\"pill-new\">New</span>" if k=="ai-networking" else ""}</h3><p style="font-size:13.5px">{d}</p></a>'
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
    s = body('markets')
    s = rep(s, '<span class="lbl">Markets</span>', '<span class="lbl">Markets</span><a href="markets.html#overview">At a glance</a><a href="markets.html#ai-networking">AI Scale-up Networking</a>')
    overview = f'''<section id="overview" style="padding-bottom:20px"><div class="wrap">
  {section_head('At a glance', 'What each market needs<br><span class="grad">from the fabric.</span>', 'Six requirements, six markets. Select a market to jump to it.')}
  <div class="mt-m">{M.matrix()}</div>
</div></section>'''
    s = rep(s, '<section id="data-center"', overview + ai_networking() + '<section id="data-center"')
    s = s.replace('<span class="chip">AI scale-up infrastructure</span><span class="chip">AI scale-out infrastructure</span><span class="chip">High-radix switch fabrics</span>', '<span class="chip">AI scale-out infrastructure</span><span class="chip">CXL memory expansion</span>')
    return ('markets', 'Markets: AI Scale-up Networking, Data Center, AI Acceleration, Infrastructure, Automotive, IoT', 'Baya Systems fabric IP and design software for AI scale-up networking switches, data center, AI accelerators, networking infrastructure, automotive and physical AI, and edge devices.', 'markets', s)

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
