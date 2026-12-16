"""Sketch board, 16 dec: the part script in three uses (A titles, B dense and empty, C write with parts)
and the new kits row. Writes sketches/index.html. Every letter is built from the real outlines."""
import html
import pathlib
import random

from script import LETTERS, PERSIAN, P_VAV2, count, layout, svg_parts, width, word

HERE = pathlib.Path(__file__).resolve().parent
INK, WHITE, CHROME, LOUD, GREY = '#0A0A0B', '#EEF0F2', '#C7CBD1', '#2238D6', '#6B7078'
e = html.escape

for t in ['wall', 'build', 'bold', 'you', 'nai', 'noi', 'nadia', 'yumi', 'lou', 'ali', 'hana', 'lion', 'taboo', 'noon']:
    assert all(c in LETTERS or c == ' ' for c in t), t


def svg(w, h, body, bg=WHITE, label=''):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{e(label)}">'
            f'<rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')


def text(x, y, s, size=14, face='mono', fill=INK, anchor='start', weight=400, extra=''):
    fam = {'mono': "'Geist Mono'", 'body': "'Geist'", 'disp': "'Unbounded'"}[face]
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{e(s)}</text>')


def vtext(x, y, s, size=13, fill=INK, face='mono'):
    return text(x, y, s, size, face, fill, extra='style="writing-mode:vertical-rl"')


def photo(x, y, w, h, src):
    return f'<image href="img/{src}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/>'


def seal(x, y, s, rot=-9):
    return f'<image href="img/seal-red.png" x="{x}" y="{y}" width="{s}" height="{s}" transform="rotate({rot} {x + s / 2} {y + s / 2})"/>'


WORDS = ['nai', 'noi', 'wall', 'build', 'bold', 'you', 'lion', 'noon', 'taboo', 'hana', 'yumi', 'lou', 'nadia', 'but', 'do', 'up', 'on']


def field(x, y, w, h, s, seed=1, colour=INK, step=10.5):
    """A dense mass of part words, laid in rows on the grid and cut by the frame."""
    rnd = random.Random(seed)
    cid = f'c{seed}{int(x)}{int(y)}'
    rows, yy = [], 10.5
    while yy * s < h + 10 * s:
        xx = -rnd.uniform(0, 12)
        while xx * s < w:
            t = rnd.choice(WORDS)
            rows.append(word(t, xx, yy, 1, colour))
            xx += width(t) + 2
        yy += step
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
            f'<g clip-path="url(#{cid})"><g transform="translate({x} {y}) scale({s})">{"".join(rows)}</g></g>')


def big(t, x, y, s, colour=INK):
    return word(t, x / s, y / s, s, colour) if False else f'<g transform="translate({x} {y}) scale({s})">{word(t, 0, 0, 1, colour)}</g>'


def cjk(x, y, zh, ja, size=13):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{GREY}" font-family="\'PingFang SC\',\'Hiragino Sans\',sans-serif">'
            f'<tspan lang="zh-Hans">{zh}</tspan><tspan dx="14" lang="ja">{ja}</tspan></text>')


def fits(t):
    c = count(t)
    m = max(c.values())
    k = 'S' if m <= 5 else 'M' if m <= 10 else 'L' if m <= 15 else 'more than L'
    used = ', '.join(f'{v} {p}' for p, v in c.items() if v)
    return used, k


# ---------- A. part-built titles: the word is the image, the plain title stays small beside it ----------
W, H = 1280, 560
A = []
A.append(('the wall', 'the title runs off the left edge; the plain title, the chinese and japanese lines sit small at its foot.',
          svg(W, H, big('wall', -60, 330, 26) + text(40, 400, 'the wall', 22, 'body', weight=500) + cjk(40, 426, '作品墙', 'ウォール')
              + text(40, 470, 'made by you. numbered by us. tag @nei.nai.noi', 13)
              + photo(760, 60, 220, 300, '004-terrace.jpg') + photo(1000, 120, 240, 320, '003-pair.jpg'), label='wall')))
A.append(('build', 'one word, cut by the page on two sides. the instruction is one small line.',
          svg(W, H, big('build', 380, 600, 48) + text(40, 60, 'build', 22, 'body', weight=500) + cjk(40, 86, '搭建', '組み立てる')
              + text(40, 130, 'make your own. see what it needs.', 13), label='build')))
