"""r13 (19 Dec 2026, site owner): "History of network-on-chip", an educational page linked from Resources (a short era rail sits
before the Glossary there, with a "Read more" link here). Built in the Resources page shell by content.source().

Research notes, verification status and the full source list: qa/NOC-HISTORY-SOURCES.md. Data rules as for trends.py: only
facts confirmed in a published source; items the research could not verify (Hemani et al. 2000, CHI Issue H, UALink 2.0,
exact Horowitz picojoule values) are left out; sources are paraphrased and linked, never quoted.
"""

ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'

SLUG = 'noc-history'
TITLE = 'History of Network-on-Chip | Baya Systems'
DESC = ('How on-chip interconnect evolved from shared buses to packet-switched networks, coherent meshes, chiplets and '
        'scale-up fabrics: milestones, concepts and sources, 1984 to today.')

# (years, title, summary): the six eras, shared by this page and the Resources teaser
ERAS = [
    ('1990s', 'The shared bus',
     'Early systems-on-chip connect a handful of blocks over one arbitrated bus: AMBA, CoreConnect, later Wishbone. Simple and '
     'inexpensive, but only one transfer proceeds at a time, and long global wires slow down with every process node.'),
    ('2000–2007', 'Route packets, not wires',
     'Crossbars and AXI bring parallel, point-to-point transactions. Researchers propose on-chip packet switching, and prototypes '
     'from MIT Raw to Intel’s 80-tile Polaris prove the idea in silicon.'),
    ('2006–2017', 'Coherent rings and meshes',
     'NoC becomes a commercial IP category. Many-core processors move from rings to meshes, and cache coherency moves onto the '
     'network with ACE and the packetized CHI protocol.'),
    ('2016–today', 'AI data movement',
     'AI accelerators are limited by data movement more than by arithmetic. Scale-up and scale-out standards arrive in rapid '
     'succession, and the interconnect becomes a first-order design problem from the router to the rack.'),
    ('2017–today', 'Chiplets',
     'Monolithic dies reach their cost and reticle limits. Systems split into chiplets, and open die-to-die standards stretch the '
     'on-chip network across dies in one package.'),
    ('Next', 'Unified fabrics',
     'Co-packaged optics, 3D hybrid bonding and fabrics that carry coherent, non-coherent and custom traffic on one transport, '
     'generated from specifications rather than written by hand.'),
]

KPIS = [('1987', 'deadlock-freedom theorem for routed networks'),
        ('~6.6%', 'estimated chip area for an on-chip network, 2001'),
        ('80', 'tiles in a 10×8 research mesh, 2007'),
        ('3', 'UCIe generations in three years, 2022–2025')]

CONCEPTS = [
    ('Routers, links and flits',
     'Blocks exchange packets through small routers joined by short links. Each packet is divided into flits, the unit a link moves '
     'in one step: a header flit carries the route, and body flits follow it in sequence.'),
    ('Topology',
     'The shape of the network. Rings are simple but lengthen with every stop; a 2D mesh maps naturally onto a flat die; a torus adds '
     'wrap-around links; a crossbar connects everything to everything at rising cost. Each choice trades latency, bandwidth, area '
     'and floorplan fit.'),
    ('Flow control',
     'Rules for when data may move, so that no buffer overflows. Wormhole flow control streams flits through routers in a pipeline; '
     'credit-based schemes let a sender transmit only when the receiver has advertised free space.'),
    ('Virtual channels',
     'Several logical lanes share one physical link, each with its own buffer, so traffic can pass a blocked packet. Introduced by '
     'Dally in 1992, virtual channels raise throughput, separate traffic classes and help prevent deadlock.'),
    ('Deadlock freedom',
     'Deadlock occurs when packets wait on one another in a cycle and none can advance. Dally and Seitz proved in 1987 that a network '
     'is deadlock-free if its channel dependency graph has no cycles; routing restrictions and separate message classes enforce it.'),
    ('Quality of service',
     'Not all traffic is equal: a display deadline matters more than a background copy. Priorities, bandwidth regulation and '
     'dedicated virtual channels keep latency and bandwidth predictable for critical traffic under load.'),
]

