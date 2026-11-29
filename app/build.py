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

NAV = [('shop', 'shop.html'), ('collectibles', 'collectibles.html'), ('worlds', 'worlds.html'), ('the wall', 'wall.html'), ('bag', 'bag.html')]

# Secondary lines for an Asia-first audience. To be checked by native speakers before launch.
CJK = {
    'descriptor': ('自己搭建的可穿戴建筑', '自分で組み立てる、着る建築'),
    'what': ('什么是 neinainoi？', 'neinainoi とは？'),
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


def page(file, title, body, cls='', current='', field=False):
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
<body class="{cls}">
<header class="bar">
  <a class="home" href="index.html" aria-label="neinainoi home">{WORDMARK.replace('class="name" ', '')}</a>
  <nav aria-label="main">{nav}</nav>
</header>
{body}
<footer class="foot">
  <a href="all.html">index</a><a href="all.html#shipping">shipping</a><a href="mailto:hello@neinainoi.com">contact</a>
  <a href="https://www.instagram.com/nei.nai.noi/">instagram @nei.nai.noi</a><a href="all.html#xiaohongshu">[xiaohongshu]</a><a href="all.html#legal">[legal]</a>
  <a class="preview" href="guide.html">private preview. guide</a>
</footer>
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


def field(start='', home=False):
    """The builder. On the home page it does not write to the address; on build.html it does, for shared links."""
    adders = ''.join(f'<button class="chip add" data-addpart="{p}">{glyph(p, "glyph sm")}<span>{p}</span></button>' for p in GLYPH)
    counts = ''.join(f'<span>{glyph(p, "glyph sm")} {p} <b data-out="{p}">0</b></span>' for p in GLYPH)
    return (f'<div class="field" data-field{" data-nohash" if home else ""} data-start="{start}">'
            f'<div class="field-stage"><input type="file" accept="image/*" data-photo-in class="hide" id="photo-{"h" if home else "b"}"></div>'
            f'<div class="chips adders">{adders}</div>'
            f'<div class="field-side"><div class="counts mono">{counts}<span>joined buttons <b data-out="joins">0</b></span></div>'
            f'<p class="mono">kit you need: [_]</p>'
            f'<div class="chips"><button class="chip" data-turn>turn</button><button class="chip" data-remove>remove</button><button class="chip" data-clear>clear</button></div>'
            f'<div class="chips"><label class="chip" for="photo-{"h" if home else "b"}">your photo</label><button class="chip" data-photo-off hidden>no photo</button>'
            f'<button class="chip" data-save>save image</button><button class="chip" data-print>print</button><button class="chip" data-copy>copy link</button></div>'
            f'</div></div>')


SIZE_WORD = {'s': 'small', 'm': 'medium', 'l': 'large'}
LOOK_BUILD = {'harness': 'harness', 'column': 'column', 'pair': 'skirt', 'terrace': 'structure'}


def look_url(l):
    return f'look-{l["no"]}.html'


def look_card(l):
    return (f'<a class="look" href="{look_url(l)}"><div class="frame"><img src="{l["img"]}" alt="{e(l["alt"])}" loading="lazy"></div>'
            f'<div class="cap"><span>no. {l["no"]} {e(l["name"])}</span><span>{e(l["price"])}</span></div></a>')


def kit_book(k):
    items = []
    for item in k['becomes']:
        if item[0] == 'shot':
            items.append(f'<a class="bk" href="shop.html#kit-{k["size"]}"><div class="frame"><img src="{item[1]}" alt="a look from kit {k["size"]}" loading="lazy"></div><span class="mono">{e(item[2])}</span></a>')
        else:
            code = build_code(item[1])
            href = f'build.html#{code}' if code else 'build.html'
            items.append(f'<a class="bk" href="{href}"><div class="frame draw">{drawing(item[1])}</div><span class="mono">{e(item[1])}</span></a>')
    items.append('<a class="bk you" href="build.html"><div class="frame"><span>+ yours</span></div><span class="mono">build it</span></a>')
    return f'<div class="kc-book" aria-label="what kit {k["size"]} becomes">{"".join(items)}</div>'


def kit_compare(k):
    rows = ''.join(f'<li>{glyph(p, "glyph sm")}<span>{p}</span><span class="n">[_]</span></li>' for p in GLYPH)
    s = k['size']
    return (f'<article class="kc {s}">'
            f'<a class="kc-head" href="shop.html#kit-{s}"><span class="letter">{SIZE_WORD[s]}</span><span class="mono">{e(k["says"].split(". ", 1)[1])}</span></a>'
            f'<ul class="kc-parts" aria-label="in kit {s}">{rows}</ul>'
            f'<div class="kc-foot"><span class="mono">kit {s}</span><span class="mono">{e(k["price"])}</span></div>'
            f'{kit_book(k)}'
            f'<a class="btn ghost" href="shop.html#kit-{s}">see kit {s}</a></article>')


def c_url(c):
    return f'{c["no"].replace(" ", "")}.html'


def collectible(c):
    """A collectible on the home page and the collectibles page: who made what, how many are left."""
    return (f'<a class="cb {c["size"]}" href="{c_url(c)}"><div class="frame"><img src="img/seal-ink.svg" alt=""></div>'
            f'<figcaption><span>{e(c["no"])}</span><span>{e(c["by"])}</span><span>{e(c["what"])}</span>'
            f'<span class="row"><span>{e(c["left"])}</span><span>{e(c["price"])}</span></span></figcaption></a>')


YOU = '<a class="cb you" href="mailto:hello@neinainoi.com"><span class="big">+ you</span><span class="mono">make one with us. hello@neinainoi.com</span></a>'

L, K, W = DATA['looks'], DATA['kits'], DATA['worlds']
CH, DROP = DATA['challenge'], DATA['drop']
NAME = WORDMARK.replace('class="name" ', '')

HERO = f'''<section class="hero" aria-label="neinainoi looks">
  <div class="ph p1"><img src="{L[0]["img"]}" alt="{e(L[0]["alt"])}"></div>
  <div class="ph p2"><video autoplay muted loop playsinline poster="media/series-001-poster.jpg" aria-label="black and white film. two people at a railing in neinainoi looks while others walk past."><source src="media/series-001.mp4" type="video/mp4"><source src="media/series-001.webm" type="video/webm"></video></div>
  <div class="ph p3"><img src="{L[1]["img"]}" alt="{e(L[1]["alt"])}"></div>
  <div class="ph p4"><img src="{L[2]["img"]}" alt="{e(L[2]["alt"])}"></div>
  {glyph("noi", "creature c1")}
  <img class="seal" src="img/seal-red.png" alt="">
  <a class="hero-go btn" href="#build-one">build one</a>
  <div class="name">{NAME}</div>
  <p class="vline">wearable architecture you build yourself.</p>
  {cjk("descriptor", "cjk vline2")}
</section>'''

TRIO = ''.join(
    f'<figure>{glyph(p, "glyph xl")}<figcaption><span class="big">{p}</span><span class="mono">{say}</span></figcaption></figure>'
    for p, say in [('nei', 'I. a bar.'), ('nai', 'U. an arch.'), ('noi', 'Y. a wishbone.')])


def wall_item(x, big=False):
    code = build_code(x['build']) if x.get('build') else None
    recipe = f'<a class="mono recipe" href="build.html#{code}">open the build</a>' if code else ''
    by = f'  {e(x["by"])}' if big else ''
    return (f'<figure data-world="{x["world"]}"><img src="{x["img"]}" alt="a look made by someone else, {x["no"]}" loading="lazy">'
            f'<figcaption>no. {x["no"]}{by}</figcaption>{recipe if big else ""}</figure>')


WAYS = ''.join(f'<li><a href="worlds.html#{e(w).replace(" ", "-")}">{e(w)}</a></li>' for w, _ in DATA['ways'])
HARNESS = build_code('harness')

# home: the project first, the shop as its end. each section has its own composition.
page('index.html', 'neinainoi', f'''
<main>
{HERO}

<section class="sec parts3" aria-label="what is neinainoi">
  <h2 class="big">what is neinainoi?</h2>{cjk("what")}
  <p class="lead">three soft parts: nei, nai and noi. you join them on your body and build what you wear, over your clothes or on skin. take it apart. build it again.</p>
  <div class="trio">{TRIO}</div>
</section>

<section class="sec play" id="build-one">
  <div class="play-text"><h2 class="huge play-title">build one.</h2>{cjk("build")}
    <p class="mono">drag the parts. tap twice to turn.</p></div>
  {field(start=HARNESS, home=True)}
</section>

<section class="sec looks-sec">
  <div class="vhead"><h2 class="vtitle">looks</h2>{cjk("looks", "cjk vt")}</div>
  <div><div class="looks">{"".join(look_card(l) for l in L)}</div>
  <p class="mono" style="margin-top:16px"><a href="shop.html">all looks</a></p></div>
</section>

<section class="sec made">
  <div class="made-in">
    <div class="frame"><span class="mono">[knitting footage: a part leaving the machine, flat, then snapped on a body]</span></div>
    <div><p class="num">[process name]</p><h2 class="big">knitted whole.</h2>{cjk("knitted")}
      <p class="mono">each part comes off the machine in one piece. no cutting, no sewing. <span class="confirm">[to confirm before launch]</span></p>
      <p class="mono">every piece is numbered.</p></div>
  </div>
</section>

<section class="sec">
  <h2 class="big">kits</h2>{cjk("kits")}
  <div class="compare">{"".join(kit_compare(k) for k in K)}</div>
</section>

<section class="sec worlds-sec">
  <h2 class="huge q">which one are you?</h2>{cjk("which")}
  <p class="lead">the same look, worn by different people, says different things. add it to your clothes or wear it alone. <a href="worlds.html">see how</a></p>
  <ul class="ways">{WAYS}</ul>
</section>

<section class="sec wall-sec">
  <h2 class="big">the wall</h2>{cjk("wall")}
  <p class="mono" style="margin:12px 0 24px">made by you. numbered by us. tag @nei.nai.noi. <a href="wall.html">all of it</a></p>
  <div class="wall">{"".join(wall_item(x) for x in DATA["wall"])}</div>
  <div class="challenge"><span class="mono">this week</span><p class="big">{e(CH["title"])}</p><span class="mono">{e(CH["tag"])}  until {e(CH["until"])}</span></div>
</section>

<section class="sec drop-sec">
  <div class="drop-num"><span class="mono">drop</span><span class="num-huge">{e(DROP["no"])}</span><span class="mono">{e(DROP["date"])}</span></div>
  <div><h2 class="big">collectibles</h2>{cjk("collectibles")}<p class="mono" style="margin:12px 0 24px"><a href="collectibles.html">all collectibles</a></p>
  <div class="collabs">{"".join(collectible(c) for c in DATA["collectibles"][:3])}</div></div>
</section>

<section class="sec join-sec">
  <p class="big">get each drop early.</p>{cjk("drop")}<div style="margin-top:20px">{signup()}</div>
</section>
</main>''', cls='cobalt', field=True)

# look pages: everything about one look
for l in L:
    bname = LOOK_BUILD.get(l['name'])
    code = build_code(bname) if bname else None
    draw = f'<div class="pd-draw">{drawing(bname)}</div>' if bname else '<div class="pd-draw empty mono">[drawing of this build]</div>'
    open_build = f'<a class="btn ghost" href="build.html#{code}">open it in the field</a>' if code else ''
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
    <div class="pd-buy"><span class="price">{e(l["price"])}</span><button class="btn" data-add="look {l["no"]} {e(l["name"])}">add to bag</button></div>
    <p class="mono">no size. no season. no gender.</p>
    <h2 class="mono h">what is in it</h2><ul class="kc-parts">{rows}</ul>
    <p class="mono">comes in kit {l["kit"]}. <a href="shop.html#kit-{l["kit"]}">see kit {l["kit"]}</a></p>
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
</main>''', cls='acid', current='collectibles')

# shop
page('shop.html', 'shop, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">shop</h1>{cjk("shop")}
  <div class="looks" style="margin-top:40px">{"".join(look_card(l) for l in L)}</div>
</section>
<section class="sec" id="kits">
  <h2 class="big" style="margin-bottom:28px">kits</h2>
  <div class="kitpick">
    <div class="sizes" role="group" aria-label="kit size">{"".join(f'<button class="size" data-size="{k["size"]}" aria-pressed="{"true" if k["size"] == "m" else "false"}">{k["size"]}</button>' for k in K)}</div>
    <div>{"".join(f"""<div class="detail" id="kit-{k['size']}" data-kit="{k['size']}" {'' if k['size'] == 'm' else 'hidden'}>
      <div class="drawing" style="outline:var(--line);outline-offset:-1.5px;display:grid;place-items:center;aspect-ratio:1">{drawing(k['becomes'][1][1])}</div>
      <div style="display:flex;flex-direction:column;gap:14px">
        <p class="huge long">{SIZE_WORD[k['size']]}</p>
        <p class="mono">{e(k['says'].split('. ', 1)[1])}</p>
        <ul class="kc-parts">{''.join(f'<li>{glyph(p, "glyph sm")}<span>{p}</span><span class="n">[_]</span></li>' for p in GLYPH)}</ul>
        <p class="mono">kit {k['size']}  {e(k['price'])}</p>
        <button class="btn" data-add="kit {k['size']}">add kit {k['size']} to bag</button>
      </div></div>""" for k in K)}</div>
  </div>
</section>
</main>''', cls='acid', current='shop')

