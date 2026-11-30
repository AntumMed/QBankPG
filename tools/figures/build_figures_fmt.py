#!/usr/bin/env python3
"""
Builds assets/js/data/fmt/figures-fmt.js: original schematic drawings (SVG)
for Forensic Medicine and Toxicology, used in questions as {{fig:name}}.

All drawings are simplified teaching schematics made for this project.
Run:  python3 tools/figures/build_figures_fmt.py
"""
import json, math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'assets', 'js', 'data', 'fmt')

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

# ---------------------------------------------------------------- firearm
def range_panel(cx, cy, kind):
    b = ''
    if kind == 'contact':
        b += circle(cx, cy, 30, '#d9b8a3', 'none', 0)
        b += circle(cx, cy, 25, 'none', SOOT, 2.5, 'stroke-dasharray="3 3"')   # muzzle imprint
        b += path(f'M{cx} {cy-16} L{cx+4} {cy-4} L{cx+16} {cy} L{cx+4} {cy+4} L{cx} {cy+16} L{cx-4} {cy+4} L{cx-16} {cy} L{cx-4} {cy-4} Z', AIR, AIR, 1)
    if kind in ('close', 'near'):
        if kind == 'close':
            b += circle(cx, cy, 22, '#b98a6c', 'none', 0)          # singeing / burn
            b += circle(cx, cy, 14, SOOT, 'none', 0, 'opacity="0.75"')  # blackening
        for i in range(70 if kind == 'close' else 60):
            a = rnd.random() * 2 * math.pi
            r = (8 + rnd.random() * (32 if kind == 'close' else 36))
            b += circle(round(cx + r * math.cos(a), 1), round(cy + r * math.sin(a), 1), 1.1, '#2b2b2b', 'none', 0)
    b += circle(cx, cy, 5 if kind != 'contact' else 0, AIR, BROWN, 2)
    if kind == 'distant':
        b += circle(cx, cy, 7, 'none', '#b07457', 2.2)               # abrasion collar only
    return b


rp = ''
for i, (k, x) in enumerate([('contact', 60), ('close', 160), ('near', 260), ('distant', 360)]):
    rp += ellipse(x, 110, 45, 45, SKIN, '#d7b8a2', 1)
    rp += range_panel(x, 110, k)
    rp += text(x, 180, chr(65 + i), 15, weight='bold')
FIG['gsw-ranges'] = svg(420, 200, rp, 'Four rifled-firearm entry wounds on skin (schematic), panels A–D')

# skull bevelling
sb = path('M40 70 L380 70 L380 120 L40 120 Z', BONE, INK, 1.6)
sb += path('M180 70 L230 70 L250 120 L160 120 Z', '#fff', INK, 1.6)
sb += text(395, 78, 'outer table', 11, 'start', color=MUTED) + text(395, 124, 'inner table', 11, 'start', color=MUTED)
sb += line(205, 20, 205, 62, RED, 2) + path('M199 52 L205 64 L211 52', 'none', RED, 2)
sb += text(205, 160, 'Arrow: direction of the bullet', 11, color=MUTED)
FIG['skull-bevel'] = svg(400, 175, sb, 'Section through skull vault at a bullet hole (schematic)', 0, 80)

# shotgun pattern
sp = ellipse(200, 120, 120, 95, SKIN, '#d7b8a2', 1)
sp += path('M188 108 Q200 96 214 110 Q222 124 206 134 Q190 138 184 124 Z', AIR, BROWN, 2)
for (x, y) in [(150, 80), (255, 95), (240, 160), (160, 165), (130, 120), (270, 130), (205, 70), (215, 175)]:
    sp += circle(x, y, 3, AIR, BROWN, 1.2)
FIG['shotgun-pattern'] = svg(400, 240, sp, 'Shotgun entry wound on the chest (schematic)')

# ---------------------------------------------------------------- neck / ligature
def neck_base():
    b = path('M120 30 Q200 -10 280 30 Q300 80 280 120 L300 250 L100 250 L120 120 Q100 80 120 30 Z', SKIN, '#c9a58c', 1.5)
    b += path('M185 150 Q200 140 215 150 L212 170 Q200 176 188 170 Z', '#e9c6ae', '#c9a58c', 1.2)   # thyroid prominence
    return b


