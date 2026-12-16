"""Writes the private preview pages from data.json. Run: python3 app/build.py

Every page is static HTML, so the site and the index work without JavaScript.
app.js adds the bag, filters and switchers; field.js is the builder.
"""
import html
import json
import pathlib

HERE = pathlib.Path(__file__).parent
DATA = json.loads((HERE / 'data.json').read_text())
WORDMARK = (HERE / 'wordmark.svg').read_text().strip()
e = html.escape

# The three parts as centrelines, drawn one limb (w) wide: units of w, origin at the foot centre, y up negative.
# Heights, curves and button rows measured from the founder's final drawing (29 Nov 2026). The leg spread of
# nai and noi follows her rule: legs 4w apart, the distance from button 1 to button 3 on nei, so the legs
# snap on every second button. (Her screenshot showed 3.33w; the rule wins.) The PDF replaces these.
PARTS = {
    'nei': 'M0 0V-9',
    'nai': 'M-2 0V-0.9A2 3.6 0 0 1 2 -0.9V0',
    'noi': 'M-2 0C-2.000 -0.121 -2.005 -0.502 -2.000 -0.727C-1.995 -0.952 -1.985 -1.143 -1.968 -1.351C-1.951 -1.558 -1.927 -1.766 -1.898 -1.974C-1.869 -2.182 -1.840 -2.390 -1.796 -2.597C-1.751 -2.805 -1.694 -3.013 -1.631 -3.221C-1.568 -3.429 -1.504 -3.636 -1.419 -3.844C-1.335 -4.052 -1.221 -4.260 -1.121 -4.468C-1.022 -4.675 -0.919 -4.883 -0.823 -5.091C-0.728 -5.299 -0.633 -5.506 -0.548 -5.714C-0.462 -5.922 -0.375 -6.130 -0.311 -6.338C-0.247 -6.545 -0.208 -6.753 -0.164 -6.961C-0.120 -7.169 -0.071 -7.377 -0.047 -7.584C-0.022 -7.792 -0.023 -8.039 -0.015 -8.208C-0.007 -8.377 -0.003 -8.468 0.000 -8.600C0.003 -8.732 0.000 -8.933 0.000 -9.000M2 0C2.000 -0.121 2.005 -0.502 2.000 -0.727C1.995 -0.952 1.985 -1.143 1.968 -1.351C1.951 -1.558 1.927 -1.766 1.898 -1.974C1.869 -2.182 1.840 -2.390 1.796 -2.597C1.751 -2.805 1.694 -3.013 1.631 -3.221C1.568 -3.429 1.504 -3.636 1.419 -3.844C1.335 -4.052 1.221 -4.260 1.121 -4.468C1.022 -4.675 0.919 -4.883 0.823 -5.091C0.728 -5.299 0.633 -5.506 0.548 -5.714C0.462 -5.922 0.375 -6.130 0.311 -6.338C0.247 -6.545 0.208 -6.753 0.164 -6.961C0.120 -7.169 0.071 -7.377 0.047 -7.584C0.022 -7.792 0.023 -8.039 0.015 -8.208C0.007 -8.377 0.003 -8.468 0.000 -8.600C-0.003 -8.732 0.000 -8.933 0.000 -9.000',
}

# Buttons: w/2 above the floor, then every 2w: the same rows on every part.
BUTTONS = {
    'nei': [(0, -0.5), (0, -2.5), (0, -4.5), (0, -6.5), (0, -8.5)],
    'nai': [(-2, -0.5), (-1.77, -2.5), (0, -4.5), (1.77, -2.5), (2, -0.5)],
    'noi': [(-2, -0.5), (-1.83, -2.5), (-1.12, -4.5), (0, -6.5), (0, -8.5), (1.12, -4.5), (1.83, -2.5), (2, -0.5)],
}