# collectibles: each one a product, credited to whoever made it
page('collectibles.html', 'collectibles, neinainoi', f'''
<main>
<section class="sec drop-sec" style="padding-top:40px">
  <div class="drop-num"><span class="mono">drop</span><span class="num-huge">{e(DROP["no"])}</span><span class="mono">{e(DROP["date"])}</span></div>
  <div><h1 class="huge long">collectibles</h1>{cjk("collectibles")}<div style="height:32px"></div>
  <div class="collabs full">{"".join(collectible(c) for c in DATA["collectibles"])}{YOU}</div></div>
</section>
</main>''', cls='acid', current='collectibles')

def way_card(w, say):
    anchor = e(w).replace(' ', '-')
    return (f'<figure id="{anchor}"><div class="frame mono"><span>[photo: <b data-wl>{e(L[0]["name"])}</b>, {e(w)}]</span></div>'
            f'<figcaption><span class="big">{e(w)}</span><span class="mono">{e(say)}</span></figcaption></figure>')


WAYGRID = ''.join(way_card(w, say) for w, say in DATA['ways'])

# worlds: people are different. one look, worn their way
page('worlds.html', 'worlds, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge q">which one are you?</h1>{cjk("which")}
  <p class="lead">one look. worn by everyone differently. over your clothes or on skin, bold or covered, for fun or after dark.</p>
  <div class="chips" role="group" aria-label="look" style="margin:24px 0">{"".join(f'<button class="chip" data-waylook="{e(l["name"])}" aria-pressed="{"true" if i == 0 else "false"}">no. {l["no"]} {l["name"]}</button>' for i, l in enumerate(L))}</div>
  <div class="waygrid">{WAYGRID}</div>
</section>
</main>''', current='worlds')

# the wall
page('wall.html', 'the wall, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">the wall</h1>{cjk("wall")}
  <p class="mono" style="margin:12px 0 28px">made by you. numbered by us. tag @nei.nai.noi or post on [xiaohongshu].</p>
  <div class="challenge wide"><span class="mono">this week</span><p class="big">{e(CH["title"])}</p><span class="mono">{e(CH["tag"])}  until {e(CH["until"])}</span></div>
  <div class="chips" role="group" aria-label="filter" style="margin:28px 0"><button class="chip" data-filter="all" aria-pressed="true">all</button>{"".join(f'<button class="chip" data-filter="{w}" aria-pressed="false">{w}</button>' for w, _ in W)}</div>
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
  <h1 class="big">index</h1>{cjk("index")}
  <h2>looks</h2><ul>{"".join(f'<li><a href="{look_url(l)}">no. {l["no"]} {e(l["name"])}</a><span>{e(l["price"])}</span></li>' for l in L)}</ul>
  <h2>kits</h2><ul>{"".join(f'<li><a href="shop.html#kit-{k["size"]}">kit {k["size"]}, {SIZE_WORD[k["size"]]}</a><span>{e(k["parts"])}  {e(k["price"])}</span></li>' for k in K)}</ul>
  <h2>collectibles</h2><ul>{"".join(f'<li><a href="{c_url(c)}">{e(c["no"])} {e(c["title"])} by {e(c["by"])}</a><span>{e(c["price"])}</span></li>' for c in DATA["collectibles"])}<li><a href="mailto:hello@neinainoi.com">make one with us</a></li></ul>
  <h2>pages</h2><ul><li><a href="index.html">home</a></li><li><a href="shop.html">shop</a></li><li><a href="collectibles.html">collectibles</a></li><li><a href="worlds.html">worlds</a></li><li><a href="wall.html">the wall</a></li><li><a href="build.html">build</a></li><li><a href="bag.html">bag</a></li></ul>
  <h2 id="shipping">shipping</h2><ul><li><span>europe and the uk. prices include vat and import duty. shipping is added at checkout.</span></li><li><span>[times and costs]</span></li></ul>
  <h2>contact</h2><ul><li><a href="mailto:hello@neinainoi.com">hello@neinainoi.com</a></li><li><a href="https://www.instagram.com/nei.nai.noi/">instagram @nei.nai.noi</a></li><li id="xiaohongshu"><span>xiaohongshu [account to come]</span></li></ul>
  <h2 id="legal">legal</h2><ul><li><span>[legal notice, from the founder]</span></li></ul>
</main>''')

