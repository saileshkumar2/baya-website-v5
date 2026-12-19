import os as _os
LEG = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'legacy_content') + _os.sep
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import os, re, base64, json, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import layout, nav, footer
import p_v2, p_learn

OUT = os.environ.get('BAYA_OUT', ROOT)
PREVIEW = os.environ.get('BAYA_PREVIEW', _os.path.join(ROOT,'_preview.html'))

# old URL -> new location (used for redirect stubs and as a safety net for links)
REDIRECTS = {
 'weaveip':'products.html#weaveip','non-coherent-fabric':'products.html#calico','coherent-fabric':'products.html#cashmere','custom-fabric':'products.html#chiffon-ai',
 'neurascale':'products.html#neurascale','d2d-ip':'products.html#d2d-ip','ppi':'products.html#hardened','weaverpro':'products.html#weaverpro',
 'fabricstudio':'products.html#fabricstudio','cachestudio':'products.html#cachestudio','systemstudio':'products.html#systemstudio',
 'data-center':'markets.html#data-center','ai-acceleration':'markets.html#ai-acceleration','infrastructure':'markets.html#infrastructure','automotive':'markets.html#automotive','iot':'markets.html#iot',
 'podcasts':'resources.html#podcasts','glossary':'learn.html#glossary','events':'news.html#events','awards':'news.html#awards',
 'about':'company.html#about','leadership':'company.html#leadership','quality-policy':'company.html#quality',
}
pages = [fn() for m in (p_v2, p_learn) for fn in m.PAGES]
import headers
_rep = []
pages = [(p[0], p[1], p[2], p[3], headers.apply(p[0], p[4], _rep)) + tuple(p[5:]) for p in pages]
for r in _rep: print('heading without pattern:', r)
import media
_ms = {'covers': 0, 'awards': 0}
pages = [(p[0], p[1], p[2], p[3], media.apply(p[0], p[4], _ms)) + tuple(p[5:]) for p in pages]
print('real post art:', _ms['covers'], '| award logos:', _ms['awards'])
slugs = {p[0] for p in pages}

def fix_links(html):
    def rep(m):
        s, anchor = m.group(1), m.group(2) or ''
        if s in slugs: return m.group(0)
        if s in REDIRECTS:
            tgt = REDIRECTS[s]
            return f'href="{tgt.split("#")[0]}{anchor or "#"+tgt.split("#")[1]}"'
        return m.group(0)
    return re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"', rep, html)

# clean old html in OUT
for f in os.listdir(OUT):
    if f.endswith('.html'): os.remove(os.path.join(OUT, f))
built = {}
for slug, title, desc, active, body in pages:
    html = fix_links(layout(slug, title, desc, active, body))
    built[slug] = html
    open(f'{OUT}/{slug}.html','w').write(html)
for old, tgt in REDIRECTS.items():
    open(f'{OUT}/{old}.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Redirecting…</title><link rel="canonical" href="{tgt}"><meta http-equiv="refresh" content="0; url={tgt}"><script>location.replace("{tgt}")</script></head><body><a href="{tgt}">Continue</a></body></html>')
urls = ''.join(f'<url><loc>https://bayasystems.com/{"" if s=="index" else s+"/"}</loc></url>' for s in slugs)
open(f'{OUT}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')

# link + anchor + image check
ids = {s: set(re.findall(r'\sid="([^"]+)"', h)) for s,h in built.items()}
bad = set()
for s,h in built.items():
    for page, anchor in re.findall(r'href="([a-z0-9-]+)\.html(?:#([^"]*))?"', h):
        if page not in slugs: bad.add((s, page))
        elif anchor and anchor not in ids[page]: bad.add((s, f'{page}#{anchor}'))
    for a in re.findall(r'href="#([^"/]+)"', h):
        if a not in ids[s]: bad.add((s, '#'+a))
    for im in re.findall(r'assets/img/([^"\')\s]+)', h):
        if not os.path.exists(f'{OUT}/assets/img/{im}'): bad.add((s, 'IMG '+im))
print('pages:', len(pages), '| redirects:', len(REDIRECTS), '| broken:', sorted(bad) or 'none')

# ---------- single-file preview ----------
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
css = open(f'{OUT}/assets/css/site.css').read()
css = re.sub(r'url\(\.\./fonts/([^)]+)\)', lambda m: f'url(data:font/woff2;base64,{b64(OUT+"/assets/fonts/"+m.group(1))})', css)
js = open(f'{OUT}/assets/js/site.js').read()
imgs = set()
def imgsub(html):
    def rep(m): imgs.add(m.group(1)); return f'data-img="{m.group(1)}"'
    return re.sub(r'src="assets/img/([^"]+)"', rep, html)
shell_nav = imgsub(fix_links(nav('home'))); shell_foot = imgsub(fix_links(footer()))
imgs.update(['logo.webp','weaveip.webp','weaverpro.webp'])
tpls=''; meta={}
for slug, title, desc, active, body in pages:
    tpls += f'<template data-page="{slug}">{imgsub(fix_links(body))}</template>\n'
    meta[slug] = {'t': ('Baya Systems | The Connectivity Platform for Every Silicon' if slug=='index' else f'{title} | Baya Systems'), 'a': active}