# Suggested builds: (part, x, y, rotation) with the part's foot centre at x, y. Rotations in 90 degree steps,
# so every drawing opens in the field. Where parts meet, their buttons sit on the same rows.
DRAWINGS = {
    'collar': ('-9 -7 18 9', [('nai', -6, 0, 0), ('nai', -2, -1, 180), ('nai', 2, 0, 0), ('nai', 6, -1, 180)]),
    'cuff': ('-3.5 -14 7 15', [('nei', -2, 0, 0), ('nei', 2, 0, 0), ('nai', 0, -8, 0)]),
    'headpiece': ('-7 -6 14 7', [('nai', -4, 0, 0), ('nai', 0, 0, 0), ('nai', 4, 0, 0)]),
    'harness': ('-5.5 -14 11 15', [('nai', 0, -8, 0), ('nei', -4.5, -8.5, 90), ('noi', 0, 0, 0)]),
    'skirt': ('-5.5 -14 11 15', [('nai', -2, -8, 0), ('nai', 2, -8, 0), ('nei', -4, 0, 0), ('nei', 0, 0, 0), ('nei', 4, 0, 0)]),
    'column': ('-3.5 -14 7 15', [('nai', 0, 0, 0), ('nai', 0, -2, 0), ('nai', 0, -4, 0), ('nai', 0, -6, 0), ('nai', 0, -8, 0)]),
    'structure': ('-5.5 -15 11 16', [('noi', -2, 0, 0), ('noi', 2, 0, 0), ('nei', -4.5, -8.5, 90), ('nai', 0, -8, 0)]),
}

NAV = [('home', 'index.html'), ('shop', 'shop.html'), ('collectibles', 'collectibles.html'), ('the wall', 'wall.html'), ('bag', 'bag.html')]

# Secondary lines for an Asia-first audience. To be checked by native speakers before launch.
CJK = {
    'descriptor': ('可穿戴建筑', '着る建築'),
    'what': ('什么是内耐挪？', 'ネイナイノイとは？'),  # the name: 内耐挪 nèi nài nuó (inside, lasting, moved), ネイナイノイ in katakana
    'which': ('你是哪一个？', 'あなたはどれ？'),
    'build': ('搭一个', '組んでみて'),
    'looks': ('造型', 'ルック'),
    'knitted': ('一体织成', 'ひとつながりに編む'),
    'kits': ('套装', 'キット'),
    'wall': ('作品墙', 'ウォール'),
    'collectibles': ('收藏品', 'コレクティブル'),
    'drop': ('抢先收到每次发售', '新作をいち早く'),
    'shop': ('商店', 'ショップ'),
    'bag': ('购物袋', 'バッグ'),
    'index': ('目录', '目次'),
}
# The rule: every page title and every home section title carries its chinese and japanese line directly
# beneath it. Body text, buttons, product names, captions and small subheads stay english only.


def cjk(key, cls='cjk'):
    zh, ja = CJK[key]
    return f'<span class="{cls}"><span lang="zh-Hans">{zh}</span><span lang="ja">{ja}</span></span>'


# --- builds as codes, the same format as field.js (letter, quarter turns, x, y on a half-unit grid)
LETTER = {'nei': 'i', 'nai': 'u', 'noi': 'y'}


