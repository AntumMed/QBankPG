#!/usr/bin/env python3
"""
Builds assets/js/data/figures/figures-ent.js and figures-peds.js:
original schematic drawings (SVG) used in questions as {{fig:name}}.

All drawings are simplified teaching schematics made for this project.
Run:  python3 tools/figures/build_figures.py
"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'assets', 'js', 'data', 'figures')

INK = '#1f2633'; MUTED = '#5b6577'; RED = '#c9302c'; BLUE = '#2459b8'
SKIN = '#f4d9c6'; TM = '#e9e2d8'; PINK = '#f2b6ae'; BONE = '#efe6d2'; AIR = '#20242b'
FONT = 'font-family="Arial, Helvetica, sans-serif"'


def svg(w, h, body, title='', padL=0, padR=0):
    t = f'<title>{title}</title>' if title else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-padL} 0 {w + padL + padR} {h}" role="img" '
            f'aria-label="{title}">{t}<rect x="{-padL}" width="{w + padL + padR}" height="{h}" fill="#fff"/>{body}</svg>')


def text(x, y, s, size=13, anchor='middle', weight='normal', color=INK, italic=False):
    st = ' font-style="italic"' if italic else ''
    return (f'<text x="{x}" y="{y}" {FONT} font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" fill="{color}"{st}>{s}</text>')


def line(x1, y1, x2, y2, color=INK, w=1.4, dash=None, cap='round'):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}" stroke-linecap="{cap}"{d}/>'


def path(d, fill='none', stroke=INK, w=1.6, extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def circle(cx, cy, r, fill='none', stroke=INK, w=1.6, extra=''):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def ellipse(cx, cy, rx, ry, fill='none', stroke=INK, w=1.6, extra=''):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def tag(x, y, s, tx, ty, anchor=None):
    """Leader line from (x,y) to a label at (tx,ty)."""
    if anchor is None:
        anchor = 'start' if tx > x else 'end' if tx < x else 'middle'
    dx = 4 if anchor == 'start' else -4 if anchor == 'end' else 0
    return (line(x, y, tx, ty - 4, MUTED, 1) + circle(x, y, 2.2, MUTED, MUTED, 1) +
            text(tx + dx, ty, s, 13, anchor, 'bold' if len(s) <= 2 else 'normal'))


def labelled(items, letters):
    """items: list of (x, y, name, tx, ty). letters=True -> A, B, C..."""
    out = ''
    for i, (x, y, name, tx, ty) in enumerate(items):
        out += tag(x, y, chr(65 + i) if letters else name, tx, ty)
    return out


FIG = {}

# --------------------------------------------------------------------------
# Tympanic membrane (right ear, otoscopic view)
# --------------------------------------------------------------------------
CX, CY, R = 260, 160, 108


def tm_base(fill=TM, landmarks=True, cone=True):
    b = circle(CX, CY, R + 10, '#d9c2a8', '#b79a7c', 2)          # canal wall
    b += circle(CX, CY, R, fill, '#8f7a63', 2.2)                  # annulus
    if landmarks:
        # malleolar folds and pars flaccida
        b += path(f'M{CX-62} {CY-78} Q{CX-10} {CY-70} {CX+2} {CY-64} Q{CX+20} {CY-70} {CX+56} {CY-82}', stroke='#9b8670', w=1.4)
        b += path(f'M{CX-36} {CY-100} Q{CX} {CY-108} {CX+30} {CY-100} L{CX+2} {CY-64} Z', fill='#e3c9b2', stroke='#9b8670', w=1.2)
        # handle of malleus
        b += path(f'M{CX+12} {CY-66} L{CX+2} {CY-6}', stroke='#c9a47e', w=7)
        b += circle(CX + 12, CY - 68, 5, '#e2c49f', '#a98563', 1.4)  # lateral process (anterosuperior)
        b += circle(CX + 1, CY - 3, 4, '#d7b48c', '#a98563', 1.2)    # umbo
        if cone:
            b += path(f'M{CX+8} {CY+6} L{CX+74} {CY+60} L{CX+52} {CY+80} Z', fill='#fffdf3', stroke='none', w=0)
    return b


def tm_figure(name, title, body_extra='', fill=TM, landmarks=True, cone=True, labels=None, letters=False, h=320):
    b = tm_base(fill, landmarks, cone) + body_extra
    if labels:
        b += labelled(labels, letters)
    b += text(CX, h - 8, 'Right ear · otoscopic view (anterior to the right)', 11, color=MUTED)
    FIG[name] = svg(590, h, b, title)


TM_LABELS = [
    (CX - 4, CY - 90, 'Pars flaccida', 120, 34),
    (CX + 12, CY - 68, 'Lateral process of malleus', 400, 34),
    (CX + 7, CY - 36, 'Handle of malleus', 405, 96),
    (CX + 1, CY - 3, 'Umbo', 410, 150),
    (CX + 48, CY + 52, 'Cone of light', 410, 236),
    (CX - 60, CY + 40, 'Pars tensa', 110, 250),
]
tm_figure('tm-normal', 'Normal right tympanic membrane', labels=TM_LABELS)
tm_figure('tm-letters', 'Right tympanic membrane with lettered landmarks', labels=TM_LABELS, letters=True)

# quadrants
quad = (line(CX + 6, CY - 112, CX + 14, CY + 112, BLUE, 1.2, '5 4') + line(CX - 112, CY - 2, CX + 112, CY + 6, BLUE, 1.2, '5 4') +
        text(CX - 52, CY - 34, 'PS', 15, weight='bold', color=BLUE) + text(CX + 62, CY - 34, 'AS', 15, weight='bold', color=BLUE) +
        text(CX - 52, CY + 58, 'PI', 15, weight='bold', color=BLUE) + text(CX + 66, CY + 50, 'AI', 15, weight='bold', color=BLUE))
tm_figure('tm-quadrants', 'Quadrants of the right tympanic membrane', quad, cone=True)

# central perforation (kidney-shaped, anteroinferior + posteroinferior, rim intact)
perf = path(f'M{CX-58} {CY+18} Q{CX-40} {CY-14} {CX} {CY+14} Q{CX+44} {CY-2} {CX+56} {CY+30} Q{CX+50} {CY+76} {CX} {CY+72} Q{CX-50} {CY+78} {CX-58} {CY+18} Z', fill='#6e3b35', stroke='#7a5b44', w=2)
perf += ellipse(CX - 30, CY + 50, 12, 9, '#a55a4f', 'none', 0) + ellipse(CX + 26, CY + 52, 10, 7, '#a55a4f', 'none', 0)
tm_figure('tm-central-perforation', 'Central perforation of pars tensa with intact rim', perf, cone=False)

# attic perforation with cholesteatoma flakes
att = path(f'M{CX-30} {CY-100} Q{CX} {CY-110} {CX+26} {CY-100} L{CX+4} {CY-70} Z', fill='#3a2a22', stroke='#7a5b44', w=2)
att += ''.join(circle(CX - 10 + i * 9, CY - 90 + (i % 2) * 6, 4, '#f7f4ea', '#c9c2b0', 1) for i in range(4))
tm_figure('tm-attic', 'Attic perforation with white keratin flakes', att, cone=True)

# marginal posterosuperior perforation
marg = path(f'M{CX-100} {CY-48} Q{CX-70} {CY-70} {CX-30} {CY-58} Q{CX-28} {CY-18} {CX-62} {CY-4} Q{CX-96} {CY-8} {CX-106} {CY-30} Z', fill='#3a2a22', stroke='#7a5b44', w=2)
marg += ''.join(circle(CX - 80 + i * 12, CY - 40 + (i % 2) * 8, 4, '#f7f4ea', '#c9c2b0', 1) for i in range(3))
tm_figure('tm-marginal', 'Posterosuperior marginal perforation reaching the annulus', marg, cone=True)

# acute otitis media - bulging red membrane, landmarks lost
aom = circle(CX, CY, R - 2, 'url(#aomg)', 'none', 0)
defs = '<defs><radialGradient id="aomg" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#f6c4b6"/><stop offset="1" stop-color="#c9473a"/></radialGradient></defs>'
aom = defs + aom + path(f'M{CX-70} {CY-40} Q{CX} {CY-62} {CX+70} {CY-36}', stroke='#e9a090', w=1.2) + ellipse(CX + 6, CY + 10, 34, 18, '#f9d8cc', 'none', 0, 'opacity=".6"')
tm_figure('tm-aom', 'Red, bulging tympanic membrane with loss of landmarks', aom, fill='#d45a48', landmarks=False, cone=False)

# otitis media with effusion: amber, retracted, fluid level + bubbles
ome = path(f'M{CX-104} {CY+18} L{CX+104} {CY+18}', stroke='#9a6a1c', w=1.6)
ome += ''.join(circle(CX - 60 + i * 30, CY + 44 + (i % 2) * 14, 7 + (i % 3), 'none', '#b98b3a', 1.2) for i in range(5))
tm_figure('tm-ome', 'Dull amber membrane with a fluid line and air bubbles', ome, fill='#ead2a2', cone=False)

# grommet in anteroinferior quadrant
grom = (ellipse(CX + 54, CY + 50, 17, 13, '#3c7fd1', '#1d4f94', 2) + ellipse(CX + 54, CY + 50, 6, 5, '#13253f', 'none', 0))
tm_figure('tm-grommet', 'Ventilation tube in anteroinferior quadrant', grom, cone=False)

# retraction pocket (posterosuperior) - deep, ossicles outlined
ret = path(f'M{CX-92} {CY-56} Q{CX-50} {CY-82} {CX-22} {CY-58} Q{CX-30} {CY-10} {CX-70} {CY-6} Q{CX-98} {CY-20} {CX-92} {CY-56} Z', fill='#c7b6a0', stroke='#8c735b', w=2)
ret += path(f'M{CX-64} {CY-54} L{CX-48} {CY-24}', stroke='#e6d7bf', w=4) + circle(CX - 46, CY - 22, 4, '#e6d7bf', '#a58c70', 1)
tm_figure('tm-retraction', 'Deep posterosuperior retraction pocket draped over the incus', ret, cone=False)

# --------------------------------------------------------------------------
# Audiograms (right ear: AC O red, BC [ red)
# --------------------------------------------------------------------------
FREQS = [250, 500, 1000, 2000, 4000, 8000]
AX, AY, AW, AH = 70, 40, 300, 240   # plot box
DBMIN, DBMAX = -10, 120


def ax_x(i):
    return AX + i * AW / (len(FREQS) - 1)


def ax_y(db):
    return AY + (db - DBMIN) * AH / (DBMAX - DBMIN)


def audiogram(name, title, ac, bc=None, ear='R', note='', ac2=None):
    b = ''
    for db in range(-10, 121, 10):
        y = ax_y(db)
        b += line(AX, y, AX + AW, y, '#e3e7ee', 1)
        b += text(AX - 8, y + 4, db, 10, 'end', color=MUTED)
    for i, f in enumerate(FREQS):
        x = ax_x(i)
        b += line(x, AY, x, AY + AH, '#e3e7ee', 1)
        b += text(x, AY - 10, f'{f // 1000}k' if f >= 1000 else f, 10, color=MUTED)
    b += f'<rect x="{AX}" y="{AY}" width="{AW}" height="{AH}" fill="none" stroke="#9aa3b2"/>'
    b += f'<rect x="{AX}" y="{ax_y(-10)}" width="{AW}" height="{ax_y(25) - ax_y(-10)}" fill="#e9f6ee" opacity=".7"/>'
    b += text(AX + AW / 2, AY + AH + 22, 'Frequency (Hz)', 11, color=MUTED)
    b += f'<text transform="translate(22 {AY + AH / 2}) rotate(-90)" {FONT} font-size="11" text-anchor="middle" fill="{MUTED}">Hearing level (dB HL)</text>'
    col = RED if ear == 'R' else BLUE

    def series(vals, sym, color):
        pts = [(ax_x(i), ax_y(v)) for i, v in enumerate(vals) if v is not None]
        s = ''
        if sym in ('O', 'X'):
            s += path('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke=color, w=1.8)
        else:
            s += path('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke=color, w=1.3, extra='stroke-dasharray="5 4"')
        for x, y in pts:
            if sym == 'O':
                s += circle(x, y, 6, '#fff', color, 2)
            elif sym == 'X':
                s += line(x - 5, y - 5, x + 5, y + 5, color, 2) + line(x - 5, y + 5, x + 5, y - 5, color, 2)
            elif sym == '[':
                s += path(f'M{x+3} {y-7} L{x-3} {y-7} L{x-3} {y+7} L{x+3} {y+7}', stroke=color, w=2)
            elif sym == ']':
                s += path(f'M{x-3} {y-7} L{x+3} {y-7} L{x+3} {y+7} L{x-3} {y+7}', stroke=color, w=2)
        return s
    b += series(ac, 'O' if ear == 'R' else 'X', col)
    if bc:
        b += series(bc, '[' if ear == 'R' else ']', col)
    if ac2:
        b += series(ac2, 'X', BLUE)
    leg = (circle(AX + 8, AY + AH + 42, 5, '#fff', col, 2) + text(AX + 18, AY + AH + 46, 'Air conduction (right)' if ear == 'R' else 'Air conduction', 11, 'start'))
    if bc:
        leg += path(f'M{AX+186} {AY+AH+35} L{AX+180} {AY+AH+35} L{AX+180} {AY+AH+49} L{AX+186} {AY+AH+49}', stroke=col, w=2) + text(AX + 194, AY + AH + 46, 'Bone conduction (masked)', 11, 'start')
    if ac2:
        leg += line(AX + 3, AY + AH + 58, AX + 13, AY + AH + 68, BLUE, 2) + line(AX + 3, AY + AH + 68, AX + 13, AY + AH + 58, BLUE, 2) + text(AX + 18, AY + AH + 67, 'Air conduction (left)', 11, 'start')
    b += leg
    if note:
        b += text(AX + AW / 2, AY + AH + (88 if ac2 else 72), note, 11, color=MUTED, italic=True)
    FIG[name] = svg(400, 370 if ac2 else 350, b, title)


audiogram('aud-normal', 'Audiogram: normal hearing', [10, 5, 5, 10, 10, 15], [5, 5, 5, 10, 10, None])
audiogram('aud-conductive', 'Audiogram with an air–bone gap', [40, 40, 35, 35, 40, 40], [5, 5, 10, 10, 10, None])
audiogram('aud-sloping', 'Audiogram: bilateral symmetrical high-frequency loss (right shown)', [15, 20, 30, 50, 65, 80], [15, 20, 30, 50, 65, None])
audiogram('aud-notch', 'Audiogram with a dip at 4 kHz', [10, 10, 15, 25, 55, 25], [10, 10, 15, 25, 55, None])
audiogram('aud-carhart', 'Audiogram: air–bone gap with bone dip at 2 kHz', [40, 45, 40, 40, 35, 35], [5, 10, 15, 30, 10, None])
audiogram('aud-lowfreq', 'Audiogram: low-frequency sensorineural loss', [55, 50, 40, 25, 20, 25], [55, 50, 40, 25, 20, None])
audiogram('aud-mixed', 'Audiogram: mixed hearing loss', [70, 70, 75, 80, 85, 90], [35, 35, 40, 50, 55, None])
audiogram('aud-unilateral-snhl', 'Audiogram: right-sided sensorineural loss, left normal', [45, 50, 55, 60, 70, 75], [45, 50, 55, 60, 70, None], ac2=[10, 10, 5, 10, 15, 15])

# --------------------------------------------------------------------------
# Tympanograms
# --------------------------------------------------------------------------
TX, TY, TW, TH = 60, 30, 300, 200   # pressure -400..+200 daPa, compliance 0..2 ml


def tp_x(p):
    return TX + (p + 400) * TW / 600


def tp_y(c):
    return TY + TH - c * TH / 2.5


def tymp(name, title, peak_p, peak_c, flat=False, label=None):
    b = ''
    for c in [0, 0.5, 1.0, 1.5, 2.0, 2.5]:
        y = tp_y(c)
        b += line(TX, y, TX + TW, y, '#e3e7ee', 1) + text(TX - 8, y + 4, c, 10, 'end', color=MUTED)
    for p in [-400, -300, -200, -100, 0, 100, 200]:
        x = tp_x(p)
        b += line(x, TY, x, TY + TH, '#e3e7ee', 1) + text(x, TY + TH + 16, p, 10, color=MUTED)
    b += f'<rect x="{TX}" y="{TY}" width="{TW}" height="{TH}" fill="none" stroke="#9aa3b2"/>'
    b += f'<rect x="{tp_x(-100)}" y="{tp_y(1.65)}" width="{tp_x(50) - tp_x(-100)}" height="{tp_y(0.3) - tp_y(1.65)}" fill="#e9f6ee" opacity=".8"/>'
    pts = []
    for i in range(0, 61):
        p = -400 + i * 10
        if flat:
            c = 0.25 + 0.0004 * (p + 400) * 0.4
        else:
            w = 70.0
            c = 0.25 + (peak_c - 0.25) * math.exp(-((p - peak_p) ** 2) / (2 * w * w))
        pts.append((tp_x(p), tp_y(min(c, 2.45))))
    b += path('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke=BLUE, w=2.4)
    b += text(TX + TW / 2, TY + TH + 34, 'Ear canal pressure (daPa)', 11, color=MUTED)
    b += f'<text transform="translate(18 {TY + TH / 2}) rotate(-90)" {FONT} font-size="11" text-anchor="middle" fill="{MUTED}">Compliance (ml)</text>'
    if label:
        b += text(TX + TW - 8, TY + 20, label, 16, 'end', 'bold', BLUE)
    FIG[name] = svg(400, 280, b, title)


tymp('tymp-a', 'Tympanogram: normal peak at ambient pressure', 0, 1.0)
tymp('tymp-as', 'Tympanogram: low peak at ambient pressure', 0, 0.45)
tymp('tymp-ad', 'Tympanogram: very high peak at ambient pressure', 0, 2.2)
tymp('tymp-b', 'Tympanogram: flat, no peak', 0, 0, flat=True)
tymp('tymp-c', 'Tympanogram: peak at high negative pressure', -260, 0.9)
for k, lab in [('a', 'A'), ('as', 'As'), ('ad', 'Ad'), ('b', 'B'), ('c', 'C')]:
    pass

# --------------------------------------------------------------------------
# BERA waves
# --------------------------------------------------------------------------
def bera(name, letters=False):
    b = line(40, 200, 380, 200, '#9aa3b2', 1)
    for ms in range(0, 11, 2):
        x = 40 + ms * 34
        b += line(x, 200, x, 205, '#9aa3b2', 1) + text(x, 220, ms, 10, color=MUTED)
    b += text(210, 240, 'Latency (ms)', 11, color=MUTED)
    peaks = [(1.6, 'I', 'Distal cochlear nerve'), (2.7, 'II', 'Proximal cochlear nerve'), (3.8, 'III', 'Cochlear nucleus'),
             (4.9, 'IV', 'Superior olivary complex'), (5.7, 'V', 'Lateral lemniscus / inferior colliculus')]
    d = 'M40 150'
    xs = []
    for t, lab, _ in peaks:
        x = 40 + t * 34
        h = 70 if lab == 'V' else 48 if lab in ('I', 'III') else 32
        d += f' Q{x-12} 158 {x} {150 - h} Q{x+10} 162 {x+18} 148'
        xs.append((x, 150 - h, lab))
    d += ' Q330 150 380 152'
    b += path(d, stroke=BLUE, w=2.2)
    for i, (x, y, lab) in enumerate(xs):
        b += text(x, y - 8, lab, 14, weight='bold', color=RED)
    if not letters:
        for i, (t, lab, gen) in enumerate(peaks):
            b += text(40, 262 + i * 16, f'{lab}: {gen}', 11, 'start')
    FIG[name] = svg(420, 350 if not letters else 250, b, 'Brainstem evoked response audiometry waveform')


bera('bera-normal')
bera('bera-waves', letters=True)

# --------------------------------------------------------------------------
# Middle ear medial wall (schematic box)
# --------------------------------------------------------------------------
def middle_ear(name, letters):
    b = f'<rect x="60" y="40" width="280" height="220" rx="8" fill="#fbf7ef" stroke="{INK}" stroke-width="1.6"/>'
    b += path('M60 40 L340 40', stroke=INK, w=3)
    b += ellipse(200, 165, 62, 48, '#f1e3cf', '#8f7a63', 1.6)          # promontory
    b += ellipse(260, 110, 24, 14, '#fff', INK, 1.8)                    # oval window
    b += path('M248 110 L272 110 M252 104 L252 116 M268 104 L268 116', stroke='#8f7a63', w=2)  # stapes footplate
    b += ellipse(244, 222, 16, 12, '#2a2f38', INK, 1.4)                 # round window
    b += path('M100 70 Q200 58 320 76', stroke=RED, w=7, extra='opacity=".55"')   # facial canal
    b += path('M110 92 Q150 82 180 90', stroke='#8f7a63', w=9, extra='opacity=".45"')  # lateral SCC prominence
    b += circle(300, 78, 7, '#fbf7ef', INK, 1.4)                       # processus cochleariformis
    b += path('M70 150 Q110 160 130 200', stroke=BLUE, w=1.6, extra='stroke-dasharray="4 3"')  # tympanic plexus
    b += text(200, 34, 'Roof: tegmen tympani', 11, color=MUTED) + text(200, 276, 'Floor: jugular bulb', 11, color=MUTED)
    b += text(52, 150, 'Posterior', 11, 'end', color=MUTED) + text(348, 150, 'Anterior', 11, 'start', color=MUTED)
    items = [(200, 170, 'Promontory (basal turn)', 200, 300), (260, 110, 'Oval window', 370, 106),
             (244, 222, 'Round window', 370, 228), (210, 64, 'Facial canal', 120, 18),
             (150, 86, 'Lateral semicircular canal', 30, 112), (300, 78, 'Processus cochleariformis', 372, 70)]
    b += labelled(items, letters)
    FIG[name] = svg(460, 320, b, 'Medial wall of the middle ear (right, schematic)', 150, 90)


middle_ear('middle-ear-medial', False)
middle_ear('middle-ear-medial-letters', True)

# --------------------------------------------------------------------------
# Facial nerve course (schematic)
# --------------------------------------------------------------------------
def facial(name):
    b = ''
    pts = [(40, 70), (120, 70), (170, 70), (200, 60), (290, 95), (310, 125), (312, 250)]
    b += path('M40 70 L120 70 L170 70 Q190 60 200 62 L290 98 Q314 110 312 140 L312 250', stroke='#d4a017', w=8)
    b += path('M40 70 L120 70 L170 70 Q190 60 200 62 L290 98 Q314 110 312 140 L312 250', stroke='#8a6a00', w=1.2)
    b += circle(200, 62, 9, '#f2c94c', '#8a6a00', 1.6)
    b += path('M200 62 L150 24', stroke='#8a6a00', w=2)              # GSPN
    b += path('M312 160 L340 160', stroke='#8a6a00', w=2)            # nerve to stapedius
    b += path('M312 200 Q280 190 250 140', stroke='#8a6a00', w=2)    # chorda tympani
    b += text(80, 58, 'Meatal (IAC)', 11) + text(150, 92, 'Labyrinthine', 11) + text(200, 44, 'Geniculate ganglion', 11)
    b += text(150, 18, 'Greater superficial petrosal n. (lacrimation)', 11, 'middle')
    b += text(250, 74, 'Tympanic', 11, 'start') + text(320, 112, 'Second genu', 11, 'start')
    b += text(345, 164, 'Nerve to stapedius', 11, 'start') + text(240, 132, 'Chorda tympani (taste)', 11, 'end')
    b += text(322, 230, 'Mastoid', 11, 'start') + text(312, 272, 'Stylomastoid foramen', 11)
    for i, (x, y) in enumerate([(130, 70), (230, 74), (312, 150), (312, 182), (312, 232)]):
        b += circle(x, y, 10, '#fff', BLUE, 1.6) + text(x, y + 4, str(i + 1), 12, weight='bold', color=BLUE)
    b += text(40, 300, 'Numbered circles mark lesion sites 1–5 from proximal to distal', 10, 'start', color=MUTED)
    FIG[name] = svg(470, 316, b, 'Intratemporal course of the facial nerve (schematic)')


facial('facial-course')

# --------------------------------------------------------------------------
# Ossicles & McEwen triangle
# --------------------------------------------------------------------------
oss = (path('M70 60 Q60 40 80 34 Q100 32 104 52 L98 96 Q96 150 104 196', stroke=INK, w=2, fill='#f3e8d4') +
       path('M110 50 Q140 30 168 52 Q178 72 160 86 L172 150 Q170 160 162 162', stroke=INK, w=2, fill='#f3e8d4') +
       path('M162 162 L212 150 L252 168 L212 186 Z', stroke=INK, w=2, fill='#f3e8d4') + ellipse(256, 168, 6, 24, '#f3e8d4', INK, 2))
FIG['ossicles'] = svg(380, 240, oss + labelled([(84, 46, 'Head of malleus', 40, 20), (100, 150, 'Handle of malleus', 30, 210),
                                                (148, 52, 'Body of incus', 200, 22), (168, 130, 'Long process of incus', 230, 110),
                                                (230, 168, 'Stapes', 300, 200), (256, 168, 'Footplate (oval window)', 300, 150)], False),
                      'Ear ossicles (schematic)', 70, 120)

mce = (circle(200, 170, 34, '#2a2f38', INK, 2) +
       path('M120 118 Q200 92 300 110', stroke=INK, w=3) +
       path('M166 140 L230 120 L232 170 Z', fill='#f5d58a', stroke='#9a7a1c', w=2, extra='opacity=".85"') +
       path('M90 210 Q140 260 250 250 Q300 230 300 200', stroke=MUTED, w=2, extra='stroke-dasharray="5 4"'))
mce += text(305, 106, 'Supramastoid crest (temporal line)', 11, 'start') + text(240, 196, 'External auditory canal', 11, 'start')
mce += text(198, 145, 'MT', 13, weight='bold', color='#6b5310') + text(260, 262, 'Mastoid process', 11, 'start')
FIG['mcewen'] = svg(460, 290, mce, 'Suprameatal (MacEwen) triangle — surface marking of mastoid antrum, left side', 0, 110)

# Cochlear duct section
coch = (path('M60 260 L200 40 L340 260 Z', fill='#fdf9f2', stroke=INK, w=1.6) +
        path('M120 166 L280 166', stroke=INK, w=2.2) + path('M130 166 L230 80', stroke=INK, w=1.4) +
        path('M280 166 L280 110 Q290 90 268 70', stroke='#b0413e', w=6, extra='opacity=".5"') +
        ellipse(206, 156, 26, 9, '#f2b6ae', '#a55a4f', 1.4))
coch_items = [(200, 230, 'Scala tympani', 360, 236), (166, 110, 'Scala vestibuli', 60, 92), (240, 140, 'Scala media (cochlear duct)', 360, 130),
              (180, 122, "Reissner's membrane", 50, 140), (180, 166, 'Basilar membrane', 40, 186), (206, 156, 'Organ of Corti', 330, 186),
              (280, 120, 'Stria vascularis', 360, 92)]
FIG['cochlea-section'] = svg(470, 290, coch + labelled(coch_items, False), 'Cross-section of a cochlear turn (schematic)', 110, 80)
FIG['cochlea-section-letters'] = svg(470, 290, coch + labelled(coch_items, True), 'Cross-section of a cochlear turn, lettered', 20, 10)

# --------------------------------------------------------------------------
# NOSE
# --------------------------------------------------------------------------
def lateral_wall(name, letters):
    b = path('M40 250 L40 120 Q60 40 170 30 L330 40 L360 120 L360 250 Z', fill='#fbf1ea', stroke=INK, w=1.6)
    b += path('M70 220 Q200 190 330 222 Q300 238 200 240 Q100 240 70 220 Z', fill='#f2c5b4', stroke='#a46d58', w=1.6)    # inferior turbinate
    b += path('M110 160 Q220 130 320 160 Q290 178 210 178 Q130 178 110 160 Z', fill='#f2c5b4', stroke='#a46d58', w=1.6)   # middle
    b += path('M200 105 Q260 90 320 108 Q300 122 260 122 Q220 122 200 105 Z', fill='#f2c5b4', stroke='#a46d58', w=1.6)  # superior
    b += path('M330 60 L356 60 L356 100 L330 100 Z', fill='#e8d9c8', stroke=INK, w=1.2)  # sphenoid sinus box
    b += circle(343, 112, 5, AIR, INK, 1)         # sphenoid ostium in SE recess
    b += circle(282, 128, 4, AIR, INK, 1)         # post ethmoid (sup meatus)
    b += circle(150, 160, 4, AIR, INK, 1)         # frontonasal (frontal recess)
    b += circle(196, 186, 4, AIR, INK, 1)         # maxillary ostium (hiatus)
    b += circle(236, 182, 4, AIR, INK, 1)         # ant ethmoid / bulla
    b += circle(104, 234, 4, AIR, INK, 1)         # nasolacrimal duct
    b += path('M178 186 Q220 196 256 184', stroke=INK, w=1.2, extra='stroke-dasharray="3 3"')  # hiatus semilunaris
    items = [(343, 112, 'Sphenoid sinus ostium (sphenoethmoidal recess)', 300, 20),
             (282, 128, 'Posterior ethmoid cells (superior meatus)', 410, 140),
             (150, 160, 'Frontal sinus (frontal recess)', 30, 100),
             (196, 186, 'Maxillary sinus ostium (hiatus semilunaris)', 160, 290),
             (236, 182, 'Anterior/middle ethmoid cells (middle meatus)', 410, 200),
             (104, 234, 'Nasolacrimal duct (inferior meatus)', 30, 290)]
    b += labelled(items, letters)
    b += text(200, 315, 'Turbinates removed in outline; openings shown as dots. Left = anterior.', 10, color=MUTED)
    FIG[name] = svg(560, 325, b, 'Lateral wall of the nose: openings of sinuses and ducts', 10 if letters else 120, 10 if letters else 250)


lateral_wall('lateral-nasal-wall', False)
lateral_wall('lateral-nasal-wall-letters', True)

lit = path('M60 250 L60 70 Q120 30 330 40 L360 250 Z', fill='#fbf1ea', stroke=INK, w=1.6)
lit += ellipse(110, 200, 38, 30, '#f6c3b8', 'none', 0, 'opacity=".9"')
lit += path('M300 60 Q200 110 112 196', stroke=RED, w=2.2)          # anterior ethmoidal
lit += path('M340 150 Q240 170 116 200', stroke=RED, w=2.2)         # sphenopalatine (septal)
lit += path('M250 250 Q180 230 120 206', stroke=RED, w=2.2)         # greater palatine (via incisive canal)
lit += path('M40 232 Q80 220 108 204', stroke=RED, w=2.2)           # superior labial (septal br.)
lit += ellipse(320, 200, 28, 22, 'none', BLUE, 1.6, 'stroke-dasharray="4 3"')
lit_items = [(112, 196, "Little's area (Kiesselbach's plexus)", 40, 28), (230, 92, 'Anterior ethmoidal artery', 300, 26),
             (250, 168, 'Sphenopalatine artery (septal branch)', 380, 150), (180, 232, 'Greater palatine artery', 250, 290),
             (60, 226, 'Superior labial artery (septal branch)', 20, 290), (320, 200, "Woodruff's plexus area (posterior)", 380, 230)]
FIG['littles-area'] = svg(560, 300, lit + labelled(lit_items, False), "Arterial supply of the nasal septum and Little's area", 160, 200)
FIG['littles-area-letters'] = svg(560, 300, lit + labelled(lit_items, True), 'Nasal septum vessels, lettered', 20, 20)

# Waters view (schematic) with right-sided fluid level
wat = ellipse(200, 150, 150, 130, '#3b4048', '#9aa3b2', 2)
wat += path('M120 120 Q100 150 110 190 Q140 200 175 190 Q185 150 170 120 Z', fill='#1a1d22', stroke='#c8ccd3', w=1.6)
wat += path('M230 120 Q215 150 225 190 Q260 200 290 190 Q300 150 280 120 Z', fill='#1a1d22', stroke='#c8ccd3', w=1.6)
wat += path('M112 162 L176 162 L175 190 Q140 200 110 190 Z', fill='#c9ced6', stroke='none', w=0, extra='opacity=".9"')
wat += path('M150 60 Q200 40 250 60 Q240 90 200 92 Q160 90 150 60 Z', fill='#1a1d22', stroke='#c8ccd3', w=1.4)
wat += line(200, 95, 200, 220, '#c8ccd3', 2)
wat += text(200, 292, "Occipitomental (Waters') view, upright · patient's right on viewer's left", 11, color=MUTED)
FIG['waters-fluid'] = svg(400, 300, wat, 'Plain sinus radiograph showing an air–fluid level in one maxillary antrum')

# Ohngren line
ohn = path('M140 40 Q230 30 250 110 Q262 140 280 150 Q262 160 262 176 Q270 190 256 200 Q262 230 232 250 Q200 272 150 268', stroke=INK, w=2)
ohn += circle(214, 108, 6, '#fff', INK, 1.4) + line(214, 108, 132, 268, RED, 2.4, '7 5')
ohn += text(150, 150, 'Posterosuperior', 12, 'end', color=MUTED) + text(250, 238, 'Anteroinferior', 12, 'start', color=MUTED)
ohn += text(220, 100, 'Medial canthus', 11, 'start') + text(120, 286, 'Angle of mandible', 11, 'start')
FIG['ohngren'] = svg(400, 300, ohn, "Ohngren's line (profile view)")

# Le Fort lines (frontal skull schematic)
lf = ellipse(200, 120, 120, 105, 'none', INK, 2)
lf += path('M120 220 Q200 300 280 220', stroke=INK, w=2)
lf += ellipse(150, 118, 30, 24, 'none', INK, 1.6) + ellipse(250, 118, 30, 24, 'none', INK, 1.6)
lf += path('M188 150 L200 186 L212 150', stroke=INK, w=1.6)
lf += path('M92 205 L308 205', stroke='#2a7f3e', w=3)
lf += path('M126 192 L150 150 L180 112 L220 112 L250 150 L274 192', stroke=BLUE, w=3)
lf += path('M84 112 L120 110 L180 100 L220 100 L280 110 L316 112', stroke=RED, w=3)
lf += text(320, 210, 'I', 16, 'start', 'bold', '#2a7f3e') + text(282, 186, 'II', 16, 'start', 'bold', BLUE) + text(324, 116, 'III', 16, 'start', 'bold', RED)
FIG['lefort'] = svg(400, 300, lf, 'Le Fort fracture lines I, II and III (schematic)')

# Ostiomeatal complex coronal CT schematic
omc = path('M60 40 L340 40 L340 260 L60 260 Z', fill='#2a2f38', stroke='none', w=0)
omc += path('M200 40 L200 260', stroke='#d8dbe0', w=4)
omc += path('M90 150 Q90 230 160 240 L180 160 Z', fill='#11141a', stroke='#d8dbe0', w=2)       # maxillary sinus left
omc += path('M110 70 L190 70 L190 140 L110 140 Z', fill='#11141a', stroke='#d8dbe0', w=1.4)     # ethmoids
omc += path('M130 70 L130 140 M150 70 L150 140 M170 70 L170 140 M110 105 L190 105', stroke='#d8dbe0', w=1)
omc += ellipse(160, 150, 14, 12, '#11141a', '#d8dbe0', 1.6)                                    # bulla
omc += path('M176 196 Q170 168 186 150', stroke='#d8dbe0', w=3)                                # middle turbinate
omc += path('M150 170 Q140 160 152 140', stroke='#f0c060', w=2.4)                               # uncinate
omc += path('M184 226 Q160 230 150 214', stroke='#d8dbe0', w=4)                                 # inferior turbinate
omc_items = [(150, 158, 'Uncinate process', 30, 150), (160, 150, 'Ethmoid bulla', 370, 70), (155, 172, 'Infundibulum/ostium region', 370, 280),
             (182, 170, 'Middle turbinate', 370, 170), (120, 200, 'Maxillary sinus', 30, 250), (150, 100, 'Ethmoid air cells', 30, 70)]
FIG['omc'] = svg(400, 300, omc + labelled(omc_items, False), 'Ostiomeatal complex on coronal CT (schematic, one side)', 140, 190)
FIG['omc-letters'] = svg(400, 300, omc + labelled(omc_items, True), 'Ostiomeatal complex, lettered', 20, 20)

# posterior rhinoscopy
pr = ellipse(200, 150, 160, 110, '#f5d7cc', INK, 1.6)
pr += path('M200 52 L200 248', stroke='#c9907c', w=10)
pr += ellipse(140, 150, 40, 62, '#3a2a28', INK, 1.4) + ellipse(260, 150, 40, 62, '#3a2a28', INK, 1.4)
pr += path('M120 120 Q140 110 160 122 M120 170 Q140 160 160 172', stroke='#e9a69a', w=6) + path('M240 120 Q260 110 280 122 M240 170 Q260 160 280 172', stroke='#e9a69a', w=6)
pr += ellipse(68, 150, 14, 20, '#5b3c37', INK, 1.4) + path('M60 120 Q52 150 62 182', stroke='#d39b8c', w=7)
pr += path('M110 60 Q200 30 290 60', stroke='#d39b8c', w=12, extra='opacity=".7"')
pr_items = [(200, 100, 'Posterior border of septum (vomer)', 200, 18), (140, 150, 'Choana', 40, 280), (68, 150, 'Eustachian tube opening', 20, 230),
            (58, 122, 'Torus tubarius', 20, 90), (48, 176, 'Fossa of Rosenmüller (behind torus)', 10, 196), (200, 48, 'Adenoid (nasopharyngeal tonsil)', 330, 40)]
FIG['posterior-rhinoscopy'] = svg(420, 300, pr + labelled(pr_items, False), 'Posterior rhinoscopy view (schematic)', 230, 190)

# --------------------------------------------------------------------------
# THROAT
# --------------------------------------------------------------------------
wr = circle(200, 150, 110, 'none', MUTED, 1.4, 'stroke-dasharray="6 5"')
for (x, y, rx, ry, lab, tx, ty, anc) in [(200, 40, 46, 18, 'Adenoid (nasopharyngeal)', 200, 18, 'middle'),
                                        (106, 92, 16, 22, 'Tubal tonsil', 40, 70, 'end'), (294, 92, 16, 22, 'Tubal tonsil', 360, 70, 'start'),
                                        (96, 180, 20, 34, 'Palatine tonsil', 60, 230, 'end'), (304, 180, 20, 34, 'Palatine tonsil', 340, 230, 'start'),
                                        (200, 260, 50, 16, 'Lingual tonsil', 200, 292, 'middle')]:
    wr += ellipse(x, y, rx, ry, '#f2b6ae', '#a55a4f', 1.6)
    wr += text(tx, ty, lab, 12, anc)
FIG['waldeyer'] = svg(400, 300, wr, "Waldeyer's ring (schematic)", 70, 80)

pta = path('M60 40 L340 40 L340 270 L60 270 Z', fill='#f6d5cc', stroke=INK, w=1.6)
pta += path('M80 70 Q200 40 320 70 L320 120 Q200 100 80 120 Z', fill='#f1c2b6', stroke='#a46d58', w=1.2)  # soft palate
pta += path('M200 104 Q212 132 222 150 Q212 162 204 150', fill='#e7a596', stroke='#a46d58', w=1.6)        # uvula displaced
pta += path('M110 110 Q90 170 120 230', stroke='#a46d58', w=3) + path('M290 110 Q312 170 282 230', stroke='#a46d58', w=3)
pta += ellipse(130, 150, 46, 50, '#ea8f7c', '#a5463a', 2) + ellipse(276, 175, 16, 26, '#f2b6ae', '#a46d58', 1.4)
pta += path('M80 250 Q200 210 320 250', fill='#e9a99b', stroke='#a46d58', w=1.6)
pta += text(130, 152, 'bulge', 12, color='#7a2a20', italic=True)
pta += text(200, 290, 'Open-mouth view: right soft palate bulges, uvula pushed to the left', 11, color=MUTED)
FIG['peritonsillar'] = svg(400, 300, pta, 'Oral examination: unilateral palatal bulge with deviated uvula')

# Neck node levels
nk = path('M120 30 Q100 120 110 270 L290 270 Q300 120 280 30 Z', fill='#fbf3ec', stroke=INK, w=1.6)
nk += path('M120 60 Q200 110 280 60', stroke=INK, w=1.6)       # mandible
nk += path('M150 72 L250 72 L240 104 L160 104 Z', fill='none', stroke=BLUE, w=1.2, extra='stroke-dasharray="4 3"')
nk += path('M150 70 L130 260 M250 70 L270 260', stroke='#b07b5a', w=6, extra='opacity=".45"')   # SCM
nk += line(140, 150, 260, 150, MUTED, 1, '4 4') + line(136, 210, 264, 210, MUTED, 1, '4 4')
labels = [(200, 92, 'I'), (152, 130, 'II'), (148, 182, 'III'), (142, 236, 'IV'), (104, 180, 'V'), (296, 180, 'V'), (200, 200, 'VI')]
for x, y, s in labels:
    nk += circle(x, y, 13, '#fff', RED, 1.6) + text(x, y + 5, s, 12, weight='bold', color=RED)
nk += text(310, 150, 'Hyoid level', 10, 'start', color=MUTED) + text(310, 210, 'Cricoid level', 10, 'start', color=MUTED)
FIG['neck-levels'] = svg(420, 290, nk, 'Cervical lymph node levels (schematic, frontal view)')

# Lateral neck x-ray schematic: thumb sign
def lat_neck(name, kind):
    b = '<rect x="0" y="0" width="400" height="300" fill="#3a3f47"/>'
    # cervical vertebral bodies (right = posterior)
    for i in range(6):
        y = 34 + i * 44
        b += f'<rect x="282" y="{y}" width="40" height="36" rx="5" fill="#d8dbe0"/>'
    t = 12 if kind != 'retro' else 46            # prevertebral soft tissue thickness
    air_r = 282 - t
    b += f'<rect x="{air_r}" y="20" width="{t}" height="270" fill="#8a9099"/>'              # prevertebral soft tissue
    b += f'<path d="M{air_r} 20 L{air_r - 34} 20 Q{air_r - 46} 150 {air_r - 30} 290 L{air_r} 290 Z" fill="#14171c"/>'  # airway
    b += '<path d="M150 150 L196 142" stroke="#e3e6ea" stroke-width="6" stroke-linecap="round"/>'    # hyoid
    if kind == 'thumb':
        b += f'<path d="M{air_r-40} 96 Q{air_r-14} 92 {air_r-12} 118 Q{air_r-16} 140 {air_r-40} 134 Z" fill="#a9afb8"/>'
        b += text(120, 92, 'thickened epiglottis', 12, 'middle', color='#e3e6ea', italic=True)
    else:
        b += f'<path d="M{air_r-40} 100 Q{air_r-26} 96 {air_r-22} 108" stroke="#a9afb8" stroke-width="4" fill="none"/>'
    if kind == 'retro':
        b += text(120, 202, 'prevertebral soft tissue', 12, 'middle', color='#e3e6ea', italic=True)
        b += line(180, 206, air_r + 10, 206, '#e3e6ea', 1)
    b += text(200, 294, 'Lateral soft-tissue neck radiograph (schematic): anterior to the left', 10, color='#c8ccd3')
    FIG[name] = svg(400, 300, b, 'Lateral neck radiograph schematic')


lat_neck('xray-thumb', 'thumb')
lat_neck('xray-retropharyngeal', 'retro')

steeple = '<rect width="400" height="300" fill="#2a2f38"/>'
steeple += path('M150 20 L150 120 Q150 170 186 220 L186 290 M250 20 L250 120 Q250 170 214 220 L214 290', stroke='#c8ccd3', w=3)
steeple += path('M152 30 L248 30 L248 120 Q248 168 212 220 L212 290 L188 290 L188 220 Q152 168 152 120 Z', fill='#11141a', stroke='none', w=0)
steeple += text(200, 294, 'AP neck radiograph: tapering subglottic air column (schematic)', 10, color='#c8ccd3')
FIG['xray-steeple'] = svg(400, 300, steeple, 'AP neck radiograph schematic')

# --------------------------------------------------------------------------
# LARYNX (indirect / endoscopic view: anterior commissure at top)
# --------------------------------------------------------------------------
LCX = 200


def larynx(name, title, mode='normal', letters=False, labels=True):
    b = ellipse(LCX, 150, 150, 120, '#f6d5cc', '#a46d58', 1.6)
    b += path('M90 70 Q200 0 310 70 Q260 50 200 52 Q140 50 90 70 Z', fill='#f2c0b2', stroke='#a46d58', w=2)  # epiglottis
    if mode == 'omega':
        b = ellipse(LCX, 150, 150, 120, '#f6d5cc', '#a46d58', 1.6)
        b += path('M120 120 Q110 40 170 40 Q200 70 230 40 Q290 40 280 120 Q250 80 230 76 Q200 110 170 76 Q150 80 120 120 Z', fill='#f2c0b2', stroke='#a46d58', w=2)
    b += path('M95 90 Q90 170 132 238', stroke='#c98f80', w=10, extra='opacity=".6"')      # aryepiglottic fold L
    b += path('M305 90 Q310 170 268 238', stroke='#c98f80', w=10, extra='opacity=".6"')
    b += path('M140 92 Q120 160 150 228', stroke='#e9a69a', w=12)                            # ventricular folds
    b += path('M260 92 Q280 160 250 228', stroke='#e9a69a', w=12)
    # glottis and cords: anterior commissure at (200,92)
    if mode == 'paralysis':
        left = 'M200 92 L196 230'; right = 'M200 92 L236 230'
    elif mode == 'abductor':
        left = 'M200 92 L193 230'; right = 'M200 92 L207 230'
    else:
        left = 'M200 92 L168 230'; right = 'M200 92 L232 230'
    gl = left.split(' L')[1].split(' '); gr = right.split(' L')[1].split(' ')
    b += path(f'M200 92 L{gl[0]} {gl[1]} L{gr[0]} {gr[1]} Z', fill=AIR, stroke='none', w=0)
    b += path(left, stroke='#f4f1ea', w=9) + path(right, stroke='#f4f1ea', w=9)
    b += ellipse(float(gl[0]) - 8, 240, 16, 12, '#efb7a8', '#a46d58', 1.4) + ellipse(float(gr[0]) + 8, 240, 16, 12, '#efb7a8', '#a46d58', 1.4)
    b += ellipse(70, 210, 24, 40, '#e9b1a3', '#a46d58', 1.2, 'opacity=".7"') + ellipse(330, 210, 24, 40, '#e9b1a3', '#a46d58', 1.2, 'opacity=".7"')
    if mode == 'nodules':
        b += ellipse(181, 138, 6, 5, '#fff', '#c9c2b0', 1.2) + ellipse(219, 138, 6, 5, '#fff', '#c9c2b0', 1.2)
    if mode == 'polyp':
        b += ellipse(226, 160, 14, 11, '#d86b5c', '#9b3b2f', 1.4)
    if mode == 'web':
        b += path('M200 92 L188 130 Q200 140 212 130 Z', fill='#f4f1ea', stroke='#c9c2b0', w=1.2)
    if mode == 'reinke':
        b += path('M200 92 Q160 160 170 230', stroke='#f0e5c8', w=20, extra='opacity=".95"') + path('M200 92 Q240 160 230 230', stroke='#f0e5c8', w=20, extra='opacity=".95"')
    if mode == 'leukoplakia':
        b += path('M194 110 L180 200', stroke='#ffffff', w=11) + path('M190 130 L186 150 M184 168 L182 186', stroke='#d9d9d9', w=3)
    if mode == 'tumour':
        b += path('M194 108 Q170 130 178 170 Q172 200 182 214 Q196 190 196 150 Z', fill='#f1e8d8', stroke='#b07b5a', w=1.6)
        b += ''.join(circle(180 + (i % 2) * 6, 130 + i * 14, 3, '#e3d3bd', '#b07b5a', 0.8) for i in range(6))
    if mode == 'papilloma':
        for i in range(10):
            b += circle(186 + (i % 3) * 10, 110 + i * 10, 6, '#f3d6c6', '#b07b5a', 1)
    if mode == 'contact':
        b += ellipse(176, 222, 9, 7, '#f7ede0', '#b07b5a', 1.2) + ellipse(224, 222, 9, 7, '#e7b9a9', '#b07b5a', 1.2)
    if labels and mode == 'normal':
        items = [(200, 40, 'Epiglottis', 200, 16), (154, 150, 'Ventricular (false) fold', 30, 120), (190, 160, 'True vocal cord', 30, 160),
                 (200, 190, 'Rima glottidis', 210, 290), (156, 240, 'Arytenoid', 60, 290), (110, 160, 'Aryepiglottic fold', 20, 80),
                 (70, 210, 'Pyriform fossa', 10, 250)]
        b += labelled(items, letters)
    b += text(200, 306 if labels else 290, 'Anterior commissure at top (laryngoscopic view)', 10, color=MUTED)
    FIG[name] = svg(400, 312 if labels else 296, b, title, (150 if not letters else 20) if labels else 0, 40 if labels else 0)


larynx('larynx-normal', 'Laryngoscopic view of normal larynx')
larynx('larynx-letters', 'Laryngoscopic view, lettered', letters=True)
larynx('larynx-nodules', 'Laryngoscopy: small symmetrical swellings on both cords', 'nodules', labels=False)
larynx('larynx-polyp', 'Laryngoscopy: single pedunculated reddish mass on one cord', 'polyp', labels=False)
larynx('larynx-paralysis', 'Laryngoscopy on phonation: one cord fixed away from the midline', 'paralysis', labels=False)
larynx('larynx-abductor', 'Laryngoscopy on inspiration: both cords near the midline', 'abductor', labels=False)
larynx('larynx-web', 'Laryngoscopy: membrane at the anterior commissure', 'web', labels=False)
larynx('larynx-omega', 'Laryngoscopy in an infant: curled epiglottis', 'omega', labels=False)
larynx('larynx-reinke', "Laryngoscopy: diffuse pale swelling of both cords", 'reinke', labels=False)
larynx('larynx-leukoplakia', 'Laryngoscopy: white patch on one cord', 'leukoplakia', labels=False)
larynx('larynx-tumour', 'Laryngoscopy: irregular growth on one cord', 'tumour', labels=False)
larynx('larynx-papilloma', 'Laryngoscopy in a child: multiple warty growths', 'papilloma', labels=False)
larynx('larynx-contact', 'Laryngoscopy: ulcer with matching granuloma over vocal processes', 'contact', labels=False)

# Tracheostomy site
tr = path('M150 20 L250 20 L250 290 L150 290 Z', fill='#fbf3ec', stroke='none', w=0)
tr += path('M160 30 Q200 20 240 30 L236 70 Q200 80 164 70 Z', fill='#e8dcc6', stroke=INK, w=1.6)   # thyroid cartilage
tr += path('M166 84 L234 84 L232 104 L168 104 Z', fill='#efe4d0', stroke=INK, w=1.6)               # cricoid
for i in range(7):
    y = 114 + i * 22
    tr += path(f'M170 {y} L230 {y} L230 {y+14} L170 {y+14} Z', fill='#f3ead9', stroke=INK, w=1.2)
tr += path('M150 132 Q200 120 250 132 L250 170 Q200 182 150 170 Z', fill='#e4a59a', stroke='#a5463a', w=1.4, extra='opacity=".75"')  # isthmus
tr += path('M120 180 Q170 140 250 150', stroke='none', w=0)
tr += line(130, 208, 270, 208, RED, 2, '6 4')
tr_items = [(200, 50, 'Thyroid cartilage', 40, 40), (200, 94, 'Cricoid cartilage', 360, 90), (200, 150, 'Thyroid isthmus (rings 2–4)', 360, 150),
            (200, 186, '3rd–4th tracheal rings', 360, 210), (200, 76, 'Cricothyroid membrane', 40, 96)]
FIG['tracheostomy'] = svg(500, 300, tr + labelled(tr_items, False) + text(120, 212, 'usual site', 11, 'end', RED, True),
                          'Landmarks for tracheostomy (anterior view, schematic)', 130, 70)
FIG['tracheostomy-letters'] = svg(500, 300, tr + labelled(tr_items, True), 'Anterior neck landmarks, lettered', 20, 20)

# Tuning fork tests table as SVG summary
tf = ''
rows = [('Finding', 'Rinne (affected ear)', 'Weber'), ('Normal', 'Positive (AC > BC)', 'Central'),
        ('Conductive loss', 'Negative (BC > AC)', 'To affected ear'), ('Sensorineural loss', 'Positive', 'To better ear'),
        ('Dead ear', 'False negative', 'To better ear')]
for r, row in enumerate(rows):
    y = 34 + r * 34
    for c, cell in enumerate(row):
        x = [20, 170, 330][c]
        tf += text(x, y, cell, 13, 'start', 'bold' if r == 0 else 'normal')
    tf += line(16, y + 12, 460, y + 12, '#dde2ea', 1)
FIG['tuning-fork-table'] = svg(470, 210, tf, 'Tuning fork test summary')

# --------------------------------------------------------------------------
# PEDIATRICS figures
# --------------------------------------------------------------------------
PFIG = {}


def cxr(name, title, kind):
    b = '<rect width="400" height="320" fill="#20242b"/>'
    b += path('M60 40 Q40 160 70 290 L330 290 Q360 160 340 40 Z', fill='#2f343d', stroke='none', w=0)
    b += path('M90 70 Q70 180 100 280 L190 280 L190 70 Z', fill='#14171c', stroke='none', w=0)
    b += path('M310 70 Q330 180 300 280 L210 280 L210 70 Z', fill='#14171c', stroke='none', w=0)
    b += line(200, 30, 200, 290, '#9aa0aa', 6)
    if kind == 'boot':
        b += path('M170 150 Q150 200 168 250 L270 252 Q290 236 282 210 Q266 186 248 196 Q236 186 214 150 Z', fill='#c8ccd3', stroke='none', w=0)
        b += text(200, 312, 'Upturned apex, concave pulmonary bay, dark lung fields', 10, color='#c8ccd3')
    elif kind == 'egg':
        b += path('M188 120 L212 120 L214 160 Q270 170 278 210 Q276 256 206 256 Q140 256 136 214 Q140 172 186 160 Z', fill='#c8ccd3', stroke='none', w=0)
        b += text(200, 312, 'Narrow superior mediastinum, oval cardiac shadow', 10, color='#c8ccd3')
    elif kind == 'snowman':
        b += path('M150 80 Q130 100 140 140 L260 140 Q270 100 250 80 Q200 64 150 80 Z', fill='#c8ccd3', stroke='none', w=0)
        b += path('M150 150 Q120 200 150 250 L260 250 Q286 200 252 150 Z', fill='#c8ccd3', stroke='none', w=0)
        b += text(200, 312, 'Figure-of-eight cardiomediastinal silhouette', 10, color='#c8ccd3')
    elif kind == 'boxheart':
        b += path('M120 140 L290 140 L294 258 L116 258 Z', fill='#c8ccd3', stroke='none', w=0)
        b += text(200, 312, 'Massively enlarged, box-shaped heart', 10, color='#c8ccd3')
    PFIG[name] = svg(400, 320, b, title)


cxr('cxr-boot', 'Chest radiograph silhouette (schematic) A', 'boot')
cxr('cxr-egg', 'Chest radiograph silhouette (schematic) B', 'egg')
cxr('cxr-snowman', 'Chest radiograph silhouette (schematic) C', 'snowman')
cxr('cxr-box', 'Chest radiograph silhouette (schematic) D', 'boxheart')

db = '<rect width="400" height="300" fill="#2a2f38"/>'
db += path('M60 40 Q40 150 60 270 L340 270 Q360 150 340 40 Z', fill='#3a4049', stroke='none', w=0)
db += ellipse(150, 110, 52, 38, '#0f1116', '#c8ccd3', 1.4) + ellipse(240, 130, 34, 26, '#0f1116', '#c8ccd3', 1.4)
db += path('M98 118 L202 118', stroke='#c8ccd3', w=1.4) + path('M206 136 L274 136', stroke='#c8ccd3', w=1.4)
db += text(200, 292, 'Erect abdominal radiograph (schematic): no distal bowel gas', 10, color='#c8ccd3')
PFIG['xray-double-bubble'] = svg(400, 300, db, 'Abdominal radiograph schematic')

# growth chart (height-for-age schematic) - two patterns
def growth(name, title, pattern):
    X0, Y0, W, H = 60, 30, 300, 230
    b = f'<rect x="{X0}" y="{Y0}" width="{W}" height="{H}" fill="none" stroke="#9aa3b2"/>'
    def cy(base, x):           # centile curve: rises left to right
        return base - (x - X0) * 0.3
    bases = [(97, 150), (75, 180), (50, 200), (25, 220), (3, 250)]
    for pc, base in bases:
        b += line(X0, cy(base, X0), X0 + W, cy(base, X0 + W), '#c3cad6', 1.4)
        b += text(X0 + W + 6, cy(base, X0 + W) + 4, f'{pc}rd' if pc == 3 else f'{pc}th', 10, 'start', color=MUTED)
    xs = [X0 + 20 + i * 44 for i in range(7)]
    if pattern == 'parallel':
        pts = [(x, cy(262, x)) for x in xs]
    else:
        pts = [(x, cy(200, x) + max(0, i - 2) * 20) for i, x in enumerate(xs)]
    b += path('M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts), stroke=RED, w=2.4)
    for x, y in pts:
        b += circle(x, y, 4, '#fff', RED, 2)
    b += text(X0 + W / 2, Y0 + H + 22, 'Age (years) 2 → 14', 11, color=MUTED)
    b += f'<text transform="translate(24 {Y0 + H / 2}) rotate(-90)" {FONT} font-size="11" text-anchor="middle" fill="{MUTED}">Height</text>'
    PFIG[name] = svg(400, 290, b, title)


growth('growth-parallel', 'Height chart: growth parallel to the 3rd centile', 'parallel')
growth('growth-crossing', 'Height chart: falling across centiles', 'crossing')


def write(fname, figs, header):
    js = '/* ' + header + ' — generated by tools/figures/build_figures.py; edit the generator, not this file. */\n'
    js += '(function () {\n  \'use strict\';\n  var F = PMM.figures;\n'
    for k in sorted(figs):
        js += f'  F[{json.dumps(k)}] = {json.dumps(figs[k])};\n'
    js += '})();\n'
    with open(os.path.join(OUT, fname), 'w') as fh:
        fh.write(js)
    print(fname, len(figs), 'figures', len(js) // 1024, 'KB')


os.makedirs(OUT, exist_ok=True)
write('figures-ent.js', FIG, 'ENT figures (original schematic drawings)')
write('figures-peds.js', PFIG, 'Pediatric figures (original schematic drawings)')