lh = neck_base()
lh += path('M110 175 Q200 140 250 112 Q268 100 285 90', 'none', '#8d5a3b', 9)
lh += path('M110 175 Q200 140 250 112 Q268 100 285 90', 'none', '#b07a58', 3)
lh += text(200, 270, 'Front view, head slightly turned', 11, color=MUTED)
FIG['ligature-hanging'] = svg(400, 280, lh, 'Ligature mark on the neck (schematic) — pattern 1')

ls = neck_base()
ls += path('M100 205 Q200 222 300 205', 'none', '#8d5a3b', 9)
ls += path('M100 205 Q200 222 300 205', 'none', '#b07a58', 3)
ls += text(200, 270, 'Front view', 11, color=MUTED)
FIG['ligature-strangulation'] = svg(400, 280, ls, 'Ligature mark on the neck (schematic) — pattern 2')

# hyoid fracture
hy = path('M140 120 Q200 140 260 120', 'none', INK, 10)
hy += path('M140 120 Q200 140 260 120', 'none', BONE, 6)
hy += path('M138 120 L95 72', 'none', INK, 7) + path('M138 120 L95 72', 'none', BONE, 3.5)
hy += path('M262 120 L290 92', 'none', INK, 7) + path('M262 120 L290 92', 'none', BONE, 3.5)
hy += path('M296 84 L312 82', 'none', INK, 7) + path('M296 84 L312 82', 'none', BONE, 3.5)
hy += line(288, 84, 300, 96, RED, 1.5, '3 2')
hy += text(200, 175, 'Hyoid bone viewed from above; posterior is at the top', 11, color=MUTED)
hy += text(320, 70, 'fragment displaced', 11, 'start', color=MUTED) + text(320, 84, 'inward (medially)', 11, 'start', color=MUTED)
FIG['hyoid-fracture'] = svg(430, 190, hy, 'Fracture of the greater horn of hyoid (schematic)', 0, 30)

# ---------------------------------------------------------------- thanatology
X0, Y0, W, H = 60, 30, 300, 180
ac = path(f'M{X0} {Y0} L{X0} {Y0+H} L{X0+W} {Y0+H}', 'none', INK, 1.4)
pts = []
for i in range(0, 61):
    t = i / 60 * 30               # hours
    if t < 3:
        T = 37 - 0.05 * t
    else:
        T = 37 - 0.15 - (37 - 0.15 - 22) * (1 - math.exp(-(t - 3) / 9))
    pts.append((X0 + t / 30 * W, Y0 + (38 - T) / (38 - 20) * H))