# (date, name, detail, highlight)
FOUNDATIONS = [
    ('1984', 'MESI-style snooping', 'Papamarcos and Patel define the four-state “Illinois” coherence protocol, later known as MESI.', False),
    ('1984', 'GALS', 'Chapiro’s thesis introduces globally asynchronous, locally synchronous design: clock islands that communicate asynchronously.', False),
    ('1987', 'Deadlock-free routing', 'Dally and Seitz: a network is deadlock-free if its channel dependency graph is acyclic.', True),
    ('1990', 'Directory coherence', 'Stanford DASH replaces broadcast snooping with a distributed directory and point-to-point messages.', False),
    ('1992', 'Virtual channels', 'Dally’s virtual-channel flow control lets packets pass blocked traffic on a shared link.', True),
    ('1995', 'The memory wall', 'Wulf and McKee show that memory access, not processor speed, will come to dominate performance.', False),
]
BUSES = [
    ('1996', 'AMBA', 'Arm releases AMBA (ASB and APB), the first widely licensed open on-chip bus specification.', False),
    ('1999', 'AMBA 2 AHB', 'A pipelined, multi-master bus that becomes the workhorse of microcontrollers and early SoCs.', False),
    ('By 1999', 'IBM CoreConnect', 'A three-tier hierarchical bus (PLB, OPB, DCR), offered royalty-free.', False),
    ('1999', 'Sonics SiliconBackplane', 'An early commercial “smart interconnect” that borrows networking ideas for SoCs.', False),
    ('2001', 'OCP-IP', 'A standard socket interface so IP cores can plug into any interconnect.', False),
    ('2003', 'AMBA 3 AXI', 'Separate read and write channels with multiple outstanding, out-of-order transactions: suited to networks, not buses.', True),
]
BIRTH = [
    ('2000', 'SPIN', 'Guerrier and Greiner publish one of the first on-chip packet-switched networks.', False),
    ('2001', 'Route packets, not wires', 'Dally and Towles call for a general-purpose on-chip network in place of dedicated global wiring.', True),
    ('2002', 'Networks on Chips', 'Benini and De Micheli frame the NoC as a layered design methodology and popularize the name.', True),
    ('2002', 'MIT Raw', '16 tiles connected by four on-chip mesh networks: the network as a first-class architectural element.', False),
    ('2004', '×pipes', 'A library of composable switches, links and network interfaces with a compiler: early NoC generation.', False),
    ('2005', 'Æthereal', 'Philips combines guaranteed-throughput and best-effort traffic: early on-chip quality of service.', False),
    ('2005', 'Cell EIB', 'Four data rings connect twelve elements in a high-profile on-chip ring interconnect.', False),
    ('2007', 'Intel Polaris', '80 tiles in a 10×8 mesh reach teraflop-class performance on one chip.', True),
    ('2007', 'Tilera TILE64', 'The first commercial 64-core mesh processor, with five on-chip mesh networks.', False),
]
MESHES = [
    ('2010', 'Intel Nehalem-EX', 'Two counter-rotating rings link eight cores and shared L3 slices.', False),
    ('2011', 'Sandy Bridge ring', 'A ring interconnect reaches mainstream PCs: cores, L3, graphics and system agent share one ring.', False),
    ('2011', 'AMBA 4 ACE', 'Hardware coherency between CPU clusters, plus I/O coherency through ACE-Lite.', True),
    ('2012', 'CoreLink CCN-504', 'Arm’s first cache-coherent network: up to 16 coherent cores with L3 and a snoop filter.', False),
    ('2013', 'AMBA 5 CHI', 'A packetized, layered coherent protocol designed for networks rather than buses.', True),
    ('2016', 'CoreLink CMN-600', 'A coherent mesh over CHI, scaling to 128 cores.', False),
    ('2017', 'Intel Skylake-SP mesh', 'Rings stop scaling with core count; a 2D mesh becomes Intel’s server fabric.', True),
    ('2021', 'CoreLink CMN-700', 'The mesh grows to 12×12 crosspoints, adds CXL and spans two chips.', False),
]
CHIPLETS = [
    ('2012', 'CoWoS and Virtex-7 2000T', 'Four FPGA slices on a silicon interposer: an early 2.5D multi-die product.', False),
    ('2017', 'AMD EPYC', 'Four dies linked by Infinity Fabric; AMD estimated about 41% lower cost than one large die.', True),
    ('2017', 'Intel EMIB', 'An embedded silicon bridge provides dense die-to-die wiring without a full interposer.', False),
    ('2019', 'AMD Zen 2', 'CPU chiplets on a leading node around an I/O die on a mature one.', True),
    ('2019', 'Cerebras WSE', '400,000 cores on one wafer, joined by a 2D mesh with 100 Pb/s aggregate bandwidth.', False),
    ('2020', 'AIB to CHIPS Alliance', 'Intel contributes an open, royalty-free die-to-die PHY.', False),
    ('2022', 'UCIe 1.0', 'An open die-to-die standard, so chiplets from different vendors can share one package.', True),
    ('2022', 'BoW 1.0 and 3D V-Cache', 'A simple open chiplet PHY; hybrid-bonded cache stacked on a consumer CPU.', False),
    ('2024', 'CHI C2C · UCIe 2.0', 'Coherent traffic crosses chiplet links; UCIe-3D targets hybrid bonding down to about 1 µm pitch.', True),
]
PROTOCOLS = [
    ('2016', 'NVLink', 'GPU-to-GPU links at up to 160 GB/s aggregate, against about 31.5 GB/s for PCIe 3.0 ×16.', False),
    ('2018', 'NVSwitch', 'An 18-port switch chip fully connects 16 GPUs: a network inside the node.', False),
    ('2019', 'CXL 1.0', 'Cache-coherent, memory and I/O protocols over the PCIe physical layer.', True),
    ('2022', 'PCIe 6.0 · CXL 3.0', '64 GT/s with PAM4 and FLIT encoding; CXL adds multi-level switching and fabrics.', False),
    ('2023', 'TPU v4 optical switching', 'Optical circuit switches reconfigure the chip-to-chip topology of a 4,096-chip system.', False),
    ('2025', 'UALink 1.0', 'An open accelerator scale-up interconnect with memory semantics, up to 1,024 accelerators.', True),
    ('2025', 'Ultra Ethernet 1.0', 'A complete Ethernet-based stack, including a new transport, for AI and HPC scale-out.', True),
    ('2025', 'PCIe 7.0 · UCIe 3.0', '128 GT/s per lane for PCIe; up to 64 GT/s die-to-die for UCIe.', False),
    ('2025', 'NVLink Fusion · SUE · ESUN', 'NVLink opens to third-party silicon; Ethernet is adapted for scale-up.', False),
    ('2025', 'AXI Issue L · CXL 4.0', 'An optional credit-based AXI transport; CXL doubles to 128 GT/s.', True),
]

