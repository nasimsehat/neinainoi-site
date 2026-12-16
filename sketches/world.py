"""The world of neinainoi, 16 dec: graphics made only of the three parts. Writes sketches/world.html.

Every mark is nei, nai or noi from the real outlines, one limb wide. Letters keep quarter turns;
graphics may turn a part any way. Moving pieces use SMIL so one clock can be stepped for gif export.
"""
import html
import math
import pathlib
import random
import re

from script import LETTERS, PERSIAN, PARTS, layout, width

HERE = pathlib.Path(__file__).resolve().parent
INK, WHITE, CHROME, LOUD, GREY = '#0A0A0B', '#EEF0F2', '#C7CBD1', '#2238D6', '#6B7078'
e = html.escape
W, H = 1080, 1350          # every poster is a 4:5 post


# ---------- geometry ----------

def _pairs(d):
    n = [float(v) for v in re.findall(r'-?\d*\.?\d+', d)]
    return list(zip(n[0::2], n[1::2]))


def _local(name):
    """points along the centre line of a part, in its own units."""
    if name == 'nei':
        return [(0, -9 * t / 12) for t in range(13)]
    if name == 'nai':
        pts = [(-2, 0), (-2, -0.9), (2, -0.9), (2, 0)]
        pts += [(-2 * math.cos(t * math.pi / 10), -0.9 - 3.6 * math.sin(t * math.pi / 10)) for t in range(11)]
        return pts
    return _pairs(PARTS['noi'])[::2]


LOCAL = {k: _local(k) for k in PARTS}


def rot(x, y, deg):
    a = math.radians(deg)
    return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)


def pts(parts):
    out = []
    for p, x, y, d in parts:
        out += [(x + a, y + b) for a, b in (rot(u, v, d) for u, v in LOCAL[p])]
    return out


def glyph(ch, rtl=None):
    """a letter as parts (name, x, y, degrees) and dots, centred on its own middle."""
    rtl = ch in PERSIAN if rtl is None else rtl
    ps, ds, _ = layout(ch, rtl)
    ps = [(p, x, y, r * 90) for p, x, y, r in ps]
    P = pts(ps) + list(ds)
    cx = (min(a for a, _ in P) + max(a for a, _ in P)) / 2
    cy = (min(b for _, b in P) + max(b for _, b in P)) / 2
    return [(p, x - cx, y - cy, d) for p, x, y, d in ps], [(x - cx, y - cy) for x, y in ds]


def place(g, x, y, deg=0, k=1.0):
    """a glyph copy turned by deg and moved to x, y (units)."""
    ps, ds = g
    out = []
    for p, a, b, d in ps:
        u, v = rot(a, b, deg)
        out.append((p, x + u, y + v, d + deg))
    return out, [(x + u, y + v) for u, v in (rot(a, b, deg) for a, b in ds)]


def path(p, x, y, d, extra=''):
    return f'<path transform="translate({x:.2f} {y:.2f}) rotate({d:.1f})" d="{PARTS[p]}"{extra}/>'


def draw(parts, dots=(), colour=INK, s=1, tx=0, ty=0, sw=1, extra='', each=None):
    """parts in units, drawn at scale s and moved by tx, ty px."""
    body = ''.join(path(*q, each(i) if each else '') for i, q in enumerate(parts))
    body += ''.join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.55" fill="{colour}" stroke="none"/>' for x, y in dots)
    return (f'<g transform="translate({tx:g} {ty:g}) scale({s:g})" fill="none" stroke="{colour}" stroke-width="{sw}" {extra}>'
            f'{body}</g>')


def through(cx, cy, deg, n):
    """a ribbon of n nei whose middle is at cx, cy."""
    u, v = rot(0, -9 * n / 2, deg)
    return chain(cx - u, cy - v, deg, n)


def chain(x, y, deg, n):
    """n nei end to end along one direction from x, y: a ribbon n x 9 long."""
    out = []
    for k in range(n):
        u, v = rot(0, -9 * k, deg)
        out.append(('nei', x + u, y + v, deg))
    return out


# ---------- page pieces ----------

def svg(body, bg=WHITE, w=W, h=H, label='', defs=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" role="img" aria-label="{e(label)}">'
            f'<defs>{defs}</defs><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')


def text(x, y, s, size=14, face='mono', fill=INK, anchor='start', weight=400, extra=''):
    fam = {'mono': "'Geist Mono'", 'body': "'Geist'", 'disp': "'Unbounded'"}[face]
    return (f'<text x="{x:g}" y="{y:g}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{e(s)}</text>')


def photo(x, y, w, h, src, extra=''):
    return f'<image href="img/{src}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" preserveAspectRatio="xMidYMid slice" {extra}/>'