ac += path('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), 'none', RED, 2.4)
ac += line(X0, Y0 + (38 - 22) / 18 * H, X0 + W, Y0 + (38 - 22) / 18 * H, MUTED, 1, '4 3')
ac += text(X0 + 6, Y0 + (38 - 22) / 18 * H - 6, 'ambient', 10, 'start', color=MUTED)
ac += text(X0 + W / 2, Y0 + H + 24, 'Hours after death', 11, color=MUTED)
ac += f'<text transform="translate(28 {Y0 + H / 2}) rotate(-90)" {FONT} font-size="11" text-anchor="middle" fill="{MUTED}">Rectal temperature</text>'
ac += tag(X0 + 14, Y0 + 9, 'A', X0 + 40, Y0 - 6) + tag(X0 + 110, Y0 + 92, 'B', X0 + 150, Y0 + 60) + tag(X0 + 270, Y0 + 155, 'C', X0 + 250, Y0 + 125)
FIG['algor-curve'] = svg(400, 245, ac, 'Postmortem cooling curve (schematic)')

# livor mortis, supine body seen from the back
lv = path('M200 20 Q228 20 230 50 Q232 70 220 78 L270 92 Q290 100 292 130 L300 230 Q300 240 290 238 L278 236 L272 140 L262 140 L262 260 L250 360 L222 360 L212 268 L188 268 L178 360 L150 360 L138 260 L138 140 L128 140 L122 236 L110 238 Q100 240 100 230 L108 130 Q110 100 130 92 L180 78 Q168 70 170 50 Q172 20 200 20 Z',
          '#b4588a', '#7c3a5f', 1.4, 'opacity="0.85"')
for (cx, cy, rx, ry) in [(170, 118, 22, 16), (230, 118, 22, 16), (178, 252, 26, 16), (222, 252, 26, 16), (164, 350, 10, 7), (236, 350, 10, 7)]:
    lv += ellipse(cx, cy, rx, ry, '#f1dccb', 'none', 0)
lv += text(200, 385, 'Back of a body that lay supine (schematic)', 11, color=MUTED)
FIG['livor-supine'] = svg(400, 395, lv, 'Postmortem staining on the back of a body (schematic)')

# ---------------------------------------------------------------- head CT
def head_ct(kind):
    b = ellipse(200, 150, 120, 140, '#d9d9d9', '#f2f2f2', 9)
    b += ellipse(200, 150, 108, 128, '#6f6f6f', 'none', 0)
    b += line(200, 30, 200, 270, '#8a8a8a', 1.2)
    b += ellipse(170, 150, 12, 26, '#3c3c3c', 'none', 0) + ellipse(230, 150, 12, 26, '#3c3c3c', 'none', 0)
    if kind == 'edh':
        b += path('M100 90 Q72 150 100 210 Q132 150 100 90 Z', '#f5f5f5', '#ffffff', 1)
    elif kind == 'sdh':
        b += path('M128 52 Q60 150 128 254 Q92 150 128 52 Z', '#f5f5f5', '#ffffff', 1)
    elif kind == 'sah':
        for d in ['M200 120 Q185 140 170 150', 'M200 120 Q215 140 230 150', 'M200 120 L200 175', 'M178 192 Q200 182 222 192']:
            b += path(d, 'none', '#f2f2f2', 5)
    b += text(200, 300, 'Axial non-contrast CT (schematic); patient’s right on viewer’s left', 10, color=MUTED)
    return b


FIG['ct-edh'] = svg(400, 310, head_ct('edh'), 'Head CT showing an extra-axial collection (schematic) — pattern 1')
FIG['ct-sdh'] = svg(400, 310, head_ct('sdh'), 'Head CT showing an extra-axial collection (schematic) — pattern 2')
FIG['ct-sah'] = svg(400, 310, head_ct('sah'), 'Head CT showing hyperdensity in the basal cisterns (schematic)')

# ring fracture of skull base
rf = ellipse(200, 140, 150, 115, BONE, INK, 1.6)
rf += ellipse(200, 175, 30, 36, '#fff', INK, 1.6)
rf += ellipse(200, 172, 58, 62, 'none', RED, 2.4, 'stroke-dasharray="6 4"')
rf += text(200, 180, 'foramen', 10, color=MUTED) + text(200, 192, 'magnum', 10, color=MUTED)
rf += text(200, 280, 'Base of skull viewed from above (schematic)', 11, color=MUTED)
FIG['ring-fracture'] = svg(400, 290, rf, 'Fracture line around the foramen magnum (schematic)')

# ---------------------------------------------------------------- wounds
ws = ''
# A: spindle incised wound
ws += path('M30 80 Q80 64 130 80 Q80 94 30 80 Z', '#9b1d1d', '#6d1313', 1.2) + text(80, 125, 'A', 15, weight='bold')
# B: lacerated wound with tissue bridges
ws += path('M170 70 L182 84 L192 68 L205 88 L216 70 L228 86 L240 74 L248 82 L238 92 L224 96 L212 90 L198 98 L186 90 L172 92 L164 84 Z', '#8e2323', '#5e1414', 1.2)
ws += line(190, 75, 196, 92, '#e7c9b4', 2) + line(220, 76, 222, 94, '#e7c9b4', 2) + text(206, 125, 'B', 15, weight='bold')
# C: stab, single-edged (one end acute, one end blunt)
ws += path('M290 80 L340 70 L342 90 Z', '#9b1d1d', '#6d1313', 1.2) + text(320, 125, 'C', 15, weight='bold')
# D: stab, double-edged (both ends acute)
ws += path('M380 80 L410 72 L440 80 L410 88 Z', '#9b1d1d', '#6d1313', 1.2) + text(410, 125, 'D', 15, weight='bold')
FIG['wound-shapes'] = svg(470, 140, ws, 'Four wounds on skin (schematic), labelled A–D')

# abrasion direction: graze with heaped epithelium at one end
ab = path('M60 70 L300 60 L310 110 L60 100 Z', '#d98c7a', 'none', 0, 'opacity="0.7"')
for i in range(10):
    y = 66 + i * 4
    ab += line(60, y + 2, 296, y - 6 + i * 0.4, '#b5574a', 1)
ab += path('M300 58 Q318 85 310 112', 'none', '#7a2e22', 6)
ab += text(200, 150, 'Surface view of a graze (schematic)', 11, color=MUTED)
FIG['graze'] = svg(380, 165, ab, 'Graze abrasion with heaped epithelium at one end (schematic)')

# ---------------------------------------------------------------- identification
def ridge_arch(cx, cy):
    b = ''
    for i in range(9):
        y = cy + 30 - i * 7
        b += path(f'M{cx-48} {y+10} Q{cx} {y-22+i} {cx+48} {y+10}', 'none', INK, 1.3)
    return b


def ridge_loop(cx, cy):
    b = ''
    for i in range(6):
        r = 8 + i * 6
        b += path(f'M{cx-r} {cy+40} L{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy} L{cx+r} {cy+12} Q{cx+r} {cy+40} {cx+48} {cy+44}', 'none', INK, 1.3)
    b += path(f'M{cx-48} {cy+48} Q{cx} {cy+40} {cx+48} {cy+52}', 'none', INK, 1.3)
    return b


def ridge_whorl(cx, cy):
    b = ''
    for i in range(6):
        b += ellipse(cx, cy, 7 + i * 7, 6 + i * 6, 'none', INK, 1.3)
    b += path(f'M{cx-48} {cy+48} Q{cx} {cy+38} {cx+48} {cy+48}', 'none', INK, 1.3)
    return b


fp = ''
for i, (fn, x) in enumerate([(ridge_arch, 70), (ridge_loop, 190), (ridge_whorl, 310)]):
    fp += f'<clipPath id="fpc{i}"><ellipse cx="{x}" cy="95" rx="50" ry="64"/></clipPath>'
    fp += ellipse(x, 95, 50, 64, '#f7efe8', '#c9a58c', 1.2)
    fp += f'<g clip-path="url(#fpc{i})">' + fn(x, 95) + '</g>'
    fp += text(x, 185, chr(65 + i), 15, weight='bold')
FIG['fingerprint-patterns'] = svg(380, 200, fp, 'Three fingerprint ridge patterns (schematic), labelled A–C')


def wrist_xray(name, carpals, title):
    b = '<rect x="0" y="0" width="380" height="268" fill="#1f2228"/>'
    # radius and ulna
    b += path('M140 268 L150 206 Q170 194 196 202 L200 268 Z', '#cfd3da', 'none', 0)
    b += path('M215 268 L220 214 Q236 206 248 216 L246 268 Z', '#cfd3da', 'none', 0)
    # metacarpals
    for x in [120, 158, 196, 232, 262]:
        b += path(f'M{x} 120 L{x+18} 120 L{x+16} 40 L{x+2} 40 Z', '#cfd3da', 'none', 0)
    spots = [(196, 178, 14, 12), (226, 176, 12, 11), (236, 200, 9, 8), (160, 190, 10, 9), (172, 166, 9, 8),
             (140, 164, 9, 8), (212, 198, 7, 6), (250, 186, 6, 5)]
    for (x, y, rx, ry) in spots[:carpals]:
        b += ellipse(x, y, rx, ry, '#cfd3da', 'none', 0)
    b += text(190, 288, 'PA radiograph of hand and wrist (schematic)', 10, color=MUTED)
    FIG[name] = svg(380, 300, b, title)


wrist_xray('wrist-3-carpals', 3, 'Hand and wrist radiograph of a child (schematic) — case 1')
wrist_xray('wrist-7-carpals', 7, 'Hand and wrist radiograph of a child (schematic) — case 2')

# pelvis subpubic angle
pv = ''
for i, (x, ang) in enumerate([(110, 38), (290, 62)]):
    a = math.radians(ang)
    L = 85
    pv += path(f'M{x - L*math.sin(a):.1f} {150 + L*math.cos(a):.1f} L{x} 150 L{x + L*math.sin(a):.1f} {150 + L*math.cos(a):.1f}', 'none', INK, 8)
    pv += path(f'M{x - L*math.sin(a):.1f} {150 + L*math.cos(a):.1f} L{x} 150 L{x + L*math.sin(a):.1f} {150 + L*math.cos(a):.1f}', 'none', BONE, 4)
    pv += path(f'M{x - 30*math.sin(a):.1f} {150 + 30*math.cos(a):.1f} A30 30 0 0 0 {x + 30*math.sin(a):.1f} {150 + 30*math.cos(a):.1f}', 'none', RED, 1.6)
    pv += text(x, 120, 'symphysis', 10, color=MUTED) + text(x, 270, chr(65 + i), 15, weight='bold')
FIG['subpubic-angle'] = svg(400, 285, pv, 'Pubic arch of two adult pelves, anterior view (schematic), labelled A and B')

# ---------------------------------------------------------------- toxicology
sd = ''
# A: datura seed — kidney shaped, flattened, brown, thick curved ridge on convex border
# convex border sweeps over the top and down the right; the hilum notch bites into the left
sd += path('M86 118 C60 78 84 42 118 42 C150 42 170 70 166 100 C163 126 142 142 120 136 '
           'C108 132 104 118 100 110 C96 102 92 104 86 118 Z', '#a87a4b', '#5e3d20', 2)
sd += path('M86 118 C60 78 84 42 118 42 C150 42 170 70 166 100 C163 126 142 142 120 136',
           'none', '#5e3d20', 6)
for (x, y) in [(104, 74), (120, 66), (136, 80), (112, 94), (134, 104), (124, 118)]:
    sd += circle(x, y, 2, '#6d4a2b', 'none', 0)
sd += text(110, 165, 'A', 15, weight='bold')
# B: chilli seed — round, flat, pale yellow, smooth, hilum notch
sd += path('M260 55 Q320 50 322 95 Q322 135 270 135 Q230 130 232 95 Q234 70 252 64 L258 76 Z', '#f0d58a', '#b8973f', 2)
sd += text(275, 165, 'B', 15, weight='bold')
FIG['seeds-datura-capsicum'] = svg(380, 180, sd, 'Two seeds, magnified (schematic), labelled A and B')

ab2 = ''
for (x, y, rot) in [(110, 90, -15), (200, 80, 10), (290, 95, -5)]:
    ab2 += f'<g transform="rotate({rot} {x} {y})">' + ellipse(x, y, 32, 24, '#d1281f', '#8f150f', 1.6)
    ab2 += path(f'M{x+14} {y-21} Q{x+40} {y} {x+14} {y+21} Q{x+26} {y} {x+14} {y-21} Z', '#151515', 'none', 0)
    ab2 += ellipse(x - 10, y - 8, 7, 4, '#ff8a80', 'none', 0, 'opacity="0.6"') + '</g>'
ab2 += text(200, 160, 'Seeds, about 6–8 mm, glossy (schematic)', 11, color=MUTED)
FIG['abrus-seeds'] = svg(400, 175, ab2, 'Seeds recovered from the stomach (schematic)')

bm = ''
# A: two fang punctures with small marks
bm += ellipse(100, 90, 80, 60, SKIN, '#d7b8a2', 1)
bm += circle(78, 80, 5, '#7d1d1d', 'none', 0) + circle(122, 80, 5, '#7d1d1d', 'none', 0)
bm += text(100, 175, 'A', 15, weight='bold')
# B: rows of small teeth marks, no fang marks
bm += ellipse(300, 90, 80, 60, SKIN, '#d7b8a2', 1)
for i in range(7):
    a = math.radians(200 + i * 20)
    bm += circle(round(300 + 42 * math.cos(a), 1), round(100 + 32 * math.sin(a), 1), 2, '#9b3b3b', 'none', 0)
    bm += circle(round(300 + 30 * math.cos(a), 1), round(100 + 22 * math.sin(a), 1), 2, '#9b3b3b', 'none', 0)
bm += text(300, 175, 'B', 15, weight='bold')
FIG['snakebite-marks'] = svg(400, 190, bm, 'Two snakebite patterns on skin (schematic), labelled A and B')

ks = '<rect x="0" y="0" width="400" height="200" fill="#151515"/>'
for row in range(3):
    for col in range(9):
        x = 30 + col * 40; y = 40 + row * 60
        if row == 1:
            ks += path(f'M{x} {y} L{x+12} {y-18} L{x+30} {y-18} L{x+42} {y} L{x+30} {y+18} L{x+12} {y+18} Z', '#262626', '#e8e8e8', 1.4)
        else:
            ks += ellipse(x + 20, y, 14, 10, '#202020', '#bdbdbd', 1)
for col in range(0, 9, 2):
    ks += f'<rect x="{30 + col*40}" y="0" width="40" height="200" fill="#ffffff" opacity="0.18"/>'
ks += text(200, 194, 'Dorsal scales, mid-body (schematic)', 10, color='#cfcfcf')
FIG['krait-scales'] = svg(400, 200, ks, 'Dorsal view of a snake (schematic)')

mn = path('M120 40 Q200 20 280 40 L290 230 Q200 250 110 230 Z', '#f3d6c8', '#c9a58c', 2)
for y in [110, 150]:
    mn += path(f'M118 {y} Q200 {y-8} 284 {y}', 'none', '#ffffff', 6)
mn += text(200, 270, 'Fingernail (schematic)', 11, color=MUTED)
FIG['nail-bands'] = svg(400, 280, mn, 'Fingernail showing transverse white bands (schematic)')

gl = path('M40 60 Q200 120 360 60 L360 150 L40 150 Z', '#e9a2a0', 'none', 0)
for i in range(6):
    x = 60 + i * 50
    gl += path(f'M{x} 130 L{x} 230 Q{x+20} 245 {x+40} 230 L{x+40} 130 Z', '#f8f6ef', '#bfb8a8', 1.2)
gl += path('M50 132 Q200 122 350 132', 'none', '#33466e', 5)
gl += text(200, 265, 'Upper gum and teeth (schematic)', 11, color=MUTED)
FIG['gum-line'] = svg(400, 275, gl, 'Gingival margin showing a line (schematic)')

fl = path('M60 40 L340 40 L340 240 L60 240 Z', SKIN, 'none', 0)
def branch(x, y, ang, ln, depth):
    if depth == 0 or ln < 6:
        return ''
    x2 = x + ln * math.cos(ang); y2 = y + ln * math.sin(ang)
    s = line(round(x, 1), round(y, 1), round(x2, 1), round(y2, 1), '#c0392b', max(0.8, depth * 0.7))
    return s + branch(x2, y2, ang - 0.45, ln * 0.72, depth - 1) + branch(x2, y2, ang + 0.4, ln * 0.7, depth - 1)
fl += branch(200, 238, -math.pi / 2, 60, 7)
fl += text(200, 262, 'Skin of the trunk (schematic)', 11, color=MUTED)
FIG['arborescent'] = svg(400, 270, fl, 'Branching red pattern on the skin (schematic)')

# electric entry: crater with pale raised rim
ej = ellipse(200, 110, 120, 80, SKIN, '#d7b8a2', 1)
ej += ellipse(200, 110, 46, 34, '#f6efe4', '#d0c2ad', 2)
ej += ellipse(200, 110, 30, 22, '#a07f63', '#7a5d46', 1.2)
ej += ellipse(200, 110, 60, 46, 'none', '#e7b9a6', 3, 'opacity="0.7"')
ej += text(200, 215, 'Palm of the hand (schematic)', 11, color=MUTED)
FIG['joule-burn'] = svg(400, 225, ej, 'Lesion on the palm (schematic)')


def write(fname, figs, header):
    js = '/* ' + header + ' — generated by tools/figures/build_figures_fmt.py; edit the generator, not this file. */\n'
    js += '(function () {\n  \'use strict\';\n  var F = PMM.figures;\n'
    for k in sorted(figs):
        js += f'  F[{json.dumps(k)}] = {json.dumps(figs[k])};\n'
    js += '})();\n'
    with open(os.path.join(OUT, fname), 'w') as fh:
        fh.write(js)
    print(fname, len(figs), 'figures', len(js) // 1024, 'KB')


os.makedirs(OUT, exist_ok=True)
write('figures-fmt.js', FIG, 'Forensic Medicine and Toxicology figures (original schematic drawings)')
