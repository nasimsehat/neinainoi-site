"""Writes the private preview pages from data.json. Run: python3 app/build.py

Every page is static HTML, so the site and the index work without JavaScript.
app.js only adds the bag count, filters and the world switcher.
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


def drawing(name):
    box, items = DRAWINGS[name]
    paths = ''.join(
        f'<path class="part" transform="translate({x} {y}) rotate({r}) translate(0 -3)" d="{PARTS[p]}"/>'
        for p, x, y, r in items)
    return f'<svg viewBox="{box}" data-fit role="img" aria-label="a possible {e(name)}">{paths}</svg>'


def page(file, title, body, cls='', current=''):
    nav = ''.join(
        f'<a href="{href}"{" aria-current=page" if label == current else ""}>{label}{" <span data-bag>0</span>" if label == "bag" else ""}</a>'
        for label, href in NAV)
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
  <a href="https://www.instagram.com/nei.nai.noi/">instagram @nei.nai.noi</a><a href="all.html#legal">[legal]</a>
  <span class="preview">private preview. not public.</span>
</footer>
<script src="app.js" defer></script>
</body>
</html>
'''
    (HERE / file).write_text(out)


def look_card(l):
    return (f'<a class="look" href="shop.html#look-{l["no"]}"><div class="frame"><img src="{l["img"]}" alt="{e(l["alt"])}" loading="lazy"></div>'
            f'<div class="cap"><span>no. {l["no"]} {e(l["name"])}</span><span>{e(l["price"])}</span></div></a>')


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


SIZE_WORD = {'s': 'small', 'm': 'medium', 'l': 'large'}


def kit_book(k):
    items = []
    for item in k['becomes']:
        if item[0] == 'shot':
            items.append(f'<a class="bk" href="shop.html#kit-{k["size"]}"><div class="frame"><img src="{item[1]}" alt="a look from kit {k["size"]}" loading="lazy"></div><span class="mono">{e(item[2])}</span></a>')
        else:
            items.append(f'<div class="bk"><div class="frame draw">{drawing(item[1])}</div><span class="mono">{e(item[1])}</span></div>')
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


def collectible(c, full=False):
    """One collectible: who made what. On the home page the credit, on its own page the whole card."""
    anchor = c['no'].replace(' ', '')
    cap = f'<span>{e(c["no"])}</span><span>{e(c["by"])}</span><span>{e(c["what"])}</span>'
    if full:
        cap += (f'<span class="row"><span>{e(c["title"])}</span><span>{e(c["price"])}</span></span><span>{e(c["edition"])}</span>'
                f'<button class="btn ghost" data-add="{e(c["no"])} {e(c["title"])}">add to bag</button>')
        return f'<figure class="cb {c["size"]}" id="{anchor}"><div class="frame"><img src="img/seal-ink.svg" alt=""></div><figcaption>{cap}</figcaption></figure>'
    return (f'<a class="cb {c["size"]}" href="collectibles.html#{anchor}"><div class="frame"><img src="img/seal-ink.svg" alt=""></div>'
            f'<figcaption>{cap}</figcaption></a>')


YOU = '<a class="cb you" href="mailto:hello@neinainoi.com"><span class="big">+ you</span><span class="mono">make one with us. hello@neinainoi.com</span></a>'


L, K, W = DATA['looks'], DATA['kits'], DATA['worlds']
NAME = WORDMARK.replace('class="name" ', '')
HERO = f'''<section class="hero" aria-label="neinainoi looks">
  <div class="ph p1"><img src="{L[0]["img"]}" alt="{e(L[0]["alt"])}"></div>
  <div class="ph p2"><video autoplay muted loop playsinline poster="media/series-001-poster.jpg" aria-label="black and white film. two people at a railing in neinainoi looks while others walk past."><source src="media/series-001.mp4" type="video/mp4"><source src="media/series-001.webm" type="video/webm"></video></div>
  <div class="ph p3"><img src="{L[1]["img"]}" alt="{e(L[1]["alt"])}"></div>
  <div class="ph p4"><img src="{L[2]["img"]}" alt="{e(L[2]["alt"])}"></div>
  {glyph("noi", "creature c1")}
  <img class="seal" src="img/seal-red.png" alt="">
  <div class="name">{NAME}</div>
  <p class="vline">wearable architecture you build yourself.</p>
</section>'''

TRIO = ''.join(
    f'<figure>{glyph(p, "glyph xl")}<figcaption><span class="big">{p}</span><span class="mono">{say}</span></figcaption></figure>'
    for p, say in [('nei', 'I. a bar.'), ('nai', 'U. an arch.'), ('noi', 'Y. a wishbone.')])

WALL = ''.join(f'<figure><img src="{x["img"]}" alt="a look made by someone else, {x["no"]}" loading="lazy"><figcaption>no. {x["no"]}</figcaption></figure>' for x in DATA['wall'])
WORLDS = ''.join(f'<li><a href="worlds.html#{w}">{w}</a></li>' for w, _ in W)

# home: the project first, the shop as its end
page('index.html', 'neinainoi', f'''
<main>
{HERO}

<section class="sec parts3" aria-label="the three parts">
  <div class="sec-head"><h2 class="big">three parts. no limit.</h2><span class="mono">one connector joins them all.</span></div>
  <div class="trio">{TRIO}</div>
</section>

<section class="sec">
  <div class="sec-head"><h2 class="big">looks</h2><span class="mono">shot by us. <a href="shop.html">all looks</a></span></div>
  <div class="looks">{"".join(look_card(l) for l in L)}</div>
</section>

<section class="sec made">
  <div class="made-in">
    <div class="frame"><span class="mono">[knitting footage]</span></div>
    <div><h2 class="big">knitted whole.</h2>
      <p class="mono">each part comes off the machine in one piece. no cutting, no sewing. <span class="confirm">[to confirm before launch]</span></p>
      <p class="mono">every piece is numbered.</p></div>
  </div>
</section>

<section class="sec">
  <div class="sec-head"><h2 class="big">kits</h2></div>
  <div class="compare">{"".join(kit_compare(k) for k in K)}</div>
</section>

<section class="sec">
  <div class="sec-head"><h2 class="big">worlds</h2><span class="mono">which one are you? <a href="worlds.html">find out</a></span></div>
  <ul class="worlds-strip">{WORLDS}</ul>
</section>

<section class="sec">
  <div class="sec-head"><h2 class="big">the wall</h2><span class="mono">made by you. numbered by us. tag @nei.nai.noi. <a href="wall.html">all of it</a></span></div>
  <div class="wall">{WALL}</div>
</section>

<section class="sec">
  <div class="sec-head"><h2 class="big">collectibles</h2><span class="mono">made by others, for the snap. <a href="collectibles.html">all collectibles</a></span></div>
  <div class="collabs">{"".join(collectible(c) for c in DATA["collectibles"][:3])}</div>
</section>

<section class="sec">
  <p class="big" style="font-size:clamp(28px,3vw,44px);margin-bottom:20px">get each drop early.</p>{signup()}
</section>
</main>''', cls='cobalt', current='')

# shop
page('shop.html', 'shop, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <div class="sec-head"><h1 class="huge">shop</h1></div>
  <div class="sec-head"><h2 class="big">looks</h2><span class="mono">complete looks, ready to wear and to take apart.</span></div>
  <div class="looks">{"".join(f'<div class="look" id="look-{l["no"]}"><div class="frame"><img src="{l["img"]}" alt="{e(l["alt"])}" loading="lazy"></div><div class="cap"><span>no. {l["no"]} {e(l["name"])}</span><span>{e(l["price"])}</span></div><button class="btn ghost" data-add="look {l["no"]} {e(l["name"])}">add to bag</button></div>' for l in L)}</div>
</section>
<section class="sec" id="kits">
  <div class="sec-head"><h2 class="big">kits</h2><span class="mono">drawings are suggestions. build your own.</span></div>
  <div class="kitpick">
    <div class="sizes" role="group" aria-label="kit size">{"".join(f'<button class="size" data-size="{k["size"]}" aria-pressed="{"true" if k["size"] == "m" else "false"}">{k["size"]}</button>' for k in K)}</div>
    <div>{"".join(f"""<div class="detail" id="kit-{k['size']}" data-kit="{k['size']}" {'' if k['size'] == 'm' else 'hidden'}>
      <div class="drawing" style="outline:var(--line);outline-offset:-1.5px;display:grid;place-items:center;aspect-ratio:1">{drawing(k['becomes'][1][1])}</div>
      <div style="display:flex;flex-direction:column;gap:14px">
        <p class="huge" style="font-size:180px">{k['size']}</p>
        <p class="mono">{e(k['says'])}</p><p class="mono">{e(k['parts'])}</p><p class="mono">kit {k['size']}  {e(k['price'])}</p>
        <button class="btn" data-add="kit {k['size']}">add kit {k['size']} to bag</button>
      </div></div>""" for k in K)}</div>
  </div>
</section>
</main>''', cls='acid', current='shop')

# collectibles: each one a product, credited to whoever made it
page('collectibles.html', 'collectibles, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <div class="sec-head"><h1 class="huge long">collectibles</h1><span class="mono">made by others, for the snap. numbered. few of each.</span></div>
  <div class="collabs full">{"".join(collectible(c, True) for c in DATA["collectibles"])}{YOU}</div>
</section>
</main>''', cls='acid', current='collectibles')

# worlds
page('worlds.html', 'worlds, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px"><div class="sec-head"><h1 class="huge">worlds</h1><span class="mono">you do not need to understand it.</span></div></section>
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
  <div class="sec-head"><h1 class="huge">the wall</h1><span class="mono">made by you. tag @nei.nai.noi. we choose what goes up.</span></div>
  <div class="chips" role="group" aria-label="filter" style="margin-bottom:28px"><button class="chip" data-filter="all" aria-pressed="true">all</button>{"".join(f'<button class="chip" data-filter="{w}" aria-pressed="false">{w}</button>' for w, _ in W)}</div>
  <div class="wall big">{"".join(f'<figure data-world="{x["world"]}"><img src="{x["img"]}" alt="a look made by someone else, {x["no"]}" loading="lazy"><figcaption>no. {x["no"]}  {e(x["by"])}</figcaption></figure>' for x in DATA["wall"])}</div>
</section>
</main>''', cls='cobalt', current='the wall')

# build: the field comes here
page('build.html', 'build, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <div class="sec-head"><h1 class="huge">build</h1><span class="mono">three parts. no rules.</span></div>
  <div class="split" style="align-items:start">
    <div class="three">
      <svg viewBox="-1 -0.1 2 6.2" role="img" aria-label="nei"><path class="part" d="{PARTS["nei"]}"/></svg>
      <svg viewBox="-2.05 2.45 4.1 3.65" role="img" aria-label="nai"><path class="part" d="{PARTS["nai"]}"/></svg>
      <svg viewBox="-2.05 -0.1 4.1 6.2" role="img" aria-label="noi"><path class="part" d="{PARTS["noi"]}"/></svg>
    </div>
    <div><p class="big" style="font-size:clamp(28px,3vw,44px)">the field comes here.</p>
    <p class="mono" style="margin-top:16px">drag nei, nai and noi onto a snap grid, join them, see the part count and the kit you need, and share the build as a link.</p></div>
  </div>
</section>
</main>''', current='build')

# bag
page('bag.html', 'bag, neinainoi', '''
<main>
<section class="sec" style="padding-top:40px">
  <div class="sec-head"><h1 class="huge">bag</h1></div>
  <ul class="lines" data-lines><li><span>empty.</span></li></ul>
  <div style="display:flex;gap:12px;margin-top:24px;flex-wrap:wrap"><button class="btn" disabled>checkout opens at launch</button><button class="btn ghost" data-clear>empty the bag</button></div>
  <p class="mono" style="margin-top:16px;color:var(--grey)">prices include vat and import duty. shipping is added at checkout. europe and the uk.</p>
</section>
</main>''', current='bag')

# index: plain text, every state one click away, no javascript needed
page('all.html', 'index, neinainoi', f'''
<main class="plain">
  <h1 class="big">index</h1>
  <h2>looks</h2><ul>{"".join(f'<li><a href="shop.html#look-{l["no"]}">no. {l["no"]} {e(l["name"])}</a><span>{e(l["price"])}</span></li>' for l in L)}</ul>
  <h2>kits</h2><ul>{"".join(f'<li><a href="shop.html#kit-{k["size"]}">kit {k["size"]}</a><span>{e(k["parts"])}  {e(k["price"])}</span></li>' for k in K)}</ul>
  <h2>pages</h2><ul><li><a href="index.html">home</a></li><li><a href="shop.html">shop</a></li><li><a href="collectibles.html">collectibles</a></li><li><a href="worlds.html">worlds</a></li><li><a href="wall.html">the wall</a></li><li><a href="build.html">build</a></li><li><a href="bag.html">bag</a></li></ul>
  <h2 id="shipping">shipping</h2><ul><li><span>europe and the uk. prices include vat and import duty. shipping is added at checkout.</span></li><li><span>[times and costs]</span></li></ul>
  <h2>collectibles</h2><ul>{"".join(f'<li><a href="collectibles.html#{c["no"].replace(" ", "")}">{e(c["no"])} {e(c["title"])} by {e(c["by"])}</a><span>{e(c["price"])}</span></li>' for c in DATA["collectibles"])}<li><a href="mailto:hello@neinainoi.com">make one with us</a></li></ul>
  <h2>contact</h2><ul><li><a href="mailto:hello@neinainoi.com">hello@neinainoi.com</a></li><li><a href="https://www.instagram.com/nei.nai.noi/">instagram @nei.nai.noi</a></li></ul>
  <h2 id="legal">legal</h2><ul><li><span>[legal notice, from the founder]</span></li></ul>
</main>''', current='')

print('written:', sorted(p.name for p in HERE.glob('*.html')))
