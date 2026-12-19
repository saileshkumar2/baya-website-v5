"""Learn hub: NoC history, fundamentals, FAQ, glossary; reference designs; evidence & sources."""
import json, math, itertools
from common import *
import common
from p_rest import GLOSS

# ======================================================================
#  small SVG helpers
# ======================================================================
def svg(w, h, inner, label, cls='dg'):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">{inner}</svg>'

def node(x, y, r=7, c='#6aa8ff'):
    return f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" rx="3" fill="#0b1a3c" stroke="{c}" stroke-width="1.6"/>'

def topo(kind):
    c = '#6aa8ff'; L = lambda x1, y1, x2, y2, o=.55: f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-opacity="{o}" stroke-width="1.6"/>'
    g = ''
    if kind == 'ring':
        pts = [(80 + 52*math.cos(2*math.pi*i/8 - math.pi/2), 70 + 52*math.sin(2*math.pi*i/8 - math.pi/2)) for i in range(8)]
        g += f'<circle cx="80" cy="70" r="52" fill="none" stroke="{c}" stroke-opacity=".55" stroke-width="1.6"/>' + ''.join(node(x, y) for x, y in pts)
    elif kind == 'mesh':
        xs = [26, 62, 98, 134]; ys = [22, 58, 94, 130]
        g += ''.join(L(26, y, 134, y) for y in ys) + ''.join(L(x, 22, x, 130) for x in xs) + ''.join(node(x, y) for x in xs for y in ys)
    elif kind == 'torus':
        xs = [26, 62, 98, 134]; ys = [22, 58, 94, 130]
        g += ''.join(L(26, y, 134, y) for y in ys) + ''.join(L(x, 22, x, 130) for x in xs)
        g += ''.join(f'<path d="M26 {y}C6 {y} 6 {y-14} 26 {y-14}" fill="none" stroke="{c}" stroke-opacity="0"/>' for y in ys)
        g += ''.join(f'<path d="M134 {y}Q152 {y} 152 {y-10}Q152 {y-24} 80 {y-24}" fill="none" stroke="#ffc531" stroke-opacity=".45" stroke-width="1.2"/>' for y in ys[1:2])
        g += f'<path d="M134 22C158 22 158 130 134 130" fill="none" stroke="#ffc531" stroke-opacity=".55" stroke-width="1.3"/><path d="M26 22C2 22 2 130 26 130" fill="none" stroke="#ffc531" stroke-opacity=".55" stroke-width="1.3"/>'
        g += ''.join(node(x, y) for x in xs for y in ys)
    elif kind == 'crossbar':
        ys = [24, 50, 76, 102, 128]
        g += ''.join(L(20, y, 140, y, .35) for y in ys) + ''.join(L(40 + i*20, 14, 40 + i*20, 138, .35) for i in range(5))
        g += ''.join(f'<circle cx="{40+i*20}" cy="{ys[j]}" r="2.6" fill="{c}" opacity=".8"/>' for i in range(5) for j in range(5))
    elif kind == 'tree':
        lv = [[(80, 18)], [(40, 66), (120, 66)], [(20, 118), (60, 118), (100, 118), (140, 118)]]
        g += L(80, 18, 40, 66) + L(80, 18, 120, 66) + ''.join(L(px, 66, x, 118) for px, xs in [(40, (20, 60)), (120, (100, 140))] for x in xs)
        g += ''.join(node(x, y) for row in lv for x, y in row)
    elif kind == 'clos':
        cols = [24, 80, 136]; ys = [26, 62, 98, 134]
        g += ''.join(L(cols[0], a, cols[1], b, .3) for a in ys for b in ys) + ''.join(L(cols[1], a, cols[2], b, .3) for a in ys for b in ys)
        g += ''.join(node(x, y) for x in cols for y in ys)
    return f'<svg class="topo" viewBox="0 0 160 150" role="img" aria-label="{kind} topology">{g}</svg>'

# ======================================================================
#  LEARN HUB
# ======================================================================
HISTORY = [
    ('1990s', 'Shared buses', 'Each SoC vendor used its own on-chip bus. One transfer at a time, and every block on the bus sees every transaction.'),
    ('1996', 'Arm AMBA', 'Arm publishes AMBA, an open on-chip bus specification, so blocks from different suppliers can share one interface.'),
    ('1999', 'AMBA 2 and AHB', 'Pipelined, multi-manager buses. Bandwidth improves, but the bus is still one shared resource.'),
    ('2000', 'The first packet-switched proposals', 'Guerrier and Greiner propose SPIN, a packet-switched on-chip interconnect, at DATE 2000.'),
    ('2001', '"Route packets, not wires"', 'Dally and Towles argue that an on-chip network should replace global wiring, at an estimated area overhead of about 6.6%.'),
    ('2002', 'NoC as an SoC paradigm', 'Benini and De Micheli\'s "Networks on Chips: A New SoC Paradigm" (IEEE Computer) brings network design methods to SoC design.'),
    ('2003', 'AMBA 3 AXI', 'Separate read and write channels, multiple outstanding transactions and register slices: the interface that made packetized fabrics practical.'),
    ('2007', 'Many-core meshes in silicon', 'Research and commercial chips with tens of cores ship with 2D mesh networks, showing that NoCs scale where buses cannot.'),
    ('2011', 'AMBA 4 ACE', 'Hardware cache coherency across clusters arrives in mainstream mobile SoCs.'),
    ('2013', 'AMBA 5 CHI', 'A packet-based coherent protocol designed for distributed networks rather than buses, with home nodes and system-level cache slices.'),
    ('2017+', 'Coherent meshes in servers', 'Server CPUs move from rings to meshes as core counts climb past a few dozen.'),
    ('2022', 'UCIe and the chiplet era', 'An open die-to-die standard lets fabrics span several dies in one package. The fabric now crosses die boundaries.'),
    ('2025', 'A year of new standards', 'UALink 1.0 (April), PCIe 7.0 and Ultra Ethernet 1.0 (June), UCIe 3.0 (August) and CXL 4.0 (November).'),
    ('2026', 'Scale-up goes open', 'ESUN 1.0 (March) and UALink 2.0 extend open scale-up networking for AI pods.'),
    ('Next', 'Unified fabrics', 'One transport for coherent, non-coherent and custom traffic, on one die or across many, designed in software from the workload.'),
]