def b36(n):
    digits = '0123456789abcdefghijklmnopqrstuvwxyz'
    n = int(round(n * 60)) + 23328
    return digits[n // 1296] + digits[n // 36 % 36] + digits[n % 36]


def build_code(name):
    """The share code of a drawing: per part a letter, quarter turns, then x and y (field.js reads the same)."""
    _, items = DRAWINGS[name]
    return 'b-' + ''.join(f'{LETTER[p]}{(r // 90) % 4}{b36(x)}{b36(y)}' for p, x, y, r in items)


def drawing(name):
    box, items = DRAWINGS[name]
    paths = ''.join(
        f'<path class="part" transform="translate({x} {y}) rotate({r})" d="{PARTS[p]}"/>'
        for p, x, y, r in items)
    return f'<svg viewBox="{box}" data-fit role="img" aria-label="a possible {e(name)}">{paths}</svg>'


def page(file, title, body, cls='cobalt', current='', field=False):
    nav = ''.join(
        f'<a href="{href}"{" aria-current=page" if label == current else ""}>{label}{" <span data-bag>0</span>" if label == "bag" else ""}</a>'
        for label, href in NAV)
    scripts = '<script src="app.js" defer></script>'
    if field:
        scripts = f'<script>window.NNN_PARTS={json.dumps(PARTS)};window.NNN_BUTTONS={json.dumps(BUTTONS)}</script><script src="field.js" defer></script>' + scripts
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{e(title)}</title>
<meta name="theme-color" content="#EEF0F2">
<link rel="icon" href="favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="site.css">
</head>
<body class="{cls}" id="top">
<header class="bar">
  <a class="home" href="index.html" aria-label="neinainoi home">{WORDMARK.replace('class="name" ', '')}</a>
  <nav aria-label="main">{nav}</nav>
</header>
{body}
<footer class="foot">
  <a href="all.html">index</a><a href="all.html#shipping">shipping</a><a href="all.html#contact">contact</a>
  <a href="https://www.instagram.com/nei.nai.noi/">instagram</a><a href="all.html#tiktok">[tiktok]</a><a href="all.html#xiaohongshu">[xiaohongshu]</a><a href="all.html#legal">[legal]</a>
  <a class="preview" href="guide.html">private preview. guide</a>
</footer>
<a class="totop" href="#top" aria-label="back to the top" hidden><img src="img/seal-ink.svg" alt=""></a>
{scripts}
</body>
</html>
'''
    (HERE / file).write_text(out)


def signup():
    return '''<form class="signup" action="/api/subscribe" method="post">
      <label class="hide" for="email">email</label>
      <input id="email" type="email" name="email" placeholder="email" autocomplete="email" required>
      <input class="hide" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn" type="submit">join</button>
    </form>
    <p class="mono done" role="status" hidden></p>'''


# the three parts with their letters: nei I, nai U, noi Y. drawn the way they stand (founder's call)
GLYPH = {
    # every box ends at the floor (y=0), so the three stand on one line
    'nei': ('I', '-0.6 -9.1 1.2 9.1'),
    'nai': ('U', '-2.6 -5.2 5.2 5.2'),
    'noi': ('Y', '-2.6 -9.1 5.2 9.1'),
}


def glyph(part, cls='glyph'):
    letter, box = GLYPH[part]
    x, y, w, h = map(float, box.split())
    # sized in units of w (--u), so every part is drawn at the same scale
    return (f'<svg class="{cls}" viewBox="{box}" style="width:calc({w} * var(--u));height:calc({h} * var(--u))" role="img" aria-label="{part}, {letter}">'
            f'<path class="part" d="{PARTS[part]}"/></svg>')


# small icons for the field's tools, drawn for this site in the same line weight
ICONS = {
    'turn': '<path d="M18.5 12a6.5 6.5 0 1 1-1.9-4.6"/><path d="M18.5 4.5v3.5H15"/>',
    'remove': '<path d="M6 12h12"/>',
    'clear': '<path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/>',
    'photo': '<path d="M4 8h3.5l1.8-2.5h5.4L16.5 8H20v10.5H4z"/><circle cx="12" cy="13" r="3.2"/>',
    'nophoto': '<path d="M4 8h3.5l1.8-2.5h5.4L16.5 8H20v10.5H4z"/><path d="M5 19.5L19 5"/>',
    'save': '<path d="M12 4.5v10M7.5 10.5l4.5 4.5 4.5-4.5M5 19.5h14"/>',
    'print': '<path d="M7.5 9V4.5h9V9M7.5 16.5H4.5V9h15v7.5h-3"/><path d="M7.5 13.5h9v6h-9z"/>',
    'link': '<path d="M10.5 13.5a3.5 3.5 0 0 0 5 0l3-3a3.5 3.5 0 0 0-5-5l-1 1"/><path d="M13.5 10.5a3.5 3.5 0 0 0-5 0l-3 3a3.5 3.5 0 0 0 5 5l1-1"/>',
}


def icon(name, label, attr='', tag='button'):
    svg = f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'
    kind = ' type="button"' if tag == 'button' else ''
    return f'<{tag} class="ico" {attr}{kind} title="{label}" aria-label="{label}">{svg}<span class="tip">{label}</span></{tag}>'


def field(start='', home=False):
    """The builder. On the home page it does not write to the address; on build.html it does, for shared links."""
    pid = 'photo-' + ('h' if home else 'b')
    parts = ''.join(f'<button class="pt" type="button" data-addpart="{p}" aria-label="add a {p}">{glyph(p, "glyph sm")}<span class="pt-name">{p}</span><b data-out="{p}">0</b></button>' for p in GLYPH)
    tools = (icon('turn', 'turn', 'data-turn') + icon('remove', 'remove', 'data-remove') + icon('clear', 'clear', 'data-clear') +
             icon('photo', 'your photo', f'for="{pid}"', 'label') + icon('nophoto', 'no photo', 'data-photo-off hidden') +
             icon('save', 'save image', 'data-save') + icon('print', 'print', 'data-print') + icon('link', 'copy link', 'data-copy'))
    kits = ','.join(f'{k["name"]}:{k["count"]}' for k in DATA['kits'])
    adjust = ('<div class="adjust" data-adjust hidden>'
              '<label><span>piece</span><input type="range" data-piece-size min="0.3" max="1.6" step="0.01" value="1" aria-label="size of the piece"></label>'
              '<label><span>photo</span><input type="range" data-photo-size min="0.5" max="3" step="0.01" value="1" aria-label="size of your photo"></label></div>')
    return (f'<div class="field" data-field{" data-nohash" if home else ""} data-start="{start}" data-kits="{kits}">'
            f'<div class="field-in"><div class="field-stage"><input type="file" accept="image/*" data-photo-in class="hide" id="{pid}"></div>'
            f'<div class="field-side"><div class="field-parts">{parts}</div>'
            f'<p class="mono kitneed" data-out="kit">you need {kit_name(DATA["kits"][0])}</p>'
            f'<div class="field-low"><div class="tools" role="toolbar" aria-label="tools">{tools}</div>{adjust}</div></div></div></div>')


LOOK_BUILD = {'harness': 'harness', 'column': 'column', 'pair': 'skirt', 'terrace': 'structure'}


def look_url(l):
    return f'look-{l["no"]}.html'


def kit_of(size):
    return next(k for k in DATA['kits'] if k['size'] == size)


def kit_name(k):
    return f"kit {k['name']}"


def look_card(l):
    return (f'<a class="look" href="{look_url(l)}"><div class="frame"><img src="{l["img"]}" alt="{e(l["alt"])}" loading="lazy"></div>'
            f'<div class="cap"><span>no. {l["no"]} {e(l["name"])}</span><span>{kit_name(kit_of(l["kit"]))}</span></div></a>')


def kit_book(k):
    # a photograph and a drawing of the same thing are one frame, in two halves, with one name
    groups = {}
    for item in k['becomes']:
        g = groups.setdefault(item[2] if item[0] == 'shot' else item[1], {})
        g['shot' if item[0] == 'shot' else 'draw'] = item[1]
    items = []
    for name, g in groups.items():
        halves = ''
        if 'shot' in g:
            halves += f'<div class="half"><img src="{g["shot"]}" alt="a look from kit {k["size"]}, {e(name)}" loading="lazy"></div>'
        if 'draw' in g:
            halves += f'<div class="half draw">{drawing(g["draw"])}</div>'
        code = build_code(g['draw']) if 'draw' in g else None
        href = f'build.html#{code}' if code else f'shop.html#kit-{k["size"]}'
        pair = ' pair' if len(g) == 2 else ''
        items.append(f'<a class="bk{pair}" href="{href}"><div class="frame">{halves}</div><span class="mono">{e(name)}</span></a>')
    items.append('<a class="bk you" href="build.html"><div class="frame"><span>+ yours</span></div><span class="mono">build it</span></a>')
    return f'<div class="kc-book" aria-label="what {kit_name(k)} becomes">{"".join(items)}</div>'


def kit_compare(k):
    s = k['size']
    return (f'<article class="kc {s}">'
            f'<a class="kc-head" href="shop.html#kit-{s}"><span class="letter">{kit_name(k)}</span><span class="mono">{e(k["says"].split(". ", 1)[1])}</span></a>'
            f'{kit_book(k)}'
            f'<div class="kc-foot"><span class="mono">{k["count"] * 3} parts</span><span class="mono">{e(k["price"])}</span></div></article>')


def c_url(c):
    return f'{c["no"].replace(" ", "")}.html'


def collectible(c):
    """A collectible on the home page and the collectibles page: who made what, how many are left."""
    return (f'<a class="cb {c["size"]}" href="{c_url(c)}"><div class="frame"><img src="img/seal-ink.svg" alt=""></div>'
            f'<figcaption><span>{e(c["no"])}</span><span>{e(c["by"])}</span><span>{e(c["what"])}</span>'
            f'<span class="row"><span>{e(c["left"])}</span><span>{e(c["price"])}</span></span></figcaption></a>')


YOU = '<a class="cb you" href="mailto:hello@neinainoi.com"><span class="big">+ you</span><span class="mono">make one with us. hello@neinainoi.com</span></a>'

L, K = DATA['looks'], DATA['kits']
CH, DROP = DATA['challenge'], DATA['drop']
NAME = WORDMARK.replace('class="name" ', '')

HERO = f'''<section class="hero" aria-label="neinainoi looks">
  <div class="ph p1"><img src="{L[0]["img"]}" alt="{e(L[0]["alt"])}"></div>
  <div class="ph p2"><video autoplay muted loop playsinline poster="media/series-001-poster.jpg" aria-label="black and white film. two people at a railing in neinainoi looks while others walk past."><source src="media/series-001.mp4" type="video/mp4"><source src="media/series-001.webm" type="video/webm"></video></div>
  <div class="ph p3"><img src="{L[1]["img"]}" alt="{e(L[1]["alt"])}"></div>
  <div class="ph p4"><img src="{L[2]["img"]}" alt="{e(L[2]["alt"])}"></div>
  {glyph("noi", "creature c1")}
  <img class="seal" src="img/seal-red.png" alt="">
  <div class="name">{NAME}</div>
  <p class="vline">wearable architecture.</p>
  {cjk("descriptor", "cjk vline2")}
</section>'''

TRIO = ''.join(
    f'<figure>{glyph(p, "glyph xl")}<figcaption><span class="big">{p}</span></figcaption></figure>' for p in GLYPH)


def wall_item(x, big=False):
    code = build_code(x['build']) if x.get('build') else None
    recipe = f'<a class="mono recipe" href="build.html#{code}">open the build</a>' if code else ''
    by = f'  {e(x["by"])}' if big else ''
    return (f'<figure data-way="{e(x["way"]).replace(" ", "-")}"><img src="{x["img"]}" alt="a look made by someone else, {x["no"]}" loading="lazy">'
            f'<figcaption>no. {x["no"]}{by}</figcaption>{recipe if big else ""}</figure>')


def way_img(w):
    return next(x for x in DATA['wall'] if x['way'] == w)


WAYS = ''.join(f'<li><button type="button" class="way" data-way-pick="{e(w).replace(" ", "-")}" data-img="{way_img(w)["img"]}" data-no="{way_img(w)["no"]}" aria-pressed="{"true" if i == 0 else "false"}">{e(w)}</button></li>'
               for i, (w, _) in enumerate(DATA['ways']))
W0 = DATA['ways'][0][0]
WAY_PHOTO = (f'<a class="way-photo" href="wall.html#{e(W0).replace(" ", "-")}" data-way-photo><img src="{way_img(W0)["img"]}" alt="a look, worn {e(W0)}" loading="lazy">'
             f'<span class="mono">no. {way_img(W0)["no"]}, {e(W0)}</span></a>')
HARNESS = build_code('harness')

# home: the project first, the shop as its end. each section has its own composition.
page('index.html', 'neinainoi', f'''
<main>
{HERO}

<section class="sec parts3" aria-label="what is neinainoi">
  <h2 class="big">what is neinainoi?</h2>{cjk("what")}
  <p class="lead">three soft parts. join them on your body, over your clothes or on skin. take it apart. build it again.</p>
  <div class="trio">{TRIO}</div>
</section>

<section class="sec">
  <h2 class="big">looks</h2>{cjk("looks")}
  <div class="looks" style="margin-top:24px">{"".join(look_card(l) for l in L)}</div>
  <p class="mono" style="margin-top:16px"><a href="shop.html">all looks</a></p>
</section>

<section class="sec made">
  <div class="made-in">
    <div class="frame"><span class="mono">[knitting footage: a part leaving the machine, flat, then snapped on a body]</span></div>
    <div><p class="num">[process name]</p><h2 class="big">knitted whole.</h2>{cjk("knitted")}
      <p class="mono">each part comes off the machine in one piece. no cutting, no sewing. <span class="confirm">[to confirm before launch]</span></p>
      <p class="mono">every part is numbered.</p></div>
  </div>
</section>

<section class="sec">
  <h2 class="big">kits</h2>{cjk("kits")}
  <div class="compare">{"".join(kit_compare(k) for k in K)}</div>
</section>

<section class="sec worlds-sec">
  <div class="way-text"><h2 class="big">which one are you?</h2>{cjk("which")}
  <p class="lead">the same look, worn by different people, says different things. <a href="wall.html">see how people wear it</a></p>
  <ul class="ways" role="group" aria-label="ways of wearing it">{WAYS}</ul></div>
  {WAY_PHOTO}
</section>

<section class="sec wall-sec">
  <h2 class="big">the wall</h2>{cjk("wall")}
  <p class="mono" style="margin:12px 0 24px">made by you. numbered by us. tag @nei.nai.noi. <a href="wall.html">see the wall</a></p>
  <div class="wall">{"".join(wall_item(x) for x in DATA["wall"])}</div>
  <div class="challenge"><span class="mono">this week</span><p class="big">{e(CH["title"])}</p><span class="mono">{e(CH["tag"])}  until {e(CH["until"])}</span></div>
</section>

<section class="sec play" id="build-one">
  <div class="play-text"><h2 class="big">build one.</h2>{cjk("build")}
    <p class="mono">drag the parts. tap twice to turn.</p></div>
  {field(start=HARNESS, home=True)}
</section>

<section class="sec drop-sec">
  <div class="drop-num"><span class="mono">drop</span><span class="num-huge">{e(DROP["no"])}</span><span class="mono">{e(DROP["date"])}</span></div>
  <div><h2 class="big">collectibles</h2>{cjk("collectibles")}<p class="mono" style="margin:12px 0 24px"><a href="collectibles.html">all collectibles</a></p>
  <div class="collabs">{"".join(collectible(c) for c in DATA["collectibles"][:3])}</div></div>
</section>

<section class="sec join-sec">
  <h2 class="big">get each drop early.</h2>{cjk("drop")}<div style="margin-top:20px">{signup()}</div>
</section>
</main>''', cls='cobalt', current='home', field=True)

# look pages: everything about one look
for l in L:
    bname = LOOK_BUILD.get(l['name'])
    code = build_code(bname) if bname else None
    draw = f'<div class="pd-draw">{drawing(bname)}</div>' if bname else '<div class="pd-draw empty mono">[drawing of this build]</div>'
    open_build = f'<a class="btn ghost" href="build.html#{code}">build it</a>' if code else ''
    kit = kit_of(l['kit'])
    rows = ''.join(f'<li>{glyph(p, "glyph sm")}<span>{p}</span><span class="n">[_]</span></li>' for p in GLYPH)
    page(look_url(l), f'no. {l["no"]} {l["name"]}, neinainoi', f'''
<main class="pd">
  <section class="pd-gallery" aria-label="photographs">
    <div class="pd-main"><img src="{l["img"]}" alt="{e(l["alt"])}"></div>
    <div class="pd-more"><div class="ph mono">[photo 2]</div><div class="ph mono">[photo 3]</div><div class="ph mono">[film]</div></div>
  </section>
  <section class="pd-info">
    <p class="mono">no. {l["no"]}</p>
    <h1 class="huge">{e(l["name"])}</h1>
    <p class="mono">made from <a href="shop.html#kit-{kit["size"]}">{kit_name(kit)}</a></p>
    <div class="pd-buy"><span class="price">{e(kit["price"])}</span><button class="btn" data-add="{kit_name(kit)}">add {kit_name(kit)} to bag</button></div>
    <p class="mono">no size. no season. no gender.</p>
    <h2 class="mono h">what is in it</h2><ul class="kc-parts">{rows}</ul>
    {draw}{open_build}
    <h2 class="mono h">ways to wear it</h2><p class="mono">[three ways, photographed]</p>
    <h2 class="mono h">made</h2><p class="mono">knitted whole. <span class="confirm">[to confirm]</span> numbered, with a certificate pressed with the seal.</p>
    <h2 class="mono h">care</h2><p class="mono">[care]</p>
    <h2 class="mono h">delivery and returns</h2><p class="mono">ships to europe and the uk. price includes vat and import duty. [delivery time] [returns]</p>
  </section>
</main>''', current='shop')

# collectible pages: who made what
for c in DATA['collectibles']:
    page(c_url(c), f'{c["no"]} {c["by"]}, neinainoi', f'''
<main class="pd">
  <section class="pd-gallery" aria-label="photographs">
    <div class="pd-main seal-frame"><img src="img/seal-ink.svg" alt=""></div>
    <div class="pd-more"><div class="ph mono">[the piece]</div><div class="ph mono">[on a body]</div><div class="ph mono">[the maker at work]</div></div>
  </section>
  <section class="pd-info">
    <p class="mono">{e(c["no"])}  drop {e(DROP["no"])}</p>
    <h1 class="huge long">{e(c["title"])}</h1>
    <p class="big by">by {e(c["by"])}</p>
    <p class="mono">{e(c["what"])}</p>
    <div class="pd-buy"><span class="price">{e(c["price"])}</span><button class="btn" data-add="{e(c["no"])} {e(c["title"])}">add to bag</button></div>
    <p class="mono">{e(c["edition"])}. {e(c["left"])}.</p>
    <h2 class="mono h">who made it</h2><p class="mono">[the maker, in their words]</p>
    <h2 class="mono h">how it fits the snap</h2><p class="mono">[which parts it joins]</p>
    <h2 class="mono h">delivery and returns</h2><p class="mono">ships to europe and the uk. [delivery time] [returns]</p>
  </section>
</main>''', cls='cobalt', current='collectibles')

# shop
page('shop.html', 'shop, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">shop</h1>{cjk("shop")}
  <div class="looks" style="margin-top:40px">{"".join(look_card(l) for l in L)}</div>
</section>
<section class="sec" id="kits">
  <h2 class="big">kits</h2>
  <div class="kitpick">
    <div class="sizes" role="group" aria-label="kit">{"".join(f'<button class="size" data-size="{k["size"]}" aria-pressed="{"true" if k["size"] == "m" else "false"}">{kit_name(k)}</button>' for k in K)}</div>
    <div>{"".join(f"""<div class="detail" id="kit-{k['size']}" data-kit="{k['size']}" {'' if k['size'] == 'm' else 'hidden'}>
      <div class="board" aria-label="what {kit_name(k)} can make">{''.join(f'<figure><div class="drawing">{drawing(x[1])}</div><figcaption class="mono">{e(x[1])}</figcaption></figure>' for x in k['becomes'] if x[0] == 'draw')}</div>
      <div class="kit-info">
        <p class="mono">{e(k['says'].split('. ', 1)[1])}</p>
        <ul class="kc-parts">{''.join(f'<li>{glyph(p, "glyph sm")}<span>{p}</span><span class="n">{k['count']}</span></li>' for p in GLYPH)}</ul>
        <div class="pd-buy"><span class="price">{e(k['price'])}</span><button class="btn" data-add="{kit_name(k)}">add to bag</button></div>
      </div></div>""" for k in K)}</div>
  </div>
</section>
</main>''', cls='cobalt', current='shop')

