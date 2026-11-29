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

# Stand-in centrelines in units of w (see CLAUDE.md). The real outlines replace these in one commit.
PARTS = {
    'nei': 'M0 6 V0',
    'nai': 'M-1.5 6 V4.5 A1.5 1.5 0 0 1 1.5 4.5 V6',
    'noi': 'M-1.5 6 C-1.5 3.9 0 2.8 0 1.2 V0 M1.5 6 C1.5 3.9 0 2.8 0 1.2',
}

# Suggested builds, drawn from the stand-ins: (part, x, y, rotation), in units of w, and a viewBox.
# Every part is drawn at true size, so every line in every drawing has the same thickness.
DRAWINGS = {
    'collar': ('-8 -4 16 8', [('nai', -4.5, 0, 0), ('nai', -1.5, 0, 180), ('nai', 1.5, 0, 0), ('nai', 4.5, 0, 180)]),
    'cuff': ('-4 -8 8 12', [('nei', -1.5, 0, 0), ('nei', 0, 0, 0), ('nei', 1.5, 0, 0), ('nai', 0, -6, 0)]),
    'headpiece': ('-7 -7 14 12', [('noi', 0, 0, 180), ('nai', -3.2, -2.5, -35), ('nai', 3.2, -2.5, 35)]),
    'harness': ('-6 -8 12 16', [('nai', 0, -6, 0), ('nei', 0, -3, 90), ('noi', 0, 0, 0)]),
    'skirt': ('-6 -6 12 10', [('nai', 0, -6, 0), ('nei', -1.5, 0, 6), ('nei', 1.5, 0, -6), ('nei', -4, 0.4, 14), ('nei', 4, 0.4, -14)]),
    'column': ('-3 -9 6 18', [('nai', 0, -6, 0), ('nai', 0, -3, 0), ('nai', 0, 0, 0), ('nai', 0, 3, 0), ('nai', 0, 6, 0)]),
    'structure': ('-7 -7 14 14', [('noi', -3, 0, 0), ('noi', 3, 0, 0), ('nei', 0, -3, 90), ('nai', -1.5, -6, 0), ('nai', 1.5, -6, 0)]),
}

NAV = [('shop', 'shop.html'), ('collectibles', 'collectibles.html'), ('worlds', 'worlds.html'), ('the wall', 'wall.html'), ('build', 'build.html'), ('bag', 'bag.html')]

# Secondary lines for an Asia-first audience. To be checked by native speakers before launch.
CJK = {
    'descriptor': ('自己搭建的可穿戴建筑', '自分で組み立てる、着る建築'),
    'three': ('三个部件，无限可能', '三つのパーツ、限りなく'),
    'which': ('你是哪一个？', 'あなたはどれ？'),
    'build': ('搭一个', '組んでみて'),
}


def cjk(key, cls='cjk'):
    zh, ja = CJK[key]
    return f'<span class="{cls}"><span lang="zh-Hans">{zh}</span><span lang="ja">{ja}</span></span>'


# --- builds as codes, the same format as field.js (letter, quarter turns, x, y on a half-unit grid)
LETTER = {'nei': 'i', 'nai': 'u', 'noi': 'y'}


