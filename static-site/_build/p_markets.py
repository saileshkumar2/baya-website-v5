"""Markets: overview matrix, featured AI scale-up networking segment with summary visual, condensed segments."""
from common import *
from visuals import emblem

NEEDS = ['Bandwidth', 'Latency &amp; determinism', 'Coherency', 'Multi-die scale', 'Safety &amp; security', 'Power &amp; area']
MATRIX = [
    ('ai-networking', 'AI Scale-up Networking', [3, 3, 1, 3, 2, 2]),
    ('data-center', 'Data Center', [3, 2, 3, 3, 2, 2]),
    ('ai-acceleration', 'AI Acceleration', [3, 2, 2, 3, 1, 2]),
    ('graphics', 'Graphics &amp; Visual Computing', [3, 2, 2, 2, 1, 2]),
    ('infrastructure', 'Networking &amp; Telecom', [3, 3, 1, 2, 2, 2]),
    ('automotive', 'Automotive &amp; Physical AI', [2, 3, 2, 2, 3, 2]),
    ('iot', 'IoT &amp; Edge', [1, 2, 1, 1, 2, 3]),
]

def matrix():
    head = '<tr><th></th>' + ''.join(f'<th>{n}</th>' for n in NEEDS) + '</tr>'
    rows = ''
    for slug, name, lv in MATRIX:
        rows += f'<tr{" class=hl" if slug == "ai-networking" else ""}><th><a href="#{slug}">{name}</a></th>' + ''.join(f'<td><span class="lv lv{v}" aria-label="{["","Moderate","High","Critical"][v]}"><i></i><i></i><i></i></span></td>' for v in lv) + '</tr>'
    return f'''<div class="card mx rv"><div class="tablewrap"><table class="needs">{head}{rows}</table></div>
  <div class="mx-k"><span><span class="lv lv1"><i></i><i></i><i></i></span>Moderate</span><span><span class="lv lv2"><i></i><i></i><i></i></span>High</span><span><span class="lv lv3"><i></i><i></i><i></i></span>Critical</span><em>Baya's view of typical requirements in each market.</em></div></div>'''

def pod_svg():
    g = ''
    tops = [(40 + i*66, 34) for i in range(8)]; bots = [(40 + i*66, 314) for i in range(8)]
    sw = [(196, 150), (296, 150), (196, 210), (296, 210)]
    for (x, y) in tops + bots:
        tx, ty = (x + 24, y + 34) if y < 100 else (x + 24, y)
        tgt = min(sw, key=lambda s: abs(s[0] + 45 - tx) + abs(s[1] + 25 - ty))
        g += f'<path d="M{tx} {ty}L{tgt[0]+45} {tgt[1]+(0 if y<100 else 50)}" stroke="#27d3f5" stroke-opacity=".35" stroke-width="1.4"/>'
    g += ''.join(f'<rect x="{x}" y="{y}" width="48" height="34" rx="6" fill="#0b1a3c" stroke="#9b7dff" stroke-width="1.3"/><text x="{x+24}" y="{y+21}" text-anchor="middle" class="bs">XPU</text>' for x, y in tops + bots)
    g += '<rect x="180" y="136" width="224" height="138" rx="14" fill="rgba(255,158,94,.07)" stroke="#ff9e5e" stroke-width="1.4"/>'
    for (x, y) in sw:
        g += f'<rect x="{x}" y="{y}" width="90" height="50" rx="7" fill="#0b1a3c" stroke="#ff9e5e" stroke-opacity=".8"/>'
        for i in range(4):
            for j in range(2):
                cc = '#2e9bff' if (i in (1, 2)) else '#27d3f5'
                if j == 1 and i in (1, 2) and y > 200: cc = '#ffc531'
                g += f'<rect x="{x+8+i*19}" y="{y+8+j*18}" width="15" height="13" rx="2" fill="none" stroke="{cc}" stroke-width="1.1"/>'
    g += '<text x="292" y="128" text-anchor="middle" class="bl" fill="#ffb98a">Scale-up switch · 4 chiplets of tiles</text>'
    g += '<path d="M404 205H470" stroke="#2ee6b6" stroke-width="2" stroke-dasharray="4 4"/><rect x="470" y="180" width="86" height="50" rx="8" fill="rgba(46,230,182,.08)" stroke="#2ee6b6"/><text x="513" y="202" text-anchor="middle" class="bs">Scale-out</text><text x="513" y="217" text-anchor="middle" class="bs">network</text>'
    g += '<text x="292" y="22" text-anchor="middle" class="bt">One pod: accelerators share memory through the switch</text>'
    return f'<svg class="dg" viewBox="0 0 580 360" role="img" aria-label="An AI scale-up pod: sixteen accelerators connected to a scale-up switch built from four chiplets of tiles, with a link to the scale-out network">{g}</svg>'