PROTO_TABLE = [
    # protocol, scope, milestones, what it carries
    ('AMBA AXI', 'On-die', '2003 · Issue L, 2025', 'Non-coherent memory-mapped traffic'),
    ('AMBA CHI', 'On-die', '2013 · CHI C2C, 2024', 'Coherent traffic, now across dies'),
    ('UCIe', 'Die-to-die', '1.0, 2022 · 3.0, 2025', 'Chiplet links; maps PCIe and CXL natively'),
    ('PCIe', 'Chip-to-chip', '6.0, 2022 · 7.0, 2025', 'I/O, up to 128 GT/s per lane'),
    ('CXL', 'Chip-to-chip', '1.0, 2019 · 4.0, 2025', 'Coherent cache, memory and I/O over PCIe'),
    ('NVLink', 'Scale-up', '2016 · Fusion, 2025', 'GPU-to-GPU and CPU-to-GPU traffic'),
    ('UALink', 'Scale-up', '1.0, 2025', 'Load, store and atomics across accelerators'),
    ('Scale-up Ethernet', 'Scale-up', 'SUE · ESUN, 2025', 'Ethernet framing tuned for XPU clusters'),
    ('Ultra Ethernet', 'Scale-out', '1.0, 2025', 'AI and HPC traffic across the data center'),
]

