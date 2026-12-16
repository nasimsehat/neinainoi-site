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
D = 6.364                    # a nei at an eighth turn reaches 9 / sqrt 2 across and up


def bar(x, y, r=1):
    """A nei laid flat from x to x+9 (r=1) or standing (r=0)."""
    return ('nei', x, y, r)


# (parts, width, dots). Rotations are quarter turns; 0.5 marks an eighth turn (v, x, z only).
LETTERS = {
    'a': ([N0, bar(0, -2)], 9, []),                       # the arch with a bar that runs out: keshide
    'b': ([U0, ('nei', 0.5, 0, 0)], 5, []),
    'c': ([('nai', 5, -2.5, 3)], 5, []),
    'd': ([U0, ('nei', 4.5, 0, 0)], 5, []),
    'e': ([('nai', 5, -2.5, 3), bar(0, -2.5)], 9, []),
    'f': ([('nei', 4.5, 0, 0), ('nai', 6.5, -4, 0), bar(0, -4.5)], 9, []),   # r with a cross bar
    'g': ([U0, ('nei', 4.5, 4, 0), ('nai', 2.5, 4, 2)], 5, []),
    'h': ([N0, ('nei', 0.5, 0, 0)], 5, []),
    'i': ([('nei', 0.5, 0, 0)], 1, [(0.5, -10.5)]),
    'j': ([('nei', 4.5, 4, 0), ('nai', 2.5, 4, 2)], 5, [(4.5, -6.5)]),
    'k': ([('nei', 0.5, 0, 0), ('noi', 9.5, -4, 3)], 10, []),             # the fork on its side
    'l': ([('nei', 0.5, 0, 0)], 1, []),
    'm': ([N0, ('nai', 6.5, 0, 0)], 9, []),               # two arches share a leg: legs 4w apart
    'n': ([N0], 5, []),
    'o': ([('nai', 2.5, -5, 0), ('nai', 2.5, -5, 2)], 5, []),   # an arch over a bowl: the tall o
    'p': ([N0, ('nei', 0.5, 4, 0)], 5, []),
    'q': ([N0, ('nei', 4.5, 4, 0)], 5, []),
    'r': ([('nei', 0.5, 0, 0), ('nai', 2.5, -4, 0)], 5, []),   # one leg on the stem, one left open
    's': ([('nai', 5, -6.5, 3), ('nai', 5, -2.5, 1)], 10, []),  # two arches meet on one leg
    't': ([('nei', 4.5, 0, 0), bar(0, -5)], 9, []),
    'u': ([U0], 5, []),
    'v': ([('nei', D + 0.5, 0, -0.5), ('nei', D + 0.5, 0, 0.5)], 2 * D + 1, []),
    'w': ([U0, ('nai', 6.5, -5, 2)], 9, []),
    'x': ([('nei', 0.5, 0, 0.5), ('nei', D + 0.5, 0, -0.5)], D + 1, []),
    'y': ([('noi', 2.5, -5, 2)], 5, []),
    'z': ([bar(0, -D - 0.5), ('nei', 9 - D, -0.5, 0.5), bar(9 - D, -0.5)], 18 - D, []),
    '.': ([], 1, [(0.5, -0.6)]),
}
GAP, SPACE = 1.5, 4

# persian, isolated forms, drawn on the same baseline. the dots are buttons.
P_ALEF = [('nei', 0.5, 0, 0)]
P_BOAT = [bar(0, -0.5)]
P_JIM = [bar(0, -0.5), ('nai', 5, 1.5, 3)]
P_DAL = [('nai', 0.5, -2, 1)]
P_RE = [('nei', D + 0.5, -1, 2.5)]
# the bowl sits under the line; a nei laid on the line joins it to the teeth or the loop (founder, 16 dec)
P_BOWL = [('nai', 2.5, 0, 2)]
P_JOIN = [bar(4, -0.5)]
P_SIN = P_BOWL + P_JOIN + [('nai', 15, -5, 2), ('nai', 19, -5, 2)]
P_LOOP = [('nai', 5.5, -2.5, 1), ('nai', 5.5, -2.5, 3)]
P_SAD = P_BOWL + P_JOIN + [('nai', 14.5, -2.5, 1), ('nai', 14.5, -2.5, 3)]
P_TA = P_LOOP + [('nei', 1, -2.5, 0)]          # the stem rises from the loop's far left tip
P_AIN = [('nai', 5, -7, 3), ('nai', 5, -3, 3)]
P_FA = [bar(0, -0.5), ('nai', 6.5, -0.5, 0)]
P_QAF = [('nai', 2.5, 0, 2), ('nai', 6.5, 0, 0)]
P_KAF = [('nei', 8.5, 0, 0), bar(0, -0.5), ('nei', 8.5, -9, 2.5)]
P_LAM = [('nei', 4.5, 0, 0), ('nai', 2.5, 0, 2)]
P_MIM = P_LOOP + [('nei', 1, 6.5, 0)]          # the tail drops from the same tip: one piece
P_NUN = [('nai', 2.5, -5, 2)]
P_VAV = P_LOOP + [('nei', 10, 6.5, 0)]         # mim mirrored: the tail drops from the right tip
P_VAV2 = P_LOOP + [('nei', 10 - D, -2.5 + D, 0.5)]   # alternate: the tail leans back under the loop, like a 9
P_HE = [('nai', 2.5, -5, 0), ('nai', 2.5, -5, 2)]
P_YE = [('nai', 5, -6.5, 1), ('nai', 5, -2.5, 3)]


