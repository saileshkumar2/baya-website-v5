"""Markets page: AI Scale-up Networking (new) plus the six markets of the 17 Dec content round
(Data Center, AI Acceleration, Graphics & Visual Computing, Networking & Telecom, Automotive & Physical AI, IoT & Edge),
each with three points and the products that fit it."""
import re

MARKET_PAGE = [
    ('data-center', 'Data Center', 'Coherent at any scale.',
     "When CPUs, GPUs, memory and networking can't move data fast enough, expensive compute sits idle. Baya keeps it busy, from a server SoC to CXL memory and chiplet-based processors.",
     [('Coherent at scale', 'multi-level coherency across CPUs and accelerators.'),
      ('Memory kept close', 'system-level cache and CXL-ready memory paths.'),
      ('Predictable under load', 'QoS and congestion isolation bound tail latency.')],
     ['cashmere', 'calico', 'd2d-ip']),
    ('ai-acceleration', 'AI Acceleration', 'Data at the speed of AI.',
     "Utilization, not peak FLOPS, sets AI performance, and utilization depends on moving data. Baya doesn't build AI chips: we remove the connectivity bottlenecks inside them.",
     [('Built for AI traffic', 'custom protocols, hardware multicast and deep virtual channels.'),
      ('Memory kept fed', 'channels from 8 to 2048 bits between compute, caches and HBM.'),
      ('Chiplet-ready', 'every protocol across dies over one UCIe link.')],
     ['chiffon-ai', 'neurascale', 'd2d-ip']),
    ('graphics', 'Graphics', 'Every pixel, fed on time.',
     'GPUs and visual-computing SoCs stream textures, geometry and frames between shader cores, caches and memory. The fabric decides sustained frame rate and power.',
     [('Sustained bandwidth', 'shader cores and caches fed from high-bandwidth memory.'),
      ('Coherent CPU-GPU memory', 'for unified-memory graphics and compute.'),
      ('Real-time QoS', 'display and frame deadlines kept while compute runs.')],
     ['calico', 'cashmere', 'fabricstudio']),
    ('infrastructure', 'Networking &amp; Telecom', 'Every packet on time.',
     'From 5G and 6G radio access to switches, SmartNICs and the core, network silicon must move huge volumes of data within tight power, latency and thermal budgets.',
     [('Line-rate bandwidth', 'high-radix switching that scales across dies.'),
      ('Deterministic latency', 'built-in QoS and congestion isolation.'),
      ('Lower power per bit', 'one shared transport and fewer hops.')],
     ['calico', 'neurascale', 'cashmere']),
    ('automotive', 'Automotive &amp; Physical AI', 'Safe by design.',
     'Software-defined vehicles and robots centralize compute, AI perception and sensors. Data movement now governs responsiveness and safety.',
     [('Functional safety and security', 'ISO 26262 development, ASIL-B targeted Q1 2027 and ASIL-D Q2 2027.'),
      ('Mixed criticality', 'isolated channels keep safety-critical traffic deterministic.'),
      ('Zonal to central', 'one fabric from zonal controllers to central compute.')],
     ['calico', 'cashmere', 'fabricstudio']),
    ('iot', 'IoT &amp; Edge', 'Big AI, tiny power.',
     'Industrial, gateway and consumer devices process data near their source, in tight power, area and cost budgets. The same transport that scales up also scales down.',
     [('Power and area first', 'right-sized fabrics for constrained devices.'),
      ('Heterogeneous compute', 'CPUs, DSPs, NPUs and MCUs on one fabric.'),
      ('Real-time control', 'weighted QoS for deterministic loops.')],
     ['calico', 'cashmere', 'fabricstudio']),
]
MK_COLOR = {'data-center': 'blue', 'ai-acceleration': 'violet', 'graphics': 'sky', 'infrastructure': 'cyan', 'automotive': 'teal', 'iot': 'amber'}

CARD = re.compile(r'<a href="products\.html#([a-z0-9-]+)" class="card prod[^"]*"[^>]*><div class="emblem-mini">(<svg.*?</svg>)</div>(<span class="lockup sm">.*?)<p[^>]*>(.*?)</p>', re.S)

def product_cards(home_body):
    """Recommended-product cards in the approved style, using each product's emblem from the home page."""
    out = {}
    for slug, emb, lock, desc in CARD.findall(home_body):
        out[slug] = ('<a href="products.html#%s" class="card hov" style="display:grid;grid-template-columns:120px 1fr;gap:16px;align-items:center;padding:12px;border-radius:14px">'
                     '<div style="border-radius:10px;overflow:hidden;line-height:0">%s</div><div>%s<p style="font-size:12.5px;margin-top:6px">%s</p></div></a>') % (slug, emb, lock, desc)
    return out

def sections(home_body):
    cards = product_cards(home_body); out = []
    for k, (id_, name, tag, lead, pts, prods) in enumerate(MARKET_PAGE):
        c = MK_COLOR[id_]
        li = ''.join('<li><b>%s:</b> %s</li>' % p for p in pts)
        out.append('<section id="%s" class="psec mk" style="--pc:var(--%s);--acc:var(--%s)"><div class="wrap">\n'
                   '  <div class="phead%s" style="align-items:start">\n'
                   '    <div><h2 class="rv d1">%s.<br><span class="grad">%s</span></h2><p class="lead rv d2">%s</p>\n'
                   '      <ul class="mk-pts rv d3">%s</ul></div>\n'
                   '    <div class="rv d2" style="display:grid;gap:10px"><span class="tag" style="margin:0 0 4px">Recommended products</span>%s</div>\n'
                   '  </div>\n</div></section>\n' % (id_, c, c, ' rev' if k % 2 else '', name, tag, lead, li, ''.join(cards[p] for p in prods)))
    return ''.join(out)
