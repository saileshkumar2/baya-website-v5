"""Use the real post artwork and award logos (from the v5 site repo) on news cards and awards.

- Any card that links to a post with artwork shows that artwork instead of a generated cover.
- Award cards and the recognition strip show the award's own logo instead of a trophy icon.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
COVERS = json.load(open(os.path.join(HERE, 'post_covers.json')))
SKIP = {'2025-was-the-year-failure-became-a-real-outcome-for-baya.webp'}  # shows funding and win counts
AWARDS = {
    'Electronics Weekly Elektra Awards': 'elektra-awards-2026-start-up-of-the-year.webp',
    'EPDT': 'epdt-product-of-the-year-2025.webp',
    'Frost &amp; Sullivan': 'frost-sullivan-best-practices-award-2025.webp',
    'SBT': 'sbt-top-13-ai-ml-startups-2026.webp',
    'Andes Technology': 'andes-partner-of-the-year-2025.webp',
    'EE Times Silicon 100': 'ee-times-silicon-100.webp',
    'TÜV Rheinland': 'iso-9001-2015-certified-tuv-rheinland.webp',
}

CARD = re.compile(r'(<a\b[^>]*\bhref="([^"]+)"[^>]*>)(.*?)(</a>)', re.S)
SVG = re.compile(r'<svg class="cover" viewBox="0 0 (\d+) (\d+)"[^>]*>.*?</svg>', re.S)

def covers(body, stats):
    def card(m):
        href, inner = m.group(2), m.group(3)
        f = COVERS.get(href)
        if not f or f in SKIP or 'class="cover"' not in inner:
            return m.group(0)
        stats['covers'] += 1
        img = lambda c: f'<img class="cover-img" src="assets/img/posts/{f}" alt="" loading="lazy" style="aspect-ratio:{c.group(1)}/{c.group(2)}">'
        return m.group(1) + SVG.sub(img, inner, count=1) + m.group(4)
    return CARD.sub(card, body)

def awards(body, stats):
    pat = re.compile(r'<div class="tr"><svg.*?</svg></div>(</div><div><b>|<span class="tag"[^>]*>)([^<]+)', re.S)
    def sub(m):
        f = AWARDS.get(m.group(2).strip())
        if not f: return m.group(0)
        stats['awards'] += 1
        return f'<div class="tr img"><img src="assets/img/awards/{f}" alt="{m.group(2)} logo" loading="lazy"></div>' + m.group(1) + m.group(2)
    return pat.sub(sub, body)

def apply(slug, body, stats):
    return awards(covers(body, stats), stats)