imgmap = {n: f'data:image/{"png" if n.endswith(".png") else "webp"};base64,{b64(OUT+"/assets/img/"+n)}' for n in imgs}
router = '''(function(){
const IMG=__IMG__,META=__META__,RED=__RED__;window.__IMGMAP=IMG;
window.__fillImgs=function(root){root.querySelectorAll('[data-img]').forEach(i=>{if(!i.getAttribute('src')||i.getAttribute('src').indexOf('data:')!==0)i.src=IMG[i.dataset.img]||''});root.querySelectorAll('img[src^="assets/img/"]').forEach(i=>{const n=i.getAttribute('src').slice(11);if(IMG[n])i.src=IMG[n]})};
const JS=__JS__.split("'assets/img/logo.webp'").join(JSON.stringify(IMG['logo.webp']));
const main=document.querySelector('main');let cur=null;
function setActive(a){const map={technology:0,products:1,markets:2,resources:3,news:4,company:5,support:6};document.querySelectorAll('.menu>li').forEach((li,i)=>li.classList.toggle('active',map[a]===i))}
function scrollTo(anchor){requestAnimationFrame(()=>{if(anchor){const el=document.getElementById(anchor);if(el){el.scrollIntoView({behavior:cur?'smooth':'auto'});return}}window.scrollTo(0,0)})}
function go(slug,anchor,push){if(RED[slug]){const t=RED[slug].split('#');slug=t[0].replace('.html','');anchor=anchor||t[1]}
  if(!document.querySelector('template[data-page="'+slug+'"]'))slug='index';
  const nav=document.querySelector('.nav');nav.classList.remove('mobile-open');document.body.style.overflow='';
  if(slug===cur){scrollTo(anchor);if(push!==false)history.pushState(null,'','#/'+slug+(anchor?'/'+anchor:''));return}
  const t=document.querySelector('template[data-page="'+slug+'"]');main.innerHTML='';main.appendChild(t.content.cloneNode(true));window.__fillImgs(main);
  document.title=META[slug].t;setActive(META[slug].a);document.body.dataset.page=slug;
  (new Function(JS))();
  if(push!==false)history.pushState(null,'','#/'+slug+(anchor?'/'+anchor:''));const first=cur===null;cur=slug;scrollTo(anchor)}
document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a)return;const h=a.getAttribute('href');const m=h.match(/^([a-z0-9-]+)\\.html(?:#(.*))?$/);
  if(m){e.preventDefault();go(m[1],m[2]);return}
  if(h.startsWith('#')&&h.length>1&&!h.startsWith('#/')){const el=document.getElementById(h.slice(1));if(el){e.preventDefault();el.scrollIntoView({behavior:'smooth'})}}},true);
function fromHash(){const p=(location.hash||'').replace(/^#\\/?/,'').split('/');go(p[0]||'index',p[1],false)}
addEventListener('popstate',fromHash);window.__fillImgs(document);fromHash();
})();'''
router = router.replace('__IMG__', json.dumps(imgmap)).replace('__META__', json.dumps(meta)).replace('__RED__', json.dumps(REDIRECTS)).replace('__JS__', json.dumps(js))
preview = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Baya Systems — Website Preview</title>
<style>{css}</style></head><body>{shell_nav}<main></main>{shell_foot}
{tpls}<script>{router}</script></body></html>'''
open(PREVIEW,'w').write(preview)
print('preview KB', len(preview)//1024)

# ---- AI search / SEO helpers ----
open(f'{OUT}/robots.txt','w').write('User-agent: *\nAllow: /\n\nSitemap: https://bayasystems.com/sitemap.xml\n')
open(f'{OUT}/llms.txt','w').write("""# Baya Systems

> Baya Systems develops network-on-chip (NoC) and chiplet fabric IP (WeaveIP) and AI-first system design software (WeaverPro). The fabric moves data between CPUs, accelerators, memory and I/O inside SoCs and multi-die systems. Founded 2023, headquartered in Santa Clara, California, with offices in Austin, Cambridge (UK) and Bengaluru.

Key facts:
- WeaveIP fabric families: Calico (non-coherent, AMBA AXI/ACE-Lite), Cashmere (cache-coherent, Arm CHI-E/F/G compatible, multi-level coherency), Chiffon-AI (custom-protocol AI fabric), NeuraScale (non-blocking scale-up/out switch fabric for UALink, Ethernet/ESUN, Ultra Ethernet, UCIe and AMBA ports), Unified D2D (die-to-die over UCIe). Delivered as soft IP or as a hardened fabric solution.
- WeaverPro design software: CacheStudio (memory hierarchy), FabricStudio (fabric architecture and generation), SystemStudio (AI-first SoC integration).
- Proven in tape-outs, test chips and emulation of every customer design. ISO 9001 certified; ISO 26262 ASIL-B targeted Q1 2027, ASIL-D Q2 2027.
- Markets: AI scale-up networking, data center, AI acceleration, graphics and visual computing, networking and telecom, automotive and physical AI, IoT and edge.

## Learn
- [NoC fundamentals](https://bayasystems.com/learn/#fundamentals): topology, routing, flow control, deadlock, QoS, protocols, coherency, physical design, chiplets, scale-up switching, verification.
- [History of on-chip connectivity](https://bayasystems.com/learn/#history)
- [FAQ, including build vs. license NoC IP](https://bayasystems.com/learn/#faq)
- [Glossary](https://bayasystems.com/learn/#glossary)
- [Reference designs](https://bayasystems.com/reference-designs/): AI inference accelerator, chiplet-based scale-up switch, coherent many-core CPU, CXL memory pooling controller, automotive ADAS SoC.
- [The evidence](https://bayasystems.com/evidence/): memory wall, data-movement energy, first-silicon success, design cost, interconnect standards, with sources.

## Products and markets
- [Technology](https://bayasystems.com/technology/)
- [Products](https://bayasystems.com/products/)
- [Markets](https://bayasystems.com/markets/)

## Company
- [About, leadership, board, investors, partners](https://bayasystems.com/company/)
- [Careers](https://bayasystems.com/careers/)
- [Contact](https://bayasystems.com/contact/)
""")