CHAPTERS = [
 ('why', 'Why a network on chip', None,
  '<p>Early SoCs connected their blocks with a shared bus: one transfer at a time, with every block listening. As block counts grew, designers moved to crossbars, which allow parallel transfers but grow with the square of the port count and turn into a wiring problem.</p>'
  '<p>A network on chip (NoC) replaces global wires with routers and links. Blocks send packets, and the network carries them hop by hop. Wires are shorter and pipelined, bandwidth scales with the network, and a new block attaches through a standard network interface instead of new wiring. Dally and Towles summed it up in 2001 as "route packets, not wires", and estimated the area overhead of a simple on-chip network at about 6.6%.</p>'
  '<p>Today the question is no longer whether to use a NoC but how to shape it. Topology, protocols, quality of service and physical layout together decide what the chip delivers.</p>',
  ['NoC', 'Bus', 'Crossbar', 'Router'], 'Dally &amp; Towles, "Route Packets, Not Wires", DAC 2001. Benini &amp; De Micheli, "Networks on Chips: A New SoC Paradigm", IEEE Computer, 2002.'),
 ('topology', 'Topology', 'topos',
  '<p>Topology is the shape of the network: which routers connect to which. A <b>ring</b> is simple and cheap, but latency grows with the number of nodes. A <b>2D mesh</b> matches the floorplan of a tiled chip and scales well. A <b>torus</b> adds wrap-around links to cut the average distance. <b>Trees</b> suit traffic that converges on a few targets such as memory controllers. A <b>crossbar</b> gives one hop between any pair, but its area grows with the square of the ports, so it is used locally. Multi-stage <b>Clos</b> networks build large non-blocking switches from smaller ones.</p>'
  '<p>Two numbers summarise a topology: <b>diameter</b>, the worst-case hop count, and <b>bisection bandwidth</b>, the bandwidth across the cut that splits the network in half. Real SoCs rarely use one textbook shape. The best topology follows the traffic and the floorplan.</p>',
  ['Mesh', 'Torus', 'Bisection bandwidth', 'Diameter'], 'Dally &amp; Towles, Principles and Practices of Interconnection Networks, 2004. Clos, "A Study of Non-Blocking Switching Networks", Bell System Technical Journal, 1953.'),
 ('routing', 'Routing', None,
  '<p>Routing decides the path a packet takes. <b>Deterministic</b> routing, such as dimension-order (XY) routing in a mesh, always takes the same path. It is simple, keeps packets in order and is easy to prove deadlock-free. <b>Adaptive</b> routing picks among several paths based on congestion, which helps under uneven load but complicates ordering and deadlock rules.</p>'
  '<p>Routes can be computed at each router from the destination address, or chosen at the source and carried in the packet header. Most SoC fabrics combine fixed routes for ordered traffic with route choice or load balancing where ordering does not matter.</p>',
  ['XY routing', 'Adaptive routing', 'Hop'], 'Glass &amp; Ni, "The Turn Model for Adaptive Routing", ISCA 1992.'),
 ('flow', 'Flow control', None,
  '<p>Flow control decides when a packet may use a buffer or a link. Packets are split into <b>flits</b>, the unit a link carries in one cycle. <b>Store-and-forward</b> waits for the whole packet before sending it on. <b>Virtual cut-through</b> forwards as soon as the header arrives, if the next buffer can hold the whole packet. <b>Wormhole</b> forwards flit by flit with small buffers, the usual choice on chip.</p>'
  '<p><b>Credit-based</b> flow control keeps the network lossless: a sender transmits only when the receiver has advertised free buffer space. Backpressure then propagates upstream instead of packets being dropped.</p>',
  ['Flit', 'Wormhole', 'Credit-based flow control', 'Backpressure'], 'Dally &amp; Towles, Principles and Practices of Interconnection Networks, chapters 12–13.'),
 ('deadlock', 'Virtual channels and deadlock', None,
  '<p>A deadlock happens when packets wait on each other in a cycle and none can move. <b>Routing deadlocks</b> come from cyclic dependencies between links. <b>Protocol deadlocks</b> come from message classes, for example when responses are stuck behind requests that need those responses.</p>'
  '<p><b>Virtual channels</b> (VCs) give one physical link several independent buffer queues. Putting message classes on separate VCs breaks protocol deadlocks, and routing rules such as the turn model or escape channels break routing cycles. Freedom from deadlock can be checked formally on the <b>channel dependency graph</b>: if the graph has no cycles, the network cannot deadlock. Baya fabrics are generated so that this holds by construction.</p>',
  ['Deadlock', 'VC (Virtual channel)', 'CDG (Channel Dependency Graph)'], 'Dally &amp; Seitz, "Deadlock-Free Message Routing in Multiprocessor Interconnection Networks", IEEE Trans. Computers, 1987.'),
 ('qos', 'Quality of service and arbitration', None,
  '<p>When several flows want the same link, an arbiter decides who goes first. Round-robin is fair per input but not per flow: a source far from its destination can end up with a fraction of the bandwidth of a nearby one. Weighted and age-based arbitration correct this.</p>'
  '<p>Quality of service (QoS) builds on arbitration. Traffic classes reserve a share of bandwidth, latency-critical traffic gets priority, and unused bandwidth is shared. Isolating classes on separate virtual channels avoids <b>head-of-line blocking</b>, where one stalled packet holds up unrelated traffic behind it. For mixed workloads, such as camera input next to bulk DMA, QoS is what keeps tail latency predictable.</p>',
  ['QoS', 'Arbitration', 'Head-of-line blocking'], ''),
 ('protocols', 'Protocols and layering', None,
  '<p>Blocks speak protocols such as AMBA AXI for loads and stores, ACE or CHI for coherent caches, or a custom message protocol for an accelerator. A well-structured fabric separates the <b>protocol layer</b>, which understands transactions and ordering, from the <b>transport layer</b>, which only moves packets. Network interfaces at the edge translate each protocol into packets.</p>'
  '<p>That separation is what lets one transport carry coherent, non-coherent and custom traffic, and lets the same transport cross a die boundary without changing what each block sees.</p>',
  ['AXI', 'CHI', 'Transport', 'Protocol'], 'Arm, AMBA AXI and ACE Protocol Specification; AMBA CHI Architecture Specification.'),
 ('coherency', 'Cache coherency at scale', None,
  '<p>Coherency keeps caches that hold the same address consistent. Small systems <b>snoop</b>: every request is broadcast to every cache. Larger systems use <b>directories</b> or <b>snoop filters</b> at home nodes that track which caches may hold a line, so requests go only where they are needed. Interleaving addresses across many home nodes and system-level cache slices spreads the load.</p>'
  '<p>At multi-chiplet scale, coherency becomes hierarchical. Clusters stay coherent locally, and a second level keeps clusters, sockets or dies coherent with each other.</p>',
  ['Home node', 'Snoop filter', 'System-level cache (SLC)', 'Directory'], 'Sorin, Hill &amp; Wood, A Primer on Memory Consistency and Cache Coherence, 2nd ed., 2020.'),
 ('physical', 'Physical design of the fabric', None,
  '<p>On advanced nodes, wire delay does not shrink the way gate delay does, so long wires need repeaters and pipeline stages. A fabric has to be planned with the floorplan: router placement, link lengths, pipeline registers, clock-domain crossings and power domains all affect timing closure and area.</p>'
  '<p><b>Tiling</b>, replicating a hardened fabric tile across the die, turns one large closure problem into many identical small ones. Getting the physical plan right early avoids the late loop of timing failures and re-architecture.</p>',
  ['Tiling', 'Clock domain', 'Pipelining'], 'Ho, Mai &amp; Horowitz, "The Future of Wires", Proceedings of the IEEE, 2001.'),
 ('chiplets', 'Chiplets and die-to-die links', None,
  '<p>Chiplets split a system across several dies in one package to improve yield, mix process nodes and reuse silicon. The fabric then has to cross die boundaries through die-to-die (D2D) links such as UCIe.</p>'
  '<p>D2D links add latency and carry less bandwidth per millimetre than on-die wiring. A good fabric packetizes traffic efficiently across the boundary, keeps protocol semantics such as ordering and coherency intact, and avoids sending traffic across dies when it does not need to.</p>',
  ['UCIe', 'D2D (die-to-die)', 'Chiplet'], 'UCIe Consortium, Universal Chiplet Interconnect Express Specification.'),
 ('scaleup', 'Scale-up switching', None,
  '<p>A <b>scale-up</b> network connects accelerators so they can share memory with load and store semantics, at higher bandwidth and lower latency than a scale-out network. UALink 1.0 defines pods of up to 1,024 accelerators with under 1 µs round trip. ESUN and Ultra Ethernet bring Ethernet-based alternatives.</p>'
  '<p>The switch at the centre of the pod needs very high radix, non-blocking behaviour under full load, fairness between ports, lossless delivery and isolation between virtual pods. A monolithic crossbar\'s area grows with the square of its port count. Building the switch from replicated tiles connected by an on-chip network keeps growth close to linear and lets the switch span several chiplets.</p>',
  ['Scale-up', 'Scale-out', 'Radix', 'Non-blocking'], 'UALink Consortium, UALink 200G 1.0 Specification, 2025. OCP, ESUN Base Specification 1.0, 2026.'),
 ('verify', 'Verifying a fabric', None,
  '<p>Fabric bugs are system bugs: they appear only when many blocks interact, so they are expensive to find late. Three kinds of verification matter. <b>Functional</b>: every transaction arrives intact and in order. <b>Deadlock freedom</b>: proven formally, rather than hoped for in simulation. <b>Performance</b>: bandwidth and latency checked against real traffic before RTL is frozen.</p>'
  '<p>Emulating the fabric together with the rest of the design catches integration issues that block-level tests miss. In the 2026 Wilson Research Group study, only 5% of IC/ASIC projects reported first-silicon success, which is a strong argument for designing fabric correctness in rather than testing it in.</p>',
  ['Formal verification', 'Emulation', 'First-silicon success'], 'Siemens EDA &amp; Wilson Research Group, 2026 Functional Verification Study.'),
]