A.append(('you, in the one colour', 'the signup. the word in cobalt is the only loud thing on the page.',
          svg(W, H, big('you', 40, 420, 30, LOUD) + text(720, 300, 'get each drop early.', 22, 'body', weight=500)
              + cjk(720, 326, '抢先获取每一季', '新作をいち早く') + f'<rect x="720" y="360" width="380" height="44" fill="none" stroke="{INK}"/>'
              + text(736, 388, 'your email', 13, fill=GREY) + f'<rect x="1100" y="360" width="120" height="44" fill="{INK}"/>'
              + text(1160, 388, 'join', 13, fill=WHITE, anchor='middle'), label='you')))
naiu = svg_parts([('nei', -4.5, 0, 0), ('nei', 4.5, 0, 0), ('nei', -4.5, -9, 1), ('noi', 0, -1.5, 0)])
A.append(('内, built', 'nei in chinese is 内: a frame of three nei, one noi inside with its stem through the top. the frame and the person inside it.',
          svg(W, H, f'<g transform="translate(330 510) scale(42)">{naiu}</g>'
              + vtext(560, 70, '内耐挪', 22, INK, 'body') + vtext(600, 70, 'ネイナイノイ', 22, INK, 'body')
              + text(720, 380, 'what is neinainoi?', 22, 'body', weight=500) + cjk(720, 406, '什么是内耐挪？', 'ネイナイノイとは？')
              + text(720, 450, 'three parts. one limb wide. worn as you build them.', 13), label='nei as 内')))
S5 = 32   # one scale: every part keeps its width and its length
three = (f'<g transform="translate(140 440) scale({S5})">{svg_parts([("nai", 2.5, 0, 0)])}</g>'
         f'<g transform="translate(540 440) scale({S5})">{svg_parts([("nai", 2.5, -5, 2)], [(2.5, -7.5)])}</g>'
         f'<g transform="translate(980 440) scale({S5})">{svg_parts([("nei", -4.5, 0, 0), ("nei", 4.5, 0, 0), ("nei", -4.5, -9, 1), ("noi", 0, -1.5, 0)])}</g>')
A.append(('one part, three scripts', 'drawn at one scale, so every part keeps its width and length. nai standing is n. nai hanging, with a button over it, is the persian ن. three nei and a noi are 内. [ن is a letter study: words in persian are yours to write]',
          svg(W, H, three + text(220, 500, 'n', 13, anchor='middle') + text(620, 500, 'ن  nun', 13, anchor='middle')
              + text(980, 500, '内  nei', 13, anchor='middle'), label='n, nun, nei')))

# ---------- B. one dense field per page, emptiness everywhere else ----------
W, H = 1280, 800
B = []
B.append(('home', 'the lower half is a black mass of words; the film sits in the white above it. the wordmark stays the drawn one.',
          svg(W, H, field(0, 430, W, 370, 9, 3) + photo(40, 40, 300, 360, '001-harness.jpg') + photo(370, 90, 260, 300, '002-column.jpg')
              + vtext(1230, 40, 'wearable architecture.', 13) + seal(560, 300, 170), label='home')))
B.append(('looks', 'the mass is a column on the left. on the right, nothing but the list: name, kit, price.',
          svg(W, H, field(0, 0, 460, H, 7, 5)
              + ''.join(text(560, 200 + i * 64, f'no. 00{i + 1}  {n}', 22, 'body', weight=500) + text(1100, 200 + i * 64, f'kit {k}   [€ ]', 13, anchor='end')
                        for i, (n, k) in enumerate([('harness', 'M'), ('column', 'L'), ('pair', 'M'), ('terrace', 'L')]))
              + photo(560, 480, 200, 260, '001-harness.jpg'), label='looks')))
B.append(('the wall', 'a band of words runs behind the photographs, like the posters that fill the sheet.',
          svg(W, H, field(0, 260, W, 300, 8, 7) + photo(80, 160, 260, 360, '003-pair.jpg') + photo(420, 220, 220, 300, '004-terrace.jpg')
              + photo(720, 140, 240, 380, '002-column.jpg') + photo(1020, 230, 210, 290, '001-harness.jpg')
              + text(80, 640, 'bold   playful   after dark', 22, 'body', weight=500), label='the wall')))
