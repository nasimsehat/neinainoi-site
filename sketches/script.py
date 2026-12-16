"""The part script: letters built only from nei, nai and noi, at quarter turns, one limb wide.

Units are w. A letter has its origin at the left of the baseline, y up negative, like the parts.
Each entry is (parts, width), parts as (part, x, y, quarter turns) with the part's foot centre at x, y.
The dot of i is a button, not a part.
"""
import ast, pathlib, re
# one source for the outlines: read PARTS out of app/build.py without running it
_src = (pathlib.Path(__file__).resolve().parent.parent / 'app' / 'build.py').read_text()
PARTS = ast.literal_eval(re.search(r'^PARTS = (\{.*?^\})', _src, re.S | re.M).group(1))

N0 = ('nai', 2.5, 0, 0)      # arch up, standing on the line
U0 = ('nai', 2.5, -5, 2)     # arch down, hanging to the line
LETTERS = {
    'n': ([N0], 5),
    'u': ([U0], 5),
    'o': ([('nai', 2.5, -5, 0), ('nai', 2.5, -5, 2)], 5),   # an arch over a bowl: the tall o
    'i': ([('nei', 0.5, 0, 0)], 1),
    'l': ([('nei', 0.5, 0, 0)], 1),
    'a': ([N0, ('nei', 0, -2, 1)], 9),          # arch with a bar that runs out: the keshide
    'e': ([('nai', 5, -2.5, 3), ('nei', 0, -2.5, 1)], 9),
    'c': ([('nai', 5, -2.5, 3)], 5),
    'd': ([U0, ('nei', 4.5, 0, 0)], 5),
    'b': ([U0, ('nei', 0.5, 0, 0)], 5),
    'h': ([N0, ('nei', 0.5, 0, 0)], 5),
    'p': ([N0, ('nei', 0.5, 4, 0)], 5),
    'y': ([('noi', 2.5, -5, 2)], 5),
    't': ([('nei', 4.5, 0, 0), ('nei', 0, -5, 1)], 9),
    'm': ([N0, ('nai', 6.5, 0, 0)], 9),         # two arches share a leg: legs 4w apart
    'w': ([U0, ('nai', 6.5, -5, 2)], 9),
}
DOT = {'i'}
GAP, SPACE = 1.5, 4


def layout(text):
    """Placed parts and dots for a line of text, and its width."""
    x, parts, dots = 0.0, [], []
    for ch in text:
        if ch == ' ':
            x += SPACE
            continue
        ps, wd = LETTERS[ch]
        parts += [(p, x + px, py, r) for p, px, py, r in ps]
        if ch in DOT:
            dots.append((x + 0.5, -10.5))
        x += wd + GAP
    return parts, dots, x - GAP


def count(text):
    parts, _, _ = layout(text)
    c = {'nei': 0, 'nai': 0, 'noi': 0}
    for p, *_ in parts:
        c[p] += 1
    return c


def svg_parts(parts, dots=(), colour='#0A0A0B'):
    out = [f'<path transform="translate({x:g} {y:g}) rotate({r * 90})" d="{PARTS[p]}"/>' for p, x, y, r in parts]
    out += [f'<circle cx="{x:g}" cy="{y:g}" r="0.55" stroke="none" fill="{colour}"/>' for x, y in dots]
    return (f'<g fill="none" stroke="{colour}" stroke-width="1" stroke-linecap="butt">' + ''.join(out) + '</g>')


def word(text, x=0, y=0, s=1, colour='#0A0A0B', dots=True):
    parts, ds, _ = layout(text)
    return f'<g transform="translate({x:g} {y:g}) scale({s:g})">{svg_parts(parts, ds if dots else (), colour)}</g>'


def width(text):
    return layout(text)[2]