FAQ = [
 ('What is a network-on-chip (NoC)?',
  'A network-on-chip is the on-chip interconnect that moves data between the blocks of a chip, such as CPUs, accelerators, memory controllers and I/O, using routers and packets instead of dedicated wires or a shared bus. It is the backbone of every modern SoC and chiplet system.'),
 ('Should we build our NoC in-house or license NoC IP?',
  'Build in-house only if the interconnect itself is your differentiation and you can staff a dedicated fabric team for architecture, verification and physical design across several chip generations. Most teams get more from licensing a proven transport and keeping control of what is specific to them: topology, traffic classes, custom protocols and software integration. With Baya, that control stays with you: you configure the fabric in FabricStudio, can define your own protocol on Chiffon-AI, and can take it as soft IP or as a hardened fabric.'),
 ('How should we evaluate NoC IP?',
  'Ask for evidence in silicon. Run your own traffic, not a datasheet benchmark, and compare bandwidth, tail latency and area at the same configuration. Check how deadlock freedom is proven, how the fabric is closed physically at your node (tiling, pipelining, clock crossings), how coherent and custom protocols coexist, how it crosses die boundaries, what safety and security features exist, and how fast you can iterate when the architecture changes. Feature lists alone do not separate vendors; results on your workload do.'),
 ('What does Baya Systems offer?',
  'Two products. WeaveIP is the fabric IP: Calico (non-coherent), Cashmere (cache-coherent), Chiffon-AI (custom protocol), NeuraScale (scale-up switch fabric) and Unified D2D, delivered as soft IP or as a hardened fabric solution. WeaverPro is the design software: CacheStudio, FabricStudio and SystemStudio, which take a design from workload to verified, integrated SoC.'),
 ('What is the difference between scale-up and scale-out?',
  'Scale-up connects accelerators inside a pod so they can share memory directly, with very low latency and memory semantics (load and store). Scale-out connects pods across a data center over a network, with higher latency and message semantics. UALink and ESUN target scale-up; Ultra Ethernet targets scale-out and also informs scale-up Ethernet.'),
 ('What are UALink, ESUN and Ultra Ethernet?',
  'Open interconnect standards for AI systems. UALink 1.0 (2025) defines a memory-semantic scale-up interconnect for up to 1,024 accelerators per pod. ESUN (Ethernet for Scale-Up Networking, an Open Compute Project workstream) published its 1.0 specification in 2026. Ultra Ethernet 1.0 (2025) defines an Ethernet-based transport stack for AI and HPC networking.'),
 ('How does a NoC support chiplets?',
  'The fabric extends across die boundaries through die-to-die links such as UCIe. The transport packetizes traffic for the link, keeps protocol semantics including coherency intact, and routes traffic so that only what needs to cross a die boundary does.'),
 ('Can a NoC be certified for automotive functional safety?',
  'Yes. A safety-ready fabric includes safety mechanisms such as parity, ECC and duplication, plus the work products a safety case needs: safety manual, FMEA and FMEDA. Baya develops WeaveIP to ISO 26262 with TÜV Rheinland, with ASIL-B certification targeted for Q1 2027 and ASIL-D for Q2 2027.'),
]

EXTRA_GLOSS = [
 ('Arbitration', 'Choosing which of several competing requests may use a shared resource, such as a link, next.'),
 ('Bisection bandwidth', 'The total bandwidth across the narrowest cut that divides a network into two equal halves. A common measure of a topology\'s capacity.'),
 ('Bus', 'A shared interconnect on which one transfer happens at a time and all attached blocks see every transaction.'),
 ('Chiplet', 'One die among several in a package that together form a system.'),
 ('Clos network', 'A multi-stage switching network that builds a large non-blocking switch from smaller switches.'),
 ('Credit-based flow control', 'Flow control in which a sender transmits only when the receiver has advertised free buffer space, keeping the network lossless.'),
 ('Crossbar', 'A switch that connects any input to any output directly. Area grows with the square of the port count.'),
 ('D2D (die-to-die)', 'The link between dies in a multi-die package, for example UCIe.'),
 ('Diameter', 'The largest number of hops between any two nodes of a network.'),
 ('Directory', 'A structure that records which caches may hold each line, so coherency requests go only where needed.'),
 ('ESUN', 'Ethernet for Scale-Up Networking: an Open Compute Project workstream defining Ethernet for AI scale-up networks. Version 1.0 was published in 2026.'),
 ('Head-of-line blocking', 'When a stalled packet at the front of a queue holds up packets behind it that could otherwise proceed.'),
 ('Lossless', 'A network that never drops packets under congestion, usually through credit-based flow control.'),
 ('Network interface (NI)', 'The block at the edge of a NoC that turns protocol transactions into packets and back.'),
 ('Non-blocking', 'A switch that can connect any unused input to any unused output without disturbing existing connections.'),
 ('Radix', 'The number of ports on a router or switch.'),
 ('Scale-out', 'Networking between accelerator pods or servers across a data center, with message semantics.'),
 ('Scale-up', 'Networking that connects accelerators within a pod with memory semantics and very low latency.'),
 ('Snoop filter', 'A structure at a home node that tracks which caches may hold a line, to limit snoop traffic.'),
 ('System-level cache (SLC)', 'A large cache shared by the agents of a system, often sliced and distributed across home nodes.'),
 ('Tiling', 'Building a fabric from identical hardened tiles placed by abutment, to simplify physical design.'),
 ('Torus', 'A mesh with wrap-around links connecting opposite edges, which halves the worst-case distance.'),
 ('UALink', 'Ultra Accelerator Link: an open, memory-semantic scale-up interconnect for AI accelerators. Version 1.0 (2025) supports up to 1,024 accelerators per pod.'),
 ('Ultra Ethernet', 'An Ethernet-based transport stack for AI and HPC networking, defined by the Ultra Ethernet Consortium. Version 1.0 was released in June 2025.'),
 ('Virtual cut-through', 'Flow control that forwards a packet as soon as its header arrives, if the next buffer can hold the whole packet.'),
 ('Wormhole', 'Flow control that forwards a packet flit by flit through small buffers; the usual choice on chip.'),
 ('XY routing', 'Dimension-order routing in a 2D mesh: travel along X first, then Y. Deterministic and deadlock-free.'),
 ('Adaptive routing', 'Routing that chooses among several paths based on congestion.'),
 ('Hop', 'One traversal of a link from one router to the next.'),
 ('Emulation', 'Running the design on dedicated hardware at much higher speed than simulation, to test the full system with real software before tape-out.'),
 ('First-silicon success', 'A chip that works as intended from the first manufactured version, with no respin needed.'),
 ('Formal verification', 'Proving a property of a design mathematically, for example that a fabric can never deadlock, instead of testing it with stimulus.'),
 ('Pipelining', 'Inserting registers along a long path so that it meets timing at the target clock frequency, at the cost of added cycles of latency.'),
]