B.append(('drop 01', 'the mass fills the page; one empty block holds the number and the seal.',
          svg(W, H, field(0, 0, W, H, 8, 11) + f'<rect x="360" y="180" width="560" height="440" fill="{WHITE}"/>'
              + text(400, 470, '01', 260, 'disp', LOUD, weight=500, extra='letter-spacing="-12"') + seal(760, 420, 150)
              + text(400, 590, 'collectibles. [drop date]', 13), label='drop 01')))
B.append(('signup, nearly empty', 'the opposite page: one small knot of words in a corner, the rest air.',
          svg(W, H, field(1000, 560, 280, 240, 6, 13) + text(80, 380, 'get each drop early.', 22, 'body', weight=500)
              + f'<rect x="80" y="410" width="380" height="44" fill="none" stroke="{INK}"/>' + text(96, 438, 'your email', 13, fill=GREY), label='signup')))

# ---------- C. write with the parts ----------
W, H = 390, 760
C = []
used, k = fits('nadia')
C.append(('type a name', f'nadia is built as you type, and the count says which kit writes it: {used}. kit {k}.',
          svg(W, H, text(24, 60, 'write', 22, 'body', weight=500) + f'<line x1="24" y1="110" x2="366" y2="110" stroke="{INK}"/>' + text(24, 100, 'nadia', 18, 'body')
              + big('nadia', 24, 380, 7.4) + text(24, 470, used, 13) + text(24, 496, f'fits kit {k}', 13)
              + f'<rect x="24" y="680" width="342" height="48" fill="{INK}"/>' + text(195, 710, 'save it', 13, fill=WHITE, anchor='middle'), label='type a name')))
used, k = fits('yumi')
C.append(('the saved story', 'nine by sixteen, ready to post: the name, the seal, the handle. nothing else.',
          svg(W, H, big('yumi', 50, 420, 11) + seal(230, 470, 130) + text(24, 730, '@nei.nai.noi', 13), label='a saved story')))
C.append(('the name on the photograph', 'the word sits over a look in the one loud colour, like a stamp of who wears it.',
          svg(W, H, photo(0, 0, W, H, '001-harness.jpg') + big('lou', 40, 720, 15, LOUD), label='a name on a photograph')))
lx = 60 + 10.5 * 13 - 2 * 13   # under the l of ali, the o and u centred on it
cross = (big('ali', 60, 260, 13) + big('o', lx, 260 + 11.5 * 13, 13) + big('u', lx, 260 + 18.5 * 13, 13))
C.append(('names that meet', 'ali runs across, lou runs down, japanese style, and they share the l. the way parts join, said with letters.',
          svg(W, H, cross + text(24, 600, 'ali + lou', 13) + text(24, 626, 'one l, shared', 13), label='two names sharing a letter')))
used, k = fits('hana')
C.append(('the weekly word', 'a challenge for the wall: the week has one word. people build it, wear it, tag it.',
          svg(W, H, text(24, 60, 'this week', 13) + big('hana', 24, 300, 8) + text(24, 380, 'build it. wear it. tag @nei.nai.noi', 13)
              + text(24, 406, f'{used}. kit {k}.', 13) + photo(24, 450, 342, 280, '003-pair.jpg'), label='the weekly word')))

# ---------- the kits row on home, and the kit in the shop ----------

def wu(text, xu, yu, s, colour=INK, rtl=False):
    """a word placed in units of w at scale s (word() itself takes outer coordinates)."""
    return word(text, xu * s, yu * s, s, colour, rtl=rtl)


# ---------- B, further: the page is a letter ----------
LETTER = ('dear you. we made three parts. a bar an arch and a fork. they join. what you build you wear. '
          'we number every one. some of you wear it bold. some playful. some after dark. write back.')


def wrap(text, maxw, rtl=False):
    out, cur = [], ''
    for wd in text.split(' '):
        nxt = (cur + ' ' + wd).strip()
        if cur and width(nxt, rtl) > maxw:
            out.append(cur)
            cur = wd
        else:
            cur = nxt
    return out + ([cur] if cur else [])


