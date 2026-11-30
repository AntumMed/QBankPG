#!/usr/bin/env python3
"""
Builds assets/js/data/fmt/figures-anes.js: original schematic drawings (SVG)
for Anaesthesiology, used in questions as {{fig:name}}.

All drawings are simplified teaching schematics made for this project.
Run:  python3 tools/figures/build_figures_anes.py
"""
import json, math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'assets', 'js', 'data', 'anes')

INK = '#1f2633'; MUTED = '#5b6577'; RED = '#c9302c'; BLUE = '#2459b8'
SKIN = '#f4d9c6'; BONE = '#efe6d2'; AIR = '#20242b'; SOOT = '#3a3a3a'; BROWN = '#8a4b2a'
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
    if anchor is None:
        anchor = 'start' if tx > x else 'end' if tx < x else 'middle'
    dx = 4 if anchor == 'start' else -4 if anchor == 'end' else 0
    return (line(x, y, tx, ty - 4, MUTED, 1) + circle(x, y, 2.2, MUTED, MUTED, 1) +
            text(tx + dx, ty, s, 13, anchor, 'bold' if len(s) <= 2 else 'normal'))


def labelled(items, letters):
    out = ''
    for i, (x, y, name, tx, ty) in enumerate(items):
        out += tag(x, y, chr(65 + i) if letters else name, tx, ty)
    return out


FIG = {}
rnd = random.Random(7)

GAS = {'o2': '#111111', 'n2o': '#1f5fbf', 'air': '#5a6472', 'co2': '#8a8f98'}
TRACE = '#176b3a'

# ---------------------------------------------------------------- airway views
def mouth_panel(cx, cy, cls):
    """Mallampati classes I-IV: how much is seen on mouth opening."""
    b = ellipse(cx, cy, 44, 56, '#f6dccb', INK, 1.8)                 # open mouth
    b += path(f'M{cx-32} {cy+30} Q{cx} {cy+52} {cx+32} {cy+30}', '#d98f86', '#a85f58', 1.4)  # tongue
    if cls <= 3:
        b += path(f'M{cx-26} {cy-36} Q{cx} {cy-16} {cx+26} {cy-36}', 'none', '#9c5b55', 2)   # soft palate
    if cls <= 2:
        b += path(f'M{cx-20} {cy-28} Q{cx-16} {cy-6} {cx-13} {cy+2}', 'none', '#9c5b55', 2.4)  # pillars
        b += path(f'M{cx+20} {cy-28} Q{cx+16} {cy-6} {cx+13} {cy+2}', 'none', '#9c5b55', 2.4)
    if cls == 1:
        b += path(f'M{cx} {cy-20} L{cx-3} {cy+4} L{cx+3} {cy+4} Z', '#b56a63', '#8d504a', 1.2)  # uvula, whole
    elif cls == 2:
        b += path(f'M{cx} {cy-18} L{cx-3} {cy-6} L{cx+3} {cy-6} Z', '#b56a63', '#8d504a', 1.2)  # uvula base only
    return b


for i, cl in enumerate([1, 2, 3, 4]):
    pass
mp = ''
for i, cl in enumerate([1, 2, 3, 4]):
    cx = 85 + i * 160
    mp += mouth_panel(cx, 80, cl) + text(cx, 168, chr(65 + i), 16, weight='bold')
FIG['mallampati'] = svg(660, 185, mp, 'Four views of the open mouth, labelled A to D')


def laryngoscopy_panel(cx, cy, grade):
    """Cormack-Lehane grades 1-4 seen at laryngoscopy."""
    b = ellipse(cx, cy, 46, 50, '#e8b9a8', INK, 1.6)                 # field
    epi = f'M{cx-30} {cy-20} Q{cx} {cy-40} {cx+30} {cy-20} Q{cx} {cy-6} {cx-30} {cy-20} Z'
    if grade == 1:                      # whole cord opening seen below the epiglottis
        b += path(epi, '#d99a8c', '#a8695e', 1.4)
        b += path(f'M{cx-15} {cy-6} L{cx-5} {cy+32} L{cx+5} {cy+32} L{cx+15} {cy-6} Z', '#2b2f36', INK, 1.4)
        b += path(f'M{cx-11} {cy+2} L{cx-3} {cy+30} M{cx+11} {cy+2} L{cx+3} {cy+30}', 'none', '#f2efe9', 2.4)
    elif grade == 2:                    # only the back part of the opening
        b += path(epi, '#d99a8c', '#a8695e', 1.4)
        b += path(f'M{cx-11} {cy+14} L{cx-5} {cy+32} L{cx+5} {cy+32} L{cx+11} {cy+14} Z', '#2b2f36', INK, 1.4)
    elif grade == 3:                    # epiglottis alone, nothing below it
        b += path(epi, '#d99a8c', '#a8695e', 1.8)
        b += path(f'M{cx-26} {cy-18} Q{cx} {cy-6} {cx+26} {cy-18}', 'none', '#8d564c', 1.6)
    else:                               # neither opening nor epiglottis
        b += path(f'M{cx-34} {cy+2} Q{cx} {cy-18} {cx+34} {cy+2}', 'none', '#a8695e', 3.4)
        b += path(f'M{cx-30} {cy+16} Q{cx} {cy+4} {cx+30} {cy+16}', 'none', '#c69187', 2)
    return b


cl = ''
for i, g in enumerate([1, 2, 3, 4]):
    cx = 85 + i * 160
    cl += laryngoscopy_panel(cx, 70, g) + text(cx, 150, chr(65 + i), 16, weight='bold')