def _gloss_all():
    have = {a.split(' (')[0].lower() for a, _ in GLOSS}
    allg = list(GLOSS) + [g for g in EXTRA_GLOSS if g[0].split(' (')[0].lower() not in have]
    return sorted(allg, key=lambda x: x[0].upper())

def _gid(term):
    return 'g-' + ''.join(ch for ch in term.lower().split(' (')[0] if ch.isalnum())

def learn():
    sn = subnav('Learn', [('learn.html#history', 'History'), ('learn.html#fundamentals', 'Fundamentals'), ('reference-designs.html', 'Reference designs'), ('evidence.html', 'The evidence'), ('learn.html#faq', 'FAQ'), ('learn.html#glossary', 'Glossary')])
    tl = ''.join(f'<li class="rv d{i%3}"><b>{y}</b><div><h4>{t}</h4><p>{d}</p></div></li>' for i, (y, t, d) in enumerate(HISTORY))
    topos = '<div class="topos">' + ''.join(f'<figure>{topo(k)}<figcaption>{n}</figcaption></figure>' for k, n in [('ring', 'Ring'), ('mesh', '2D mesh'), ('torus', 'Torus'), ('tree', 'Tree'), ('crossbar', 'Crossbar'), ('clos', 'Clos (3-stage)')]) + '</div>'
    allg = _gloss_all()
    toc = ''.join(f'<a href="#ch-{k}"><span>{i+1:02d}</span>{t}</a>' for i, (k, t, *_r) in enumerate(CHAPTERS))
    chs = ''
    for i, (k, t, extra, body, terms, refs) in enumerate(CHAPTERS):
        tlinks = ' '.join(f'<a class="chip" href="#{_gid(x)}">{x}</a>' for x in terms)
        chs += f'''<details class="chap rv" id="ch-{k}"{' open' if i == 0 else ''}><summary><span class="n">{i+1:02d}</span><h3>{t}</h3><i></i></summary>
  <div class="chap-b">{body}{topos if extra == 'topos' else ''}<div class="chap-f"><div class="chips">{tlinks}</div>{f'<p class="src">Further reading: {refs}</p>' if refs else ''}</div></div></details>'''
    faq = ''.join(f'<details class="faq rv"><summary>{q}<i></i></summary><p>{a}</p></details>' for q, a in FAQ)
    groups = itertools.groupby(allg, key=lambda x: x[0][0].upper())
    letters = []; gl = ''
    for L, items in groups:
        letters.append(L)
        gl += f'<div class="gl-l" id="gl-{L}">{L}</div><div class="gloss">' + ''.join(f'<dl id="{_gid(a)}"><dt>{a}</dt><dd>{b}</dd></dl>' for a, b in items) + '</div>'
    az = '<div class="az">' + ''.join(f'<a href="#gl-{L}">{L}</a>' for L in letters) + '</div>'
    common.JSONLD['learn'] = [json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}),
                              json.dumps({"@context": "https://schema.org", "@type": "TechArticle", "headline": "Network-on-chip fundamentals", "about": ["Network-on-chip", "SoC interconnect", "Chiplet interconnect"], "author": {"@type": "Organization", "name": "Baya Systems"}, "hasPart": [{"@type": "TechArticle", "headline": t} for k, t, *_r in CHAPTERS]}),
                              json.dumps({"@context": "https://schema.org", "@type": "DefinedTermSet", "name": "Network-on-chip glossary", "hasDefinedTerm": [{"@type": "DefinedTerm", "name": a.replace('&amp;', '&'), "description": b.replace('&amp;', '&')} for a, b in allg]})]
    body = hero('Learn', 'How on-chip networks<br><span class="grad">really work.</span>', 'A practical guide to networks-on-chip: where they came from, how they are built, and what changes with chiplets and AI scale-up. Written by the engineers at Baya.', btn('Start with the fundamentals', '#fundamentals') + btn('See the reference designs', 'reference-designs.html', 'ghost'), fx=None, short=True) + sn + f'''
<section id="history"><div class="wrap"><div class="split" style="align-items:start">
  <div class="sticky-col">{section_head('History', 'From shared buses<br><span class="grad">to unified fabrics.</span>', 'Thirty years of on-chip connectivity, in fifteen steps. Each step solved the bottleneck the previous one created.')}</div>
  <ol class="timeline">{tl}</ol>
</div></div></section>

<section id="fundamentals" class="psec"><div class="wrap"><div class="learn-grid">
  <aside class="learn-toc"><span class="tag">Fundamentals · 12 chapters</span>{toc}<a class="btn btn-ghost btn-sm" href="evidence.html" style="margin-top:18px">The evidence behind the trends</a></aside>
  <div>{section_head('Fundamentals', 'NoC design in<br><span class="grad">twelve short chapters.</span>', 'Each chapter takes two minutes to read. Open one, or read straight through.')}<div class="chaps mt-m">{chs}</div></div>
</div></div></section>

<section class="tight"><div class="wrap"><a class="card banner rv" href="reference-designs.html"><div><span class="tag">Worked examples</span><h3>Five reference designs, from AI accelerator to automotive SoC</h3><p>Independent designs built from public architectures, showing the traffic, the fabric choices and the design steps.</p></div><span class="link">Open the reference designs</span></a></div></section>

<section id="faq" class="psec"><div class="wrap"><div class="split" style="align-items:start">
  <div class="sticky-col">{section_head('FAQ', 'Questions chip teams<br><span class="grad">ask us.</span>', 'Including the one every team asks first: build or buy?')}</div>
  <div class="faqs">{faq}</div>
</div></div></section>

<section id="glossary" class="psec"><div class="wrap">{section_head('Glossary', 'The language<br><span class="grad">of on-chip fabrics.</span>', f'{len(allg)} terms, from arbitration to XY routing.')}{az}{gl}</div></section>
''' + cta('Have a fabric question?', 'Our architects are happy to talk through topology, coherency or scale-up choices for your design.', ('Talk to an architect', 'contact.html'), ('Read the evidence', 'evidence.html'))
    return ('learn', 'Learn: Network-on-Chip Fundamentals, History, FAQ and Glossary', 'A practical guide to network-on-chip (NoC) design: history from buses to chiplets, twelve chapters on topology, routing, flow control, deadlock, QoS, coherency, physical design, chiplets and scale-up switching, plus FAQ and glossary.', 'resources', body)

# ======================================================================
#  REFERENCE DESIGNS
# ======================================================================
def _blk(x, y, w, h, label, c='#6aa8ff', sub='', fill=None):
    f = fill or 'rgba(47,140,255,.08)'
    t = f'<text x="{x+w/2}" y="{y+h/2+(0 if sub else 4)}" text-anchor="middle" class="bl">{label}</text>'
    if sub: t += f'<text x="{x+w/2}" y="{y+h/2+15}" text-anchor="middle" class="bs">{sub}</text>'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{f}" stroke="{c}" stroke-opacity=".8" stroke-width="1.3"/>' + t

def _ln(pts, c='#2ee6b6', w=2, dash=''):
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-opacity=".75"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'