SIGNALS = [
    ('~$1T', 'Forecast spending on AI back-end switches, 2026–2030. Scale-up is expected to be more than half of it by 2030.', 'Dell\'Oro Group, July 2026'),
    ('2026', 'Merchant UALink and Ethernet scale-up switches begin to ship, alongside proprietary fabrics.', 'LightCounting, April 2026'),
    ('1,024', 'Accelerators per pod in UALink 1.0, with under 1 µs round-trip latency.', 'UALink Consortium, April 2025'),
    ('2028', 'Custom AI ASICs expected to out-ship GPUs: 10.5 million units against 10.1 million.', 'Omdia, August 2026'),
]
NEEDS_MAP = [
    ('High radix, non-blocking', 'Every port talks to every port at full load.', 'NeuraScale tile array: up to 1.6 Pb/s with 16 chiplets.', 'neurascale'),
    ('Low, deterministic latency', 'Memory semantics only work if latency stays low under load.', 'Under 32 ns maximum latency for 128 ports at 2 GHz.', 'neurascale'),
    ('Fairness and isolation', 'Collectives oversubscribe outputs; tenants share pods.', 'Weighted fair allocation; isolated virtual channels per pod.', 'neurascale'),
    ('Lossless, multi-protocol ports', 'UALink, ESUN and Ultra Ethernet are all in play.', 'Credit-based flow control; UALink, Ethernet, UCIe and AMBA ports.', 'neurascale'),
    ('Grows with chiplets', 'Port counts outgrow one die.', 'Unified D2D: add chiplets to add ports and bandwidth.', 'd2d'),
    ('Ships while the standards move', 'Specs revise yearly; first movers win sockets.', 'Configure in FabricStudio, deliver as hardened tiles.', 'ppi'),
]