FIG['cormack-lehane'] = svg(660, 168, cl, 'Four laryngoscopic views, labelled A to D')

# ---------------------------------------------------------------- capnography
def capno(cx, cy, w, h, kind):
    """One capnograph trace in a small axis box."""
    b = path(f'M{cx} {cy-h} L{cx} {cy} L{cx+w} {cy}', 'none', INK, 1.3)
    seg = w / 3.0
    d = ''
    if kind == 'normal':
        for k in range(3):
            x = cx + k * seg
            d += (f'M{x+2} {cy} L{x+10} {cy} L{x+16} {cy-h*0.78} '
                  f'L{x+36} {cy-h*0.86} L{x+38} {cy} ')
    elif kind == 'obstruction':          # sloping plateau, "shark fin"
        for k in range(3):
            x = cx + k * seg
            d += (f'M{x+2} {cy} L{x+10} {cy} Q{x+22} {cy-h*0.42} {x+36} {cy-h*0.84} '
                  f'L{x+38} {cy} ')
    elif kind == 'rebreathing':          # baseline does not return to zero
        for k in range(3):
            x = cx + k * seg
            d += (f'M{x+2} {cy-h*0.22} L{x+10} {cy-h*0.22} L{x+16} {cy-h*0.80} '
                  f'L{x+36} {cy-h*0.88} L{x+38} {cy-h*0.22} ')
        b += line(cx, cy - h * 0.22, cx + w, cy - h * 0.22, MUTED, 1, '3 3')
    elif kind == 'cleft':                # curare cleft in the plateau
        for k in range(3):
            x = cx + k * seg
            d += (f'M{x+2} {cy} L{x+10} {cy} L{x+16} {cy-h*0.80} L{x+22} {cy-h*0.84} '
                  f'L{x+26} {cy-h*0.50} L{x+30} {cy-h*0.84} L{x+36} {cy-h*0.86} L{x+38} {cy} ')
    b += path(d, 'none', TRACE, 2.2)
    return b