def rd_ai():
    g = ''
    xs = [150 + i*44 for i in range(8)]; ys = [60 + j*34 for j in range(8)]
    g += ''.join(_ln([(xs[0], y), (xs[-1], y)], '#2ee6b6', 1.2) for y in ys) + ''.join(_ln([(x, ys[0]), (x, ys[-1])], '#2ee6b6', 1.2) for x in xs)
    g += ''.join(f'<rect x="{x-12}" y="{y-10}" width="24" height="20" rx="4" fill="#0b1a3c" stroke="#7cc4ff" stroke-width="1.2"/>' for x in xs for y in ys)
    for i, y in enumerate([70, 150, 230, 310]):
        side = 40 if i < 2 else 40
    g += _blk(24, 60, 80, 90, 'HBM', '#ffc531', 'stack 0') + _blk(24, 200, 80, 90, 'HBM', '#ffc531', 'stack 1') + _blk(496, 60, 80, 90, 'HBM', '#ffc531', 'stack 2') + _blk(496, 200, 80, 90, 'HBM', '#ffc531', 'stack 3')
    g += _ln([(104, 105), (138, 105)], '#ffc531', 2.4) + _ln([(104, 245), (138, 245)], '#ffc531', 2.4) + _ln([(462, 105), (496, 105)], '#ffc531', 2.4) + _ln([(462, 245), (496, 245)], '#ffc531', 2.4)
    g += _blk(150, 318, 120, 30, 'Control CPU', '#9b7dff') + _blk(330, 318, 120, 30, 'PCIe / UCIe', '#ff9e5e')
    g += '<text x="300" y="36" text-anchor="middle" class="bt">64 compute tiles on a 2D mesh</text>'
    return svg(600, 360, g, 'AI inference accelerator: 8 by 8 grid of compute tiles on a mesh fabric, four HBM stacks at the edges, control CPU and host links')

def rd_switch():
    g = ''
    for k, (ox, oy) in enumerate([(40, 40), (320, 40), (40, 200), (320, 200)]):
        g += f'<rect x="{ox}" y="{oy}" width="240" height="130" rx="10" fill="rgba(255,158,94,.05)" stroke="#ff9e5e" stroke-opacity=".7"/>'
        for i in range(4):
            for j in range(3):
                x = ox + 20 + i*54; y = oy + 18 + j*36
                cc = '#2e9bff' if j == 1 else ('#27d3f5' if j == 0 else '#ffc531')
                g += f'<rect x="{x}" y="{y}" width="42" height="26" rx="4" fill="#0b1a3c" stroke="{cc}" stroke-width="1.2"/>'
        g += f'<text x="{ox+120}" y="{oy+124}" text-anchor="middle" class="bs">chiplet {k}</text>'
    g += _ln([(280, 105), (320, 105)], '#ffc531', 3) + _ln([(280, 265), (320, 265)], '#ffc531', 3) + _ln([(160, 170), (160, 200)], '#ffc531', 3) + _ln([(440, 170), (440, 200)], '#ffc531', 3)
    g += '<text x="300" y="352" text-anchor="middle" class="bt">Cyan: UALink / ESUN port tiles · Blue: switching core · Amber: UCIe D2D</text>'
    return svg(600, 360, g, 'Scale-up switch built from four chiplets of tiles: port tiles, switching core tiles and die-to-die tiles')

def rd_cpu():
    g = ''
    xs = [70 + i*66 for i in range(8)]; ys = [70, 150, 230]
    g += ''.join(_ln([(xs[0], y), (xs[-1], y)], '#7cc4ff', 1.4) for y in ys) + ''.join(_ln([(x, ys[0]), (x, ys[-1])], '#7cc4ff', 1.4) for x in xs)
    for x in xs:
        for y in ys:
            if y == 150: g += f'<rect x="{x-20}" y="{y-12}" width="40" height="24" rx="5" fill="rgba(46,230,182,.12)" stroke="#2ee6b6" stroke-width="1.2"/><text x="{x}" y="{y+4}" text-anchor="middle" class="bs">HN+SLC</text>'
            else: g += f'<rect x="{x-20}" y="{y-14}" width="40" height="28" rx="5" fill="#0b1a3c" stroke="#7cc4ff" stroke-width="1.2"/><text x="{x}" y="{y+4}" text-anchor="middle" class="bs">4 cores</text>'
    g += ''.join(_blk(30 + i*72, 286, 60, 30, 'DDR', '#ffc531') for i in range(8))
    g += _blk(30, 22, 160, 28, 'CXL / PCIe', '#ff9e5e') + _blk(410, 22, 160, 28, 'UCIe to die 2', '#9b7dff')
    return svg(600, 330, g, 'Coherent many-core CPU chiplet: 64 cores in clusters on a mesh, home nodes with system-level cache slices, 8 DDR channels, CXL and die-to-die links')

def rd_cxl():
    g = ''
    hosts = [(30, 40 + i*70) for i in range(4)]
    g += ''.join(_blk(x, y, 110, 46, f'Host {i}', '#9b7dff', 'CXL port') for i, (x, y) in enumerate(hosts))
    g += '<rect x="200" y="40" width="200" height="256" rx="12" fill="rgba(46,230,182,.05)" stroke="#2ee6b6" stroke-opacity=".7"/><text x="300" y="66" text-anchor="middle" class="bl">Fabric + QoS per host</text>'
    g += _blk(225, 84, 150, 40, 'Pool manager', '#2ee6b6') + _blk(225, 140, 150, 40, 'Address translation', '#2ee6b6') + _blk(225, 196, 150, 40, 'RAS / ECC / telemetry', '#2ee6b6') + _blk(225, 248, 150, 34, 'Security', '#2ee6b6')
    g += ''.join(_ln([(140, y + 23), (200, y + 23)], '#9b7dff', 2) for x, y in hosts)
    g += ''.join(_blk(460, 40 + i*64, 110, 46, f'DDR5 ch {i}', '#ffc531') for i in range(4))
    g += ''.join(_ln([(400, 63 + i*64), (460, 63 + i*64)], '#ffc531', 2) for i in range(4))
    return svg(600, 320, g, 'CXL memory pooling controller: four hosts on CXL ports, a fabric with per-host quality of service, pooling, translation, RAS and security, and four DDR5 channels')

def rd_auto():
    g = ''
    g += '<rect x="170" y="110" width="260" height="110" rx="12" fill="rgba(47,140,255,.05)" stroke="#6aa8ff" stroke-opacity=".7"/><text x="300" y="136" text-anchor="middle" class="bl">Fabric with isolated traffic classes</text>'
    g += '<text x="300" y="160" text-anchor="middle" class="bs">safety-critical · real-time · best-effort</text><text x="300" y="184" text-anchor="middle" class="bs">ECC · parity · duplication · FMEDA</text>'
    blocks = [(30, 30, 'CPU cluster', '#7cc4ff'), (220, 30, 'NPU', '#2ee6b6'), (410, 30, 'ISP / vision', '#27d3f5'), (30, 260, 'Safety island', '#ff5d7a'), (220, 260, 'LPDDR', '#ffc531'), (410, 260, 'Ethernet / CAN', '#ff9e5e')]
    for x, y, t, c in blocks:
        g += _blk(x, y, 160, 46, t, c)
        cx = x + 80; cy = y + 46 if y < 100 else y
        ty = 110 if y < 100 else 220
        g += _ln([(cx, cy), (cx if 170 <= cx <= 430 else (190 if cx < 300 else 410), ty)], c, 2)
    g += _blk(470, 140, 110, 50, 'Cameras', '#27d3f5', '8+ inputs') + _ln([(470, 165), (430, 165)], '#27d3f5', 2)
    return svg(600, 320, g, 'Automotive ADAS and zonal SoC: CPU cluster, NPU, image signal processor, safety island, LPDDR and vehicle networks on a fabric with isolated traffic classes and safety mechanisms')