NEXT = [
    ('Optics moves into the package',
     'Co-packaged optics is shipping in data-center switches, optical I/O chiplets have been demonstrated next to compute dies, and '
     'optical circuit switches already reconfigure supercomputer topologies.'),
    ('Three-dimensional networks',
     'Hybrid bonding and UCIe-3D make vertical die-to-die links denser and more efficient than 2D wiring. Routers begin to connect up '
     'and down as well as across.'),
    ('Unified fabrics',
     'One SoC carries coherent CPU traffic, non-coherent accelerator traffic, memory expansion, die-to-die links and scale-up '
     'protocols. The direction is one transport with consistent QoS, security and RAS, rather than one network per protocol.'),
    ('Open chiplet ecosystems',
     'UCIe, BoW and CHI C2C aim to let chiplets from different vendors share a package. The open problems are at system level: '
     'coherency, security, power management and test across dies.'),
    ('A faster protocol cadence',
     'PCIe 7.0, CXL 4.0, UALink, Ultra Ethernet and scale-up Ethernet all arrived in 2025. Protocols now change faster than chip '
     'design cycles, so fabrics must be adaptable.'),
    ('Generated, floorplan-accurate fabrics',
     'NoC design has moved from hand-written RTL to generation from a specification. As dies and chiplets grow, accounting for the '
     'floorplan and wire lengths from the start matters more with every node.'),
]

