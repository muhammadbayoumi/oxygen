"""Contrast figures for the plan page.

The WCAG 2.2 ratio on 8-bit hex. A translucent colour is composited over its backdrop from
unrounded channels and rounded once, the method of
drafts/design-reference/XADDIN-DESIGN-REFERENCE.md, section 8.1.

Run: python -I ratios.py
It prints every figure as JSON. A figure the reference also gives carries the reference's value in
brackets, so the method is checked against the reference before the page's candidates are read.
"""
import json
import math
import sys


def parse(h):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    return r, g, b, a


def flat(stack):
    """Colours from top to bottom, the last opaque, composited and rounded once to 8-bit hex."""
    r, g, b, _ = parse(stack[-1])
    for layer in reversed(stack[:-1]):
        R, G, B, a = parse(layer)
        r, g, b = R * a + r * (1 - a), G * a + g * (1 - a), B * a + b * (1 - a)
    return '#%02x%02x%02x' % tuple(math.floor(c + 0.5) for c in (r, g, b))


def lum(h):
    def lin(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b, _ = parse(h)
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def ratio(fg, bg):
    hi, lo = sorted((lum(fg), lum(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


# Supabase's values at its pin 86c813ec, light and dark, as the reference's section 8 reads them.
LIGHT = dict(bg='#fdfdfd', field='#00000004', input='#03030325', ring='#45cd8e8c',
             warning='#ca8a10', warning_600='#dc7b18', brand='#3fcf8e', brand_link='#0a844e')
DARK = dict(bg='#131413', field='#0000001f', input='#eeefee22', ring='#45cd8e8c',
            brand_link='#00c573')
# The approved mock-up's control edge for Mint (oxygen#7, drafts/mbi-window/mock-up/index.html:34).
MOCK_EDGE = dict(light='#03030380', dark='#eeefee66')


def figures():
    L, D = LIGHT, DARK
    out = {
        # The reference's own figures, recomputed. N2 dark differs: this script composites to
        # #2e2f2e (1.374), the reference to #2e2f2f (1.375, shown as 1.38), one unit of blue
        # apart. The page cites the reference's figure.
        'N8 ring over background, light [1.47]': ratio(flat([L['ring'], L['bg']]), L['bg']),
        'N8 ring over background, dark [3.55]': ratio(flat([D['ring'], D['bg']]), D['bg']),
        'N2 input over field, light [1.44]': ratio(flat([L['input'], L['field'], L['bg']]), L['bg']),
        'N2 input over field, dark [1.38]': ratio(flat([D['input'], D['field'], D['bg']]), D['bg']),
        'T21 warning as text, light [2.89]': ratio(L['warning'], L['bg']),
        'T24 brand as text, light [1.96]': ratio(L['brand'], L['bg']),
        'T25 brand-link as text, light [4.67]': ratio(L['brand_link'], L['bg']),
        'T25 brand-link as text, dark [8.12]': ratio(D['brand_link'], D['bg']),
        # The page's candidates. The ring drawn in brand-link has T25's figures.
        'control edge as the mock-up draws it, light': ratio(
            flat([MOCK_EDGE['light'], L['field'], L['bg']]), L['bg']),
        'control edge as the mock-up draws it, dark': ratio(
            flat([MOCK_EDGE['dark'], D['field'], D['bg']]), D['bg']),
        'warning-600 as text, light': ratio(L['warning_600'], L['bg']),
    }
    out = {k: round(v, 2) for k, v in out.items()}
    # The composites the page paints.
    out['ring composite, light'] = flat([L['ring'], L['bg']])
    out['input composite, light'] = flat([L['input'], L['field'], L['bg']])
    out['input composite, dark'] = flat([D['input'], D['field'], D['bg']])
    out['mock-up edge composite, light'] = flat([MOCK_EDGE['light'], L['field'], L['bg']])
    out['mock-up edge composite, dark'] = flat([MOCK_EDGE['dark'], D['field'], D['bg']])
    return out


if __name__ == '__main__':
    json.dump(figures(), sys.stdout, indent=1)
    sys.stdout.write('\n')