# collectibles: each one a product, credited to whoever made it
page('collectibles.html', 'collectibles, neinainoi', f'''
<main>
<section class="sec drop-sec" style="padding-top:40px">
  <div class="drop-num"><span class="mono">drop</span><span class="num-huge">{e(DROP["no"])}</span><span class="mono">{e(DROP["date"])}</span></div>
  <div><h1 class="huge long">collectibles</h1>{cjk("collectibles")}<div style="height:32px"></div>
  <div class="collabs full">{"".join(collectible(c) for c in DATA["collectibles"])}{YOU}</div></div>
</section>
</main>''', cls='cobalt', current='collectibles')

# the wall
page('wall.html', 'the wall, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">the wall</h1>{cjk("wall")}
  <p class="mono" style="margin:12px 0 28px">made by you. numbered by us. tag @nei.nai.noi or post on [xiaohongshu].</p>
  <div class="challenge wide"><span class="mono">this week</span><p class="big">{e(CH["title"])}</p><span class="mono">{e(CH["tag"])}  until {e(CH["until"])}</span></div>
  <p class="lead" style="margin:28px 0 0">which one are you?</p>
  <div class="chips" role="group" aria-label="how it is worn" style="margin:16px 0 28px"><button class="chip" data-filter="all" aria-pressed="true">all</button>{"".join(f'<button class="chip" data-filter="{e(w).replace(" ", "-")}" aria-pressed="false">{e(w)}</button>' for w, _ in DATA["ways"])}</div>
  <div class="wall big">{"".join(wall_item(x, True) for x in DATA["wall"])}</div>
</section>
</main>''', cls='cobalt', current='the wall')

# build: the field
page('build.html', 'build, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">build</h1>{cjk("build")}<div style="height:28px"></div>
  {field(start=HARNESS)}
</section>
</main>''', current='build', field=True)

