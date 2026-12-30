"""City skyline: modern towers behind, Indian landmarks in front. Colours are CSS variables so day and night can blend."""
import math
import random

GROUND = 480
_rnd = random.Random(11)

def _bld(delay, inner):
    return f'<g class="bld" style="--d:{delay:.2f}s">{inner}</g>'

def _rect(x, y, w, h, fill, line='var(--cline)', sw=1.4):
    stroke = f' stroke="{line}" stroke-width="{sw}"' if line else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{stroke}/>'

def _path(d, fill='none', line='var(--cline)', sw=1.4):
    stroke = f' stroke="{line}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if line else ''
    return f'<path d="{d}" fill="{fill}"{stroke}/>'

def _dome(cx, base, r, fill):
    """onion-less Indian dome with a finial"""
    return (_path(f'M{cx-r} {base}C{cx-r} {base-r*.9} {cx-r*.45} {base-r*1.05} {cx} {base-r*1.45}'
                  f'C{cx+r*.45} {base-r*1.05} {cx+r} {base-r*.9} {cx+r} {base}Z', fill)
            + _path(f'M{cx} {base-r*1.45}v{-r*.55:.0f}'))

def _arch(x, base, w, h, fill, line='var(--cline)'):
    """pointed arch"""
    spring = base - h + w * .55
    return _path(f'M{x} {base}V{spring}Q{x} {base-h+w*.14} {x+w/2} {base-h}Q{x+w} {base-h+w*.14} {x+w} {spring}V{base}Z', fill, line, 1.2)