MK = [
 ('ai-acceleration', 'AI Acceleration', 'brain', 'Keep every compute tile busy',
  'In an AI accelerator, utilization sets performance more than peak FLOPS. The fabric decides whether weights, activations and partial results arrive on time.',
  ['Sustained bandwidth to HBM and SRAM', 'Hardware multicast and reductions for collectives', 'Custom protocols next to AXI control traffic'],
  ['AI training systems', 'AI inference platforms', 'Custom XPUs', 'Accelerator chiplets'], ['chiffon', 'd2d', 'fabric'], 'ai-accelerator',
  [('Accelerator scalability', 'Large tile arrays and multi-chiplet designs, non-blocking.'), ('Memory bandwidth', 'Less contention between accelerators, caches and memory.'), ('Collectives', 'Multicast, deep VCs and weighted QoS through bursty traffic.'), ('Lower power per packet', 'Forks deferred to the last router; shared wires.'), ('Scale-up ready', 'From single-package clusters to pods.'), ('Faster exploration', 'Workload-driven simulation before RTL.')]),
 ('data-center', 'Data Center', 'server', 'Coherent compute and memory for the data center',
  'Server CPUs, DPUs and CXL memory devices need coherent, high-bandwidth fabrics that scale across chiplets and sockets.',
  ['Many-core coherency with system-level cache', 'CXL memory expansion and pooling', 'RAS, security and telemetry at scale'],
  ['Server CPUs', 'DPUs &amp; SmartNICs', 'CXL memory expansion &amp; pooling', 'Storage controllers', 'Hyperscale platforms'], ['cashmere', 'calico', 'd2d'], 'coherent-cpu',
  [('Scalable coherency', 'Multi-level coherency across clusters, sockets and chiplets.'), ('Predictable latency', 'QoS, congestion isolation and PD-aware tiling bound tail latency.'), ('High sustained bandwidth', 'Wide channels and many parallel networks.'), ('Memory pooling', 'Per-host QoS and isolation for shared CXL memory.'), ('Chiplet-ready', 'Optimized die-to-die communication.'), ('RAS, security &amp; telemetry', 'ECC, fault containment and cross-die telemetry.')]),
 ('infrastructure', 'Infrastructure', 'antenna', 'Predictable latency for networking and 5G',
  'Networking and communications chips move large packet volumes inside tight power, latency and thermal budgets.',
  ['Bounded tail latency under load', 'Many agents and threads per chip', 'Mixed protocols on one fabric'],
  ['5G &amp; Open RAN', 'Network processors', 'Content delivery', 'Edge communications'], ['calico', 'neurascale', 'fabric'], None,
  [('High-performance connectivity', 'Processors, accelerators, memory and packet engines on one transport.'), ('Predictable tail latency', 'Built-in QoS and congestion isolation.'), ('Thread-rich scaling', 'Hundreds of agents per chiplet.'), ('Multi-protocol', 'Diverse IP blocks through one configurable fabric.'), ('High-radix switching', 'Modular switching across dies.'), ('Faster optimization', 'Workload-driven architecture exploration.')]),
 ('automotive', 'Automotive &amp; Physical AI', 'car', 'Mixed-criticality compute for vehicles and robots',
  'Software-defined vehicles and robots put perception, planning and control on one chip. Safety-critical traffic has to stay deterministic next to everything else.',
  ['Isolation between safety-critical and best-effort traffic', 'ISO 26262 safety mechanisms and work products', 'High-bandwidth camera and sensor paths'],
  ['ADAS platforms', 'Zonal &amp; central compute', 'Digital cockpit', 'Robotics &amp; physical AI'], ['calico', 'cashmere', 'chiffon'], 'automotive-adas',
  [('Zonal architectures', 'From distributed ECUs to central compute.'), ('Deterministic mixed-criticality', 'Isolated VCs and weighted QoS.'), ('Functional safety', 'Developed to ISO 26262; ASIL-B targeted Q1 2027, ASIL-D Q2 2027.'), ('Sensor data movement', 'High-bandwidth links among sensors, NPUs and memory.'), ('Chiplet-ready', 'Die-to-die connectivity for automotive chiplets.'), ('Safety case support', 'Safety manual, FMEA and FMEDA.')]),
 ('iot', 'IoT &amp; Edge', 'wifi', 'Low power at the edge',
  'Edge devices run AI next to the sensor, inside tight power, area and cost budgets. The same transport that scales up also scales down.',
  ['Lowest power and area', 'Real-time guarantees for control loops', 'Efficient on-device AI'],
  ['Edge AI', 'Industrial automation', 'Smart gateways', 'Wearables &amp; sensors'], ['calico', 'chiffon', 'fabric'], None,
  [('Power-efficient design', 'For battery-powered, constrained devices.'), ('Heterogeneous processing', 'CPUs, DSPs, NPUs and MCUs on one fabric.'), ('Compact integration', 'Balanced performance, power and area.'), ('Real-time guarantees', 'Weighted QoS and isolated VCs.'), ('Lower power per inference', 'Lean on-device AI fabrics.'), ('Faster exploration', 'Workload-driven simulation.')]),
]

def pcard(k):
    return f'<a href="{PRODUCTS[k][4]}" class="card hov mk-p"><div class="mk-e">{emblem(k)}</div><div>{lockup(k,"sm")}<p>{PRODUCTS[k][5]}</p></div></a>'