# bag
page('bag.html', 'bag, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">bag</h1>{cjk("bag")}
  <ul class="lines" data-lines style="margin-top:32px"><li><span>empty.</span></li></ul>
  <div style="display:flex;gap:12px;margin-top:24px;flex-wrap:wrap"><button class="btn" disabled>checkout opens at launch</button><button class="btn ghost" data-clear>empty the bag</button></div>
  <p class="mono" style="margin-top:16px;color:var(--grey)">prices include vat and import duty. shipping is added at checkout. europe and the uk.</p>
</section>
</main>''', current='bag')

# index: plain text, every state one click away, no javascript needed
page('all.html', 'index, neinainoi', f'''
<main class="plain">
  <h1 class="huge">index</h1>{cjk("index")}
  <h2>looks</h2><ul>{"".join(f'<li><a href="{look_url(l)}">no. {l["no"]} {e(l["name"])}</a><span>{kit_name(kit_of(l["kit"]))}</span></li>' for l in L)}</ul>
  <h2>kits</h2><ul>{"".join(f'<li><a href="shop.html#kit-{k["size"]}">{kit_name(k)}</a><span>{e(k["parts"])}  {e(k["price"])}</span></li>' for k in K)}</ul>
  <h2>collectibles</h2><ul>{"".join(f'<li><a href="{c_url(c)}">{e(c["no"])} {e(c["title"])} by {e(c["by"])}</a><span>{e(c["price"])}</span></li>' for c in DATA["collectibles"])}<li><a href="mailto:hello@neinainoi.com">make one with us</a></li></ul>
  <h2>pages</h2><ul><li><a href="index.html">home</a></li><li><a href="shop.html">shop</a></li><li><a href="collectibles.html">collectibles</a></li><li><a href="wall.html">the wall</a></li><li><a href="build.html">build</a></li><li><a href="bag.html">bag</a></li></ul>
  <h2 id="shipping">shipping</h2><ul><li><span>europe and the uk. prices include vat and import duty. shipping is added at checkout.</span></li><li><span>[times and costs]</span></li></ul>
  <h2 id="contact">contact</h2><ul><li><a href="mailto:hello@neinainoi.com">hello@neinainoi.com</a></li><li><a href="https://www.instagram.com/nei.nai.noi/">instagram @nei.nai.noi</a></li><li id="tiktok"><span>tiktok [account to come]</span></li><li id="xiaohongshu"><span>xiaohongshu [account to come]</span></li></ul>
  <h2 id="legal">legal</h2><ul><li><span>[legal notice, from the founder]</span></li></ul>
</main>''')

# the guide: how to fill the site. never part of the launched site. it lists every [note] on every page.
import re as _re
GUIDE_HOW = [
    ('looks', 'data.json, looks: number, name, photo in app/img, alt text, price, kit. each look gets its page by itself.'),
    ('kits', 'data.json, kits: what each size makes, how many nei, nai and noi, price, and what it becomes (photos or drawings).'),
    ('collectibles', 'data.json, collectibles: number, title, maker, what it is, edition, how many left, price. drop number and date under drop.'),
    ('the wall', 'data.json, wall: number, photo, the maker\'s handle, how it is worn (one of the ways), and a drawing name if the build can open in the field.'),
    ('challenge', 'data.json, challenge: the line, the hashtag, until when.'),
    ('the wall tags', 'data.json, ways: the six ways of wearing, used to tag and filter the wall. tagging to be developed.'),
    ('chinese and japanese', 'build.py, CJK: one line per title. to be checked by native speakers before launch.'),
    ('parts', 'build.py, PARTS and BUTTONS: replaced from the locked PDF in one commit.'),
    ('rule', 'anything written [like this] on the site is a note for us, never copy. the site goes public only when none are left.'),
]
notes = {}
for f in sorted(HERE.glob('*.html')):
    if f.name == 'guide.html':
        continue
    text = _re.sub(r'<[^>]+>', ' ', f.read_text())
    found = sorted(set(m.strip() for m in _re.findall(r'\[[^\]\n]{1,80}\]', text)))
    if found:
        notes[f.name] = found
page('guide.html', 'guide, neinainoi', f"""
<main class="plain">
  <h1 class="huge">guide</h1>
  <p class="mono">how to fill the site. for us only: not part of the website.</p>
  <h2>where things go</h2><ul>{"".join(f'<li><span>{e(k)}</span><span>{e(v)}</span></li>' for k, v in GUIDE_HOW)}</ul>
  <h2>open notes, page by page</h2>
  {"".join(f'<h3 class="mono">{e(n)}</h3><ul>{"".join(f"<li><span>{e(x)}</span></li>" for x in xs)}</ul>' for n, xs in notes.items())}
</main>""")
(HERE / 'GUIDE.md').write_text('# how to fill the site\n\n' + '\n'.join(f'- **{k}**: {v}' for k, v in GUIDE_HOW) + '\n\n## open notes, page by page\n\n' +
    '\n'.join(f'### {n}\n' + '\n'.join(f'- {x}' for x in xs) + '\n' for n, xs in notes.items()))

print('written:', sorted(p.name for p in HERE.glob('*.html')))