# the guide: how to fill the site. never part of the launched site. it lists every [note] on every page.
import re as _re
GUIDE_HOW = [
    ('looks', 'data.json, looks: number, name, photo in app/img, alt text, price, kit. each look gets its page by itself.'),
    ('kits', 'data.json, kits: what each size makes, how many nei, nai and noi, price, and what it becomes (photos or drawings).'),
    ('collectibles', 'data.json, collectibles: number, title, maker, what it is, edition, how many left, price. drop number and date under drop.'),
    ('the wall', 'data.json, wall: number, photo, the maker\'s handle, world, and a drawing name if the build can open in the field.'),
    ('challenge', 'data.json, challenge: the line, the hashtag, until when.'),
    ('worlds', 'data.json, ways: the six ways of wearing. photos per look and way come from the shoot.'),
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
  <h1 class="big">guide</h1>
  <p class="mono">how to fill the site. for us only: not part of the website.</p>
  <h2>where things go</h2><ul>{"".join(f'<li><span>{e(k)}</span><span>{e(v)}</span></li>' for k, v in GUIDE_HOW)}</ul>
  <h2>open notes, page by page</h2>
  {"".join(f'<h3 class="mono">{e(n)}</h3><ul>{"".join(f"<li><span>{e(x)}</span></li>" for x in xs)}</ul>' for n, xs in notes.items())}
</main>""")
(HERE / 'GUIDE.md').write_text('# how to fill the site\n\n' + '\n'.join(f'- **{k}**: {v}' for k, v in GUIDE_HOW) + '\n\n## open notes, page by page\n\n' +
    '\n'.join(f'### {n}\n' + '\n'.join(f'- {x}' for x in xs) + '\n' for n, xs in notes.items()))

print('written:', sorted(p.name for p in HERE.glob('*.html')))