def seal(x, y, s, rot_=-9):
    return f'<image href="img/seal-red.png" x="{x}" y="{y}" width="{s}" height="{s}" transform="rotate({rot_} {x + s / 2} {y + s / 2})"/>'


def word(t, x, y, s, colour=INK, rtl=False):
    ps, ds, _ = layout(t, rtl)
    return draw([(p, a, b, r * 90) for p, a, b, r in ps], ds, colour, s, x, y)


LAT = 'abcdefghijklmnopqrstuvwxyz'
PER = ''.join(PERSIAN)


# ---------- K. knots: one letter, hundreds of times, packed into one body ----------

def knot(ch, n, R, seed, turns=(0, 90, 180, 270), mask=None, falloff=0.0):
    """n copies of a letter inside a disc of radius R (units), or inside mask(x, y)."""
    rnd = random.Random(seed)
    g = glyph(ch)
    ps, ds = [], []
    tries = 0
    while len(ps) < n * len(g[0]) and tries < n * 40:
        tries += 1
        x, y = rnd.uniform(-R, R), rnd.uniform(-R, R)
        r = math.hypot(x, y) / R
        if mask is None and r > 1:
            continue
        if mask is not None and not mask(x, y):
            continue
        if falloff and rnd.random() < r ** (1 / falloff):
            continue
        d = rnd.choice(turns) if turns else rnd.uniform(0, 360)
        a, b = place(g, x, y, d)
        ps += a
        ds += b
    return ps, ds


def _dense(name):
    if name == 'nei':
        return [(0, -9 * t / 80) for t in range(81)]
    if name == 'nai':
        return ([(-2, -0.9 * t / 6) for t in range(7)] + [(2, -0.9 * t / 6) for t in range(7)]
                + [(-2 * math.cos(t * math.pi / 60), -0.9 - 3.6 * math.sin(t * math.pi / 60)) for t in range(61)])
    return _pairs(PARTS['noi'])


def near(parts, dist, k=1.0):
    """inside a shape: within dist of the centre line of parts drawn k times larger (all units)."""
    P = []
    for p, x, y, d in parts:
        P += [(k * (x + a), k * (y + b)) for a, b in (rot(u, v, d) for u, v in _dense(p))]

    def f(x, y):
        return any((x - a) ** 2 + (y - b) ** 2 < dist * dist for a, b in P)
    return f


K = []
K.append(('ه, the first knot', 'he, two arches closed into a loop, packed into a disc. the knot you liked, now one of a family.',
          svg(draw(*knot('ه', 520, 56, 8), INK, 7.4, 540, 675), label='a knot of he')))
K.append(('ن', 'nun with its button. the buttons stay, so the knot is dotted all through.',
          svg(draw(*knot('ن', 420, 56, 3), INK, 7.4, 540, 675), label='a knot of nun')))
K.append(('س', 'sin, bowl and bar and teeth. long letters make a knot that looks woven.',
          svg(draw(*knot('س', 170, 54, 4), INK, 7.4, 540, 675), label='a knot of sin')))
K.append(('ی, any angle', 'ye turned freely, not on quarter turns. the knot loses its grid and starts to move.',
          svg(draw(*knot('ی', 260, 56, 5, turns=None), INK, 7.4, 540, 675), label='a knot of ye')))
K.append(('nei alone', 'only the bar, any angle. it reads as straw, hair, a bundle of sticks.',
          svg(draw(*knot('l', 700, 58, 6, turns=None), WHITE, 7.4, 540, 675), INK, label='a knot of nei')))
K.append(('noi alone', 'only the fork. it reads as birds, or roots.',
          svg(draw(*knot('y', 420, 56, 7, turns=None), INK, 7.4, 540, 675), label='a knot of noi')))
big_n = [('nai', 0, 26, 180)]
K.append(('ن of ه', 'one big nun drawn with hundreds of small he. the letter is made of letters; its button is a knot of its own.',
          svg(draw(*knot('ه', 520, 70, 9, mask=near([('nai', 0, -2.25, 180)], 6.5, 15)), INK, 6, 540, 560)
              + draw(*knot('ه', 60, 8, 19), INK, 6, 540, 270), label='nun made of he')))
K.append(('u of y', 'nai drawn with small noi: the letters of the brand, one inside the other.',
          svg(draw(*knot('y', 380, 75, 10, turns=(0,), mask=near([('nai', 0, 2.25, 0)], 6.5, 15)), LOUD, 6, 540, 680), label='u made of y')))
K.append(('a ring, sealed', 'the knot with an empty middle. the seal sits in it, the only red.',
          svg(draw(*knot('ه', 700, 60, 11, mask=lambda x, y: 30 < math.hypot(x, y) < 60), INK, 7.4, 540, 675)
              + seal(340, 475, 400), label='a ring of he with the seal')))
