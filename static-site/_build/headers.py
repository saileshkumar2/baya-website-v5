"""One header per section, one pattern everywhere.

Rule: no eyebrow, category label or number above a heading. Every h1/h2 is
  'Plain first part<br><span class="grad">gradient finish.</span>'
Sections that a menu item jumps to (markets, library, news, company) name
themselves in the first part, so a visitor always knows where they landed.
"""
import re, html as _h

G = lambda a, b: f'{a}<br><span class="grad">{b}</span>'

MAP = {
 # home
  'Data movement decides what your silicon can do.': G('Our story', 'in 30 seconds.'),
 'Explore the problem we solve.': G('The problem', 'we solve.'),
 'One focus: connectivity. End to end.': G('One focus: connectivity.', 'End to end.'),
 'Datacenter to edge, one fabric foundation.': G('Datacenter to edge.', 'One fabric foundation.'),
 "What's new at Baya.": G('What’s new', 'at Baya.'),
 'Built on open standards, with an ecosystem behind it.': G('Built on open standards,', 'backed by an ecosystem.'),
 'Fastest TTM. Best PPA. Reduced risk.': G('Fastest TTM. Best PPA.', 'Reduced risk.'),
 # technology
 'Built for the hardest systems in silicon.': G('Built for the hardest', 'systems in silicon.'),
 'System. Chiplet. Link.': G('System. Chiplet. Link.', 'Scaled in every dimension.'),
 'RAS, security, debug, power management and FuSa, in every fabric.': G('Reliable, safe and secure,', 'in every fabric.'),
 'See what one fabric can do for your system.': G('See what one fabric', 'can do for your system.'),
 # products
 'Silicon-proven fabric IP. Delivered your way.': G('Silicon-proven fabric IP.', 'The best PPA.'),
 'One software platform. Three design steps.': G('Three design steps.', 'The fastest TTM.'),
 'Build on proven silicon. Design at AI speed.': G('Build on proven silicon.', 'Design at AI speed.'),
 # markets
 'What each market needs from the fabric.': G('Six markets.', 'What each needs from the fabric.'),
 'The switch inside every AI pod.': G('AI Scale-up Networking.', 'Switching the AI pod.'),
 'The fabric behind the AI data center.': G('Data Center.', 'Coherent at any scale.'),
 'Moving data at the speed of AI.': G('AI Acceleration.', 'Data at the speed of AI.'),
 'Predictable latency, packet after packet.': G('Infrastructure.', 'Every packet on time.'),
 'Deterministic compute for vehicles and robots.': G('Automotive &amp; Physical AI.', 'Safe by design.'),
 'Big intelligence. Tiny power budget.': G('IoT &amp; Edge.', 'Big AI, tiny power.'),
 'Benefits across every market.': G('One fabric.', 'Benefits in every market.'),
 'Partner with Baya.': G('Partner', 'with Baya.'),
 # learn
 'Questions chip teams ask us.': G('Questions', 'chip teams ask us.'),
 'Taming the complexity of next-generation design.': G('Our mission.', 'Tame complexity.'),
 'From 100 Tb/s to 1.6 Pb/s. Just add chiplets.': 'Scale to 1.6 Pb/s.<br><span class="grad-amber">Just add chiplets.</span>',
 'Have a fabric question?': G('Have a fabric', 'question?'),
 # reference designs
 'AI inference accelerator': G('AI accelerator.', '64 tiles, 4 HBM stacks.'),
 'Scale-up switch, built from chiplets': G('Scale-up switch.', 'Four chiplets, three tile types.'),
 'Coherent many-core CPU chiplet': G('Coherent CPU.', '64 cores, 16 home nodes.'),
 'CXL memory pooling controller': G('CXL memory pool.', '4 hosts, 1 shared pool.'),
 'Automotive ADAS and zonal SoC': G('ADAS SoC.', 'ASIL-ready, mixed criticality.'),
 'Want to see one on your own traffic?': G('Want to see one', 'on your own traffic?'),
 # evidence
 'Compute is outrunning the paths that feed it': G('Compute is outrunning', 'the paths that feed it.'),
 'Moving data costs more energy than computing on it': G('Moving data costs', 'more than computing.'),
 'Complex chips are missing first silicon': G('Complex chips are', 'missing first silicon.'),
 'Each respin costs more than the last': G('Each respin costs', 'more than the last.'),
 'The standards keep moving': G('The standards', 'keep moving.'),
 'How we measure our own numbers': G('How we measure', 'our own numbers.'),
 'Questions about the data?': G('Questions about', 'the data?'),
 # resources
 'Insights on data movement.': G('Insights on', 'data movement.'),
 'Perspectives from the team.': G('Blog.', 'Perspectives from the team.'),
 'Deep dives, with the data.': G('White papers.', 'Deep dives, with the data.'),
 'Watch the engineers.': G('Webinars.', 'Watch the engineers.'),
 'Watch Baya in motion.': G('Videos.', 'Baya in motion.'),
 'Tech Threads: Weaving the Intelligent Future.': G('Tech Threads podcast.', 'Weaving the intelligent future.'),
 'The language of on-chip fabric.': G('Glossary.', 'The language of on-chip fabric.'),
 # news
 'News from Baya Systems.': G('News from', 'Baya Systems.'),
 'Announcements.': G('Press releases.', 'The latest from Baya.'),
 'Baya in the press.': G('In the news.', 'Baya in the press.'),
 'Monthly momentum.': G('Newsletters.', 'Monthly momentum.'),
 'Meet Baya around the world.': G('Events.', 'Meet Baya around the world.'),
 'Recognized across the industry.': G('Awards.', 'Recognized across the industry.'),
 # company
 "Built by people who've built this before.": G('Leadership.', 'People who’ve built this before.'),
 'Guided by industry legends.': G('Board of directors.', 'Guided by industry legends.'),
 'Backed by top-tier venture and strategic investors.': G('Investors.', 'Venture and strategic backing.'),
 'Built on open standards, with partners across the stack.': G('Partners.', 'Across the whole stack.'),
 'Solve the defining problem in compute.': G('Careers.', 'Join the team.'),
 'Four offices. Three continents.': G('Offices.', 'Four sites, three continents.'),
 'Quality, by design.': G('Quality.', 'By design.'),
 'Help weave the future of intelligent compute.': G('Help weave the future', 'of intelligent compute.'),
 # careers
 'Simple, human, and quick.': G('Hiring, kept', 'simple and quick.'),
 'Ready to build what’s next?': G('Ready to build', 'what’s next?'),
 # support / contact
 "We're here to help.": G('We’re here', 'to help.'),
 'Not a customer yet?': G('Not a customer', 'yet?'),
 "Let's build something great.": G('Let’s build', 'something great.'),
 'Visit us.': G('Our offices.', 'Come and visit.'),
}