REFS = [
 ('ai-accelerator', 'AI inference accelerator', '64 compute tiles, 4 HBM stacks', rd_ai,
  'A tiled accelerator for transformer inference: an 8×8 array of compute tiles with local SRAM, four HBM stacks at the die edges, a control CPU and host links. The structure follows the published systolic-array and tiled-accelerator literature.',
  [('Weight and KV-cache streaming', 'Large, sustained reads from HBM to every tile.'), ('Neighbour exchange', 'Short tile-to-tile transfers between pipeline stages.'), ('Broadcast and reduce', 'The same data to many tiles, partial results back to one.')],
  [('Mesh matched to the tile grid', 'Short links, no long wires, one router per tile.'), ('Hardware multicast', 'One copy per branch, forks deferred to the last router.'), ('HBM-aware routing and QoS', 'Memory traffic balanced across stacks; control traffic isolated on its own class.'), ('Custom protocol', 'A message protocol tuned to the accelerator, on the same transport as AXI control traffic.')],
  ['chiffon', 'calico', 'fabric'],
  'Jouppi et al., "In-Datacenter Performance Analysis of a Tensor Processing Unit", ISCA 2017. Chen et al., "Eyeriss", IEEE JSSC 2017. Kung, "Why Systolic Architectures?", IEEE Computer 1982.'),
 ('scale-up-switch', 'Scale-up switch, built from chiplets', '4 chiplets, three tile types', rd_switch,
  'A scale-up switch for an AI pod, built from replicated tiles: port tiles for UALink or ESUN, switching-core tiles, and UCIe die-to-die tiles. One chiplet is a complete switch; four chiplets connected by abutment and D2D links form a larger one.',
  [('Any-to-any at line rate', 'Every port talks to every port under full load.'), ('Many-to-one bursts', 'Collectives and memory hot spots oversubscribe single outputs.'), ('Virtual pods', 'Tenants share the switch but must not affect each other.')],
  [('Non-blocking tile array', 'Replicated tiles instead of a monolithic crossbar, so area grows close to linearly.'), ('Weighted fair allocation', 'Equal service for every input when an output is oversubscribed.'), ('Lossless credit flow control', 'No drops, deterministic latency, isolation per virtual pod.'), ('D2D scaling', 'Add chiplets to add ports and bandwidth.')],
  ['neurascale', 'd2d', 'ppi'],
  'UALink Consortium, UALink 200G 1.0 Specification, 2025. Open Compute Project, ESUN Base Specification 1.0, 2026. Clos, Bell System Technical Journal, 1953.'),
 ('coherent-cpu', 'Coherent many-core CPU chiplet', '64 cores, 16 home nodes, 8 DDR', rd_cpu,
  'A server-class CPU chiplet: 64 cores in clusters of four, sixteen home nodes with system-level cache slices, eight DDR channels, CXL and PCIe I/O, and a die-to-die link to a second chiplet that shares memory coherently.',
  [('Coherent reads and snoops', 'Many small requests, latency-sensitive.'), ('Memory streaming', 'Bandwidth to every DDR channel at once.'), ('Cross-die coherency', 'Requests and snoops between the two chiplets.')],
  [('CHI on a mesh', 'Home nodes interleaved across the mesh to spread load.'), ('Snoop filters sized to the caches', 'Fewer broadcasts, lower latency.'), ('Two-level coherency', 'Local coherency per chiplet, a second level across dies.'), ('I/O coherency', 'CXL and PCIe devices see coherent memory without being full caching agents.')],
  ['cashmere', 'd2d', 'cache'],
  'Arm, AMBA 5 CHI Architecture Specification. Sorin, Hill &amp; Wood, A Primer on Memory Consistency and Cache Coherence, 2020.'),
 ('cxl-memory', 'CXL memory pooling controller', '4 hosts, 4 DDR5 channels', rd_cxl,
  'A memory controller that lets four hosts share a pool of DDR5 memory over CXL. Each host sees its own allocation; the controller handles pooling, translation, RAS and security in between.',
  [('Many hosts, one pool', 'Requests from several hosts converge on shared channels.'), ('Latency-sensitive reads', 'Expanded memory has to feel like local memory.'), ('Isolation', 'One busy host must not starve the others.')],
  [('Per-host QoS', 'Bandwidth shares and latency priorities per host.'), ('Channel interleaving', 'Spread each host\'s traffic across all DDR channels.'), ('RAS and telemetry', 'ECC, error containment and counters per host.'), ('Security', 'Access control between hosts\' allocations.')],
  ['calico', 'cashmere', 'fabric'],
  'CXL Consortium, Compute Express Link Specification 3.x and 4.0.'),
 ('automotive-adas', 'Automotive ADAS and zonal SoC', 'Mixed-criticality, ASIL-ready', rd_auto,
  'A central compute SoC for driver assistance: CPU cluster, NPU, image signal processing for eight or more cameras, a safety island, LPDDR, and vehicle networks. Safety-critical and best-effort traffic share one fabric.',
  [('Camera streams', 'Constant high bandwidth with hard deadlines.'), ('Perception compute', 'Bursty NPU traffic to and from memory.'), ('Safety and control', 'Low bandwidth that must never be delayed.')],
  [('Isolated traffic classes', 'Safety-critical traffic on its own virtual channels with guaranteed bandwidth.'), ('Safety mechanisms', 'ECC, parity and duplication where the safety analysis needs them.'), ('Safety work products', 'Safety manual, FMEA and FMEDA for the safety case.'), ('Deterministic QoS', 'Weighted allocation keeps camera deadlines under load.')],
  ['calico', 'cashmere', 'chiffon'],
  'ISO 26262:2018, Road vehicles: Functional safety.'),
]

