# History and Evolution of On-Chip Interconnects / Network-on-Chip (NoC): Research Notes

Prepared December 2026 for an educational page. All facts below were checked with web search against primary or near-primary sources (papers, standards bodies, company press releases, reputable trade press). Items marked **[unverified]** could not be confirmed and should be omitted or softened. Items marked **[sources differ]** have conflicting dates; use the safer wording given.

Note on method: direct page fetches were blocked in this research environment (wikipedia.org, arm.com docs, arxiv.org, etc. were not reachable), so verification relied on search-engine excerpts of the cited pages. URLs below are the pages those excerpts came from.

---

## (a) Dated timeline

| Year | Milestone | Why it matters (one sentence) | Source |
|---|---|---|---|
| 1984 | Papamarcos & Patel, "A Low-Overhead Coherence Solution for Multiprocessors with Private Cache Memories" (ISCA 1984), the "Illinois protocol" | Defined the four-state snooping scheme (Invalid / Exclusive-Unmodified / Shared-Unmodified / Exclusive-Modified) that became known as MESI. | https://www.csl.cornell.edu/courses/ece5750/papamarcos.isca84.pdf |
| 1984 | Daniel Chapiro's Stanford PhD thesis "Globally-Asynchronous Locally-Synchronous Systems" (STAN-CS-84-1026) | Introduced GALS: synchronous islands that talk asynchronously, a concept NoCs later used to escape a single global clock. | https://apps.dtic.mil/sti/tr/pdf/ADA154624.pdf |
| 1987 | Dally & Seitz, "Deadlock-Free Message Routing in Multiprocessor Interconnection Networks," IEEE Trans. Computers C-36(5), May 1987 | Proved routing is deadlock-free if the channel dependency graph has no cycles, and broke cycles by splitting physical channels into virtual channels. | https://dblp.org/rec/journals/tc/DallyS87 |
| 1990 | Lenoski et al., "The Directory-Based Cache Coherence Protocol for the DASH Multiprocessor" (ISCA 1990) | Stanford DASH replaced broadcast snooping between clusters with a distributed directory and point-to-point messages: the template for scalable coherence. | https://research.google/pubs/the-directory-based-cache-coherence-protocol-for-the-dash-multiprocessor |
| 1992 | Dally, "Virtual-Channel Flow Control," IEEE TPDS 3(2), March 1992 | Showed that multiple virtual channels per physical link raise throughput by letting packets pass blocked ones, a core technique in every modern NoC router. | https://www.csl.cornell.edu/courses/ece5970/rguides/dally-vc-tpds1992.html |
| 1995 | Wulf & McKee, "Hitting the Memory Wall: Implications of the Obvious," Computer Architecture News 23(1) (tech report Dec 1994) | Named the "memory wall": processor speed growing faster than DRAM speed means memory access eventually dominates performance. | https://libraopen.lib.virginia.edu/public_view/k35694375 |
| 1996 | Arm AMBA first released (ASB and APB) | The first widely licensed open on-chip bus specification for SoCs. | https://brendanjameslynskey.github.io/AMBA/01-history-of-amba/ (secondary; Arm's own "What is AMBA" blog confirms ASB/APB as AMBA 1) |
| 1999 | AMBA 2 adds AHB (Advanced High-performance Bus) | A pipelined, single-clock-edge, multi-master bus that became the workhorse of microcontroller and early SoC designs (still used in Cortex-M systems). | https://developer.arm.com/community/arm-community-blogs/b/architectures-and-processors-blog/posts/what-is-amba |
| 1999 | IBM CoreConnect (PLB / OPB / DCR) used in PowerPC 405GP and offered royalty-free | A three-tier hierarchical bus (fast processor bus, bridged peripheral bus, control-register bus): the classic answer to bus congestion before NoCs. | https://www.cecs.uci.edu/~papers/mpr/MPR/19990712/130903.pdf |
| 1999 | Sonics introduces SiliconBackplane "smart interconnect" (company founded 1997) | An early commercial interconnect that borrowed networking ideas to connect SoC IP blocks. | https://halfhill.com/mpr/2003/175101.pdf ; https://www.cecs.uci.edu/~papers/iccd2006/papers/SpecialInterconnectIII.pdf |
| 2000 | Guerrier & Greiner, "A Generic Architecture for On-Chip Packet-Switched Interconnections" (DATE 2000): SPIN | One of the first published on-chip packet-switched networks, explicitly arguing against the central shared bus. | https://largo.lip6.fr/pub/reports/2000/ar.gue.date00.pdf |
| 2000 | Hemani, Jantsch et al., "Network on Chip: An Architecture for Billion Transistor Era" | Early use of the term "network on chip." **[unverified: venue and exact title not confirmed; later cited as "Hemani and Jantsch 2000"]** | https://personal.hkust-gz.edu.cn/jiangxu/publications/J_TECS2006.pdf (citation only) |
| 2001 | Dally & Towles, "Route Packets, Not Wires: On-Chip Interconnection Networks" (DAC 2001, pp. 684-689) | The landmark call to replace design-specific global wiring with a general-purpose on-chip network; estimated area overhead ~6.6%. | https://bibtex.github.io/DAC-2001-DallyT.html ; https://websrv.cecs.uci.edu/~papers/compendium94-03/papers/2001/dac01/pdffiles/41_4.pdf |
| 2001 | OCP-IP (Open Core Protocol International Partnership) launched, Dec 3, 2001 (Sonics, Nokia, TI, MIPS, UMC) | Standardized a socket interface so IP cores could plug into any interconnect; OCP later passed to Accellera (Oct 2013). | https://www.umc.com/en/News/press_release/Content/technology_related/20011203 ; https://design-reuse.com/news/33065/accellera-ocp-ip-acquisition.html |
| 2002 | Benini & De Micheli, "Networks on Chips: A New SoC Paradigm," IEEE Computer 35(1), Jan 2002 | Framed NoC as a layered micro-network design methodology and popularized the name; predicted GALS-style chips. | https://ieee-ceda.org/media/685 |
| 2002 | Kumar, Jantsch, Hemani et al., "A Network on Chip Architecture and Design Methodology" (ISVLSI 2002) | Proposed a 2D mesh of switches with resources in the slots, a template for tiled NoC designs. | https://dblp.org/rec/conf/isvlsi/KumarJMOSFTH02 |
| 2002 | MIT Raw microprocessor (IEEE Micro, March 2002) | 16 tiles connected by four 32-bit on-chip mesh networks (two static, two dynamic): a tiled architecture with networks as first-class citizens. | https://commit.csail.mit.edu/papers/2002/raw-ieee-micro.pdf |
| 2002 | Wishbone B3 released (July 2002); stewardship moves from Silicore to OpenCores | Royalty-free open-source SoC interconnect, widely used in open hardware. | https://opencores.org/project,wishbone |
| 2003 | Arm AXI (AMBA 3) announced June 16, 2003 | Separate read/write channels, multiple outstanding and out-of-order transactions: a point-to-point protocol well suited to crossbars and networks rather than a shared bus. | https://www.design-reuse.com/news/5720/arm-amba-specification-axi-protocol-performance-system-chip-design.html |
| 2003-2004 | Arteris founded in Paris (2003 per most profiles; 2004 per Arteris' own site) **[sources differ]** | First company dedicated to commercial NoC IP; first product "NoC Solution" ~2006, FlexNoC ~2009. | https://www.arteris.com/about-arteris/ ; https://semiwiki.com/wikis/company-wikis/arterisip-wiki |
| 2004 | Bertozzi & Benini, "Xpipes: a Network-on-Chip Architecture for Gigascale Systems-on-Chip," IEEE Circuits & Systems Magazine 4(2) | A library of composable soft-macro switches, links and OCP network interfaces plus a compiler: early "generate a custom NoC" tooling. | https://si2.epfl.ch/~demichel/publications/archive/2005/Bertozzi_NoC_02.pdf |
| 2005 | Goossens, Dielissen & Radulescu, "Æthereal Network on Chip: Concepts, Architectures, and Implementations," IEEE Design & Test 22(5) (Philips Research) | Combined guaranteed-throughput (TDMA slot tables) and best-effort traffic: early NoC quality-of-service. | https://manuscript.isc.ac/Inventory/49/1173660.htm ; https://past.date-conference.com/proceedings-archive/2004/DATE04/PDFFILES/07A_1.PDF |
| 2005 | IBM/Sony/Toshiba Cell processor (ISSCC 2005): Element Interconnect Bus | Four 16-byte data rings (two each direction) connecting 12 elements: a high-profile on-chip ring interconnect. | https://old.hotchips.org/wp-content/uploads/hc_archives/hc17/2_Mon/HC17.S1/HC17.S1T2.pdf |
| 2007 | Intel Teraflops Research Chip ("Polaris"), ISSCC 2007: "An 80-Tile 1.28TFLOPS Network-on-Chip in 65nm CMOS" | 80 tiles in a 10x8 mesh, each with a 5-port router: proved a large mesh NoC could hit teraflop-class performance. | https://www.intel.com/pressroom/archive/releases/2007/20070204comp.htm ; https://anandtech.com/print/2170 |
| 2007 | Tilera TILE64 launched (Aug 2007), MIT Raw spin-off | First commercial 64-core mesh processor, with five specialized 2D mesh networks (iMesh). | https://www.technologyreview.com/2007/08/20/271459/a-new-design-for-computer-chips/ |
| 2009 | Intel Single-chip Cloud Computer (announced Dec 2, 2009) | 48 cores on 24 tiles in a 6x4 mesh with no hardware cache coherence: a "cluster on a chip" research platform. | https://www.hpcwire.com/2009/12/02/intel_unveils_48-core_research_chip/ |
| 2010 | Intel Nehalem-EX / Xeon 7500 (launched Mar 30, 2010) | Server CPU with two counter-rotating rings linking 8 cores and shared L3 slices; the ring approach then spread across Intel's line. | https://old.hotchips.org/wp-content/uploads/hc_archives/hc21/2_mon/HC21.24.100.ServerSystemsI-Epub/HC21.24.122-Kottapalli-Intel-NHM-EX.pdf |
| 2011 | Intel Sandy Bridge (2nd-gen Core) ring bus | Brought a ring interconnect to mainstream PCs, letting cores, L3 slices, the GPU and the system agent share cache. | https://anandtech.com/print/3922/intels-sandy-bridge-architecture-exposed |
| 2011 | Arm AMBA 4 ACE announced (June 6, 2011, at DAC); CCI-400 first implementation | Brought hardware cache coherency between CPU clusters (and I/O coherency via ACE-Lite), enabling big.LITTLE. | https://www.design-reuse.com/news/26569/amba-4-specification-heterogeneous-multicore-socs.html |
| 2012 | Arm CoreLink CCN-504 announced (Oct 2012) | Arm's first cache-coherent network: up to 16 coherent cores with integrated L3 and snoop filter. | https://www.arm.com/company/news/2012/10/arm-announces-new-high-performance-system-ip-to-address-demand-for-energy-efficient-many-core |
| 2012 | TSMC CoWoS pilot production; Xilinx Virtex-7 2000T (four FPGA slices on a silicon interposer) | One of the first commercial 2.5D multi-die products, an early chiplet ancestor. | https://pr.tsmc.com/english/news/1746 ; https://pr.tsmc.com/english/news/1792 |
| 2013 | Arm AMBA 5 CHI announced (June 2013) | A packetized, layered coherent protocol (protocol / network / link layers) designed for scalable on-chip networks rather than buses. | https://arm.com/company/news/2013/06/arm-announces-amba-5-chi-specification-to-enable-high-performance-highly-scalable-system-on-chip |
| 2014 | Horowitz, "Computing's Energy Problem (and what we can do about it)," ISSCC 2014 plenary | Quantified that moving data (especially to DRAM) costs orders of magnitude more energy than arithmetic. | https://dblp.org/rec/conf/isscc/Horowitz14 |
| 2016 | NVIDIA Tesla P100 (Pascal), GTC Apr 5, 2016: first NVLink | GPU-to-GPU link with up to 160 GB/s aggregate bidirectional bandwidth vs ~31.5 GB/s for PCIe 3.0 x16. | https://www.hpcwire.com/2016/04/05/nvidia-monster-pascal-gpu-card-gtc16/ |
| 2016 | Arm CoreLink CMN-600 announced (Sept 27, 2016) | Arm's coherent mesh network over AMBA 5 CHI, scaling to 128 cores (32 clusters). | https://www.anandtech.com/show/10711 |
| 2017 | AMD EPYC "Naples" (Zen): four "Zeppelin" dies linked by Infinity Fabric | Showed a multi-die server CPU could beat a monolithic die on cost (AMD claimed ~41% lower). | https://fuse.wikichip.org/news/1064/isscc-2018-amds-zeppelin-multi-chip-routing-and-packaging/4 ; https://www.tomshardware.com/uk/news/amd-threadripper-epyc-mcm-cost,35306.html |
| 2017 | Intel Xeon Scalable (Skylake-SP) replaces the ring with a 2D mesh | Rings stopped scaling with core counts; the mesh (first used in Knights Landing Xeon Phi) became Intel's server fabric. | https://www.intel.com/content/www/us/en/developer/articles/technical/xeon-processor-scalable-family-technical-overview.html ; https://en.wikichip.org/wiki/intel/mesh |
| 2017 | Intel EMIB in volume (Stratix 10 FPGAs; Stratix 10 MX with HBM2 announced Dec 2017) | A small embedded silicon bridge gives dense die-to-die wiring without a full interposer. | https://www.anandtech.com/show/11748 ; https://www.intc.com/news-events/press-releases/detail/186/intel-unveils-industrys-first-fpga-integrated-with-high |
| 2018 | NVIDIA NVSwitch (GTC, Mar 27, 2018) in DGX-2 | An 18-port NVLink switch chip fully connecting 16 GPUs: an on-node "network" for scale-up. | https://www.anandtech.com/show/12581 |
| 2018 | Intel acquires NetSpeed Systems (Sept 2018) | Consolidation: a coherent-NoC IP start-up (founded 2011) absorbed into a chipmaker. | https://www.tomshardware.com/news/intel-acquires-netspeed-systems-soc-maker,37778.html |
| 2018 | Intel unveils Foveros face-to-face 3D logic stacking (Architecture Day, Dec 2018) | Stacking logic on logic; first product Lakefield launched June 2020. **[Dec 2018 date from memory; sources say "2018"]** | https://www.tomshardware.com/news/intel-lakefield-cpu-specs |
| 2019 | Facebook acquires Sonics (March 2019) | A pioneering NoC IP vendor moved in-house to a hyperscaler building custom silicon. | https://design-reuse.com/news/45773/facebook-sonics-acquisition.html |
| 2019 | CXL 1.0 released (March 2019); CXL 1.1 Sept 2019 | Cache-coherent (CXL.cache), memory (CXL.mem) and I/O protocols over the PCIe physical layer. | https://www.snia.org/sites/default/files/cmss/2023/SNIA-CMSS23-Rudoff-CXL-Expanded-Capabilities.pdf |
| 2019 | AMD Zen 2 "Rome": 7nm CPU chiplets around a separate I/O die | Mainstreamed the chiplet split: logic on the newest node, I/O and memory interfaces on an older, cheaper node. | https://www.anandtech.com/show/13560 ; https://www.eetasia.com/isscc-2020-5g-chiplets-and-auto-processors/ |
| 2019 | Cerebras Wafer Scale Engine (Hot Chips, Aug 2019) | 400,000 cores on a 46,225 mm2 wafer-scale chip joined by the "Swarm" 2D mesh with 100 Pb/s aggregate bandwidth. | https://www.cerebras.ai/press-release/cerebras-systems-unveils-the-industrys-first-trillion-transistor-chip |
| 2020 | Intel contributes AIB (Advanced Interface Bus) to CHIPS Alliance (Jan 2020) | An open, royalty-free die-to-die PHY; UCIe 1.0 later built on it. | https://www.anandtech.com/show/15434 |
| 2020 | CXL 2.0 (Nov 2020) | Added switching and memory pooling. | https://www.snia.org/sites/default/files/cmss/2023/SNIA-CMSS23-Rudoff-CXL-Expanded-Capabilities.pdf |
| 2021 | Arm CMN-700 with Neoverse V1/N2 (Apr 27, 2021) | Mesh grows to up to 12x12 crosspoints, adds CXL, and splits coherence across two chips. | https://www.anandtech.com/show/16640 |
| 2022 | PCIe 6.0 released (Jan 11, 2022) | 64 GT/s with PAM4 signaling and FLIT-based encoding with FEC. | https://www.techpowerup.com/290805/pci-sig-releases-pcie-6-0-specification-64-gt-s-per-lane |
| 2022 | UCIe 1.0 announced (Mar 2, 2022) by AMD, Arm, ASE, Google Cloud, Intel, Meta, Microsoft, Qualcomm, Samsung, TSMC | An open die-to-die standard so chiplets from different vendors can share one package; maps PCIe and CXL natively. | https://venturebeat.com/2022/03/02/chip-industry-standardizes-on-ucie-chiplet-ecosystem-for-interoperability ; https://www.hpcwire.com/aiwire/2022/03/03/industry-heavyweights-team-to-drive-chiplet-interconnect-standard/ |
| 2022 | OCP ODSA Bunch of Wires (BoW) PHY v1.0 (May 2022) | A simple open chiplet PHY aimed at low-cost organic substrates. | https://opencompute.org/documents/bunch-of-wires-phy-specification-pdf |
| 2022 | CXL 3.0 (Aug 2, 2022); OpenCAPI assets folded into CXL | 64 GT/s, multi-level switching, fabrics, peer-to-peer and memory sharing. | https://www.anandtech.com/show/17520 |
| 2022 | Intel Ponte Vecchio (47 tiles, EMIB + Foveros) | Showed how far 2.5D/3D tiling could go in one package. | https://spectrum.ieee.org/amd-3d-stacking-intel-graphcore/intels-ponte-vecchio-supercomputer-chip |
| 2022 | AMD Ryzen 7 5800X3D: 3D V-Cache via TSMC SoIC hybrid bonding | Bumpless copper-to-copper bonding of a cache die onto a CPU die in a consumer product. | https://tomshardware.com/news/amd-unveils-more-ryzen-3d-packaging-and-v-cache-details-at-hot-chips |
| 2023 | UCIe 1.1 (Aug 8, 2023) | Added automotive reliability features such as runtime health monitoring and repair. | https://en.wikipedia.org/wiki/UCIe (pointer) |
| 2023 | Google TPU v4 paper (ISCA 2023): optical circuit switches | First production use of optical circuit switching to reconfigure a supercomputer's chip-to-chip (ICI) topology (4,096 chips, 3D torus). | https://arxiv.org/abs/2304.01433 |
| 2023 | AMD Instinct MI300 (CPU and GPU chiplets stacked on I/O dies, Infinity Fabric) | A heterogeneous, 3D-stacked chiplet accelerator. | https://spectrum.ieee.org/amd-mi300 |
| 2024 | Arm AMBA CHI C2C, Issue A (Feb 2024), developed with NVIDIA and partners | Packetizes CHI so coherent traffic can cross chiplet and chip-to-chip links. | https://newsroom.arm.com/blog/amba-chi-c2c-specification ; https://www.edge-ai-vision.com/2024/02/ecosystem-collaboration-drives-new-amba-specification-for-chiplets/ |
| 2024 | Intel Optical Compute Interconnect (OCI) chiplet co-packaged with a CPU (OFC, 2024) | 4 Tb/s bidirectional optical I/O chiplet (prototype), a step toward optics in the package. | https://newsroom.intel.com/artificial-intelligence/intel-unveils-first-integrated-optical-io-chiplet |
| 2024 | UCIe 2.0 (Aug 6, 2024) | Added UCIe-3D for hybrid bonding (bump pitches 9 um down to 1 um) and a manageability architecture. | https://www.businesswire.com/news/home/20240806155624/en |
| 2025 | NVIDIA Spectrum-X / Quantum-X Photonics co-packaged optics switches (GTC, Mar 18, 2025) | Co-packaged optics moves into AI data-center switches. | https://nvidianews.nvidia.com/news/nvidia-spectrum-x-co-packaged-optics-networking-switches-ai-factories |
| 2025 | UALink 200G 1.0 specification (Apr 8, 2025) | Open accelerator scale-up interconnect with memory-semantic load/store/atomics, up to 1,024 accelerators per pod. | https://www.businesswire.com/news/home/20250408050548/en |
| 2025 | NVIDIA NVLink Fusion (Computex, May 18-19, 2025) | Opens NVLink to third-party CPUs and custom accelerators. | https://nvidianews.nvidia.com/news/nvidia-nvlink-fusion-semi-custom-ai-infrastructure-partner-ecosystem |
| 2025 | Ultra Ethernet Consortium Specification 1.0 (June 11, 2025) | A full Ethernet-based stack, including a new transport (UET), for AI/HPC scale-out. | https://www.linuxfoundation.org/press/uec-launches-spec-1.0 |
| 2025 | PCIe 7.0 released (June 11, 2025) | 128 GT/s, up to 512 GB/s bidirectional on x16. | https://www.businesswire.com/news/home/20250611299049/en |
| 2025 | Broadcom Scale-Up Ethernet (SUE) framework + Tomahawk Ultra (mid-2025) | Ethernet tuned for XPU scale-up (<400 ns claimed XPU-to-XPU latency, vendor figure); spec contributed to OCP. | https://www.broadcom.com/blog/tomahawk-ultra-ethernet-to-the-rescue-for-hpc-and-ai-scale-up ; https://docs.broadcom.com/doc/scale-up-ethernet-framework |
| 2025 | UCIe 3.0 (Aug 5, 2025) | Up to 64 GT/s die-to-die, plus manageability enhancements. | https://www.businesswire.com/news/home/20250805909613/en |
| 2025 | Arm AMBA AXI Issue L (dated Aug 27, 2025) | Adds an optional credit-based transport replacing the classic VALID/READY handshake. | https://community.cadence.com/cadence_blogs_8/b/fv/posts/evolution-of-amba-axi-protocol-introduction-to-issue-l-update ; https://www.synopsys.com/blogs/chip-design/industry-first-verification-ip-arm-amba-axi-l-simplifies-soc.html |
| 2025 | Arm AMBA CHI Issue H | **[unverified: Issue H existence is implied by vendor VIP "CHI-H" support, but no release date found; latest confirmed CHI is Issue G, Mar 2024, re-released Feb 2025]** | https://www.synopsys.com/blogs/chip-design/industry-first-verification-ip-arm-amba-axi-l-simplifies-soc.html |
| 2025 | OCP ESUN (Ethernet for Scale-Up Networking) workstream (Oct 13, 2025), 12 founding companies | Industry forum to standardize Ethernet framing/switching for scale-up AI networks. | https://www.opencompute.org/news/introducing-esun-advancing-ethernet-for-scale-up-ai-infrastructure-at-ocp/ |
| 2025 | Broadcom Tomahawk 6 "Davisson" 102.4 Tb/s switch with co-packaged optics (Oct 8, 2025) | Third-generation CPO from Broadcom, after Humboldt (2021) and Bailly (Tomahawk 5). | https://news.broadcom.com/releases/broadcom-announces-tomahawk-6-davisson-the-industrys-first-102-4-tbps-ethernet-switch-with-co-packaged-optics |
| 2025 | CXL 4.0 (Nov 18, 2025) | Doubles to 128 GT/s on the PCIe 7.0 PHY, adds bundled ports. | https://www.businesswire.com/news/home/20251118275848/en/CXL-Consortium-Releases-the-Compute-Express-Link-4.0-Specification-Increasing-Speed-and-Bandwidth |
| 2026 | UALink 2.0 and a UALink chiplet specification (Apr 7, 2026) | Scale-up standards extend down to the chiplet level. **[seen only in search snippets; verify before use]** | https://www.businesswire.com/news/home/20260407620696/en/ |
| 2026 | OCP ESUN grows to 175+ participating companies (Mar 2026) | Shows how quickly scale-up Ethernet attracted participants. **[snippet only]** | https://www.opencompute.org/projects/semi-private-workstreams/ethernet-for-scale-up-networking/ |

Count: about 68 rows, of which about 60 are verified.

### Notes on specific numbers
- **Horowitz energy figures (45 nm):** The widely quoted "32-bit DRAM access ≈ 640 pJ vs 32-bit integer add ≈ 0.1 pJ" (also 32-bit FP multiply ≈ 3.7 pJ, 32-bit SRAM cache read ≈ 5 pJ) comes from tables reproduced from Horowitz's ISSCC 2014 talk, notably in Han et al. (NIPS 2015) and Pedram, Horowitz et al. (2016, which lists DRAM at 640 pJ). A GitHub transcription of Horowitz's slides gives 0.1 pJ for a 32-bit add and 1.3-2.6 nJ for a 64-bit DRAM access. **Treat these as partially verified.** Safest wording: "Fetching a word from DRAM can cost thousands of times more energy than adding two numbers (Horowitz, ISSCC 2014)." The ratio is about 6,400x if you use 640 pJ and 0.1 pJ.
- **AMBA 1 = 1996:** Confirmed only by a secondary presentation and Wikipedia-style pointers. Arm's own blog confirms ASB/APB were in the first AMBA but not the year. **[treat 1996 as well established but not primary-verified]**
- **CoreConnect year:** A July 1999 Microprocessor Report article describes it as a newly offered free architecture used in the PowerPC 405GP. Some sources date IBM's internal introduction to 1998 or earlier, so "by 1999" is the safest wording.
- **NetSpeed acquisition:** This was **2018** (Sept), not 2020 as in the brief.
- **CMN-600:** Announced **Sept 2016**, as in the brief.
- **CCN:** CCN-504 was announced **Oct 2012**, as in the brief.
- **Intel Foveros:** Intel unveiled Foveros publicly at its Dec 2018 Architecture Day. Search results confirmed "2018" but not the exact day. Lakefield launched June 2020.
- **UCIe 1.0 date:** Most sources say Mar 2, 2022, but one consortium deck places 1.0 in June 2022 (incorporation). Use "announced March 2022."
- **CXL 3.1:** Nov 2023 per a SNIA slide. CXL 3.2 also exists (late 2024) **[date unverified]**.

---

## (b) Concept explanations (plain language)

**What is a network-on-chip (NoC)?**
A NoC is a miniature packet-switched network built into a chip. Instead of every block (CPU cores, GPUs, AI engines, memory controllers, I/O) sharing one bus or needing dedicated wires to every other block, blocks send packets through a grid of small routers joined by short links. It works like a city road network instead of a single main street: many trips can happen at once on different roads.

**Routers, links and flits**
A *router* is a small switch at each network junction that decides which output to forward data to. A *link* is the bundle of wires between two routers. Packets are chopped into *flits* (flow-control units), the chunk a link moves in one step. A header flit carries the route and the body flits follow it like train cars.

**Topology**
Topology is the shape of the network: who connects to whom. Common shapes are the *ring* (simple, but long trips as it grows), the *2D mesh* (a grid, easy to lay out on a flat chip), the *torus* (a mesh with wrap-around links that shorten worst-case distances), the *crossbar* (everyone connects to everyone, fast but costly as it grows) and hierarchical or custom mixes. Choosing a topology means trading off latency, bandwidth, area, power and how easily the network fits the chip's floorplan.

**Flow control**
Flow control decides when data may move so that buffers never overflow. In *wormhole* flow control a packet's flits stream through routers in a pipeline, so each router buffers only a few flits rather than the whole packet. *Credit-based* schemes let a sender transmit only when the receiver has advertised free buffer space.

**Virtual channels (VCs)**
A virtual channel splits one physical link into several logical lanes, each with its own small buffer. If one packet is stuck waiting, packets in other lanes can still use the wire, like extra turning lanes at a junction. VCs raise throughput, separate traffic classes and are a key tool for avoiding deadlock (Dally, 1992).

**Deadlock and how it is avoided**
Deadlock happens when packets wait on each other in a circle (A waits for B's buffer, B for C's, C for A's) and nothing ever moves. Dally and Seitz (1987) showed a network is deadlock-free if its *channel dependency graph* has no cycles. Designers guarantee this with restricted routing (for example, dimension-order "XY" routing in a mesh), by separating message types onto different virtual channels or networks, and with escape channels. Protocol-level deadlock, where requests block responses, is avoided by giving each message class its own resources.

**Quality of service (QoS)**
QoS means not all traffic is equal: a display controller missing a deadline is visible, while a background copy can wait. NoCs provide QoS with priorities, bandwidth regulation, separate virtual channels and, in some designs, guaranteed-throughput slots (Philips Æthereal used TDMA slot tables). The goal is predictable latency and bandwidth for critical traffic even when the network is busy.

**Cache coherency (snooping vs directory)**
When many cores cache copies of the same memory, coherency makes sure they never see stale data: before one core writes, other copies must be invalidated or updated. *Snooping* broadcasts every request so all caches can check ("snoop") it. It is simple on a bus but becomes a flood of traffic as core counts grow. *Directory-based* coherence keeps a record of who holds each line and sends targeted messages only to those caches (pioneered at scale by Stanford DASH, 1990). Modern meshes typically use distributed directories or snoop filters at "home nodes." Cache states such as MESI and MOESI (Modified, Owned, Exclusive, Shared, Invalid) track each copy.

**Why NoCs scale better than buses**
On a shared bus only one transfer happens at a time, so the bandwidth each block gets shrinks as you add blocks, and the long, heavily loaded wires get slower with each process node. In a mesh NoC, every new tile brings its own router and links, so total (aggregate) bandwidth grows with the number of nodes. Each link only spans neighbor to neighbor, so wire length stays short and timing stays predictable however big the chip gets. The cost is some latency per hop and router area. Dally and Towles estimated the area overhead at ~6.6% in 2001.

**Chiplets and die-to-die links**
A chiplet is a smaller die that is combined with others in one package to act like a single large chip. Chiplets improve yield and cost, let each function use the best process node, and get past the maximum size a lithography tool can print (the reticle limit). Die-to-die links (UCIe, BoW, AIB, proprietary links such as Infinity Fabric) connect chiplets with thousands of short, low-energy wires through the package, interposer, bridge or a 3D bond. The on-chip network then has to stretch across those links, ideally still carrying coherency (e.g. CHI C2C, CXL).

**Scale-up vs scale-out**
*Scale-up* joins a group of accelerators so tightly that they behave almost like one giant device, sharing memory with load/store semantics, very low latency and very high bandwidth (NVLink/NVSwitch, UALink, Scale-Up Ethernet/ESUN). *Scale-out* connects many such groups across a data center over a network (InfiniBand, Ethernet, Ultra Ethernet), with higher latency but enormous reach. A useful mental model is nested networks: the NoC inside each die, die-to-die links inside the package, scale-up inside a rack and scale-out across racks.

**Memory wall and data-movement energy**
Processor speed has grown faster than memory speed for decades (Wulf & McKee, 1995), so compute often sits idle waiting for data. Moving data also costs far more energy than computing on it (Horowitz, 2014). That is why interconnect, not arithmetic, increasingly sets a chip's performance and power.

**GALS (Globally Asynchronous, Locally Synchronous)**
Distributing one perfectly aligned clock across a huge chip is hard and power-hungry. GALS lets each region run on its own clock and crosses between regions safely. NoCs suit this well because their links are natural places to cross clock domains (Chapiro, 1984; Benini & De Micheli, 2002).

---

## (c) Eras (for a short abstract timeline)

1. **The shared-bus era (c. 1990s-early 2000s).** Early SoCs connected a handful of blocks with shared, arbitrated buses such as Arm AMBA (ASB/APB, then AHB in 1999), IBM CoreConnect and later Wishbone and OCP sockets. Buses were simple and cheap, but only one transfer at a time and long global wires meant they stopped scaling as block counts and clock speeds rose.

2. **Crossbars, layered buses and the birth of NoC (c. 2000-2007).** Designers added multi-layer buses and crossbars, and Arm's AXI (2003) brought point-to-point, multi-outstanding transactions. At the same time researchers proposed "routing packets, not wires" (SPIN 2000, Dally & Towles 2001, Benini & De Micheli 2002), with prototypes such as MIT Raw, Philips Æthereal, xpipes and Intel's 80-core Polaris.

3. **Commercial NoCs and coherent meshes (c. 2006-2017).** NoC IP became a product (Arteris, Sonics), and many-core chips adopted rings (Cell, Intel Nehalem-EX/Sandy Bridge) and then meshes (Tilera, Intel Skylake-SP, Arm CMN-600). Coherency moved onto the network through Arm ACE (2011) and the packetized CHI protocol (2013), with directories and snoop filters replacing bus snooping.

4. **The chiplet era (c. 2017-present).** As monolithic dies hit cost and reticle limits, AMD EPYC (2017) and Zen 2 (2019), Intel EMIB/Foveros and TSMC CoWoS split systems into chiplets. Open die-to-die standards (AIB, BoW, UCIe 2022-2025) and coherent chip-to-chip protocols (CHI C2C, CXL) stretched the on-chip network across dies.

5. **The AI data-movement era (c. 2016-present).** AI accelerators are limited more by moving data than by math, from wafer-scale meshes (Cerebras 2019) to GPU fabrics (NVLink 2016, NVSwitch 2018). New scale-up and scale-out standards followed in quick succession (CXL 3/4, UALink, Ultra Ethernet, SUE/ESUN, NVLink Fusion), making the interconnect a first-order design problem from the router to the rack.

6. **What comes next (2025 onward).** Co-packaged optics, 3D hybrid bonding and unified fabrics that carry coherent, non-coherent and custom traffic together are coming. Interconnect design is moving from hand-tuned RTL toward automated, physically aware, software-driven generation.

---

## (d) Where it's going

- **Optics moves into the package.** Co-packaged optics is shipping in data-center switches (Broadcom Bailly, then Tomahawk 6 Davisson in Oct 2025; NVIDIA Spectrum-X/Quantum-X Photonics announced Mar 2025). Optical I/O chiplets next to compute dies have been shown (Intel OCI, 4 Tb/s bidirectional prototype, 2024, with a ~5 pJ/bit vendor claim vs ~15 pJ/bit for pluggables). Google's TPU v4 already reconfigures its chip-to-chip topology with optical circuit switches. Expect optics to keep moving from the rack toward the package.
- **3D stacking and hybrid bonding.** Bumpless copper-to-copper bonding (TSMC SoIC in AMD 3D V-Cache, 2022) and UCIe-3D (bump pitch down to ~1 um, 2024) make vertical die-to-die links that are denser and lower-energy than 2D wires. NoCs are becoming three-dimensional, with routers that connect up and down as well as sideways.
- **Unified fabrics.** One SoC now has to carry coherent CPU traffic (CHI), non-coherent accelerator and DMA traffic (AXI), memory expansion (CXL.mem), die-to-die traffic (UCIe, CHI C2C) and sometimes scale-up protocols (UALink, NVLink Fusion, SUE). The trend is a single transport that carries several protocols with consistent QoS, security and RAS, rather than separate networks for each.
- **Open chiplet ecosystems.** Standards such as UCIe (1.0 to 3.0 in about three years), BoW, CHI C2C and the 2026 UALink chiplet specification [verify] aim to let designers mix chiplets from different vendors. The hard problems that remain are system-level: coherency, security, power management and testing across dies.
- **Faster protocol cadence.** PCIe doubled to 128 GT/s (PCIe 7.0, June 2025), CXL 4.0 followed (Nov 2025), and UALink, Ultra Ethernet, SUE and ESUN all appeared in 2025. Fabrics have to be adaptable because protocols now change faster than chip design cycles.
- **Software-defined and automated NoC design.** NoC generation has moved from hand-written RTL to tools that build the network from a specification (from xpipes' compiler in 2004 to today's commercial generators). Research uses machine learning for topology, routing and floorplan exploration. Physically aware generation that accounts for wire lengths and floorplan early is increasingly important as dies and chiplets grow. (Specific "AI-designed NoC" commercial claims were not researched here.)
- **Data movement as the main constraint.** With the memory wall and data-movement energy dominating (Wulf & McKee 1995; Horowitz 2014), more effort is going into near-memory compute, larger on-die SRAM and smarter traffic management (QoS, congestion control) inside the NoC.

---

## (e) Source list

Papers and academic
- Papamarcos & Patel 1984: https://www.csl.cornell.edu/courses/ece5750/papamarcos.isca84.pdf
- Chapiro 1984 GALS thesis: https://apps.dtic.mil/sti/tr/pdf/ADA154624.pdf
- Dally & Seitz 1987: https://dblp.org/rec/journals/tc/DallyS87
- Lenoski et al. DASH 1990: https://research.google/pubs/the-directory-based-cache-coherence-protocol-for-the-dash-multiprocessor ; https://classes.engineering.wustl.edu/cse560m/papers/p148-lenoski.pdf
- Dally 1992 VC flow control: https://www.csl.cornell.edu/courses/ece5970/rguides/dally-vc-tpds1992.html ; https://people.eecs.berkeley.edu/~kubitron/courses/cs252-S07/handouts/papers/dally-ieee92.pdf
- Wulf & McKee 1995: https://libraopen.lib.virginia.edu/public_view/k35694375
- Guerrier & Greiner 2000 (SPIN): https://largo.lip6.fr/pub/reports/2000/ar.gue.date00.pdf ; https://hal.archives-ouvertes.fr/hal-01573605
- Dally & Towles 2001: https://bibtex.github.io/DAC-2001-DallyT.html ; https://websrv.cecs.uci.edu/~papers/compendium94-03/papers/2001/dac01/pdffiles/41_4.pdf
- Benini & De Micheli 2002: https://ieee-ceda.org/media/685 ; https://si2.epfl.ch/demichel/publications/archive/2002/COMPvol35iss1Jan02pg119.pdf
- Kumar et al. 2002: https://dblp.org/rec/conf/isvlsi/KumarJMOSFTH02 ; https://silago.eecs.kth.se/assets/pdf/noc.pdf
- MIT Raw 2002: https://commit.csail.mit.edu/papers/2002/raw-ieee-micro.pdf
- Xpipes 2004: https://si2.epfl.ch/~demichel/publications/archive/2005/Bertozzi_NoC_02.pdf
- Æthereal 2004/2005: https://past.date-conference.com/proceedings-archive/2004/DATE04/PDFFILES/07A_1.PDF ; https://manuscript.isc.ac/Inventory/49/1173660.htm
- Cell EIB 2005: https://old.hotchips.org/wp-content/uploads/hc_archives/hc17/2_Mon/HC17.S1/HC17.S1T2.pdf
- Horowitz 2014: https://dblp.org/rec/conf/isscc/Horowitz14 ; https://pages.cs.wisc.edu/~markhill/restricted/isscc2014_horowitz_power_scaling.pdf ; secondary tables: https://ar5iv.labs.arxiv.org/html/1602.04183 ; https://gist.github.com/V0XNIHILI/2b6fa61edd4c06d9ffce5551065124c1
- Google TPU v4 (ISCA 2023): https://arxiv.org/abs/2304.01433
- Hemani/Jantsch 2000 (citation only): https://personal.hkust-gz.edu.cn/jiangxu/publications/J_TECS2006.pdf

Arm / AMBA
- What is AMBA: https://developer.arm.com/community/arm-community-blogs/b/architectures-and-processors-blog/posts/what-is-amba
- AMBA history presentation: https://brendanjameslynskey.github.io/AMBA/01-history-of-amba/
- AXI announcement 2003: https://www.design-reuse.com/news/5720/arm-amba-specification-axi-protocol-performance-system-chip-design.html
- AMBA 3.0 program 2002: https://design-reuse.com/news/4448/arm-amba-3-0-program-participation-25-partners.html
- ACE 2011: https://www.design-reuse.com/news/26569/amba-4-specification-heterogeneous-multicore-socs.html ; https://developer.arm.com/community/arm-community-blogs/b/architectures-and-processors-blog/posts/big-little-and-amba-4-ace-keep-your-cache-warm-and-avoid-flushes
- CHI 2013: https://arm.com/company/news/2013/06/arm-announces-amba-5-chi-specification-to-enable-high-performance-highly-scalable-system-on-chip
- AMBA 5 page: https://www.arm.com/architecture/system-architectures/amba/amba-5
- CHI C2C: https://newsroom.arm.com/blog/amba-chi-c2c-specification ; https://www.edge-ai-vision.com/2024/02/ecosystem-collaboration-drives-new-amba-specification-for-chiplets/
- AXI Issue L: https://community.cadence.com/cadence_blogs_8/b/fv/posts/evolution-of-amba-axi-protocol-introduction-to-issue-l-update ; https://www.synopsys.com/blogs/chip-design/industry-first-verification-ip-arm-amba-axi-l-simplifies-soc.html
- CCN-504 2012: https://www.arm.com/company/news/2012/10/arm-announces-new-high-performance-system-ip-to-address-demand-for-energy-efficient-many-core
- CMN-600 2016: https://www.anandtech.com/show/10711 ; https://www.semiaccurate.com/2016/09/27/arm-adds-cmn-600-interconnect-dmc-620-memory-controllers/
- CMN-700 2021: https://www.anandtech.com/show/16640 ; https://www.arm.com/products/silicon-ip-system/corelink-interconnect/cmn-700

Other buses and sockets
- CoreConnect: https://www.cecs.uci.edu/~papers/mpr/MPR/19990712/130903.pdf ; https://www.electronicdesign.com/technologies/embedded/article/21766469/coreconnect-the-onchip-bus-system
- OCP-IP: https://www.umc.com/en/News/press_release/Content/technology_related/20011203 ; https://design-reuse.com/news/33065/accellera-ocp-ip-acquisition.html
- Wishbone: https://opencores.org/project,wishbone ; https://wbspec.readthedocs.io/en/rst/

Commercial NoC companies
- Arteris: https://www.arteris.com/about-arteris/ ; https://semiwiki.com/wikis/company-wikis/arterisip-wiki ; https://semiengineering.com/entities/arterisip/
- Sonics: https://halfhill.com/mpr/2003/175101.pdf ; https://design-reuse.com/news/45773/facebook-sonics-acquisition.html
- NetSpeed: https://www.tomshardware.com/news/intel-acquires-netspeed-systems-soc-maker,37778.html ; https://semiengineering.com/intel-buys-netspeed-for-noc-fabric-ip

Many-core and research chips
- Intel Polaris: https://www.intel.com/pressroom/archive/releases/2007/20070204comp.htm ; https://anandtech.com/print/2170
- Tilera: https://www.technologyreview.com/2007/08/20/271459/a-new-design-for-computer-chips/
- Intel SCC: https://www.hpcwire.com/2009/12/02/intel_unveils_48-core_research_chip/ ; https://spectrum.ieee.org/semiconductors/processors/intel-lifts-the-hood-on-its-singlechip-cloud-computer
- Nehalem-EX: https://old.hotchips.org/wp-content/uploads/hc_archives/hc21/2_mon/HC21.24.100.ServerSystemsI-Epub/HC21.24.122-Kottapalli-Intel-NHM-EX.pdf ; https://www.intel.com/pressroom/archive/releases/2010/20100330comp_sm.htm
- Sandy Bridge ring: https://anandtech.com/print/3922/intels-sandy-bridge-architecture-exposed
- Skylake-SP mesh: https://www.intel.com/content/www/us/en/developer/articles/technical/xeon-processor-scalable-family-technical-overview.html ; https://fuse.wikichip.org/news/1017/isscc-2018-intels-skylake-sp-mesh-and-floorplan/2

Chiplets and packaging
- AMD Zeppelin/Naples: https://fuse.wikichip.org/news/1064/isscc-2018-amds-zeppelin-multi-chip-routing-and-packaging/4 ; https://www.tomshardware.com/uk/news/amd-threadripper-epyc-mcm-cost,35306.html
- AMD Zen 2 chiplets: https://www.anandtech.com/show/13560 ; https://www.eetasia.com/isscc-2020-5g-chiplets-and-auto-processors/
- TSMC CoWoS: https://pr.tsmc.com/english/news/1746 ; https://pr.tsmc.com/english/news/1792
- Intel EMIB: https://www.anandtech.com/show/11748 ; https://www.intc.com/news-events/press-releases/detail/186/intel-unveils-industrys-first-fpga-integrated-with-high
- Intel Foveros / Lakefield: https://www.tomshardware.com/news/intel-lakefield-cpu-specs ; https://www.intel.com/content/www/us/en/newsroom/resources/lakefield.html
- Ponte Vecchio / MI300: https://spectrum.ieee.org/amd-3d-stacking-intel-graphcore/intels-ponte-vecchio-supercomputer-chip ; https://spectrum.ieee.org/amd-mi300
- AMD 3D V-Cache: https://tomshardware.com/news/amd-unveils-more-ryzen-3d-packaging-and-v-cache-details-at-hot-chips
- AIB: https://www.anandtech.com/show/15434 ; https://chipsalliance.org/news/aib-2-0-draft-specification/
- BoW: https://opencompute.org/documents/bunch-of-wires-phy-specification-pdf ; https://www.opencompute.org/news/open-compute-project-foundation-announces-a-proven-soc-disaggregation-interface-specification/
- UCIe 1.0: https://venturebeat.com/2022/03/02/chip-industry-standardizes-on-ucie-chiplet-ecosystem-for-interoperability ; https://www.hpcwire.com/aiwire/2022/03/03/industry-heavyweights-team-to-drive-chiplet-interconnect-standard/
- UCIe 2.0: https://www.businesswire.com/news/home/20240806155624/en
- UCIe 3.0: https://www.businesswire.com/news/home/20250805909613/en
- UCIe 1.1 (pointer): https://en.wikipedia.org/wiki/UCIe

Scale-up / scale-out / protocols
- NVLink P100: https://www.hpcwire.com/2016/04/05/nvidia-monster-pascal-gpu-card-gtc16/ ; https://nvidianews.nvidia.com/news/nvidia-delivers-massive-performance-leap-for-deep-learning-hpc-applications-with-nvidia-tesla-p100-accelerators
- NVSwitch: https://www.anandtech.com/show/12581 ; https://www.old.hotchips.org/hc30/2conf/2.01_Nvidia_NVswitch_HotChips2018_DGX2NVS_Final.pdf
- NVLink Fusion: https://nvidianews.nvidia.com/news/nvidia-nvlink-fusion-semi-custom-ai-infrastructure-partner-ecosystem
- CXL history: https://www.snia.org/sites/default/files/cmss/2023/SNIA-CMSS23-Rudoff-CXL-Expanded-Capabilities.pdf ; CXL 3.0: https://www.anandtech.com/show/17520 ; CXL 4.0: https://www.businesswire.com/news/home/20251118275848/en/CXL-Consortium-Releases-the-Compute-Express-Link-4.0-Specification-Increasing-Speed-and-Bandwidth
- PCIe 6.0: https://www.techpowerup.com/290805/pci-sig-releases-pcie-6-0-specification-64-gt-s-per-lane ; PCIe 7.0: https://www.businesswire.com/news/home/20250611299049/en
- UALink 1.0: https://www.businesswire.com/news/home/20250408050548/en ; UALink 2026: https://www.businesswire.com/news/home/20260407620696/en/
- Ultra Ethernet 1.0: https://www.linuxfoundation.org/press/uec-launches-spec-1.0
- Broadcom SUE: https://docs.broadcom.com/doc/scale-up-ethernet-framework ; https://www.broadcom.com/blog/tomahawk-ultra-ethernet-to-the-rescue-for-hpc-and-ai-scale-up
- OCP ESUN: https://www.opencompute.org/news/introducing-esun-advancing-ethernet-for-scale-up-ai-infrastructure-at-ocp/

AI era and future
- Cerebras WSE: https://www.cerebras.ai/press-release/cerebras-systems-unveils-the-industrys-first-trillion-transistor-chip
- Tenstorrent NoC (general): https://www.theregister.com/on-prem/2024/08/27/tenstorrent-details-its-risc-v-packed-blackhole-chips/1322990
- NVIDIA CPO: https://nvidianews.nvidia.com/news/nvidia-spectrum-x-co-packaged-optics-networking-switches-ai-factories
- Broadcom CPO: https://news.broadcom.com/releases/broadcom-announces-tomahawk-6-davisson-the-industrys-first-102-4-tbps-ethernet-switch-with-co-packaged-optics ; https://www.servethehome.com/broadcom-tomahawk-5-based-51-2t-bailly-co-packaged-optics-switch-shown-cpo/
- Intel OCI: https://newsroom.intel.com/artificial-intelligence/intel-unveils-first-integrated-optical-io-chiplet

### Unverified / do-not-use-without-checking list
- Hemani et al. 2000 "billion transistor era" paper: venue and title not confirmed.
- AMBA CHI Issue H release date (2025): not found. The latest confirmed CHI is Issue G (Mar 2024; second public release Feb 2025).
- Exact Horowitz 640 pJ / 0.1 pJ values: confirmed only through secondary reproductions.
- Foveros exact announcement day (Dec 2018): year confirmed, day from memory.
- Google TPU v2 (2017) ICI details: only "TPU v2/v3 used a 2D torus" (from the TPU v4 paper) was confirmed.
- Tenstorrent topology: the sources describe two NoCs per chip with routers in each Tensix tile, but "2D torus" was not confirmed.
- UALink 2.0 / chiplet spec (Apr 2026) and ESUN 175+ members (Mar 2026): snippet-level only.