def b36(n):
    digits = '0123456789abcdefghijklmnopqrstuvwxyz'
    n = int(n * 2 + 600)
    return digits[n // 36] + digits[n % 36]


def build_code(name):
    """The share code of a drawing, or None if it uses angles the field cannot place (not 90 degree steps)."""
    _, items = DRAWINGS[name]
    if any(r % 90 for _, _, _, r in items):
        return None
    return 'b-' + ''.join(f'{LETTER[p]}{(r // 90) % 4}{b36(x)}{b36(y)}' for p, x, y, r in items)


def drawing(name):
    box, items = DRAWINGS[name]
    paths = ''.join(
        f'<path class="part" transform="translate({x} {y}) rotate({r}) translate(0 -3)" d="{PARTS[p]}"/>'
        for p, x, y, r in items)
    return f'<svg viewBox="{box}" data-fit role="img" aria-label="a possible {e(name)}">{paths}</svg>'


def page(file, title, body, cls='', current='', field=False):
    nav = ''.join(
        f'<a href="{href}"{" aria-current=page" if label == current else ""}>{label}{" <span data-bag>0</span>" if label == "bag" else ""}</a>'
        for label, href in NAV)
    scripts = '<script src="app.js" defer></script>'
    if field:
        scripts = f'<script>window.NNN_PARTS={json.dumps(PARTS)}</script><script src="field.js" defer></script>' + scripts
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
  <span class="preview">private preview. not public.</span>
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
    # every box ends at y=6, where each part ends, so the three stand on one line
    'nei': ('I', '-1 -0.1 2 6.1', 0),
    'nai': ('U', '-2.05 2.4 4.1 3.6', 0),
    'noi': ('Y', '-2.05 -0.1 4.1 6.1', 0),
}


def glyph(part, cls='glyph'):
    letter, box, rot = GLYPH[part]
    x, y, w, h = map(float, box.split())
    cx, cy = x + w / 2, y + h / 2
    # sized in units of w (--u), so every part shows the same line thickness
    return (f'<svg class="{cls}" viewBox="{box}" style="width:calc({w} * var(--u));height:calc({h} * var(--u))" role="img" aria-label="{part}, {letter}">'
            f'<path class="part" transform="rotate({rot} {cx} {cy})" d="{PARTS[part]}"/></svg>')


def field(mini=False, start=''):
    """The builder. The mini one sits on the home page, the full one on build.html."""
    adders = ''.join(f'<button class="chip add" data-addpart="{p}">{glyph(p, "glyph sm")}<span>{p}</span></button>' for p in GLYPH)
    counts = ''.join(f'<span>{glyph(p, "glyph sm")} {p} <b data-out="{p}">0</b></span>' for p in GLYPH)
    tools = '' if mini else ('<div class="chips"><button class="chip" data-turn>turn</button><button class="chip" data-remove>remove</button>'
                             '<button class="chip" data-clear>clear</button><button class="chip" data-copy>copy link</button></div>')
    side = '' if mini else (f'<div class="field-side"><div class="counts mono">{counts}<span>joins <b data-out="joins">0</b></span></div>'
                            f'<p class="mono">kit you need: [_] <span class="confirm">(when kit contents are set)</span></p>'
                            f'<p class="mono code">code <b data-out="code">empty</b></p>{tools}'
                            f'<p class="mono hint">tap a part to pick it, tap again to turn it. drag to join. keys: arrows, r, delete.</p></div>')
    return (f'<div class="field{" mini" if mini else ""}" data-field{" data-mini" if mini else ""} data-start="{start}">'
            f'<div class="field-stage"></div><div class="chips adders">{adders}</div>{side}</div>')


SIZE_WORD = {'s': 'small', 'm': 'medium', 'l': 'large'}
LOOK_BUILD = {'harness': 'harness', 'column': 'column', 'pair': None, 'terrace': 'structure'}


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


WORLDS = ''.join(f'<li><a href="worlds.html#{w}">{w}</a></li>' for w, _ in W)
HARNESS = build_code('harness')