def reference_designs():
    sn = subnav('Reference designs', [(f'reference-designs.html#{k}', t) for k, t, *_r in REFS])
    cards = ''.join(f'<a href="#{k}" class="card rd-card rv d{i%3}"><span class="n">{chr(65+i)}</span><h3>{t}</h3><p>{s}</p></a>' for i, (k, t, s, *_r) in enumerate(REFS))
    secs = ''
    for i, (k, t, s, fn, intro, traffic, fabric, prods, refs) in enumerate(REFS):
        steps = [('CacheStudio', 'Size the memory hierarchy from the workload.') if 'cache' in prods or k in ('coherent-cpu', 'ai-accelerator') else ('FabricStudio', 'Load the traffic model and floorplan.'),
                 ('FabricStudio', 'Generate topology, routes and QoS; simulate against the traffic.'),
                 ('SystemStudio', 'Integrate the fabric with every block and emit verified RTL.')]
        secs += f'''<section id="{k}" class="psec"><div class="wrap">
  <div class="rd-head"><span class="rd-n">{chr(65+i)}</span><div><span class="pkind">Reference design · {s}</span><h2>{t}</h2></div></div>
  <div class="rd-grid">
    <div class="card rd-fig rv">{fn()}</div>
    <div class="rv d1"><p class="lead" style="margin-top:0">{intro}</p>
      <h4 class="rd-h">Traffic that matters</h4><ul class="rd-l">{''.join(f'<li><b>{a}</b> {b}</li>' for a, b in traffic)}</ul></div>
  </div>
  <div class="rd-grid2 mt-s">
    <div class="card pad rv"><h4 class="rd-h" style="margin-top:0">Fabric choices</h4><ul class="rd-l">{''.join(f'<li><b>{a}</b> {b}</li>' for a, b in fabric)}</ul></div>
    <div class="card pad rv d1"><h4 class="rd-h" style="margin-top:0">Design steps</h4><ol class="rd-steps">{''.join(f'<li><b>{a}</b> {b}</li>' for a, b in steps)}</ol>
      <h4 class="rd-h">Products used</h4><div class="rd-prods">{''.join(f'<a href="{PRODUCTS[p][4]}">{lockup(p, "sm")}</a>' for p in prods)}</div></div>
  </div>
  <p class="src">Based on public sources: {refs}</p>
</div></section>'''
    body = hero('Reference designs', 'Five reference designs,<br><span class="grad">worked through.</span>', 'How the fabric is shaped for five common kinds of chip: the traffic that matters, the fabric choices, and the design steps in WeaverPro.', btn('Ask for a walkthrough', 'contact.html'), fx=None, short=True) + sn + f'''
<section class="tight"><div class="wrap">
  <div class="note rv"><b>Independent designs.</b> These reference designs are built from public architectures, published research and open specifications. They are illustrative and are not based on any customer design. Block counts are examples, not product limits.</div>
  <div class="g5 mt-m">{cards}</div>
</div></section>{secs}''' + cta('Want to see one on your own traffic?', 'Bring a traffic model or a block diagram. We will build the fabric in WeaverPro with you.', ('Book a session', 'contact.html'), ('Learn the fundamentals', 'learn.html#fundamentals'))
    return ('reference-designs', 'Reference Designs: NoC Fabrics for AI Accelerators, Switches, CPUs, CXL and Automotive', 'Five independent network-on-chip reference designs: AI inference accelerator, chiplet-based scale-up switch, coherent many-core CPU, CXL memory pooling controller and automotive ADAS SoC.', 'resources', body)

# ======================================================================
#  EVIDENCE
# ======================================================================
def ch_scaling():
    W, H, L, R, T, B = 600, 330, 58, 150, 24, 44
    PW, PH = W - L - R, H - T - B
    X = lambda yr: L + (yr - 2003) / 20 * PW
    Y = lambda v: T + (1 - math.log10(v) / 5) * PH
    g = ''.join(f'<line x1="{L}" y1="{Y(10**k):.1f}" x2="{L+PW}" y2="{Y(10**k):.1f}" class="gr"/><text x="{L-8}" y="{Y(10**k)+4:.1f}" text-anchor="end" class="ax">{["1×","10×","100×","1,000×","10,000×","100,000×"][k]}</text>' for k in range(6))
    g += ''.join(f'<text x="{X(y):.1f}" y="{H-20}" text-anchor="middle" class="ax">{y}</text>' for y in (2003, 2008, 2013, 2018, 2023))
    for rate, c, lab, end in [(3.0, '#ff5d7a', 'Peak compute', '60,000×'), (1.6, '#ffc531', 'DRAM bandwidth', '~100×'), (1.4, '#27d3f5', 'Interconnect bandwidth', '~30×')]:
        pts = [(X(2003 + t), Y(rate ** (t / 2))) for t in range(0, 21)]
        g += f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="3" class="ln"/>'
        g += f'<text x="{L+PW+10}" y="{pts[-1][1]+4:.1f}" class="lb" fill="{c}">{lab} {end}</text>'
    return svg(W, H, g, 'Peak hardware compute grew about 60,000 times over 20 years, DRAM bandwidth about 100 times and interconnect bandwidth about 30 times', 'chart')

def ch_energy():
    rows = [('32-bit integer add', .1, '#2f8cff'), ('32-bit float add', .9, '#2f8cff'), ('32-bit integer multiply', 3.1, '#27d3f5'), ('32-bit float multiply', 3.7, '#27d3f5'), ('32-bit SRAM read', 5, '#ffc531'), ('32-bit DRAM read', 640, '#ff5d7a')]
    W, rowh = 600, 40; H = len(rows) * rowh + 30; L = 190; PW = 330
    Xv = lambda v: L + (math.log10(v) + 1.5) / 4.5 * PW
    g = ''
    for i, (lab, v, c) in enumerate(rows):
        y = 10 + i * rowh
        g += f'<text x="{L-12}" y="{y+19}" text-anchor="end" class="lb2">{lab}</text><rect x="{L}" y="{y+8}" width="{PW}" height="14" rx="7" fill="rgba(255,255,255,.05)"/><rect x="{L}" y="{y+8}" width="{Xv(v)-L:.1f}" height="14" rx="7" fill="{c}" class="bar"/><text x="{L+PW+12}" y="{y+19}" class="lb2" fill="#fff">{v:g} pJ</text>'
    g += f'<text x="{L}" y="{H-4}" class="ax">log scale · 45 nm</text>'
    return svg(W, H, g, 'Energy per operation at 45 nanometres: a 32-bit DRAM read costs 640 picojoules, about 6,400 times a 32-bit integer add at 0.1 picojoules', 'chart')

def ch_bars(rows, unit='%', maxv=None, label=''):
    W = 600; rowh = 44; H = len(rows) * rowh + 16; L = 170; PW = 340
    mv = maxv or max(v for _, v, _ in rows)
    g = ''
    for i, (lab, v, c) in enumerate(rows):
        y = 8 + i * rowh
        g += f'<text x="{L-12}" y="{y+21}" text-anchor="end" class="lb2">{lab}</text><rect x="{L}" y="{y+8}" width="{PW}" height="18" rx="9" fill="rgba(255,255,255,.05)"/><rect x="{L}" y="{y+8}" width="{PW*v/mv:.1f}" height="18" rx="9" fill="{c}" class="bar"/><text x="{L+PW*v/mv+10:.1f}" y="{y+22}" class="lb2" fill="#fff">{v:g}{unit}</text>'
    return svg(W, H, g, label, 'chart')

def ch_standards():
    ev = [(3, 'UALink 1.0', 'Apr 2025', '#ff9e5e'), (5.35, 'PCIe 7.0', 'Jun 2025', '#7cc4ff'), (5.35, 'Ultra Ethernet 1.0', 'Jun 2025', '#9b7dff'), (7.15, 'UCIe 3.0', 'Aug 2025', '#ffc531'), (10.5, 'CXL 4.0', 'Nov 2025', '#2ee6b6'), (14.3, 'ESUN 1.0', 'Mar 2026', '#ff9e5e')]
    W, L, R, rowh = 600, 150, 20, 34; H = len(ev) * rowh + 50
    X = lambda m: L + (m - 2.6) / (15 - 2.6) * (W - L - R)
    g = ''
    for k, lab in [(3, 'Apr'), (6, 'Jul'), (9, 'Oct'), (12, 'Jan'), (15, 'Apr')]:
        x = X(k); g += f'<line x1="{x:.1f}" y1="6" x2="{x:.1f}" y2="{H-34}" class="gr"/><text x="{x:.1f}" y="{H-18}" text-anchor="middle" class="ax">{lab} {"2025" if k < 12 else "2026"}</text>'
    for i, (m, n, d, c) in enumerate(ev):
        y = 20 + i * rowh; x = X(m)
        g += f'<text x="{L-14}" y="{y+4}" text-anchor="end" class="lb2">{n}</text><line x1="{L}" y1="{y}" x2="{x:.1f}" y2="{y}" stroke="{c}" stroke-opacity=".35" stroke-width="2"/><circle cx="{x:.1f}" cy="{y}" r="7" fill="{c}"/><text x="{x+12:.1f}" y="{y+4}" class="ax">{d}</text>'
    return svg(W, H, g, 'Six major interconnect specifications released between April 2025 and March 2026: UALink 1.0, PCIe 7.0, Ultra Ethernet 1.0, UCIe 3.0, CXL 4.0 and ESUN 1.0', 'chart')