K.append(('two knots', 'one ink, one cobalt, touching. two people, or two drops.',
          svg(draw(*knot('ع', 300, 38, 12), INK, 6.4, 330, 500) + draw(*knot('ع', 300, 38, 13), LOUD, 6.4, 750, 850), label='two knots')))
K.append(('coming apart', 'dense at the core, loose at the edge, letters drifting off the page.',
          svg(draw(*knot('ن', 700, 110, 14, falloff=0.5), INK, 5.6, 540, 675), label='a knot falling apart')))
K.append(('a column of knots', 'small knots stacked like a totem, each a different letter.',
          svg(''.join(draw(*knot(c, 120, 18, 20 + i), INK, 4.4, 540, 130 + i * 180) for i, c in enumerate('هنعیسقم')), label='stacked knots')))


def alphabet_knots(chars, cols, seed):
    cell = W / cols
    rows_ = math.ceil(len(chars) / cols)
    h = rows_ * cell
    body = ''
    for i, c in enumerate(chars):
        cx, cy = (i % cols + 0.5) * cell, (i // cols + 0.5) * cell
        body += draw(*knot(c, 16, 11, seed + i), INK, cell / 34, cx, cy - 8) + text(cx, cy + cell / 2 - 10, c, 14, 'body', GREY, 'middle')
    return svg(body, h=h, label='every letter as a knot')


KA = [('every persian letter, knotted', 'all thirty two, each its own knot, the letter below it.', alphabet_knots(PER, 8, 100)),
      ('every latin letter, knotted', 'all twenty six.', alphabet_knots(LAT, 8, 200))]


# ---------- R. rib and waves, further ----------
R = []
s = 4.4
rib = ''
for r in range(22):
    off = (r % 2) * 2
    teeth = [('nai', off + 4 * k - 2, 0, 180) for k in range(70)]
    rib += draw(teeth, (), WHITE, s, 0, 40 + r * 60)
R.append(('rib, white on ink', 'the rib of sin as a knit, light on dark. cut anywhere, it is a swatch.', svg(rib, INK, label='rib')))
rib = ''
for r in range(30):
    yy = 30 + r * 44
    bend = 0.5 + 0.5 * math.sin(r / 4)
    teeth = [('nai', (r % 2) * 2 + 4 * k - 6 + bend * 6, 0, 180) for k in range(70)]
    rib += draw(teeth, (), INK if r % 7 else LOUD, s, 0, yy)
R.append(('rib, drawn in', 'each row shifted a little more, so the knit waves without bending one part.', svg(rib, label='waving rib')))
waves = ''
ye = glyph('ی')
for r in range(16):
    pp, dd = [], []
    for k in range(34):
        a, b = place(ye, (r % 2) * 3.25 + k * 6.5, 0)
        pp += a
        dd += b
    waves += draw(pp, dd, CHROME if r % 5 else LOUD, 5, -20, 60 + r * 82)
R.append(('ی waves at night', 'ye on ye, chrome on ink, every fifth row cobalt.', svg(waves, INK, label='ye waves')))
nn = ''
for r in range(13):
    pp, dd = [], []
    for k in range(18):
        a, b = place(glyph('ن'), k * 5.6 + (r % 2) * 2.8, 0, 0 if (r + k) % 2 else 180)
        pp += a
        dd += b
    nn += draw(pp, dd, INK, 10.5, -10, 50 + r * 100)
R.append(('ن, up and down', 'nun standing and nun hanging in turn: the bowl and the arch close into a chain stitch.', svg(nn, label='nun chain')))


# ---------- G. graphics after the references ----------
G = []

# G1 hem: a tangle of letters, ribbons falling out of it
rnd = random.Random(31)
top, tops = [], []
for i in range(400):
    x, y = rnd.uniform(-44, 44), rnd.uniform(-18, 18)
    if (x / 46) ** 2 + (y / 19) ** 2 > 1 or len(top) > 260:
        continue
    a, b = place(glyph(rnd.choice(LAT + PER)), x, y, rnd.choice((0, 90, 180, 270)))
    top += a
    tops += b
fall = []
for i in range(30):
    x = -40 + 80 * i / 29 + rnd.uniform(-1.5, 1.5)
    fall += chain(x, 12 + 2 * rnd.random(), 180 + rnd.uniform(-9, 9), rnd.randint(2, 9))
G.append(('hem', 'a tangle of letters at the top, ribbons of nei falling out of it to the floor. after the blue paper letters you sent.',
          svg(draw(top, tops, CHROME, 10.5, 540, 360) + draw(fall, (), CHROME, 10.5, 540, 360), INK, label='letters with falling ribbons')))

# G2 column: packed letters, light above, dark below
rnd = random.Random(32)
col = []
for i in range(520):
    x, y = rnd.uniform(-20, 20), rnd.uniform(-118, 118)
    a, b = place(glyph(rnd.choice(LAT)), x, y, rnd.choice((0, 90, 180, 270)))
    col.append((a, b, y))
up = [q for q in col if q[2] < 0]
dn = [q for q in col if q[2] >= 0]
cut = '<clipPath id="mk-g2"><rect x="380" y="-10" width="320" height="1400"/></clipPath>'
G.append(('column', 'one tall column of letters packed until they lock, white above, ink below, a few falling out at the foot.',
          svg(f'<g clip-path="url(#mk-g2)">' + ''.join(draw(a, b, WHITE, 5.4, 540, 640) for a, b, _ in up) + '</g>'
              + ''.join(draw(a, b, INK, 5.4, 540, 640) for a, b, _ in dn), CHROME, defs=cut, label='a column of letters')))

# G3 grid of huge words and photographs
G.append(('huge and small', 'the words as heavy as katakana, set between the photographs; one small line of plain text in the middle.',
          svg(photo(40, 40, 330, 300, '001-harness.jpg') + word('nei', 400, 300, 21) + photo(840, 40, 200, 300, '004-terrace.jpg')
              + photo(40, 380, 200, 380, '002-column.jpg') + word('wear', 270, 760, 14) + photo(870, 380, 170, 380, '003-pair.jpg')
              + text(40, 840, 'wearable architecture. drop 01. three parts.', 18, 'body', weight=500)
              + word('nai', 40, 1300, 17) + photo(470, 900, 280, 410, '003-pair.jpg') + word('noi', 780, 1080, 8.6) + word('y', 840, 1300, 19),
              label='words and photographs')))

# G4 cut: the photograph seen only through big turned nei, buttons scattered
rnd = random.Random(34)
bars = [('nei', 1.2 + 2.1 * k, 9.6 + 0.5 * k, 26) for k in range(4)] + [('nei', 0.6, 12.6 - 1.3 * k, 80 + 4 * k) for k in range(2)]
mask = f'<mask id="mk-g4"><rect width="{W}" height="{H}" fill="black"/>{draw(bars, (), "white", 100, 0, 0)}</mask>'
dots = ''.join(f'<circle cx="{rnd.uniform(60, 1020):.0f}" cy="{rnd.uniform(60, 1290):.0f}" r="7" fill="{WHITE}"/>' for _ in range(40))
G.append(('cut', 'the photograph shows only through a few huge nei, as if the page were cut. the buttons are scattered white dots.',
          svg(photo(0, 0, W, H, '002-column.jpg', 'mask="url(#mk-g4)"') + dots + text(40, 70, 'drop 01', 16, 'body', WHITE, weight=500)
              + text(1040, 1310, '@nei.nai.noi', 13, fill=WHITE, anchor='end'), INK, defs=mask, label='a photograph seen through bars')))

# G5 bricks: a wall of nei, each a window into the face
rnd = random.Random(35)
bricks = []
for r in range(30):
    y = 50 - r * 1.6
    for k in range(-1, 5):
        x = (r % 2) * 5 + k * 10 - 2
        if r > 12 and rnd.random() < (r - 12) / 16:
            continue
        j = rnd.uniform(-9, 9) if r > 14 else rnd.uniform(-0.6, 0.6)
        bricks.append(('nei', x + rnd.uniform(-0.4, 0.4) * (r > 14), y, 90 + j))
mask = f'<mask id="mk-g5"><rect width="{W}" height="{H}" fill="black"/>{draw(bricks, (), "white", 26, 0, 0)}</mask>'
G.append(('wall', 'nei laid as bricks, each one a window into the photograph; the wall breaks up as it climbs.',
          svg(photo(0, 0, W, H, '001-harness.jpg', 'mask="url(#mk-g5)"') + text(40, 70, 'the wall.', 20, 'body', weight=500)
              + text(40, 100, 'build it. wear it. tag @nei.nai.noi', 13), defs=mask, label='a wall of photograph bricks')))

# G6 three bands, three giant parts
G.append(('three bands', 'three photographs, one above the other, and one part laid huge across each, crossing the edges. a line of plain text between them.',
          svg(photo(0, 0, W, 430, '004-terrace.jpg') + photo(0, 460, W, 430, '002-column.jpg') + photo(0, 920, W, 430, '003-pair.jpg')
              + draw([('nei', 150, 360, 74)], (), INK, 1, 0, 0, 120)
              + draw([('nai', 0, 0, 0)], (), INK, 60, 560, 860)
              + draw([('noi', 0, 0, -18)], (), INK, 52, 520, 1420)
              + text(40, 450, 'nei   nai   noi', 14) + text(1040, 450, 'wearable architecture.', 14, anchor='end')
              + text(40, 910, 'drop 01   numbered', 14), WHITE, label='three bands')))

# G7 tape: cobalt parts laid over type and photographs, see through
G.append(('tape', 'cobalt parts laid over the page like tape, see through, so the text and the photographs show under them.',
          svg(photo(560, 300, 420, 560, '001-harness.jpg') + photo(90, 1000, 360, 300, '004-terrace.jpg')
              + text(60, 120, 'nei  nai  noi', 46, 'body', weight=500) + text(60, 175, '内耐挪  ネイナイノイ', 30, 'body', GREY)
              + text(60, 420, 'wearable architecture.', 26, 'body') + text(60, 460, 'drop 01. numbered.', 26, 'body')
              + text(60, 500, 'build yourself.', 26, 'body')
              + f'<g style="mix-blend-mode:multiply" opacity=".78">'
              + draw([('nei', 3, 21, 0), ('nei', 3, 12, 0), ('nai', 9, 21, 0), ('noi', 18, 21, 8), ('nei', 26, 30, -24), ('nei', 6, 2.5, 90)], (), '#7FA3E8', 44, 0, 0)
              + '</g>', '#E6E7E8', label='tape')))

# G8 a grid of columns with one huge letter across it
cols = ''.join(f'<rect x="{x}" y="0" width="216" height="{H}" fill="{c}"/>' for x, c in zip(range(0, W, 216), [WHITE, CHROME, WHITE, CHROME, WHITE]))
lines = ''.join(f'<line x1="0" x2="{W}" y1="{y}" y2="{y}" stroke="{GREY}" stroke-width=".6"/>' for y in range(270, H, 270))
G.append(('grid', 'the page as a grid of columns, one letter laid across all of them, thin text standing up in the first column.',
          svg(cols + lines + photo(216, 0, 216, H, '002-column.jpg') + draw([('noi', 0, 0, 0)], (), INK, 120, 600, 1180, 0.5)
              + draw([('nei', -4.5, -5, 90), ('nei', -4.5, 3, 90)], (), INK, 60, 540, 360, 0.5)
              + ''.join(text(40, 60 + k * 270, t, 13, extra='style="writing-mode:vertical-rl"') for k, t in enumerate(
                  ['nei. a bar.', 'nai. an arch.', 'noi. a fork.', 'drop 01.', 'wearable architecture.'])), label='grid')))

# G9 banners: the word repeated down a banner, each row cut to a thinner band
ban = ''
for b, t in enumerate(['nei', 'nai', 'noi', 'you']):
    x = 30 + b * 262
    ban += f'<rect x="{x}" y="40" width="240" height="1270" fill="{WHITE}"/>'
    s = 240 / (width(t) + 2)
    y = 60
    for r in range(40):
        h = max(4, abs(math.cos(r / 3.2)) * 10 * s)
        cid = f'mk-g9-{b}-{r}'
        ban += (f'<clipPath id="{cid}"><rect x="{x}" y="{y:.1f}" width="240" height="{h:.1f}"/></clipPath>'
                f'<g clip-path="url(#{cid})">{word(t, x + s, y + 10 * s - (10 * s - h) * 0.5, s)}</g>')
        y += h + 5
        if y > 1290:
            break
G.append(('banners', 'four banners, one word each, repeated down the cloth; each row is cut to a thinner band, so the word comes and goes. the parts are cut, never squashed.',
          svg(ban, INK, label='banners')))

# G10 stair: the word stepping down, a photo in the middle band
st = ''
wd = 'neinainoi'
s = 5.2
for r in range(9):
    for k, ch in enumerate(wd[:r + 1]):
        st += word(ch, 540 - (r * 0.5 - k) * 12 * s - 2.5 * s, 120 + r * 12 * s, s)
st += ''.join(word('n', 30, 120 + r * 12 * s, s) for r in range(20)) + ''.join(word(c, 1020, 120 + r * 12 * s, s) for r, c in enumerate(wd + 'nei nai noi'.replace(' ', '')))
G.append(('stair', 'the name built one letter more on every row, stepping out from the middle like the poster with the hands; the edges repeat.',
          svg(st + photo(240, 640, 600, 480, '003-pair.jpg') + text(40, 1320, 'build yourself.', 16, 'body', weight=500), label='stair')))

# G11 many make one: small noi in rows filling a big nai, the part names running round the frame
inside = near([('nai', 0, 2.25, 0)], 7.5, 15)
rnd = random.Random(41)
fill = []
for j in range(40):
    for i in range(40):
        x, y = -40 + i * 2.6 + (j % 2) * 1.3 + rnd.uniform(-0.4, 0.4), -45 + j * 2.6 + rnd.uniform(-0.4, 0.4)
        if inside(x, y + 4.5):
            fill.append(('noi', x, y + 9, 0))
row = 'nei nai noi nei nai noi'
frame = (word(row, 30, 78, 3.6) + f'<g transform="rotate(90 1050 78)">{word(row, 1050, 78, 3.6)}</g>'
         + f'<g transform="rotate(180 540 1300)">{word(row, 70, 1300, 3.6)}</g>' + f'<g transform="rotate(-90 30 1300)">{word(row, 30, 1300, 3.6)}</g>')
G.append(('many make one', 'hundreds of upright noi, overlapping like a crowd, fill one big nai. the part names run round the frame.',
          svg(draw(fill, (), INK, 6.4, 540, 640, 1, each=lambda i: f' fill="{WHITE}"') + frame, label='many make one')))

# G12 mirror
mirror = (photo(0, 0, W, 560, '002-column.jpg') + f'<g transform="translate(0 1120) scale(1 -1)">{photo(0, 0, W, 560, "002-column.jpg")}</g>')
glyph_nei = draw([('nei', -4.5, 0, 0), ('nei', 4.5, 0, 0), ('nei', -4.5, -9, 90), ('noi', 0, -1.5, 0)], (), INK, 14, 220, 1320)
G.append(('mirror', 'the photograph folded on itself; below, 内 and the three parts joined by one long arch, like the poster with the eyes.',
          svg(mirror + f'<rect y="1120" width="{W}" height="230" fill="{WHITE}"/>' + glyph_nei
              + draw([('nai', 0, 0, 0)], (), INK, 14, 540, 1250) + word('noi', 720, 1320, 14) + text(540, 1340, 'drop 01', 12, anchor='middle'),
              label='mirror')))

# G13 blinds: the photograph cut into nei strips, each turned a little more
strips = ''
for k in range(9):
    d = k * 1.6
    cid = f'mk-g13-{k}'
    y = 140 + k * 110
    strips += (f'<clipPath id="{cid}"><rect x="-370" y="-40" width="740" height="80" transform="translate(540 {y}) rotate({-d})"/></clipPath>'
               + photo(170, 80, 740, 990, '004-terrace.jpg', f'clip-path="url(#{cid})"'))
G.append(('blinds', 'the photograph cut into strips nine to one, the shape of nei, each turned a little more than the last. cobalt ground.',
          svg(strips + word('build yourself.', 170, 1270, 4.4, WHITE) + text(170, 1150, 'drop 01', 13, fill=WHITE)
              + text(910, 1150, 'numbered', 13, fill=WHITE, anchor='end'), LOUD, label='blinds')))

# G14 crossed ribbons
S14 = 40
rib = (draw(through(13.2, 16.6, 14, 4), (), CHROME, S14, 0, 0) + draw(through(14.2, 17.6, -26, 4), (), LOUD, S14, 0, 0)
       + draw(through(12.6, 16.0, 38, 3), (), WHITE, S14, 0, 0) + draw(through(14.6, 15.6, -8, 4), (), CHROME, S14, 0, 0))
ph = f'<mask id="mk-g14"><rect width="{W}" height="{H}" fill="black"/>{draw(through(13.6, 17.2, -44, 4), (), "white", S14, 0, 0)}</mask>'


def along(cx, cy, deg, t, colour, back=360):
    """text riding on a ribbon: start back px from its middle, reading up the ribbon."""
    u, v = rot(0, back, deg)
    return f'<g transform="translate({cx * S14 + u:.0f} {cy * S14 + v:.0f}) rotate({deg - 90})">{text(0, 5, t, 14, fill=colour)}</g>'


G.append(('crossed', 'long ribbons of nei end to end, crossing; one carries the photograph. the text rides along the ribbons.',
          svg(rib + photo(0, 0, W, H, '001-harness.jpg', 'mask="url(#mk-g14)"')
              + along(13.2, 16.6, 14, 'nei. nai. noi. wearable architecture.', INK) + along(14.2, 17.6, -26, 'drop 01. numbered. build yourself.', WHITE),
              INK, defs=ph, label='crossed ribbons')))

# more ways, not after any reference
rose = [('nei', 0, 0, k * 7.5) for k in range(48)]
G.append(('rose', 'forty eight nei turned about one end. a part becomes a flower, or a clock.',
          svg(draw(rose, (), INK, 50, 540, 680, 0.25) + draw([('nai', 0, 0, k * 15) for k in range(24)], (), LOUD, 40, 540, 680, 0.25), label='rose')))
rnd = random.Random(44)
walk, x, y, d = [], 0.0, 0.0, 0
for k in range(160):
    p = rnd.choice(['nei', 'nai', 'nai', 'noi'])
    u, v = rot(0, -9 if p == 'nei' else 0, d)
    if p != 'nei':
        u, v = rot(4, 0, d)                    # an arch or a fork steps one leg to the next: 4w
    nx, ny = x + u, y + v
    if abs(nx) > 38 or abs(ny) > 50:
        d = (d + 180) % 360
        continue
    walk.append((p, x, y, d) if p == 'nei' else (p, x + rot(2, 0, d)[0], y + rot(2, 0, d)[1], d + rnd.choice((0, 180))))
    x, y = round(nx * 2) / 2, round(ny * 2) / 2
    d = (d + rnd.choice([-90, 0, 0, 90])) % 360
G.append(('walk', 'parts joined end to end on the grid, each turning left, right or going on: a creature that draws itself.',
          svg(draw(walk, (), INK, 12, 540, 675), label='walk')))
tile = []
for i in range(-2, 16):
    for j in range(-2, 18):
        x, y = i * 8, j * 9
        tile += [('nai', x, y, 0 if (i + j) % 2 else 180), ('noi', x + 4, y + 4.5, 90 if j % 2 else 270)]
G.append(('tile', 'a repeat for paper and lining: nai and noi interlocked on the grid, no start and no end.',
          svg(draw(tile, (), INK, 9, 0, 0, 0.6), label='tile')))
rnd = random.Random(45)
dust = []
for k in range(140):
    c = rnd.choice(LAT)
    a, b = place(glyph(c), rnd.uniform(-58, 58), rnd.uniform(-72, 72), rnd.choice((0, 90, 180, 270)))
    dust.append(draw(a, b, INK, rnd.choice([2, 3, 4, 6]), 540, 675))
G.append(('scatter', 'letters at four sizes thrown on the page, no two touching on purpose. the seal sits in the open.',
          svg(''.join(dust) + seal(700, 980, 230), label='scatter')))


# ---------- M. moving: one clock per piece, stepped frame by frame for the gif ----------
M = []
T = 8


def appear(i, n, start=0.05, end=0.7, dur=T):
    t = start + (end - start) * i / max(1, n - 1)
    return (f'><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{t:.4f};{t + 0.004:.4f};0.94;1" '
            f'dur="{dur}s" repeatCount="indefinite"/></path')


def anim(parts, dots, colour, s, tx, ty, sw=1, order=None):
    """each part, and each button, appears in turn on one shared clock."""
    items = [('p', q) for q in parts] + [('d', ('dot', x, y, 0)) for x, y in dots]
    idx = sorted(range(len(items)), key=lambda i: order(items[i][1]) if order else i)
    rank = {i: k for k, i in enumerate(idx)}
    body = ''
    for i, (kind, q) in enumerate(items):
        a = appear(rank[i], len(items))[1:-6]
        if kind == 'p':
            body += path(*q, '>' + a)[:-2] + '</path>'
        else:
            body += f'<circle cx="{q[1]:.2f}" cy="{q[2]:.2f}" r="0.55" fill="{colour}" stroke="none" opacity="0">{a}</circle>'
    return f'<g transform="translate({tx:g} {ty:g}) scale({s:g})" fill="none" stroke="{colour}" stroke-width="{sw}">{body}</g>'


kp, kd = knot('ه', 520, 56, 8)
M.append(('the knot ties itself', 'the he knot, loop by loop from the middle out, then lets go.', 'knot',
          svg(anim(kp, (), INK, 7.4, 540, 675, order=lambda q: math.hypot(q[1], q[2])), label='a knot building')))
M.append(('the hem falls', 'the ribbons fall out of the tangle, one nei after another.', 'hem',
          svg(draw(top, tops, CHROME, 5.4, 540, 330) + anim(fall, (), CHROME, 5.4, 540, 330, order=lambda q: q[2]), INK, label='ribbons falling')))
mv = ''
for r in range(16):
    pp, dd = [], []
    for k in range(40):
        a, b = place(ye, (r % 2) * 3.25 + k * 6.5, 0)
        pp += a
        dd += b
    sh = 6.5 * 5
    dirn = 1 if r % 2 else -1
    mv += (f'<g><animateTransform attributeName="transform" type="translate" values="{-sh * 5 if dirn > 0 else 0} 0;{0 if dirn > 0 else -sh * 5} 0" dur="{T}s" repeatCount="indefinite"/>'
           + draw(pp, dd, CHROME if r % 5 else LOUD, 5, -20, 60 + r * 82) + '</g>')
M.append(('waves', 'the ye rows slide against each other, one row in cobalt. it loops without a seam.', 'waves', svg(mv, INK, label='moving waves')))
LETTER = 'dear you. we made three parts. they join. what you build you wear. write back.'
lp, ld = [], []
yy = 0
line = ''
lines_ = []
for wd_ in LETTER.split(' '):
    if width((line + ' ' + wd_).strip()) > 150:
        lines_.append(line)
        line = wd_
    else:
        line = (line + ' ' + wd_).strip()
lines_.append(line)
for k, ln in enumerate(lines_):
    ps, ds, _ = layout(ln)
    lp += [(p, a, b + k * 17.5, r * 90) for p, a, b, r in ps]
    ld += [(a, b + k * 17.5) for a, b in ds]
M.append(('the letter writes itself', 'the letter, part by part, left to right, line by line.', 'letter',
          svg(anim(lp, ld, INK, 6.4, 60, 200, order=lambda q: (round(q[2] / 17.5 + 0.3), q[1])), label='a letter being written')))
M.append(('the rose turns', 'the nei rose and the nai rose turn against each other.', 'rose',
          svg(f'<g transform="translate(540 680)"><g><animateTransform attributeName="transform" type="rotate" values="0;7.5" dur="{T}s" repeatCount="indefinite"/>'
              + draw(rose, (), INK, 50, 0, 0, 0.25) + f'</g><g><animateTransform attributeName="transform" type="rotate" values="0;-15" dur="{T}s" repeatCount="indefinite"/>'
              + draw([('nai', 0, 0, k * 15) for k in range(24)], (), LOUD, 40, 0, 0, 0.25) + '</g></g>', label='a turning rose')))


# ---------- page ----------

def group(letter, title, intro, items, cls='post', start=1):
    figs = []
    for i, it in enumerate(items):
        n, d, s_ = it[0], it[1], it[-1]
        slug = f'{letter}{i + start}'.lower()
        dl = f' <a href="out/{it[2]}.gif">gif</a> <a href="out/{it[2]}.mp4">mp4</a>' if len(it) == 4 else f' <a href="out/{slug}.png">png</a>'
        figs.append(f'<figure class="{cls}" id="{slug}"' + (f' data-name="{it[2]}"' if len(it) == 4 else '') + '>'
                    f'<div class="art">{s_}</div><figcaption><b>{letter}{i + start}</b> {e(n)}. '
                    f'<span>{e(d)}</span>{dl}</figcaption></figure>')
    return f'<section><h2>{letter}. {title}</h2><p class="intro">{intro}</p><div class="grid {cls}">{"".join(figs)}</div></section>'


page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>neinainoi world board</title><style>
@font-face{{font-family:"Unbounded";font-weight:200 900;src:url(fonts/Unbounded.woff2) format("woff2")}}
@font-face{{font-family:"Geist";font-weight:100 900;src:url(fonts/Geist.woff2) format("woff2")}}
@font-face{{font-family:"Geist Mono";font-weight:100 900;src:url(fonts/GeistMono.woff2) format("woff2")}}
body{{margin:0;background:{WHITE};color:{INK};font:400 16px/1.45 Geist,sans-serif;padding:40px clamp(16px,3vw,40px) 120px}}
h1{{font:500 clamp(44px,7vw,110px)/.9 Unbounded;letter-spacing:-.04em;margin:0 0 12px}}
h2{{font:500 clamp(28px,3.4vw,48px)/1 Unbounded;letter-spacing:-.03em;margin:96px 0 10px}}
.lead,.intro{{max-width:62ch;margin:0 0 24px}}
nav{{font:400 13px "Geist Mono";margin:0 0 28px}}nav a{{color:{INK}}}
.grid{{display:grid;gap:28px 20px;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr))}}
.grid.wide{{grid-template-columns:1fr}}
figure{{margin:0}}.art svg{{display:block;width:100%;height:auto;outline:1px solid {CHROME}}}
figcaption{{font:400 13px/1.45 "Geist Mono";margin-top:8px}}figcaption span{{color:{GREY}}}figcaption a{{color:{INK}}}
@media (prefers-reduced-motion:reduce){{.moving svg{{animation-play-state:paused}}}}
</style></head><body>
<nav><a href="index.html">the script</a> · world</nav>
<h1>the world</h1>
<p class="lead">graphics made only of the three parts: knots, knits, ribbons, cuts, walls. letters keep quarter turns; here a part may turn any way. every one is a 4:5 post. each has a png; the moving ones have a gif and an mp4. private, like everything that shows the parts.</p>
{group('K', 'knots', 'the knot you loved, made a family: every letter, every part, other shapes.', K)}
{group('K', 'every letter', 'each letter as its own small knot.', KA, 'wide', 13)}
{group('R', 'rib and waves', 'the rib and the waves, further.', R)}
{group('G', 'graphics', 'after the posters you sent, made with the parts, and a few that come from nowhere but the parts.', G)}
{group('M', 'moving', 'loops for stories and posts. reduced motion stops them.', M, 'post moving')}
</body></html>'''
(HERE / 'world.html').write_text(page)
print('written', len(page) // 1024, 'kb')