SOURCES = [
    ('A Low-Overhead Coherence Solution for Multiprocessors with Private Cache Memories', 'Papamarcos & Patel, ISCA 1984', 'https://www.csl.cornell.edu/courses/ece5750/papamarcos.isca84.pdf'),
    ('Globally-Asynchronous Locally-Synchronous Systems', 'Chapiro, Stanford PhD thesis, 1984', 'https://apps.dtic.mil/sti/tr/pdf/ADA154624.pdf'),
    ('Deadlock-Free Message Routing in Multiprocessor Interconnection Networks', 'Dally & Seitz, IEEE Trans. Computers, 1987', 'https://dblp.org/rec/journals/tc/DallyS87'),
    ('The Directory-Based Cache Coherence Protocol for the DASH Multiprocessor', 'Lenoski et al., ISCA 1990', 'https://research.google/pubs/the-directory-based-cache-coherence-protocol-for-the-dash-multiprocessor'),
    ('Virtual-Channel Flow Control', 'Dally, IEEE TPDS, 1992', 'https://www.csl.cornell.edu/courses/ece5970/rguides/dally-vc-tpds1992.html'),
    ('Hitting the Memory Wall: Implications of the Obvious', 'Wulf & McKee, Computer Architecture News, 1995', 'https://libraopen.lib.virginia.edu/public_view/k35694375'),
    ('What is AMBA?', 'Arm Community', 'https://developer.arm.com/community/arm-community-blogs/b/architectures-and-processors-blog/posts/what-is-amba'),
    ('IBM CoreConnect', 'Microprocessor Report, July 1999', 'https://www.cecs.uci.edu/~papers/mpr/MPR/19990712/130903.pdf'),
    ('A Generic Architecture for On-Chip Packet-Switched Interconnections', 'Guerrier & Greiner, DATE 2000', 'https://largo.lip6.fr/pub/reports/2000/ar.gue.date00.pdf'),
    ('Route Packets, Not Wires: On-Chip Interconnection Networks', 'Dally & Towles, DAC 2001', 'https://bibtex.github.io/DAC-2001-DallyT.html'),
    ('OCP International Partnership launch', 'UMC press release, Dec 2001', 'https://www.umc.com/en/News/press_release/Content/technology_related/20011203'),
    ('Networks on Chips: A New SoC Paradigm', 'Benini & De Micheli, IEEE Computer, 2002', 'https://ieee-ceda.org/media/685'),
    ('The Raw Microprocessor', 'Taylor et al., IEEE Micro, 2002', 'https://commit.csail.mit.edu/papers/2002/raw-ieee-micro.pdf'),
    ('AMBA AXI announcement', 'Design & Reuse, June 2003', 'https://www.design-reuse.com/news/5720/arm-amba-specification-axi-protocol-performance-system-chip-design.html'),
    ('×pipes: a Network-on-Chip Architecture for Gigascale Systems-on-Chip', 'Bertozzi & Benini, 2004', 'https://si2.epfl.ch/~demichel/publications/archive/2005/Bertozzi_NoC_02.pdf'),
    ('Æthereal network on chip', 'Goossens et al., DATE 2004', 'https://past.date-conference.com/proceedings-archive/2004/DATE04/PDFFILES/07A_1.PDF'),
    ('Cell Broadband Engine interconnect', 'Hot Chips 17, 2005', 'https://old.hotchips.org/wp-content/uploads/hc_archives/hc17/2_Mon/HC17.S1/HC17.S1T2.pdf'),
    ('Teraflops Research Chip', 'Intel, Feb 2007', 'https://www.intel.com/pressroom/archive/releases/2007/20070204comp.htm'),
    ('A New Design for Computer Chips (Tilera)', 'MIT Technology Review, Aug 2007', 'https://www.technologyreview.com/2007/08/20/271459/a-new-design-for-computer-chips/'),
    ('Nehalem-EX', 'Hot Chips 21', 'https://old.hotchips.org/wp-content/uploads/hc_archives/hc21/2_mon/HC21.24.100.ServerSystemsI-Epub/HC21.24.122-Kottapalli-Intel-NHM-EX.pdf'),
    ('AMBA 4 ACE', 'Design & Reuse, June 2011', 'https://www.design-reuse.com/news/26569/amba-4-specification-heterogeneous-multicore-socs.html'),
    ('CoreLink CCN-504', 'Arm, Oct 2012', 'https://www.arm.com/company/news/2012/10/arm-announces-new-high-performance-system-ip-to-address-demand-for-energy-efficient-many-core'),
    ('AMBA 5 CHI', 'Arm, June 2013', 'https://arm.com/company/news/2013/06/arm-announces-amba-5-chi-specification-to-enable-high-performance-highly-scalable-system-on-chip'),
    ('Computing’s Energy Problem (and what we can do about it)', 'Horowitz, ISSCC 2014', 'https://dblp.org/rec/conf/isscc/Horowitz14'),
    ('CoreLink CMN-600', 'AnandTech, Sept 2016', 'https://www.anandtech.com/show/10711'),
    ('Intel Xeon Scalable family technical overview', 'Intel', 'https://www.intel.com/content/www/us/en/developer/articles/technical/xeon-processor-scalable-family-technical-overview.html'),
    ('AMD Zeppelin: multi-chip routing and packaging', 'WikiChip Fuse, ISSCC 2018', 'https://fuse.wikichip.org/news/1064/isscc-2018-amds-zeppelin-multi-chip-routing-and-packaging/4'),
    ('Cerebras Wafer Scale Engine', 'Cerebras, Aug 2019', 'https://www.cerebras.ai/press-release/cerebras-systems-unveils-the-industrys-first-trillion-transistor-chip'),
    ('CXL: expanded capabilities', 'SNIA, 2023', 'https://www.snia.org/sites/default/files/cmss/2023/SNIA-CMSS23-Rudoff-CXL-Expanded-Capabilities.pdf'),
    ('Arm CMN-700', 'AnandTech, Apr 2021', 'https://www.anandtech.com/show/16640'),
    ('UCIe chiplet ecosystem standard', 'VentureBeat, Mar 2022', 'https://venturebeat.com/2022/03/02/chip-industry-standardizes-on-ucie-chiplet-ecosystem-for-interoperability'),
    ('TPU v4: optically reconfigurable supercomputer', 'Jouppi et al., ISCA 2023', 'https://arxiv.org/abs/2304.01433'),
    ('AMBA CHI C2C', 'Arm Newsroom, 2024', 'https://newsroom.arm.com/blog/amba-chi-c2c-specification'),
    ('UCIe 2.0', 'UCIe Consortium, Aug 2024', 'https://www.businesswire.com/news/home/20240806155624/en'),
    ('UALink 200G 1.0', 'UALink Consortium, Apr 2025', 'https://www.businesswire.com/news/home/20250408050548/en'),
    ('Ultra Ethernet Specification 1.0', 'Linux Foundation, June 2025', 'https://www.linuxfoundation.org/press/uec-launches-spec-1.0'),
    ('PCIe 7.0', 'PCI-SIG, June 2025', 'https://www.businesswire.com/news/home/20250611299049/en'),
    ('UCIe 3.0', 'UCIe Consortium, Aug 2025', 'https://www.businesswire.com/news/home/20250805909613/en'),
    ('Introducing ESUN', 'Open Compute Project, Oct 2025', 'https://www.opencompute.org/news/introducing-esun-advancing-ethernet-for-scale-up-ai-infrastructure-at-ocp/'),
    ('CXL 4.0', 'CXL Consortium, Nov 2025', 'https://www.businesswire.com/news/home/20251118275848/en/CXL-Consortium-Releases-the-Compute-Express-Link-4.0-Specification-Increasing-Speed-and-Bandwidth'),
]