EVID = [
 ('memory-wall', 'Compute is outrunning the paths that feed it', ch_scaling,
  'Over the past 20 years, peak server compute has grown about 3.0× every two years. DRAM bandwidth has grown 1.6× and interconnect bandwidth 1.4× over the same period. The result is the memory wall: in AI inference especially, chips wait on data rather than on arithmetic.',
  'Peak FLOPS on a datasheet will not be reached unless the fabric between compute, memory and I/O keeps up. Size the fabric from the workload, not from the compute array.',
  'Gholami et al., "AI and Memory Wall", IEEE Micro 44(3), 2024.'),
 ('energy', 'Moving data costs more energy than computing on it', ch_energy,
  'At 45 nm, reading 32 bits from DRAM takes about 640 pJ, roughly 6,400 times the energy of a 32-bit integer add. Even an on-chip SRAM read costs more than a floating-point multiply.',
  'Every hop and every off-chip access shows up in the power budget. Shorter paths, fewer copies (multicast) and keeping data local are power features, not only performance features.',
  'Horowitz, "Computing\'s Energy Problem (and what we can do about it)", ISSCC 2014; table as summarised in Han et al., "EIE", ISCA 2016.'),
 ('first-silicon', 'Complex chips are missing first silicon', lambda: ch_bars([('Historical norm', 30, '#62729a'), ('2022 study', 24, '#ffc531'), ('2024 study', 14, '#ff9e5e'), ('2026 study', 5, '#ff5d7a')], '%', 32, 'Share of IC and ASIC projects with first-silicon success: about 30% historically, 24% in 2022, 14% in 2024 and 5% in 2026'),
  'In the Siemens EDA and Wilson Research Group studies, the share of IC/ASIC projects that reached first-silicon success has fallen from a historical level of about 30% to 24% (2022), 14% (2024) and 5% (2026). In 2024, 75% of projects were behind schedule, up from about two-thirds historically. Verification now takes roughly half of project time.',
  'Interconnect bugs appear only when the whole system runs. A fabric that is correct by construction, formally deadlock-free and emulated with the full design removes a large class of respin risk.',
  'Siemens EDA &amp; Wilson Research Group, Functional Verification Studies 2022, 2024 and 2026; H. Foster, quoted in SemiEngineering, "First-Time Silicon Success Plummets".'),
 ('cost', 'Each respin costs more than the last', lambda: ch_bars([('28 nm', 51.3, '#62729a'), ('7 nm', 297.8, '#ffc531'), ('5 nm', 542.2, '#ff9e5e'), ('2 nm', 725, '#ff5d7a')], ' M$', 760, 'Estimated cost to design a large chip: 51 million dollars at 28 nanometres, 298 million at 7, 542 million at 5 and 725 million at 2 nanometres'),
  'International Business Strategies (IBS) estimates the cost of designing a large chip at about $51M at 28 nm, $298M at 7 nm, $542M at 5 nm and $725M at 2 nm, with software and verification the largest parts. IBS notes that many teams, especially those reusing IP, spend less.',
  'Schedule and respins dominate the economics of advanced-node silicon. Reusing a proven fabric and changing it in software instead of RTL is one of the few levers that reduces both.',
  'IBS estimates as reported by SemiEngineering ("Big Trouble at 3nm") and Tom\'s Hardware ("Firm Estimates a 2nm Chip Now Costs $725 Million to Design", 2023). Estimates from different years.'),
 ('standards', 'The standards keep moving', ch_standards,
  'Six major interconnect specifications were released in twelve months: UALink 1.0 (April 2025), PCIe 7.0 and Ultra Ethernet 1.0 (June 2025), UCIe 3.0 (August 2025), CXL 4.0 (November 2025) and ESUN 1.0 (March 2026). PCI-SIG has doubled PCIe bandwidth every three years and targets 256 GT/s with PCIe 8.0 by 2028.',
  'A fabric designed around one protocol is out of date by tape-out. Separating transport from protocol lets new interfaces attach without redesigning the network.',
  'Press releases from the UALink Consortium (8 Apr 2025), PCI-SIG (11 Jun 2025), Ultra Ethernet Consortium (11 Jun 2025), UCIe Consortium (5 Aug 2025), CXL Consortium (Nov 2025) and Open Compute Project (10 Mar 2026).'),
]

def evidence():
    sn = subnav('The evidence', [(f'evidence.html#{k}', t.split(' ')[0] + ' ' + t.split(' ')[1]) for k, t, *_r in EVID] + [('evidence.html#our-numbers', 'Our numbers')])
    sn = subnav('The evidence', [('evidence.html#memory-wall', 'Memory wall'), ('evidence.html#energy', 'Energy'), ('evidence.html#first-silicon', 'First silicon'), ('evidence.html#cost', 'Design cost'), ('evidence.html#standards', 'Standards'), ('evidence.html#our-numbers', 'Our numbers')])
    secs = ''
    for i, (k, t, fn, what, mean, src) in enumerate(EVID):
        secs += f'''<section id="{k}" class="psec"><div class="wrap"><div class="ev">
  <div class="ev-t rv"><span class="tag">{i+1:02d}</span><h2>{t}</h2><p>{what}</p><div class="ev-m"><b>What it means for your chip</b><p>{mean}</p></div><p class="src">Source: {src}</p></div>
  <div class="card ev-c rv d1">{fn()}</div>
</div></div></section>'''
    body = hero('The evidence', 'Why the fabric<br><span class="grad">decides the chip.</span>', 'The trends we talk about, with the data and the sources behind them, and what each one means for a chip team.', '', fx=None, short=True) + sn + secs + '''
<section id="our-numbers" class="psec"><div class="wrap"><div class="ev">
  <div class="ev-t rv"><span class="tag">06</span><h2>How we measure our own numbers</h2><p>Baya's product claims come from our own benchmarks and engagements. Here is what each one compares.</p></div>
  <div class="card pad rv d1"><dl class="claims">
    <dt>66% higher performance and 33% lower area (up to 2× performance per silicon area)</dt><dd>Baya internal benchmarks: a WeaveIP fabric against a standard mesh design with the same configuration, traffic and process node. 1.66× the performance in 0.67× the area is about 2.5× performance per unit area; the site rounds this down to "up to 2×".</dd>
    <dt>3× faster time to market</dt><dd>Fabric design, integration and closure with WeaverPro and the hardened fabric solution, compared with a conventional flow, in Baya engagements.</dd>
    <dt>Benefits radar (technology page)</dt><dd>Internal benchmark results from Baya Systems' internal audit across many designs, provided for illustrative comparison only.</dd>
    <dt>Scale figures (256 chiplets, 32 PB/s, 1.6 Pb/s)</dt><dd>Architectural limits of the product configurations, not measured system throughput.</dd>
  </dl><p class="src" style="margin-top:16px">Methodology and data are available to customers under NDA. Talk to us.</p></div>
</div></div></section>''' + cta('Questions about the data?', 'We are happy to walk through any of these sources, and our own benchmarks under NDA.', ('Talk to us', 'contact.html'), ('Learn NoC fundamentals', 'learn.html#fundamentals'))
    return ('evidence', 'The Evidence: Memory Wall, Data-Movement Energy, First-Silicon Success and Interconnect Standards', 'The data behind the data-movement problem, with sources: compute versus memory bandwidth, energy of data movement, first-silicon success rates, design costs and the pace of interconnect standards.', 'resources', body)

PAGES = [learn, reference_designs, evidence]