def markets():
    sn = subnav('Markets', [('markets.html#overview', 'Overview'), ('markets.html#ai-networking', 'AI Scale-up Networking')] + [(f'markets.html#{m[0]}', m[1]) for m in MK])
    sig = ''.join(f'<div class="sig rv d{i}"><b>{n}</b><p>{t}</p><span>{s}</span></div>' for i, (n, t, s) in enumerate(SIGNALS))
    nm = ''.join(f'<li class="rv d{i%3}"><div class="nm-need"><b>{a}</b><span>{b}</span></div><i aria-hidden="true"></i><a class="nm-ans" href="{PRODUCTS[p][4]}"><span>{c}</span>{lockup(p,"sm")}</a></li>' for i, (a, b, c, p) in enumerate(NEEDS_MAP))
    featured = f'''<section id="ai-networking" class="psec feat-mk" style="--pc:var(--orange);--acc:var(--orange)"><div class="wrap">
  <div class="mk-intro">
    <div><span class="pkind rv">AI Scale-up Networking · new focus</span><h2 class="rv d1">The switch at the centre of the AI pod</h2>
      <p class="lead rv d2">Scale-up networks connect accelerators so they share memory and work as one large processor. Until recently that meant a proprietary fabric. UALink, ESUN and Ultra Ethernet now give chip builders open alternatives, and every one of them needs switch silicon.</p>
      <p class="rv d3" style="margin-top:14px">This is where the fabric problem is hardest and the value is largest: radix, latency, fairness and time to market all decide who wins the socket. NeuraScale was built for exactly this.</p></div>
    <div class="card pod rv d2">{pod_svg()}</div>
  </div>
  <div class="sigs mt">{sig}</div>
  <div class="nm mt">
    <div class="nm-h rv"><span>What the switch must deliver</span><span>How Baya delivers it</span></div>
    <ul>{nm}</ul>
  </div>
  <div class="mk-foot mt-s rv"><div><span class="tag" style="margin:0 0 8px">Who builds these chips</span><div class="chips"><span class="chip">Switch silicon vendors</span><span class="chip">Hyperscaler custom silicon teams</span><span class="chip">Accelerator makers adding scale-up ports</span><span class="chip">Networking OEMs</span></div></div>
    <div class="ctas" style="margin:0"><a class="btn btn-primary" href="reference-designs.html#scale-up-switch">See the reference design{ARROW}</a><a class="btn btn-ghost" href="products.html#neurascale">Explore NeuraScale</a></div></div>
</div></section>'''
    secs = ''
    for i, (slug, name, icon, h2, lead, matters, apps, prods, rd, ben) in enumerate(MK):
        pc = ['var(--violet)', 'var(--blue)', 'var(--cyan)', 'var(--teal)', 'var(--amber)'][i]
        secs += f'''<section id="{slug}" class="psec mk" style="--pc:{pc};--acc:{pc}"><div class="wrap">
  <div class="mk-row">
    <div><div class="mk-ico rv">{ico(icon)}</div><span class="pkind rv">{name}</span><h2 class="rv d1">{h2}</h2><p class="lead rv d2">{lead}</p>
      <ul class="mk-m rv d2">{''.join(f'<li>{m}</li>' for m in matters)}</ul>
      {f'<a class="link rv d3" href="reference-designs.html#{rd}" style="margin-top:16px">See the reference design</a>' if rd else ''}</div>
    <div class="mk-ps rv d2"><span class="tag" style="margin:0 0 4px">Recommended</span>{''.join(pcard(k) for k in prods)}</div>
  </div>
  <details class="more rv"><summary>Applications and capabilities<i></i></summary>
    <div class="chips" style="margin:6px 0 20px">{''.join(f'<span class="chip">{a}</span>' for a in apps)}</div>
    <div class="pfeats">{''.join(f'<div class="pfeat"><h4><i></i>{t}</h4><p>{d}</p></div>' for t, d in ben)}</div></details>
</div></section>'''
    body = hero('Markets', 'Where the fabric matters most', 'Every market here shares one problem: moving more data between more blocks inside a fixed power and schedule budget. Each weights it differently.', btn('Talk to an expert') + btn('See the reference designs', 'reference-designs.html', 'ghost'), fx=None, short=True) + sn + f'''
<section id="overview"><div class="wrap">
  {section_head('At a glance', 'What each market needs from the fabric', 'Six requirements, six markets. Select a market to jump to it.')}
  <div class="mt-m">{matrix()}</div>
</div></section>
{featured}{secs}''' + cta('Building for one of these markets?', 'Tell us what you are building. An architect will map your traffic and constraints to a fabric.', ('Talk to an expert', 'contact.html'), ('Read the evidence', 'evidence.html'))
    return ('markets', 'Markets: AI Scale-up Networking, AI Acceleration, Data Center, Infrastructure, Automotive, IoT', 'Baya Systems fabric IP and design software for AI scale-up networking switches, AI accelerators, data center CPUs and CXL memory, networking infrastructure, automotive and physical AI, and edge devices.', 'markets', body)

PAGES = [markets]