def dots(xs, y):
    return [(x, y) for x in xs]


PERSIAN = {
    'ا': (P_ALEF, 1, []),
    'ب': (P_BOAT, 9, dots([4.5], 1.5)),
    'پ': (P_BOAT, 9, dots([3, 4.5, 6], 1.5)),
    'ت': (P_BOAT, 9, dots([3.5, 5.5], -2)),
    'ث': (P_BOAT, 9, dots([3, 4.5, 6], -2)),
    'ج': (P_JIM, 9, dots([3], 1.5)),
    'چ': (P_JIM, 9, dots([2, 3.5], 1.5) + dots([2.75], 3)),
    'ح': (P_JIM, 9, []),
    'خ': (P_JIM, 9, dots([4.5], -2.5)),
    'د': (P_DAL, 5, []),
    'ذ': (P_DAL, 5, dots([2.5], -6.5)),
    'ر': (P_RE, D + 1, []),
    'ز': (P_RE, D + 1, dots([D], -3)),
    'ژ': (P_RE, D + 1, dots([D - 1, D + 0.5], -3) + dots([D - 0.25], -4.5)),
    'س': (P_SIN, 21.5, []),
    'ش': (P_SIN, 21.5, dots([16, 18], -7) + dots([17], -8.5)),
    'ص': (P_SAD, 19.5, []),
    'ض': (P_SAD, 19.5, dots([14.5], -7)),
    'ط': (P_TA, 10.5, []),
    'ظ': (P_TA, 10.5, dots([5.5], -6.5)),
    'ع': (P_AIN, 5, []),
    'غ': (P_AIN, 5, dots([3], -11)),
    'ف': (P_FA, 9, dots([6.5], -7)),
    'ق': (P_QAF, 9, dots([5.5, 7.5], -7)),
    'ک': (P_KAF, 9, []),
    'گ': (P_KAF + [('nei', 8.5, -11, 2.5)], 9, []),
    'ل': (P_LAM, 5, []),
    'م': (P_MIM, 10.5, []),
    'ن': (P_NUN, 5, dots([2.5], -7.5)),
    'و': (P_VAV, 10.5, []),
    'ه': (P_HE, 5, []),
    'ی': (P_YE, 10, dots([4, 6], 1.5)),
}


def layout(text, rtl=False):
    """Placed parts and dots for a line of text, and its width. Persian runs right to left."""
    table = PERSIAN if rtl else LETTERS
    x, parts, ds, items = 0.0, [], [], []
    for ch in text:
        if ch == ' ':
            x += SPACE
            continue
        ps, wd, dd = table[ch]
        items.append((ps, wd, dd, x))
        x += wd + GAP
    total = x - GAP if items else 0
    for ps, wd, dd, x0 in items:
        ox = total - x0 - wd if rtl else x0
        parts += [(p, ox + px, py, r) for p, px, py, r in ps]
        ds += [(ox + dx, dy) for dx, dy in dd]
    return parts, ds, total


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


def word(text, x=0, y=0, s=1, colour='#0A0A0B', dots=True, rtl=False):
    parts, ds, _ = layout(text, rtl)
    return f'<g transform="translate({x:g} {y:g}) scale({s:g})">{svg_parts(parts, ds if dots else (), colour)}</g>'


def width(text, rtl=False):
    return layout(text, rtl)[2]