# home: the project first, the shop as its end. each section has its own composition.
page('index.html', 'neinainoi', f'''
<main>
{HERO}

<section class="sec play" id="build-one">
  <div class="play-text"><h2 class="huge play-title">build one.</h2>{cjk("build")}
    <p class="mono">drag the parts. tap to turn. <a href="build.html">open the field</a></p></div>
  {field(mini=True, start=HARNESS)}
</section>

<section class="sec parts3" aria-label="the three parts">
  <h2 class="big">three parts. no limit.</h2>{cjk("three", "cjk side")}
  <div class="trio">{TRIO}</div>
  <p class="mono under">one connector joins them all.</p>
</section>

<section class="sec looks-sec">
  <h2 class="vtitle">looks</h2>
  <div><div class="looks">{"".join(look_card(l) for l in L)}</div>
  <p class="mono" style="margin-top:16px">shot by us. each look comes as its parts, numbered. <a href="shop.html">all looks</a></p></div>
</section>

<section class="sec made">
  <div class="made-in">
    <div class="frame"><span class="mono">[knitting footage: a part leaving the machine, flat, then snapped on a body]</span></div>
    <div><p class="num">[process name]</p><h2 class="big">knitted whole.</h2>
      <p class="mono">each part comes off the machine in one piece. no cutting, no sewing. <span class="confirm">[to confirm before launch]</span></p>
      <p class="mono">every piece is numbered.</p></div>
  </div>
</section>

<section class="sec">
  <h2 class="big">kits</h2>
  <div class="compare">{"".join(kit_compare(k) for k in K)}</div>
</section>

<section class="sec worlds-sec">
  <h2 class="huge q">which one are you?</h2>{cjk("which")}
  <ul class="worlds-strip">{WORLDS}</ul>
</section>

<section class="sec wall-sec">
  <div class="wall">{"".join(wall_item(x) for x in DATA["wall"])}</div>
  <div class="wall-over"><h2 class="big">the wall</h2><p class="mono">made by you. numbered by us. tag @nei.nai.noi. <a href="wall.html">all of it</a></p></div>
  <div class="challenge"><span class="mono">this week</span><p class="big">{e(CH["title"])}</p><span class="mono">{e(CH["tag"])}  until {e(CH["until"])}</span></div>
</section>

<section class="sec drop-sec">
  <div class="drop-num"><span class="mono">drop</span><span class="num-huge">{e(DROP["no"])}</span><span class="mono">{e(DROP["date"])}</span></div>
  <div><h2 class="big">collectibles</h2><p class="mono">made by others, for the snap. few of each. <a href="collectibles.html">all collectibles</a></p>
  <div class="collabs">{"".join(collectible(c) for c in DATA["collectibles"][:3])}</div></div>
</section>

<section class="sec join-sec">
  <p class="big">get each drop early.</p>{signup()}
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
  <h1 class="huge">shop</h1>
  <div class="looks" style="margin-top:40px">{"".join(look_card(l) for l in L)}</div>
</section>
<section class="sec" id="kits">
  <h2 class="big">kits</h2><p class="mono" style="margin:8px 0 28px">drawings are suggestions. build your own.</p>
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
  <div><h1 class="huge long">collectibles</h1><p class="mono" style="margin:12px 0 32px">made by others, for the snap. numbered. few of each.</p>
  <div class="collabs full">{"".join(collectible(c) for c in DATA["collectibles"])}{YOU}</div></div>
</section>
</main>''', cls='acid', current='collectibles')

# worlds
page('worlds.html', 'worlds, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px"><h1 class="huge q">which one are you?</h1>{cjk("which")}</section>
<section class="stage w-loud" data-stage>
  <div class="canvas"><img data-photo src="{L[0]["img"]}" alt="{e(L[0]["alt"])}"><span class="wname" data-wname>loud</span></div>
  <div class="side">
    <div><p class="mono">look</p><div class="chips" role="group" aria-label="look">{"".join(f'<button class="chip" data-look="{l["img"]}" data-alt="{e(l["alt"])}" aria-pressed="{"true" if i == 0 else "false"}">{l["name"]}</button>' for i, l in enumerate(L))}</div></div>
    <div><p class="mono">world</p><div class="chips" role="group" aria-label="world">{"".join(f'<button class="chip" data-world="{w}" title="{e(says)}" aria-pressed="{"true" if i == 0 else "false"}">{w}</button>' for i, (w, says) in enumerate(W))}</div></div>
    <p class="mono" data-says>{e(W[0][1])}</p>
    <p class="mono">try it with your photo. [later]</p>
  </div>
</section>
</main>''', current='worlds')

# the wall
page('wall.html', 'the wall, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">the wall</h1>
  <p class="mono" style="margin:12px 0 28px">made by you. numbered by us. tag @nei.nai.noi or post on [xiaohongshu]. we choose what goes up.</p>
  <div class="challenge wide"><span class="mono">this week</span><p class="big">{e(CH["title"])}</p><span class="mono">{e(CH["tag"])}  until {e(CH["until"])}</span></div>
  <div class="chips" role="group" aria-label="filter" style="margin:28px 0"><button class="chip" data-filter="all" aria-pressed="true">all</button>{"".join(f'<button class="chip" data-filter="{w}" aria-pressed="false">{w}</button>' for w, _ in W)}</div>
  <div class="wall big">{"".join(wall_item(x, True) for x in DATA["wall"])}</div>
</section>
</main>''', cls='cobalt', current='the wall')