def plain(s):
    return ' '.join(_h.unescape(re.sub(r'<[^>]+>', ' ', s)).replace(' .', '.').replace(' ,', ',').split())

PAT = re.compile(r'(<h([12])\b[^>]*>)(.*?)(</h\2>)', re.S)
BEFORE_H = r'\s*(?=<h[12]\b)'

def apply(slug, body, report=None):
    # 1. drop eyebrows, category labels and number tags directly above a heading
    body = re.sub(r'<div class="eyebrow[^"]*">[^<]*</div>' + BEFORE_H, '', body)
    body = re.sub(r'<span class="pkind[^"]*">[^<]*</span>' + BEFORE_H, '', body)
    body = re.sub(r'<span class="tag">\d\d</span>' + BEFORE_H, '', body)
    if slug == 'markets':  # the small icon box above each market heading
        body = re.sub(r'<div class="feat rv" style="padding:0;overflow:visible"><div class="ico"[^>]*><svg.*?</svg></div></div>' + BEFORE_H, '', body, flags=re.S)
    # bios: role under the name, not a label above it
    body = re.sub(r'<div class="eyebrow">([^<]*)</div>(<h3[^>]*>[^<]*</h3>)', r'\2<p class="bio-role">\1</p>', body)
    body = body.replace('<h2 style="font-size:clamp(28px,3.4vw,46px);margin-top:18px"', '<h2 style="margin-top:18px"')
    body = body.replace('<i></i>Watch the story</a>', '<i></i>Watch our story</a>')
    # 2. one heading pattern everywhere
    def sub(m):
        inner = m.group(3); k = plain(inner)
        if k in MAP: return m.group(1) + MAP[k] + m.group(4)
        if report is not None and 'class="grad' not in inner and 'grad-amber' not in inner:
            report.append((slug, k))
        return m.group(0)
    # the h2/h1 elements outside <main> (nav/footer) never reach here: body only
    return PAT.sub(sub, body)