cp = ''
for i, k in enumerate(['normal', 'obstruction', 'rebreathing', 'cleft']):
    x = 30 + (i % 2) * 320
    y = 110 + (i // 2) * 130
    cp += capno(x, y, 250, 72, k) + text(x + 125, y + 26, chr(65 + i), 16, weight='bold')
cp += text(330, 20, 'Capnograph traces, same scale and sweep speed', 11, color=MUTED)
FIG['capnograms'] = svg(660, 270, cp, 'Four capnograph traces, labelled A to D')

single = capno(40, 110, 260, 80, 'normal')
single += tag(48, 110, 'I', 44, 142, 'middle') + tag(57, 80, 'II', 36, 60, 'end')
single += tag(72, 44, 'III', 84, 24, 'start') + tag(86, 41, 'IV', 120, 52, 'start')
single += text(170, 158, 'One normal capnograph waveform', 11, color=MUTED)
FIG['capnogram-phases'] = svg(340, 172, single, 'A single capnograph waveform with four marked points')

# ---------------------------------------------------------------- neuromuscular
def tof_panel(cx, cy, heights, label):
    b = line(cx - 10, cy, cx + 108, cy, INK, 1.3)
    for i, hgt in enumerate(heights):
        x = cx + i * 26
        if hgt <= 0:
            continue
        b += path(f'M{x} {cy} L{x+4} {cy-52*hgt} L{x+10} {cy-52*hgt} L{x+14} {cy}',
                  TRACE, TRACE, 1.2)
    b += text(cx + 49, cy + 22, label, 15, weight='bold')
    return b


tf = tof_panel(40, 80, [1, 1, 1, 1], 'A')
tf += tof_panel(200, 80, [1, .78, .52, .28], 'B')
tf += tof_panel(360, 80, [.35, .33, .33, .34], 'C')
tf += tof_panel(520, 80, [.22, 0, 0, 0], 'D')
tf += text(330, 20, 'Train-of-four responses at the adductor pollicis', 11, color=MUTED)
FIG['train-of-four'] = svg(660, 120, tf, 'Four train-of-four twitch patterns, labelled A to D')

# ---------------------------------------------------------------- cylinders
def cylinder(cx, cy, body_col, shoulder_col, name):
    b = path(f'M{cx-26} {cy+70} L{cx-26} {cy-26} Q{cx-26} {cy-50} {cx} {cy-50} '
             f'Q{cx+26} {cy-50} {cx+26} {cy-26} L{cx+26} {cy+70} Z', body_col, INK, 1.6)
    b += path(f'M{cx-26} {cy-18} L{cx-26} {cy-26} Q{cx-26} {cy-50} {cx} {cy-50} '
              f'Q{cx+26} {cy-50} {cx+26} {cy-26} L{cx+26} {cy-18} Z', shoulder_col, INK, 1.6)
    b += path(f'M{cx-6} {cy-50} L{cx-6} {cy-62} L{cx+6} {cy-62} L{cx+6} {cy-50} Z', '#b9bec7', INK, 1.4)
    b += text(cx, cy + 92, name, 15, weight='bold')
    return b


cy_ = cylinder(70, 70, GAS['o2'], '#ffffff', 'A') + cylinder(220, 70, GAS['n2o'], GAS['n2o'], 'B')
cy_ += cylinder(370, 70, GAS['co2'], GAS['co2'], 'C') + cylinder(520, 70, '#111111', '#ffffff', 'D')
# D is air: quarter the white shoulder black and white, so it cannot be mistaken for A
cy_ += path('M520 52 L546 52 L546 20 Q520 20 520 44 Z', '#111111', 'none', 0)
cy_ += path('M494 20 L520 20 L520 44 Q494 44 494 52 Z', '#111111', 'none', 0)
cy_ += path('M494 26 L546 26 L546 52 L494 52 Z', 'none', INK, 1.2)
cy_ += text(300, 182, 'Medical gas cylinders, Indian colour coding', 11, color=MUTED)
FIG['cylinder-colours'] = svg(600, 196, cy_, 'Four gas cylinders, labelled A to D')

pin = ''
pin += circle(150, 90, 62, '#eceff3', INK, 2)
pin += circle(150, 56, 9, '#fff', INK, 1.6)
pin += text(150, 20, 'gas outlet', 10, color=MUTED) + line(150, 26, 150, 46, MUTED, 1)
for i, ang in enumerate(range(200, 341, 20)):
    a = math.radians(ang)
    x, y = 150 + 46 * math.cos(a), 90 - 46 * math.sin(a)
    pin += circle(x, y, 6, '#fff', INK, 1.3) + text(x, y + 4, str(i + 1), 10)
pin += text(150, 178, 'Pin index positions on a yoke (schematic)', 11, color=MUTED)
FIG['pin-index'] = svg(300, 196, pin, 'Yoke face showing numbered pin index positions')

# ---------------------------------------------------------------- machine and circuits
am = ''
boxes = [(40, 'Cylinder', GAS['o2']), (150, 'Regulator', '#dfe4ea'), (260, 'Flowmeter', '#dfe4ea'),
         (370, 'Vaporizer', '#dfe4ea'), (480, 'Common gas outlet', '#dfe4ea')]
for i, (x, nm, col) in enumerate(boxes):
    am += path(f'M{x} 70 L{x+86} 70 L{x+86} 126 L{x} 126 Z', col, INK, 1.6)
    am += text(x + 43, 102, '', 11)
    am += text(x + 43, 148, nm, 10, color=MUTED)
    if i:
        am += path(f'M{x-24} 98 L{x-4} 98', 'none', INK, 1.6)
        am += path(f'M{x-10} 94 L{x-4} 98 L{x-10} 102 Z', INK, INK, 1)
am += text(300, 40, 'Gas pathway through the anaesthesia machine', 12, color=MUTED)
am += text(93, 102, 'high', 11, color='#fff') + text(193, 102, 'intermediate', 10)
am += text(303, 102, 'low', 11) + text(413, 102, 'low', 11) + text(523, 102, 'to patient', 10)
FIG['machine-gas-path'] = svg(600, 165, am, 'Blocks showing the gas pathway of an anaesthesia machine')


def mapleson(cx, cy, kind):
    """Simplified Mapleson circuits; bag, APL valve, fresh gas inlet, patient end."""
    b = ''
    b += path(f'M{cx} {cy} L{cx+150} {cy}', 'none', '#9fb0c4', 11)             # corrugated tubing
    b += path(f'M{cx} {cy} L{cx+150} {cy}', 'none', INK, 1.2)
    b += ellipse(cx - 22, cy, 20, 16, '#d7dde6', INK, 1.5)                     # reservoir bag
    b += path(f'M{cx+150} {cy-16} L{cx+176} {cy} L{cx+150} {cy+16} Z', '#f6dccb', INK, 1.4)  # patient
    if kind == 'A':
        b += circle(cx + 138, cy - 14, 8, '#fff', INK, 1.5)                    # APL near patient
        b += path(f'M{cx+6} {cy+22} L{cx+6} {cy+4}', 'none', BLUE, 2.4)        # FGF near bag
        b += path(f'M{cx+2} {cy+10} L{cx+6} {cy+4} L{cx+10} {cy+10} Z', BLUE, BLUE, 1)
    else:                                                                       # D / Bain
        b += circle(cx + 10, cy - 14, 8, '#fff', INK, 1.5)                     # APL near bag
        b += path(f'M{cx+134} {cy+22} L{cx+134} {cy+4}', 'none', BLUE, 2.4)    # FGF near patient
        b += path(f'M{cx+130} {cy+10} L{cx+134} {cy+4} L{cx+138} {cy+10} Z', BLUE, BLUE, 1)
    return b


mp2 = mapleson(120, 86, 'A') + text(300, 150, 'A', 17, weight='bold')
mp2 += mapleson(120, 226, 'D') + text(300, 290, 'B', 17, weight='bold')
mp2 += text(300, 28, 'Two breathing systems drawn the same way round', 11, color=MUTED)
mp2 += text(78, 58, 'bag', 10, color=MUTED) + text(300, 58, 'patient at this end', 10, color=MUTED)
mp2 += text(300, 326, 'blue arrow: fresh gas inflow   open circle: APL valve', 10, color=MUTED)
FIG['mapleson-pair'] = svg(600, 340, mp2, 'Two breathing systems, labelled A and B')

cs = ''
cs += path('M120 70 L420 70', 'none', INK, 3) + path('M120 200 L420 200', 'none', INK, 3)
cs += path('M420 70 Q470 135 420 200', 'none', INK, 3)
cs += path('M120 70 Q70 135 120 200', 'none', INK, 3)
cs += circle(230, 70, 13, '#fff', INK, 1.6) + text(230, 46, 'inspiratory valve', 10, color=MUTED)
cs += circle(300, 200, 13, '#fff', INK, 1.6) + text(300, 228, 'expiratory valve', 10, color=MUTED)
cs += path('M170 182 L230 182 L230 218 L170 218 Z', '#efe3c6', INK, 1.6)
cs += text(200, 204, 'absorber', 9)
cs += ellipse(395, 232, 22, 17, '#d7dde6', INK, 1.5) + text(395, 262, 'bag', 10, color=MUTED)
cs += path('M452 120 L452 150', 'none', BLUE, 2.4) + text(486, 138, 'fresh gas', 10, color=MUTED)
cs += path('M60 122 L30 135 L60 148 Z', '#f6dccb', INK, 1.4) + text(44, 170, 'patient', 10, color=MUTED)
FIG['circle-system'] = svg(560, 285, cs, 'A circle breathing system with absorber and one-way valves')

# ---------------------------------------------------------------- neuraxial anatomy
sp = ''
sp += path('M120 30 Q96 170 120 330', 'none', '#cfd6e0', 26)                # vertebral column body
for i in range(9):
    y = 50 + i * 32
    sp += path(f'M104 {y} L150 {y-6} L178 {y+2} L150 {y+12} L104 {y+8} Z', BONE, INK, 1.4)
sp += path('M126 44 Q150 150 138 206', 'none', '#e8c9a8', 9)                # cord
sp += path('M138 206 Q146 250 150 300', 'none', '#e8c9a8', 3)               # cauda equina
sp += text(236, 50, 'L1', 12, 'start') + line(176, 44, 230, 46, MUTED, 1)
sp += text(236, 210, 'cord ends', 11, 'start') + line(150, 206, 230, 208, MUTED, 1)
sp += path('M268 300 L170 266', 'none', RED, 2.6)
sp += path('M180 262 L166 266 L178 272 Z', RED, RED, 1)
sp += text(278, 306, 'needle', 11, 'start', color=RED)
sp += line(96, 250, 196, 250, BLUE, 1.6, '5 4') + text(60, 254, 'line', 11, 'end', color=BLUE)
sp += text(140, 356, 'Lumbar spine from the side (schematic)', 11, color=MUTED)
FIG['spinal-levels'] = svg(400, 370, sp, 'Lumbar spine from the side, with a needle and a surface line marked')

ly = ''
layers = [('skin', '#f4d9c6'), ('subcutaneous fat', '#f7e6c8'), ('supraspinous ligament', '#e2dccb'),
          ('interspinous ligament', '#d8d2bf'), ('ligamentum flavum', '#c9b98f'),
          ('epidural space', '#dfe9f6'), ('dura and arachnoid', '#cfd6e0'), ('CSF', '#eaf4ff')]
for i, (nm, col) in enumerate(layers):
    y = 34 + i * 34
    ly += path(f'M60 {y} L420 {y} L420 {y+30} L60 {y+30} Z', col, INK, 1.2)
    ly += text(240, y + 20, nm, 11)
ly += path('M40 20 L40 300', 'none', RED, 2.6)
ly += path('M34 292 L40 306 L46 292 Z', RED, RED, 1)
ly += text(440, 214, 'stop here for', 10, 'start', color=MUTED)
ly += text(440, 228, 'an epidural', 10, 'start', color=MUTED)
ly += text(440, 282, 'go on for a spinal', 10, 'start', color=MUTED)
FIG['neuraxial-layers'] = svg(560, 320, ly, 'Tissue layers crossed by a needle from skin inward')

cd = ''
cd += path('M70 40 Q60 150 96 250 L190 250 Q220 150 206 40 Z', BONE, INK, 1.8)   # sacrum
for i in range(4):
    cd += ellipse(104 + i * 0, 84 + i * 36, 7, 5, '#fff', INK, 1.1)
    cd += ellipse(172, 84 + i * 36, 7, 5, '#fff', INK, 1.1)
cd += path('M120 222 L120 196 L160 196 L160 222 Z', '#dfe9f6', INK, 1.6)          # hiatus
cd += circle(120, 196, 5, '#e7e2d2', INK, 1.4) + circle(160, 196, 5, '#e7e2d2', INK, 1.4)
cd += text(262, 196, 'cornua', 11, 'start') + line(170, 194, 256, 194, MUTED, 1)
cd += text(262, 228, 'hiatus', 11, 'start') + line(146, 218, 256, 226, MUTED, 1)
cd += path('M272 290 L162 224', 'none', RED, 2.6)
cd += path('M174 228 L158 221 L170 236 Z', RED, RED, 1)
cd += text(282, 294, 'needle', 11, 'start', color=RED)
cd += text(140, 290, 'Sacrum from behind (schematic)', 11, color=MUTED)
FIG['sacral-hiatus'] = svg(380, 310, cd, 'Back of the sacrum showing the hiatus and cornua')

# ---------------------------------------------------------------- curves and traces
X0, Y0, W, H = 70, 30, 290, 210
odc = path(f'M{X0} {Y0} L{X0} {Y0+H} L{X0+W} {Y0+H}', 'none', INK, 1.4)


def hb_curve(shift, col, width=2.6):
    p50 = 26.6 * shift
    pts = []
    for i in range(0, 101):
        po2 = i
        sat = 100 * (po2 ** 2.8) / (po2 ** 2.8 + p50 ** 2.8)
        pts.append((X0 + po2 / 100 * W, Y0 + H - sat / 100 * H))
    return path('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), 'none', col, width)


odc += hb_curve(1.0, RED)
odc += hb_curve(1.42, '#d98f2b', 2)
odc += hb_curve(0.68, BLUE, 2)
odc += text(X0 + W / 2, Y0 + H + 26, 'Partial pressure of oxygen (mmHg)', 11, color=MUTED)
odc += f'<text transform="translate(34 {Y0 + H / 2}) rotate(-90)" {FONT} font-size="11" text-anchor="middle" fill="{MUTED}">Saturation (%)</text>'
# the three curves are far apart at about 30 mmHg: tag them there
for _frac, _lab, _col in [(0.68, 'A', BLUE), (1.0, 'B', RED), (1.42, 'C', '#d98f2b')]:
    _p50 = 26.6 * _frac
    _sat = 100 * (30 ** 2.8) / (30 ** 2.8 + _p50 ** 2.8)
    _x = X0 + 30 / 100 * W
    _y = Y0 + H - _sat / 100 * H
    odc += tag(_x, _y, _lab, _x + 52, _y + 6, 'start')
FIG['oxygen-dissociation'] = svg(400, 290, odc, 'Three oxygen dissociation curves, labelled A to C')


def ecg_strip(cx, cy, w, kind):
    b = ''
    if kind == 'vf':
        pts = []
        x = cx
        while x < cx + w:
            pts.append((x, cy + rnd.uniform(-20, 20)))
            x += 4
        b += path('M' + ' L'.join(f'{a:.0f} {bb:.0f}' for a, bb in pts), 'none', TRACE, 2)
    elif kind == 'vt':
        d = f'M{cx} {cy}'
        x = cx
        up = True
        while x < cx + w:
            x += 13
            d += f' Q{x-6} {cy + (-26 if up else 26)} {x} {cy}'
            up = not up
        b += path(d, 'none', TRACE, 2)
    elif kind == 'asystole':
        b += path(f'M{cx} {cy} L{cx+w} {cy}', 'none', TRACE, 2)
    else:                                   # organised sinus complexes
        d = ''
        for k in range(4):
            x = cx + k * (w / 4)
            d += (f'M{x} {cy} L{x+14} {cy} L{x+18} {cy-6} L{x+24} {cy} L{x+28} {cy+6} '
                  f'L{x+32} {cy-30} L{x+36} {cy+10} L{x+42} {cy} L{x+w/4-4} {cy} ')
        b += path(d, 'none', TRACE, 2)
    return b


rs = ''
for i, k in enumerate(['vf', 'vt', 'asystole', 'organised']):
    y = 50 + i * 76
    rs += ecg_strip(40, y, 480, k) + text(556, y + 5, chr(65 + i), 16, weight='bold')
FIG['acls-rhythms'] = svg(600, 330, rs, 'Four rhythm strips, labelled A to D')

bi = ''
bi += path('M60 60 L60 300 L104 300 L104 60 Z', '#eef1f5', INK, 1.6)
stops = [(60, '100'), (108, '85'), (156, '65'), (204, '40'), (264, '20'), (300, '0')]
for y, lab in stops:
    bi += line(104, y, 118, y, INK, 1.2) + text(126, y + 4, lab, 11, 'start')
bands = [(60, 108, '#e7f0fb', 'awake'), (108, 156, '#dbe9f8', 'sedated'),
         (156, 204, '#c9ddf3', 'general anaesthesia'), (204, 264, '#aecbea', 'deep'),
         (264, 300, '#8fb5dd', 'burst suppression')]
for y1, y2, col, nm in bands:
    bi += path(f'M62 {y1} L102 {y1} L102 {y2} L62 {y2} Z', col, 'none', 0)
    bi += text(196, (y1 + y2) / 2 + 4, nm, 11, 'start', color=MUTED)
bi += text(180, 332, 'Processed EEG index scale', 11, color=MUTED)
FIG['depth-index-scale'] = svg(420, 346, bi, 'A vertical scale of a processed EEG depth index')

# ---------------------------------------------------------------- devices
lm = ''
# head in profile, facing left, with the pharynx running down the middle
lm += path('M250 36 Q150 36 108 104 Q78 152 96 196 Q104 220 130 228 L130 266 '
           'Q200 274 262 258 L262 36 Z', '#f7e4d8', INK, 1.6)
lm += path('M118 150 Q150 142 186 150', 'none', '#c99e8c', 2)           # mouth line
lm += path('M150 182 Q176 196 196 214', 'none', '#c99e8c', 1.6)          # chin
lm += path('M196 96 Q214 150 206 206 Q202 240 206 268', 'none', '#dfe7f0', 20)   # pharynx
lm += path('M196 96 Q214 150 206 206 Q202 240 206 268', 'none', MUTED, 1)
# device: tube entering the mouth, cuff seated low in the pharynx
lm += path('M60 134 Q130 140 180 168 Q202 180 206 206', 'none', '#aebdd0', 10)
lm += path('M60 134 Q130 140 180 168 Q202 180 206 206', 'none', INK, 1.2)
lm += ellipse(208, 226, 20, 30, '#d9e6f5', INK, 1.8)
lm += ellipse(208, 226, 12, 20, '#eef5fd', INK, 1.2)
lm += text(298, 222, 'cuff seated over', 11, 'start') + text(298, 238, 'the laryngeal inlet', 11, 'start')
lm += line(230, 226, 292, 226, MUTED, 1)
lm += text(210, 306, 'Supraglottic device in place (schematic)', 11, color=MUTED)
FIG['supraglottic-device'] = svg(500, 320, lm, 'A supraglottic airway device seated in the airway')

et = ''
et += path('M40 60 Q150 60 250 110 L250 150 Q150 100 40 100 Z', '#e4eaf2', INK, 1.6)
et += ellipse(228, 128, 26, 20, '#f2dede', '#b0585a', 1.6)                          # cuff
et += path('M252 112 L300 112 L300 148 L252 148 Z', '#dfe4ea', INK, 1.4)            # bevel end
et += circle(286, 100, 7, '#fff', INK, 1.3)                                         # Murphy eye
et += text(330, 100, 'side hole', 11, 'start') + line(294, 100, 324, 100, MUTED, 1)
et += text(330, 136, 'cuff', 11, 'start') + line(254, 132, 324, 134, MUTED, 1)
et += path('M60 70 L60 48', 'none', MUTED, 1) + text(60, 40, 'pilot line', 10)
et += text(200, 196, 'Tracheal tube, tip at the right (schematic)', 11, color=MUTED)
FIG['tracheal-tube'] = svg(440, 210, et, 'A cuffed tracheal tube seen from the side')

vm = ''
vm += path('M40 120 L130 120', 'none', BLUE, 6)
vm += path('M130 96 L190 116 L190 136 L130 156 Z', '#dfe4ea', INK, 1.6)             # jet / constriction
vm += path('M190 110 L330 96 L330 170 L190 142 Z', '#eef1f5', INK, 1.6)             # widening
for y in (84, 178):
    vm += path(f'M214 {y} L214 {126 if y < 120 else 134}', 'none', MUTED, 2)
    vm += path(f'M210 {y+(16 if y<120 else -16)} L214 {y+(26 if y<120 else -26)} '
               f'L218 {y+(16 if y<120 else -16)} Z', MUTED, MUTED, 1)
vm += text(214, 70, 'room air drawn in', 10, color=MUTED)
vm += text(214, 196, 'room air drawn in', 10, color=MUTED)
vm += text(70, 108, 'oxygen', 10, color=BLUE)
vm += text(360, 136, 'to patient', 10, 'start', color=MUTED)
FIG['venturi-entrainment'] = svg(440, 212, vm, 'A jet of oxygen entraining room air through a constriction')

sl = ''
sl += path('M80 40 L220 40 L220 250 L80 250 Z', '#efe3c6', INK, 1.8)
for r in range(6):
    for c in range(4):
        sl += circle(100 + c * 34, 64 + r * 34, 11, '#e4d3a6', '#b8a271', 1.1)
sl += path('M138 18 L162 18 L162 40 L138 40 Z', '#cfd6e0', INK, 1.4)
sl += path('M138 250 L162 250 L162 272 L138 272 Z', '#cfd6e0', INK, 1.4)
sl += text(268, 100, 'granules change', 11, 'start', color=MUTED)
sl += text(268, 116, 'colour when spent', 11, 'start', color=MUTED)
sl += line(222, 108, 262, 108, MUTED, 1)
sl += text(150, 296, 'Absorber canister (schematic)', 11, color=MUTED)
FIG['absorber-canister'] = svg(440, 310, sl, 'A canister of absorbent granules in a breathing system')

# ---------------------------------------------------------------- plexus, larynx, waveforms
bp = ''
roots = [('C5', 60), ('C6', 104), ('C7', 148), ('C8', 192), ('T1', 236)]
for nm, y in roots:
    bp += path(f'M70 {y} L150 {y}', 'none', '#e8c9a8', 7)
    bp += text(52, y + 4, nm, 11, 'end')
bp += path('M150 60 Q180 72 210 82 M150 104 Q180 94 210 82', 'none', '#e8c9a8', 7)   # upper trunk
bp += path('M150 148 Q180 148 210 148', 'none', '#e8c9a8', 7)                        # middle
bp += path('M150 192 Q180 204 210 214 M150 236 Q180 226 210 214', 'none', '#e8c9a8', 7)
bp += path('M210 82 Q290 110 350 150 M210 148 Q290 150 350 150 M210 214 Q290 190 350 150',
           'none', '#e8c9a8', 7)
bp += path('M350 150 Q400 130 440 112 M350 150 Q400 150 440 150 M350 150 Q400 172 440 190',
           'none', '#e8c9a8', 6)
for x, y, lab in [(180, 44, 'A'), (300, 108, 'B'), (390, 196, 'C')]:
    bp += circle(x, y + 14, 15, 'none', RED, 2, 'stroke-dasharray="4 3"')
    bp += text(x, y - 2, lab, 15, weight='bold')
bp += text(260, 286, 'Brachial plexus with three block sites ringed', 11, color=MUTED)
FIG['brachial-plexus-blocks'] = svg(520, 300, bp, 'Brachial plexus with three ringed block sites, A to C')

lx = ''
lx += path('M150 50 Q210 50 210 110 L210 190 Q210 240 150 240 Q90 240 90 190 L90 110 Q90 50 150 50 Z',
           '#f0dcd0', INK, 1.8)
lx += path('M112 118 L150 108 L188 118 L188 132 L150 142 L112 132 Z', '#d9b7a6', INK, 1.4)
lx += text(150, 128, 'cords', 10)
lx += path('M150 240 L150 300', 'none', INK, 1.6)
lx += path('M256 96 Q220 100 200 112', 'none', RED, 2.2)
lx += text(264, 92, 'nerve 1', 11, 'start', color=RED)
lx += path('M256 206 Q220 200 196 186', 'none', BLUE, 2.2)
lx += text(264, 210, 'nerve 2', 11, 'start', color=BLUE)
lx += text(170, 322, 'Larynx with two nerves (schematic)', 11, color=MUTED)
FIG['larynx-nerves'] = svg(420, 336, lx, 'The larynx with two nerves marked')


def vent_trace(cx, cy, kind):
    b = line(cx, cy, cx + 230, cy, INK, 1.2)
    d = ''
    for k in range(3):
        x = cx + k * 76
        if kind == 'volume':          # constant flow, ramp pressure
            d += f'M{x+4} {cy} L{x+40} {cy-54} L{x+44} {cy-54} L{x+48} {cy} '
        else:                         # pressure control, square wave
            d += f'M{x+4} {cy} L{x+8} {cy-50} L{x+44} {cy-50} L{x+48} {cy} '
    b += path(d, 'none', TRACE, 2.2)
    return b


vt = vent_trace(40, 90, 'volume') + text(155, 116, 'A', 16, weight='bold')
vt += vent_trace(330, 90, 'pressure') + text(445, 116, 'B', 16, weight='bold')
vt += text(300, 22, 'Airway pressure against time in two ventilator modes', 11, color=MUTED)
FIG['ventilator-waveforms'] = svg(600, 132, vt, 'Two airway pressure waveforms, labelled A and B')

st = ''
stages = [('I', '#e8f1fb'), ('II', '#cfe0f5'), ('III', '#aecbea'), ('IV', '#8aa8cc')]
for i, (nm, col) in enumerate(stages):
    x = 40 + i * 130
    st += path(f'M{x} 60 L{x+118} 60 L{x+118} 170 L{x} 170 Z', col, INK, 1.6)
    st += text(x + 59, 122, nm, 22, weight='bold')
st += path('M40 196 L560 196', 'none', INK, 1.6)
st += path('M550 190 L562 196 L550 202 Z', INK, INK, 1)
st += text(300, 220, 'increasing depth of anaesthesia', 11, color=MUTED)
st += text(300, 36, 'The four classical stages', 11, color=MUTED)
FIG['anaesthesia-stages'] = svg(600, 234, st, 'Four blocks showing increasing depth of anaesthesia')

# ---------------------------------------------------------------- uptake, vaporizer, misc
ux = ''
UX0, UY0, UW, UH = 70, 30, 290, 190
ux += path(f'M{UX0} {UY0} L{UX0} {UY0+UH} L{UX0+UW} {UY0+UH}', 'none', INK, 1.4)
for lam, col, lab in [(0.47, RED, 'A'), (2.4, '#d98f2b', 'B'), (12.0, BLUE, 'C')]:
    pts = []
    for i in range(0, 101):
        t = i / 100 * 30
        y = 1 - math.exp(-t / (lam * 2.2))
        pts.append((UX0 + i / 100 * UW, UY0 + UH - y * UH * 0.92))
    ux += path('M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), 'none', col, 2.4)
    _ly = {'A': UY0 + 22, 'B': UY0 + 50, 'C': UY0 + 112}[lab]
    ux += text(UX0 + UW + 12, _ly, lab, 15, 'start', weight='bold', color=col)
ux += text(UX0 + UW / 2, UY0 + UH + 26, 'Time (minutes)', 11, color=MUTED)
ux += f'<text transform="translate(34 {UY0 + UH / 2}) rotate(-90)" {FONT} font-size="11" text-anchor="middle" fill="{MUTED}">Alveolar / inspired ratio</text>'
FIG['uptake-curves'] = svg(420, 270, ux, 'Three wash-in curves of alveolar to inspired ratio, labelled A to C')

vp = ''
vp += path('M60 60 L330 60 L330 230 L60 230 Z', '#eef1f5', INK, 1.8)
vp += path('M60 150 L330 150', 'none', INK, 1.3)
vp += path('M72 160 L318 160 L318 220 L72 220 Z', '#d9e6f5', INK, 1.4)
vp += text(195, 196, 'liquid agent with wicks', 11)
vp += path('M20 100 L60 100', 'none', BLUE, 3) + text(26, 88, 'in', 10, 'start', color=BLUE)
vp += path('M330 100 L372 100', 'none', BLUE, 3) + text(360, 88, 'out', 10, 'start', color=BLUE)
vp += path('M120 100 L120 150 M270 100 L270 150', 'none', MUTED, 2, '4 3')
vp += circle(195, 100, 18, '#fff', INK, 1.6) + text(195, 105, '%', 13)
vp += text(195, 44, 'splitting ratio set by the dial', 10, color=MUTED)
vp += text(195, 258, 'Variable bypass vaporizer (schematic)', 11, color=MUTED)
FIG['vaporizer'] = svg(400, 272, vp, 'A variable bypass vaporizer in cross section')

ds = ''
ds += path('M60 170 Q130 60 250 60', 'none', '#b9c9dd', 30)        # conducting part
ds += path('M250 60 L410 60', 'none', '#e6b9b4', 30)               # gas-exchanging part
ds += path('M60 170 Q130 60 250 60 L410 60', 'none', INK, 1.3)
for _cx in (300, 346, 392):
    ds += circle(_cx, 60, 13, '#f6dede', '#b98a85', 1.2)
ds += line(250, 44, 250, 200, MUTED, 1, '4 3')
ds += text(150, 206, 'A', 17, weight='bold') + text(336, 206, 'B', 17, weight='bold')
ds += text(240, 250, 'Airway from mouth to alveolus (schematic)', 11, color=MUTED)
FIG['dead-space'] = svg(480, 264, ds, 'The airway from mouth to alveolus with two regions marked')

fg = ''
fg += path('M40 60 L40 240 L480 240', 'none', INK, 1.4)
bars = [('crystalloid', 0.25, '#9cc3e8'), ('colloid', 0.72, '#e2b35e'), ('blood', 0.95, '#c0564f')]
for i, (nm, frac, col) in enumerate(bars):
    x = 90 + i * 130
    h = frac * 160
    fg += path(f'M{x} {240-h} L{x+84} {240-h} L{x+84} 240 L{x} 240 Z', col, INK, 1.4)
    fg += text(x + 42, 262, chr(65 + i), 15, weight='bold')
fg += f'<text transform="translate(20 150) rotate(-90)" {FONT} font-size="11" text-anchor="middle" fill="{MUTED}">Fraction staying intravascular</text>'
fg += text(260, 36, 'Proportion of an infused volume remaining in the vessels at one hour', 10, color=MUTED)
FIG['fluid-retention'] = svg(520, 280, fg, 'Three bars comparing intravascular persistence, labelled A to C')

# ---------------------------------------------------------------- final few
pb = ''
PX0, PY0, PW, PH = 70, 34, 300, 180
pb += path(f'M{PX0} {PY0} L{PX0} {PY0+PH} L{PX0+PW} {PY0+PH}', 'none', INK, 1.4)
pts = []
for i in range(0, 101):
    v = i / 100
    p = 2 + 34 * (v ** 2.3)
    pts.append((PX0 + v * PW, PY0 + PH - p / 40 * PH))
pb += path('M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), 'none', RED, 2.6)
pb += line(PX0, PY0 + PH - 20 / 40 * PH, PX0 + PW, PY0 + PH - 20 / 40 * PH, MUTED, 1, '4 3')
pb += text(PX0 + 6, PY0 + PH - 20 / 40 * PH - 6, 'safe limit', 10, 'start', color=MUTED)
pb += text(PX0 + PW / 2, PY0 + PH + 26, 'Dose given', 11, color=MUTED)
pb += f'<text transform="translate(34 {PY0 + PH / 2}) rotate(-90)" {FONT} font-size="11" text-anchor="middle" fill="{MUTED}">Plasma concentration</text>'
FIG['dose-plasma-curve'] = svg(410, 260, pb, 'Plasma concentration rising with dose, with a dashed limit')

mh = ''
MX0, MY0, MW, MH = 70, 34, 300, 180
mh += path(f'M{MX0} {MY0} L{MX0} {MY0+MH} L{MX0+MW} {MY0+MH}', 'none', INK, 1.4)


def rise(delay, col, lab, ly_):
    pts = []
    for i in range(0, 101):
        t = i / 100
        v = 0 if t < delay else 1 - math.exp(-(t - delay) * 5)
        pts.append((MX0 + t * MW, MY0 + MH - v * MH * 0.86))
    return (path('M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts), 'none', col, 2.4) +
            text(MX0 + MW + 8, ly_, lab, 14, 'start', weight='bold', color=col))


mh += rise(0.08, RED, 'A', MY0 + 40)
mh += rise(0.46, '#d98f2b', 'B', MY0 + 96)
mh += text(MX0 + MW / 2, MY0 + MH + 26, 'Time from the trigger', 11, color=MUTED)
mh += text(MX0 + MW / 2, 20, 'Two signs during a crisis, same time scale', 10, color=MUTED)
FIG['crisis-timecourse'] = svg(420, 260, mh, 'Two rising curves on a shared time axis, labelled A and B')

ap = ''
ap += path('M60 50 L260 50 L260 96 L60 96 Z', '#e8f1fb', INK, 1.6) + text(160, 78, 'Is it shockable?', 12)
ap += path('M160 96 L160 124', 'none', INK, 1.6)
ap += path('M60 124 L160 124 L260 124', 'none', INK, 1.6)
ap += path('M60 124 L60 150 M260 124 L260 150', 'none', INK, 1.6)
ap += path('M10 150 L120 150 L120 200 L10 200 Z', '#dff0e4', INK, 1.6) + text(65, 180, 'A', 18, weight='bold')
ap += path('M206 150 L316 150 L316 200 L206 200 Z', '#fdeaea', INK, 1.6) + text(261, 180, 'B', 18, weight='bold')
ap += text(65, 224, 'yes', 11, color=MUTED) + text(261, 224, 'no', 11, color=MUTED)
ap += text(163, 254, 'Branch of a cardiac arrest algorithm', 11, color=MUTED)
FIG['arrest-branch'] = svg(340, 268, ap, 'A decision box branching to two boxes, A and B')

ag = ''
for i, (lab, frac, col) in enumerate([('A', 0.95, '#9cc3e8'), ('B', 0.62, '#e2b35e'), ('C', 0.18, '#c0564f')]):
    cx = 90 + i * 150
    ag += circle(cx, 110, 56, '#f4f6f9', INK, 1.6)
    ag += path(f'M{cx} 110 L{cx} 54 A56 56 0 {1 if frac > 0.5 else 0} 1 '
               f'{cx + 56 * math.sin(2 * math.pi * frac):.1f} '
               f'{110 - 56 * math.cos(2 * math.pi * frac):.1f} Z', col, INK, 1.3)
    ag += text(cx, 196, lab, 16, weight='bold')
ag += text(240, 34, 'Fraction of a dose bound to plasma protein', 11, color=MUTED)
FIG['protein-binding'] = svg(480, 210, ag, 'Three pie diagrams of protein binding, labelled A to C')


def write(fname, figs, header):
    js = '/* ' + header + ' — generated by tools/figures/build_figures_anes.py; edit the generator, not this file. */\n'
    js += '(function () {\n  \'use strict\';\n  var F = PMM.figures;\n'
    for k in sorted(figs):
        js += f'  F[{json.dumps(k)}] = {json.dumps(figs[k])};\n'
    js += '})();\n'
    with open(os.path.join(OUT, fname), 'w') as fh:
        fh.write(js)
    print(fname, len(figs), 'figures', len(js) // 1024, 'KB')


os.makedirs(OUT, exist_ok=True)
write('figures-anes.js', FIG, 'Anaesthesiology figures (original schematic drawings)')