# build: the field
page('build.html', 'build, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">build</h1>{cjk("build")}
  <p class="mono" style="margin:12px 0 28px">three parts. no rules. every build has a code: send it, post it, wear it.</p>
  {field(start=HARNESS)}
</section>
</main>''', current='build', field=True)

# bag
page('bag.html', 'bag, neinainoi', '''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">bag</h1>
  <ul class="lines" data-lines style="margin-top:32px"><li><span>empty.</span></li></ul>
  <div style="display:flex;gap:12px;margin-top:24px;flex-wrap:wrap"><button class="btn" disabled>checkout opens at launch</button><button class="btn ghost" data-clear>empty the bag</button></div>
  <p class="mono" style="margin-top:16px;color:var(--grey)">prices include vat and import duty. shipping is added at checkout. europe and the uk.</p>
</section>
</main>''', current='bag')

# index: plain text, every state one click away, no javascript needed
page('all.html', 'index, neinainoi', f'''
<main class="plain">
  <h1 class="big">index</h1>
  <h2>looks</h2><ul>{"".join(f'<li><a href="{look_url(l)}">no. {l["no"]} {e(l["name"])}</a><span>{e(l["price"])}</span></li>' for l in L)}</ul>
  <h2>kits</h2><ul>{"".join(f'<li><a href="shop.html#kit-{k["size"]}">kit {k["size"]}, {SIZE_WORD[k["size"]]}</a><span>{e(k["parts"])}  {e(k["price"])}</span></li>' for k in K)}</ul>
  <h2>collectibles</h2><ul>{"".join(f'<li><a href="{c_url(c)}">{e(c["no"])} {e(c["title"])} by {e(c["by"])}</a><span>{e(c["price"])}</span></li>' for c in DATA["collectibles"])}<li><a href="mailto:hello@neinainoi.com">make one with us</a></li></ul>
  <h2>pages</h2><ul><li><a href="index.html">home</a></li><li><a href="shop.html">shop</a></li><li><a href="collectibles.html">collectibles</a></li><li><a href="worlds.html">worlds</a></li><li><a href="wall.html">the wall</a></li><li><a href="build.html">build</a></li><li><a href="bag.html">bag</a></li></ul>
  <h2 id="shipping">shipping</h2><ul><li><span>europe and the uk. prices include vat and import duty. shipping is added at checkout.</span></li><li><span>[times and costs]</span></li></ul>
  <h2>contact</h2><ul><li><a href="mailto:hello@neinainoi.com">hello@neinainoi.com</a></li><li><a href="https://www.instagram.com/nei.nai.noi/">instagram @nei.nai.noi</a></li><li id="xiaohongshu"><span>xiaohongshu [account to come]</span></li></ul>
  <h2 id="legal">legal</h2><ul><li><span>[legal notice, from the founder]</span></li></ul>
</main>''')

print('written:', sorted(p.name for p in HERE.glob('*.html')))