# ---------- the far skyline: plain towers with windows ----------
def _towers():
    spec = [(18, 62, 190), (96, 48, 250), (168, 70, 150), (262, 54, 215), (356, 66, 300), (452, 50, 205),
            (540, 74, 330), (648, 46, 240), (718, 64, 205), (842, 52, 255), (916, 70, 318), (1014, 48, 232),
            (1092, 68, 345), (1190, 56, 222), (1270, 50, 180), (1346, 74, 290), (1446, 52, 232), (1524, 66, 310)]
    out = ''
    for i, (x, w, h) in enumerate(spec):
        top = GROUND - h
        fill = 'var(--far)' if i % 2 else 'var(--far2)'
        g = _rect(x, top, w, h, fill, None)
        kind = i % 4
        if kind == 1:
            g += _rect(x + w * .2, top - 16, w * .6, 16, fill, None) + _path(f'M{x+w/2} {top-16}v-26', line='var(--far)', sw=2)
        elif kind == 3:
            g += _path(f'M{x} {top}L{x+w} {top-24}V{top}Z', fill, None)
        cols = int((w - 10) // 13)
        pad = (w - cols * 13 + 7) / 2
        for c in range(cols):
            for row in range(int((h - 24) // 18)):
                lit = 'var(--lit)' if _rnd.random() < .34 else 'var(--win)'
                g += f'<rect x="{x+pad+c*13:.1f}" y="{top+12+row*18}" width="6" height="9" fill="{lit}"/>'
        out += _bld(.04 * i, g)
    return out

# ---------- Howrah Bridge ----------
def _howrah():
    deck = 438
    top = [(30, deck), (116, 262), (214, 362), (312, 262), (398, deck)]
    def chord(x):
        for (x0, y0), (x1, y1) in zip(top, top[1:]):
            if x0 <= x <= x1:
                return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        return deck
    xs = [30, 59, 87, 116, 149, 181, 214, 247, 279, 312, 341, 369, 398]
    lattice = ''.join(f'M{x} {deck}V{chord(x):.0f}' for x in xs[1:-1])
    lattice += ''.join(f'M{a} {deck}L{b} {chord(b):.0f}' if i % 2 == 0 else f'M{a} {chord(a):.0f}L{b} {deck}'
                       for i, (a, b) in enumerate(zip(xs, xs[1:])))
    g = _path(lattice, line='var(--steel)', sw=1.6)
    g += _path('M' + 'L'.join(f'{x} {y}' for x, y in top), line='var(--steel)', sw=4.5)
    g += _path('M116 262V480M312 262V480', line='var(--steel)', sw=7)
    g += _rect(12, deck, 404, 9, 'var(--steel)', None)
    g += _rect(100, 458, 32, 22, 'var(--near-d)') + _rect(296, 458, 32, 22, 'var(--near-d)')
    return _bld(.35, f'<g transform="translate(34 0)">{g}</g>')

# ---------- Hawa Mahal, Jaipur ----------
def _hawa():
    cx, w = 540, 32
    g = _rect(cx - 122, 432, 244, 48, 'var(--rose-s)')
    g += _arch(cx - 17, 480, 34, 40, 'var(--win)')
    for dx in (-92, -60, 60, 92):
        g += _arch(cx + dx - 8, 472, 16, 26, 'var(--lit)')
    base = 432
    for bays, height in ((7, 48), (7, 46), (5, 44), (3, 42), (1, 38)):
        left = cx - bays * w / 2
        g += _rect(left - 6, base - 5, bays * w + 12, 5, 'var(--near)')
        for k in range(bays):
            x, t = left + k * w, base - height
            g += _path(f'M{x} {base-5}V{t+13}Q{x+w*.08} {t+2} {x+w/2} {t-3}Q{x+w*.92} {t+2} {x+w} {t+13}V{base-5}Z', 'var(--rose-s)')
            g += _path(f'M{x+w/2} {t-3}v-7')
            g += _arch(x + 9, base - 10, w - 18, height - 24, 'var(--lit)' if _rnd.random() < .7 else 'var(--win)')
        base -= height
    return _bld(.5, g)

# ---------- Gateway of India, Mumbai ----------
def _gateway():
    cx = 800
    g = _rect(cx - 116, 464, 232, 16, 'var(--near-d)')
    g += _rect(cx - 96, 298, 192, 166, 'var(--near)')
    g += _rect(cx - 56, 268, 112, 30, 'var(--near)')
    g += _rect(cx - 104, 292, 208, 10, 'var(--near-d)') + _rect(cx - 62, 262, 124, 8, 'var(--near-d)')
    g += ''.join(_path(f'M{x} 262v-9') for x in range(cx - 54, cx + 60, 12))
    g += _arch(cx - 38, 464, 76, 144, 'var(--win)')
    g += _arch(cx - 27, 464, 54, 112, 'var(--shade)', None)
    for x in (cx - 83, cx + 55):
        g += _arch(x, 464, 28, 78, 'var(--win)')
        g += _arch(x + 4, 370, 20, 40, 'var(--lit)')
    for x, top in ((cx - 100, 252), (cx - 56, 232), (cx + 56, 232), (cx + 100, 252)):
        g += _rect(x - 8, top, 16, 464 - top, 'var(--near)')
        g += _rect(x - 11, top, 22, 6, 'var(--near-d)')
        g += _dome(x, top, 10, 'var(--near-d)')
    return _bld(.65, g)

# ---------- Lotus Temple, Delhi ----------
def _lotus():
    cx = 1032
    def petal(dx, w, h, lean, fill):
        x = cx + dx
        tip_x, tip_y = x + lean, 466 - h
        return (_path(f'M{x-w} 466C{x-w*1.05+lean*.2} {466-h*.5} {tip_x-w*.3} {466-h*.8} {tip_x} {tip_y}'
                      f'C{tip_x+w*.3} {466-h*.8} {x+w*1.05+lean*.2} {466-h*.5} {x+w} 466Z', fill)
                + _path(f'M{x} 466Q{x+lean*.3} {466-h*.55} {tip_x} {tip_y}', sw=.9))
    g = petal(-58, 30, 122, -34, 'var(--near-d)') + petal(58, 30, 122, 34, 'var(--near-d)')
    g += petal(-30, 30, 160, -14, 'var(--near)') + petal(30, 30, 160, 14, 'var(--near)')
    g += petal(0, 32, 184, 0, 'var(--near)')
    g += petal(-78, 34, 70, -30, 'var(--near)') + petal(78, 34, 70, 30, 'var(--near)')
    g += petal(-28, 32, 78, -6, 'var(--near-d)') + petal(28, 32, 78, 6, 'var(--near-d)')
    g += _rect(cx - 126, 466, 252, 14, 'var(--near-d)')
    return _bld(.8, g)

# ---------- Vidhana Soudha, Bengaluru ----------
def _soudha():
    cx = 1282
    g = _rect(cx - 124, 466, 248, 14, 'var(--near-d)')
    g += _rect(cx - 114, 392, 228, 74, 'var(--near)')
    g += _rect(cx - 120, 384, 240, 9, 'var(--near-d)')
    for x in range(cx - 106, cx + 100, 17):
        g += _arch(x, 458, 10, 46, 'var(--lit)' if _rnd.random() < .55 else 'var(--win)')
    g += _rect(cx - 46, 360, 92, 106, 'var(--near)')
    g += _path(f'M{cx-52} 360L{cx} 332L{cx+52} 360Z', 'var(--near-d)')
    g += ''.join(_path(f'M{x} 366V466', sw=3) for x in range(cx - 36, cx + 40, 18))
    g += _rect(cx - 26, 308, 52, 30, 'var(--near)')
    g += ''.join(_arch(x, 334, 8, 18, 'var(--lit)') for x in (cx - 18, cx - 4, cx + 10))
    g += _dome(cx, 308, 32, 'var(--near-d)')
    for x in (cx - 98, cx + 98):
        g += _rect(x - 13, 362, 26, 22, 'var(--near)') + _dome(x, 362, 15, 'var(--near-d)')
    return _bld(.95, g)

# ---------- Sea Link, Mumbai ----------
def _sealink():
    cx, tip, deck = 1472, 196, 444
    cables = ''.join(f'M{cx} {tip+18+k*20}L{cx-28-k*17} {deck}M{cx} {tip+18+k*20}L{cx+28+k*17} {deck}' for k in range(6))
    g = _path(cables, line='var(--steel)', sw=1.1)
    g += _path(f'M{cx-34} 480L{cx-12} 320L{cx} {tip}L{cx+12} 320L{cx+34} 480', line='var(--steel)', sw=7)
    g += _rect(1360, deck, 260, 8, 'var(--steel)', None)
    g += _path('M1420 452v28M1556 452v28', line='var(--steel)', sw=4)
    return _bld(1.1, g)

def _water():
    g = _rect(0, GROUND, 1600, 40, 'var(--water)', None)
    g += _path('M0 480H1600', sw=1.6)
    rnd = random.Random(5)
    d = ''.join(f'M{rnd.randint(0, 1560)} {rnd.choice((489, 498, 508))}h{rnd.randint(14, 46)}' for _ in range(70))
    return g + _path(d, line='var(--glint)', sw=1.4)

city_svg = ('<svg class="city-art" viewBox="0 0 1600 520" preserveAspectRatio="xMidYMax slice" role="img" '
            'aria-label="A city skyline with the Howrah Bridge, Hawa Mahal, the Gateway of India, the Lotus Temple, '
            'Vidhana Soudha and the Sea Link">'
            + _towers() + _howrah() + _hawa() + _gateway() + _lotus() + _sealink() + _soudha() + _water() + '</svg>')