def eras(compact=False):
    """The six eras on one rail; compact (Resources teaser) drops the summaries."""
    li = ''.join('<li class="rv d%d"><span class="y">%s</span><h3>%s</h3>%s</li>'
                 % (i % 4, y, t, '' if compact else '<p>%s</p>' % s) for i, (y, t, s) in enumerate(ERAS))
    return '<ol class="eras%s">%s</ol>' % (' compact' if compact else '', li)


def timeline(title, tag, items):
    rows = ''.join('<li class="%s"><span class="tl-d">%s</span><b>%s</b><span class="tl-x">%s</span></li>' % ('hot' if hot else '', d, n, x)
                   for d, n, x, hot in items)
    return '<div class="card pad rv tl-card"><span class="tag">%s</span><h3>%s</h3><ol class="tline">%s</ol></div>' % (tag, title, rows)


def cards(items, cls='g3'):
    return '<div class="%s">%s</div>' % (cls, ''.join('<div class="card feat rv d%d"><span class="num">%02d</span><h3>%s</h3><p>%s</p></div>'
                                                      % (i % 3, i + 1, h, p) for i, (h, p) in enumerate(items)))


# The two diagrams: a shared bus (one transfer at a time) and a 4×3 mesh (every tile adds a router and links)
def _bus():
    blocks = ''.join('<rect x="%d" y="%d" width="56" height="34" rx="5" class="nb"/><line x1="%d" y1="%d" x2="%d" y2="110" class="nl"/>'
                     % (x, y, x + 28, y + (34 if y < 100 else 0), x + 28) for x in (24, 104, 184, 264) for y in (40, 146))
    return ('<svg viewBox="0 0 344 220" class="ndiag" role="img" aria-label="A shared bus: eight blocks on one wire">'
            '<line x1="16" y1="110" x2="328" y2="110" class="nbus"/>' + blocks +
            '<circle cx="132" cy="110" r="6" class="npk"/></svg>')


def _mesh():
    pts = [(46 + 84 * c, 34 + 76 * r) for r in range(3) for c in range(4)]
    links = ''.join('<line x1="%d" y1="%d" x2="%d" y2="%d" class="nl"/>' % (x, y, x + 84, y) for x, y in pts if x < 46 + 84 * 3)
    links += ''.join('<line x1="%d" y1="%d" x2="%d" y2="%d" class="nl"/>' % (x, y, x, y + 76) for x, y in pts if y < 34 + 76 * 2)
    nodes = ''.join('<rect x="%d" y="%d" width="22" height="22" rx="4" class="nr"/>' % (x - 11, y - 11) for x, y in pts)
    pk = ''.join('<circle cx="%d" cy="%d" r="5" class="npk"/>' % p for p in ((88, 34), (214, 110), (298, 148), (130, 186)))
    return ('<svg viewBox="0 0 344 220" class="ndiag" role="img" aria-label="A 2D mesh network: twelve routers, many transfers at once">'
            + links + nodes + pk + '</svg>')


def _layers():
    rows = [('On-die', 'Network-on-chip', 'AXI · CHI · custom protocols'), ('In-package', 'Die-to-die', 'UCIe · CHI C2C · BoW'),
            ('In-rack', 'Scale-up', 'NVLink · UALink · scale-up Ethernet'), ('Across racks', 'Scale-out', 'Ethernet · Ultra Ethernet')]
    return '<div class="nlayers rv">%s</div>' % ''.join('<div style="--i:%d"><span class="tl-d">%s</span><b>%s</b><span class="tl-x">%s</span></div>'
                                                         % (i, a, b, c) for i, (a, b, c) in enumerate(rows))


