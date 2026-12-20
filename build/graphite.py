"""r36 graphite theme: recolours the site's navy family into warm graphite, everywhere colours are written
(stylesheets, site.js canvas code, inline SVG art and inline styles in the pages).

Brand accents (Baya blue, teal, amber, orange, violet) are left alone; only the blue-tinted neutrals move:
  dark navy panels  -> warm graphite of the same lightness
  slate greys       -> warm greys
  pale ice tints    -> warm paper tints
Used by brand.py while THEME == 'graphite'."""
import colorsys
import re

HUE, SAT = 34 / 360, 0.07          # the graphite tint: a warm, barely-there brown


def _keep(h, l, s, a):
    hue = h * 360
    if not (188 <= hue <= 250):     # not in the navy/ice family: accents, warm colours, greys
        return True
    if s >= 0.80 and 0.30 <= l <= 0.78 and a >= 0.4:   # saturated blues (Baya blue, sky) used as accents
        return True
    if s >= 0.80 and 0.30 <= l <= 0.62:                # brand blue tints at any alpha
        return True
    return False


def remap(r, g, b, a=1.0):
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    if s < 0.06 or _keep(h, l, s, a):
        return r, g, b
    if l > 0.70:                    # pale ice tints and light text -> warm paper
        nl, ns = min(0.95, l + 0.02), 0.16
    elif l < 0.32:                  # navy panels and screens -> graphite
        nl, ns = l * 1.04, SAT + 0.03
    else:                           # slate greys
        nl, ns = l, SAT
    nr, ng, nb = colorsys.hls_to_rgb(HUE, nl, ns)
    return round(nr * 255), round(ng * 255), round(nb * 255)


def recolour(text):
    def h6(m):
        v = m.group(1)
        if len(v) == 3:
            v = ''.join(c * 2 for c in v)
        r, g, b = (int(v[i:i + 2], 16) for i in (0, 2, 4))
        nr, ng, nb = remap(r, g, b)
        return m.group(0) if (nr, ng, nb) == (r, g, b) else '#%02x%02x%02x' % (nr, ng, nb)
    text = re.sub(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-fA-F\w-])', h6, text)

    def rgb(m):
        fn, r, g, b, tail = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), m.group(5)
        am = re.match(r'\s*,\s*([0-9.]+)', tail)
        a = float(am.group(1)) if am and fn == 'rgba' else 1.0
        nr, ng, nb = remap(r, g, b, a)
        return f'{fn}({nr},{ng},{nb}{tail}'
    return re.sub(r'(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)(\s*[,)])', rgb, text)


def protect_data(text, fn):
    """Apply fn outside data: URIs (base64 images must not be touched)."""
    parts = re.split(r'(data:[^"\')\s]+)', text)
    return ''.join(p if p.startswith('data:') else fn(p) for p in parts)