def rows(lines, x, y, s, step, colour=INK, rtl=False, right=None, hi=None):
    out = []
    for i, ln in enumerate(lines):
        c = LOUD if hi and hi in ln else colour
        lx = (right - width(ln, rtl) * s) if right is not None else x
        out.append(wu(ln, lx / s, (y + i * step * s) / s, s, c, rtl=rtl))
    return ''.join(out)


W, H = 1280, 800
B2 = []
L6 = wrap(LETTER, 150)
B2.append(('the letter', 'the page is a letter from us, written in parts, line by line. the plain words run small in the margin. the seal signs it.',
           svg(W, H, rows(L6, 60, 130, 4.6, 17.5) + seal(1040, 600, 150)
               + ''.join(text(1010, 120 + i * 20, ln, 12) for i, ln in enumerate(__import__('textwrap').wrap(LETTER, 34))),
               label='a letter in parts')))
rnd = random.Random(21)
dense = []
for i in range(14):
    ind = rnd.uniform(0, 60)
    dense.append((ind, wrap(LETTER * 2, rnd.uniform(200, 250))[i % 6]))
B2.append(('the letter, dense', 'the same letter written again and again, line on line, each line its own length, like a hand that does not stop. one line in the loud colour: write back.',
           svg(W, H, ''.join(wu(ln, (30 + ind * 3.4) / 3.4, (70 + k * 52) / 3.4, 3.4, LOUD if k == 9 else INK)
                             for k, (ind, ln) in enumerate(dense[:9] + [(10, 'write back.')] + dense[9:13])), label='a dense letter')))