def page():
    kpis = ''.join('<div class="rv d%d"><div class="n grad">%s</div><div class="l">%s</div></div>' % (i, n, l) for i, (n, l) in enumerate(KPIS))
    th = ''.join('<th>%s</th>' % h for h in ('Protocol', 'Scope', 'Milestones', 'Carries'))
    tr = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in PROTO_TABLE)
    srcs = ''.join('<li><a href="%s" rel="noopener" target="_blank">%s</a><span>%s</span></li>' % (u, t, pub) for t, pub, u in SOURCES)
    return f'''
<section class="hero centered"><canvas class="fx" data-fx="dots" aria-hidden="true"></canvas><div class="wrap"><div class="center" style="max-width:1120px;margin:0 auto"><h1 class="rv d1">From shared buses<br><span class="grad">to unified fabrics.</span></h1><p class="lead rv d2">Four decades of on-chip connectivity: how chips moved from a single shared bus to packet-switched networks that now span dies, packages and racks.</p><div class="ctas rv d3"><a href="#milestones" class="btn btn-primary">Milestones{ARROW}</a><a href="#sources" class="btn btn-ghost">Sources</a></div></div></div></section><div class="kpis" style="--n:{len(KPIS)}">{kpis}</div>

<section id="eras"><div class="wrap">
  <div class="center"><h2 class="rv d1">Six eras of<br><span class="grad">on-chip connectivity.</span></h2><p class="lead rv d2" style="margin-left:auto;margin-right:auto">Each era answered the scaling limit of the one before it.</p></div>
  <div class="mt">{eras()}</div>
</div></section>

<section id="concepts" style="padding-top:20px"><div class="wrap">
  <div class="split-head"><div class="sh-l"><h2 class="rv d1">From one wire<br><span class="grad">to a network.</span></h2></div><div class="sh-r"><p class="lead rv d2">On a shared bus, one transfer proceeds at a time, so each block’s share of bandwidth falls as blocks are added. In a mesh, every tile brings its own router and links: aggregate bandwidth grows with the system, and every wire stays short. The cost: some latency per hop, and router area once estimated at about 6.6% of the chip.</p></div></div>
  <div class="g2 mt" style="gap:14px"><div class="card pad rv ncmp"><span class="tag">Shared bus</span>{_bus()}<p>One arbitrated wire. Simple and inexpensive, but one transfer at a time, and long global wires slow down at every node.</p></div><div class="card pad rv d1 ncmp"><span class="tag">Network-on-chip</span>{_mesh()}<p>Routers and short links. Many transfers proceed at once, and bandwidth scales with the number of tiles.</p></div></div>
  <div class="mt">{cards(CONCEPTS)}</div>
</div></section>

<section id="milestones" style="padding-top:20px"><div class="wrap">
  <div class="center"><h2 class="rv d1">Milestones,<br><span class="grad">1984 to today.</span></h2><p class="lead rv d2" style="margin-left:auto;margin-right:auto">The papers, chips and standards that shaped on-chip interconnect. Highlighted entries marked a turning point.</p></div>
  <div class="trend-grid mt">{timeline('The theory arrives first', '1984–1995 · Foundations', FOUNDATIONS)}{timeline('Buses and sockets', '1996–2003 · The shared bus', BUSES)}{timeline('Route packets, not wires', '2000–2007 · The birth of NoC', BIRTH)}{timeline('Rings, meshes and coherency', '2010–2021 · Coherent networks', MESHES)}{timeline('Beyond one die', '2012–2024 · Chiplets', CHIPLETS)}{timeline('Data movement at AI scale', '2016–2025 · New protocols', PROTOCOLS)}</div>
</div></section>

<section id="coherency" style="padding-top:20px"><div class="wrap">
  <div class="split-head"><div class="sh-l"><h2 class="rv d1">Cache coherency<br><span class="grad">moves onto the network.</span></h2></div><div class="sh-r"><p class="lead rv d2">When many cores cache the same memory, coherency ensures none of them reads stale data: before one core writes, other copies are invalidated or updated. How that is enforced changed as core counts grew.</p></div></div>
  <div class="g3 mt"><div class="card feat rv"><span class="num">Snooping</span><h3>Broadcast to every cache</h3><p>Every request is broadcast so each cache can check it. Natural on a shared bus, but traffic grows with every core added. MESI-style states (1984) track each copy.</p></div><div class="card feat rv d1"><span class="num">Directory</span><h3>Message only the holders</h3><p>A directory records which caches hold each line and sends targeted messages to them alone. Stanford DASH (1990) showed the approach at scale.</p></div><div class="card feat rv d2"><span class="num">On the network</span><h3>Home nodes and snoop filters</h3><p>Modern meshes distribute directories and snoop filters across home nodes. ACE (2011), CHI (2013) and CHI C2C (2024) carry coherency from clusters to meshes to chiplets.</p></div></div>
</div></section>

<section id="chiplets" style="padding-top:20px"><div class="wrap">
  <div class="split-head"><div class="sh-l"><h2 class="rv d1">Beyond one die:<br><span class="grad">chiplets.</span></h2></div><div class="sh-r"><p class="lead rv d2">A chiplet is a smaller die combined with others in one package to act as a single large chip. The on-chip network now has to stretch across those dies, ideally while still carrying coherency.</p></div></div>
  <div class="mt">{cards([('Yield and cost', 'Smaller dies yield better. AMD estimated its four-die EPYC at about 41% lower cost than an equivalent monolithic die.'),
          ('The right node for each function', 'Logic moves to the newest process node while I/O and memory interfaces stay on mature, less expensive nodes.'),
          ('Past the reticle limit', 'A lithography tool can print only so large a die. Chiplets extend a system beyond it, up to wafer-scale designs.'),
          ('Die-to-die links', 'Thousands of short, low-energy wires cross an interposer, a bridge or a 3D bond: UCIe, BoW, AIB and proprietary links.'),
          ('Coherency across dies', 'CHI C2C and CXL carry coherent traffic between chiplets and chips, so software continues to see one system.'),
          ('Open ecosystems', 'UCIe moved from 1.0 to 3.0 in about three years, with the goal of mixing chiplets from different vendors in one package.')])}</div>
</div></section>

<section id="protocols" style="padding-top:20px"><div class="wrap">
  <div class="split-head"><div class="sh-l"><h2 class="rv d1">Nested networks,<br><span class="grad">new protocols.</span></h2></div><div class="sh-r"><p class="lead rv d2">Today’s AI systems are networks within networks: the NoC inside each die, die-to-die links inside the package, scale-up links inside the rack and scale-out networks across the data center. Each layer now has its own standards, and they are being revised faster than ever.</p></div></div>
  <div class="mt">{_layers()}</div>
  <div class="card pad rv tl-card mt"><span class="tag">Where each standard sits</span><h3>The protocol landscape</h3><div class="tablewrap"><table class="spec ptab" style="min-width:720px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div></div>
</div></section>

<section id="next" style="padding-top:20px"><div class="wrap">
  <div class="center"><h2 class="rv d1">Where it is<br><span class="grad">going next.</span></h2><p class="lead rv d2" style="margin-left:auto;margin-right:auto">Data movement, not arithmetic, now sets the limits on performance and power. Fetching a word from DRAM can cost thousands of times more energy than adding two numbers.</p></div>
  <div class="mt">{cards(NEXT)}</div>
</div></section>

<section id="sources" style="padding-top:20px"><div class="wrap">
  <div class=""><h2 class="rv d1">Sources and further reading.</h2></div>
  <ol class="srcs mt rv">{srcs}</ol>
  <p class="src" style="margin-top:16px">Dates and figures are as published in the sources listed. Third-party products and standards are cited for historical context. Links open the original publication.</p>
</div></section>

<section class="cta-band"><div class="glow"></div><div class="wrap" style="position:relative">
<h2 class="rv">The next chapter:<br><span class="grad">one unified fabric.</span></h2><p class="lead rv d1" style="margin:22px auto 0">Baya’s software-defined fabric carries coherent, non-coherent and custom protocols on one transport, from a single die to 256 chiplets.</p>
<div class="ctas rv d2"><a href="technology.html" class="btn btn-primary">Explore the technology{ARROW}</a><a href="resources.html#glossary" class="btn btn-ghost">Glossary</a></div></div></section>
'''


def teaser():
    """Resources, before the Glossary: the six eras in brief, and a link to the full page."""
    return ('<section id="noc-history" class="psec"><div class="wrap"><div class="center"><h2 class="rv d1">History of network-on-chip</h2>'
            '<p class="lead rv d2" style="margin-left:auto;margin-right:auto">From a single shared bus to packet-switched networks that span dies, '
            'packages and racks: four decades of on-chip connectivity in six eras.</p></div><div class="mt">%s</div>'
            '<div class="ctas rv" style="justify-content:center;margin-top:36px"><a class="btn btn-primary" href="%s.html">Read more%s</a></div></div></section>\n'
            % (eras(compact=True), SLUG, ARROW))