pers = ['ن ی ن ی ن ی ن ی ن ی ن ی', 'ا ا ا ا ا ا ا ا ا ا ا ا ا ا ا ا ا ا ا', 'س س س س س س س', 'ه ه ه ه ه ه ه ه ه ه ه ه ه ه']
both = ''
lat = wrap(LETTER, 140)
for k in range(8):
    y = 90 + k * 86
    if k % 2 == 0:
        both += wu(lat[k // 2], 40 / 4.2, y / 4.2, 4.2)
    else:
        ln = pers[k // 2]
        both += wu(ln, (1240 - width(ln, True) * 4.2) / 4.2, y / 4.2, 4.2, rtl=True)
B2.append(('two hands', 'english lines from the left, persian lines from the right, taking turns like two people writing to each other. [the persian lines repeat single letters: joined words are yours to write]',
           svg(W, H, both, label='english and persian lines in turn')))


def around(text, x0, y0, x1, s, step, hole, n):
    """Lines that run round a photograph: a line that meets the hole breaks and goes on after it."""
    words, k, out = (text + ' ') * 6, 0, []
    stream = words.split(' ')
    hx0, hy0, hx1, hy1 = hole
    for r in range(n):
        y = y0 + r * step * s
        segs = [(x0, x1)] if not (hy0 - 6 * s < y < hy1 + 10 * s) else [(x0, hx0 - 20), (hx1 + 20, x1)]
        for a, b in segs:
            cur = ''
            while k < len(stream):
                nxt = (cur + ' ' + stream[k]).strip()
                if width(nxt) * s > b - a:
                    break
                cur, k = nxt, k + 1
            if cur:
                out.append(wu(cur, a / s, y / s, s))
    return ''.join(out)


hole = (470, 150, 810, 640)
B2.append(('the letter round the body', 'the words run round the photograph and close in on it, the way a garment closes round the body.',
           svg(W, H, around(LETTER, 40, 70, 1240, 3.6, 13, hole, 16) + photo(hole[0], hole[1], hole[2] - hole[0], hole[3] - hole[1], '002-column.jpg'),
               label='words around a photograph')))
B2.append(('write back', 'the signup is the end of the letter. as you type your name, it is written in parts below the line.',
           svg(W, H, rows(['write back.'], 80, 260, 9, 0) + f'<rect x="80" y="380" width="460" height="48" fill="none" stroke="{INK}"/>'
               + text(96, 410, 'lou', 15, 'body') + f'<rect x="540" y="380" width="120" height="48" fill="{INK}"/>' + text(600, 410, 'send', 13, fill=WHITE, anchor='middle')
               + wu('lou', 80 / 9, 600 / 9, 9, LOUD) + seal(1020, 560, 170), label='write back')))

# ---------- persian calligraphy, built: one letter, over and over ----------
W, H = 1280, 800
E = []
s = 7
nun = ''
for col, x in enumerate([180, 330, 620, 770]):
    for r in range(11):
        nun += wu('ن', x / s, (70 + r * 9.2 * s + (col % 2) * 4.6 * s) / s, s, rtl=True)
alef_col = ''.join(svg_parts([('nei', 66, -9 * k + 115, 0) for k in range(14)]) for _ in [0])
E.append(('ن, stacked', 'nun on nun down the page, the columns half a letter out of step; one long alef of nei, end to end, runs between them.',
          svg(W, H, nun + f'<g transform="scale({s})">{svg_parts([("nei", 1010 / s, 800 / s - 9 * k, 0) for k in range(13)])}</g>', label='nun stacked')))
rnd = random.Random(5)
hang = ''
s = 3.2
line = 'ابپتثجچحخدذرزژسشصضطظعغفقکگلمنوهی'
hang += wu(line, (1240 - width(line, True) * s) / s, 120 / s, s, rtl=True)
hp = []
for k in range(60):
    x = rnd.uniform(1240 - width(line, True) * s, 1240) / s
    n = rnd.choice([1, 1, 2, 3, 4, 6, 8, 12, 16])
    hp += [('nei', x, 126 / s + 9 * (j + 1), 0) for j in range(n)]
hang += f'<g transform="scale({s})">{svg_parts(hp)}</g>'
E.append(('the alphabet, hanging', 'the thirty two letters in one line, and nei hanging from it, one to sixteen long, like threads from a hem.',
          svg(W, H, hang, label='letters with hanging lines')))
s = 4.4
rib = ''
for r in range(13):
    off = (r % 2) * 2
    teeth = [('nai', (30 / s) + off + 4 * k, (70 + r * 55) / s, 2) for k in range(int((1220 / s) / 4))]
    rib += f'<g transform="scale({s})">{svg_parts(teeth, [(30 / s + off + 2 + 4 * k, (70 + r * 55) / s - 2) for k in range(0, 70, 7)] if r % 3 == 1 else [])}</g>'
E.append(('س, a rib', 'the teeth of sin, repeated without end. row on row they become a rib knit; every third row carries the dots of shin.',
          svg(W, H, rib, label='sin teeth as rib')))
s = 4.8
waves = ''
from script import PERSIAN as _P
ye_parts, ye_dots = _P['ی'][0], _P['ی'][2]
for r in range(11):
    pp, dd = [], []
    for k in range(40):
        ox = (10 - (r % 2) * 3.5) + k * 6.5          # each ye starts inside the last one's swing
        pp += [(p, ox + x, y, q) for p, x, y, q in ye_parts]
        dd += [(ox + x, y) for x, y in ye_dots]
    waves += f'<g transform="translate(0 {70 + r * 66}) scale({s})">{svg_parts(pp, dd, LOUD if r == 6 else INK)}</g>'
E.append(('ی, waves', 'ye after ye, each swing laid on the last, the page moving like water. one row in the loud colour.',
          svg(W, H, waves, label='ye waves')))
rnd = random.Random(8)
s = 4
loops = []
for k in range(900):
    x, y = rnd.uniform(-60, 60), rnd.uniform(-60, 60)
    if x * x + y * y < 55 * 55:
        r = rnd.choice([0, 1])
        loops += [('nai', 640 / s + x, 400 / s + y, r), ('nai', 640 / s + x, 400 / s + y, r + 2)]
E.append(('ه, a knot', 'he is a loop. hundreds of them, standing and lying, packed into one round knot.',
          svg(W, H, f'<g transform="scale({s})">{svg_parts(loops)}</g>', label='a knot of loops')))
s = 7
col = ''.join(wu('ع', 300 / s, (60 + 10.5 * s * r + 10 * s) / s, s, rtl=True) for r in range(7))
nei_c = ''.join(f'<g transform="translate(640 {120 + r * 12 * s}) scale({s})">{svg_parts([("nei", -4.5, 0, 0), ("nei", 4.5, 0, 0), ("nei", -4.5, -9, 1), ("noi", 0, -1.5, 0)])}</g>' for r in range(6))
lat_c = ''.join(wu(ch, 960 / s, (130 + r * 14 * s) / s, s) for r, ch in enumerate('nainoi'))
E.append(('three scripts, three columns', 'ain stacked, 内 stacked, and nai noi read downwards: persian, chinese and english, each a column, each made of the same three parts.',
          svg(W, H, col + nei_c + lat_c, label='three columns')))

def persian_chart():
    s, out, x, y = 5.6, [], 1240, 110
    for ch, (ps, wd, dd) in PERSIAN.items():
        if x - wd * s < 40:
            x, y = 1240, y + 150
        out.append(wu(ch, (x - wd * s) / s, y / s, s, rtl=True) + text(x - wd * s / 2, y + 66, ch, 15, 'body', GREY, 'middle'))
        x -= wd * s + 44
    return svg(1280, y + 110, ''.join(out), label='the persian alphabet')


def group(letter, title, intro, items, cls):
    figs = ''.join(f'<figure class="{cls}"><div class="art">{s}</div><figcaption><b>{letter}{i + 1}</b> {e(n)}. <span>{e(d)}</span></figcaption></figure>'
                   for i, (n, d, s) in enumerate(items))
    return f'<section><h2>{letter}. {title}</h2><p class="intro">{intro}</p><div class="grid {cls}">{figs}</div></section>'


page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>neinainoi sketch board</title><style>
@font-face{{font-family:"Unbounded";font-weight:200 900;src:url(fonts/Unbounded.woff2) format("woff2")}}
@font-face{{font-family:"Geist";font-weight:100 900;src:url(fonts/Geist.woff2) format("woff2")}}
@font-face{{font-family:"Geist Mono";font-weight:100 900;src:url(fonts/GeistMono.woff2) format("woff2")}}
body{{margin:0;background:{WHITE};color:{INK};font:400 16px/1.45 Geist,sans-serif;padding:40px clamp(16px,3vw,40px) 120px}}
h1{{font:500 clamp(44px,7vw,110px)/.9 Unbounded;letter-spacing:-.04em;margin:0 0 12px}}
h2{{font:500 clamp(28px,3.4vw,48px)/1 Unbounded;letter-spacing:-.03em;margin:96px 0 10px}}
.lead,.intro{{max-width:62ch;margin:0 0 24px}}
.grid{{display:grid;gap:28px 20px}}
.grid.wide{{grid-template-columns:1fr}}
.grid.page{{grid-template-columns:repeat(auto-fill,minmax(min(100%,520px),1fr))}}
.grid.phone{{grid-template-columns:repeat(auto-fill,minmax(200px,1fr))}}
figure{{margin:0}}.art svg{{display:block;width:100%;height:auto;border:1px solid {CHROME}}}
figcaption{{font:400 13px/1.45 "Geist Mono";margin-top:8px;max-width:80ch}}figcaption span{{color:{GREY}}}
.note{{font:400 13px/1.45 "Geist Mono";color:{GREY};max-width:80ch}}
.mock{{border:1px solid {CHROME};padding:40px clamp(16px,3vw,40px);background:{WHITE}}}
.mbig{{font:500 clamp(40px,5.4vw,80px)/.95 Unbounded;letter-spacing:-.03em;margin:0}}
.mcjk{{color:{GREY};font-size:15px;margin:8px 0 32px}}
.krow{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid {INK}}}
.kr{{display:grid;grid-template-rows:auto 1fr auto;gap:10px;padding:18px 20px 22px 0;border-bottom:1px solid {INK};min-height:150px}}
.kr+.kr{{padding-left:20px;border-left:1px solid {CHROME}}}
.kn{{font:500 32px/1 Geist}}.kd{{font-size:17px}}.kp{{font:400 14px/1 "Geist Mono"}}
.mmono{{font:400 13px "Geist Mono";margin:20px 0 0}}.mmono a{{text-decoration:underline}}
@media (max-width:700px){{.krow{{grid-template-columns:1fr}}.kr+.kr{{padding-left:0;border-left:0}}.kr{{min-height:0}}}}
.tabs{{display:flex;gap:28px;margin:24px 0 20px}}.tabs b{{font:500 32px/1 Geist;color:{CHROME};padding-bottom:6px;border-bottom:5px solid transparent}}.tabs b.on{{color:{INK};border-color:{LOUD}}}
.sk2{{display:grid;grid-template-columns:minmax(0,2fr) minmax(220px,1fr);gap:24px}}
.brd{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;border:1px solid {INK};padding:16px}}
.brd img{{width:100%;aspect-ratio:3/4;object-fit:cover;display:block}}.brd figcaption{{font:400 12px "Geist Mono"}}
.inf ul{{list-style:none;padding:0;margin:20px 0;border-top:1px solid {CHROME}}}.inf li{{display:flex;justify-content:space-between;height:40px;align-items:center;border-bottom:1px solid {CHROME};font:400 14px "Geist Mono"}}
.buy{{display:flex;gap:16px;align-items:center;font:400 14px "Geist Mono"}}.btn{{background:{INK};color:{WHITE};padding:12px 16px}}
@media (max-width:700px){{.sk2{{grid-template-columns:1fr}}}}
</style></head><body>
<nav style="font:400 13px 'Geist Mono';margin:0 0 28px">the script · <a href="world.html" style="color:inherit">world</a></nav>
<h1>sketch board</h1>
<p class="lead">a script made of the three parts. every letter here is nei, nai or noi, one limb wide, from the real outlines, at quarter turns; v, x, z and a few persian strokes take an eighth turn. m and w share a leg because the legs are 4w apart. the bar that runs out of a and e is the persian keshide. the dots are the buttons. it lives in the image layer only: titles, fields, things people make. prices, kits and the menu stay plain.</p>
<figure><div class="art">{svg(1280, 520, big('abcdefghijklm', 40, 150, 7.6) + big('nopqrstuvwxyz', 40, 300, 7.6) + big('write back.', 40, 450, 7.6), label='the latin alphabet')}</div><figcaption><b>the latin alphabet</b>, all twenty six. <span>o is tall: an arch over a bowl.</span></figcaption></figure>
<figure style="margin-top:28px"><div class="art">{persian_chart()}</div><figcaption><b>the persian alphabet</b>, all thirty two, isolated forms. <span>your corrections are in: sin, shin, sad and zad have a nei on the line joining the teeth or the loop to the bowl; mim is one piece, its tail dropping from the loop; ta and za have the stem at the far left tip. vav is mim mirrored, below with the alternate that leans back like a 9. [joined forms are yours to correct]</span></figcaption></figure>
<figure style="margin-top:28px"><div class="art">{svg(1280, 300, wu('و', 380 / 7, 170 / 7, 7, rtl=True) + text(420, 270, 'و  mim mirrored', 13, anchor='middle') + f'<g transform="translate(760 170) scale(7)">{svg_parts(P_VAV2)}</g>' + text(800, 270, 'و  leaning back, like a 9', 13, anchor='middle'), label='two forms of vav')}</div><figcaption><b>vav, two ways.</b> <span>which one?</span></figcaption></figure>
{group('A', 'the word is the title', 'one built word per section, large, cut by the page. the plain title sits small beside it, so it is still read in a second.', A, 'wide')}
{group('B', 'dense and empty', 'each page gets one black mass of words, like the tehran posters that fill the sheet. everything else is japanese air.', B, 'page')}
{group('B', 'further: the page is a letter', 'the mass is not random words any more. it is a letter from us to the person reading, and it is meant to be read.', B2, 'page').replace('<b>B', '<b>B').replace('>B1<', '>B6<').replace('>B2<', '>B7<').replace('>B3<', '>B8<').replace('>B4<', '>B9<').replace('>B5<', '>B10<')}
{group('P', 'persian calligraphy, built', 'one letter repeated over and over, the way the posters you sent repeat a single stroke until it becomes a texture.', E, 'page')}
</body></html>'''
(HERE / 'index.html').write_text(page)
print('written', len(page))
