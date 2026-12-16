# neinainoi website

This file is the standing brief for this repository. Read it fully before writing code.
Decisions marked DECIDED are fixed. Items marked OPEN must be asked about, not guessed.

## 1. What neinainoi is

neinainoi is a brand of wearable architecture. It sells three reconfigurable fabric parts
that the wearer joins with connectors to build garments, harnesses and body structures.
The pieces are worn on their own or over other clothes.

- Descriptor (DECIDED, 16 Dec, was "wearable architecture you build yourself."): "wearable architecture."
- Short signature (DECIDED): "build yourself." Used on a card inside the packaging.
- Character: severe and precise as an object, playful in use, can be kinky. References are
  Rick Owens and Matieres Fecales. Never cute, never streetwear.
- It is a brand, not a project. The voice is "we", meaning the team of neinainoi.
  The founder is not named or shown unless she adds herself.
- Price target: 800 to 1,500 EUR. The object is premium; the voice is dry and short.
- Audience is wide in age (10 to 80). The site may be strange, but nobody may get stuck.

## 2. The three parts

| Name | Old working name | Shape |
|---|---|---|
| nei | Band | straight bar |
| nai | Bend | arch |
| noi | Bone | wishbone, a stem that splits into two legs |

- DECIDED: this mapping is confirmed by the founder.
- The collective noun is always "parts". Never "modules", "units" or "pieces" in copy.
- Parts carry snap connection points along their length at a fixed pitch.

### Geometry rules (measured 29 Nov 2026 from the founder's final drawing)

- Every dimension resolves to one base unit: `w = 43.671 mm`, the width of a limb. Every part
  is one limb wide everywhere.
- nei: a bar, 9w tall. nai: an arch, 5w tall outside. noi: a stem 9w tall that splits into two
  legs. Heights, curves and button rows as measured from the drawing.
- DECIDED (founder, 29 Nov): the legs of nai and noi are 4w apart, centre to centre: the distance
  from button 1 to button 3 on nei, so the legs snap on every second button of nei. The drawing
  showed 3.33w; the rule wins, and the PDF should confirm it.
- Buttons: inset w/2 from the floor, then every 2w (rows at 0.5, 2.5, 4.5, 6.5, 8.5 w). The rows
  are the same on all three parts: nei 5 buttons, nai 5, noi 8. Leg buttons of nai and noi sit at 2w
  from centre.
- Outlines and buttons live in app/build.py (PARTS, BUTTONS), measured from the drawing to
  within about 0.05 w. The locked PDF replaces them in one commit when it arrives; never redraw
  by eye.
- Do not name the joining mechanism in public copy before launch. Copy says the parts "join".

## 3. Identity

### Identity v5 (DECIDED, 29 Nov 2026, supersedes the logo, colour and type below)

Source: the artifacts "neinainoi identity v5" and "neinainoi website draft". Where this block
and the older rules below disagree, this block wins.

- Ground signal white #EEF0F2, ink #0A0A0B. Chrome #C7CBD1 is the quiet ground.
- The seal: the red stamped mark (stamp red #C81E14, cinnabar #CE2A1D on the seal board).
  Red appears only inside the seal. Pressed, not printed. Black and clean versions exist.
- One loud colour per drop, never two at once: pink #F2357D, acid #C6F034 or cobalt #2238D6.
  Every page of the website and the holding page use cobalt (one colour across the site, 16 Dec) (it sets off the red seal; Ikko Tanaka for
  Issey Miyake as reference).
- The three parts have letters: nei I, nai U, noi Y, drawn the way they stand (arch up, legs
  down; founder rotated U and Y back, 29 Nov). Always drawn at
  one shared scale so every line has the same thickness.
- Title sizes (DECIDED 16 Dec): one size per role. Every home section title `.big`, every page
  title `.huge` (`.long` only to fit a long word). The hero wordmark and the drop number are the only
  graphic exceptions.
- Type: Unbounded (display, lowercase, tight, statements only), Geist (everything people
  read), Geist Mono (numbers, captions, credits, often set vertically).
- The name is always the drawn wordmark (vector, from the website draft), never typed.
- Huge and tiny. Collage runs off the edges. Nothing centred unless it is the seal.
- Audience: gen z and beyond, Asia first, then Europe. Bold, avant garde, playful, premium.
- Favicon: the seal traced from the clean black PNG (99.3% pixel match), black on light
  tabs, light on dark tabs; ico fallback on a white disc.

### Earlier identity (v1, kept for reference)

### Logo (DECIDED for paper card and hangtag)

The mark is called Idol: one nai as a head, one nei laid horizontally as shoulders, one noi
as a body. It uses exactly one of each part. The approved artwork is on
`assets/source/boards/Recommended_lockup.pdf`: nai (neon) stands on top of nei, nei shows
three snap points, noi hangs below. The board files are flat JPEGs, not vectors. Never
retrace them. The vector master is still needed before the Idol is used on the site.
The Idol does not appear on any public page before launch.

Primary lockup, measured on the board: Idol left, wordmark right. Wordmark width is 1.47 x
the Idol height; wordmark ink top sits 0.21 x Idol height below the Idol top; the gap is
0.21 x Idol height.

- Line thickness of the mark is never changed. To make it lighter, make it smaller.
- When the wordmark sits under the mark, it is sized to exactly the mark's width.

### Wordmark (DECIDED)

- "neinainoi", one word, always lowercase.
- Typeface: Sofia Sans Extra Condensed, weight 900.
- On dark or light grounds the middle syllable "nai" may be neon. On a neon ground the
  whole word is one ink.

### Case (DECIDED)

- The whole brand is lowercase, headlines included. neinainoi, nei, nai and noi are
  lowercase everywhere, in every typeface, no exceptions.
- Full sentences may start with a capital only in long running text such as terms.

### It must not look machine made (DECIDED, strict)

The founder does not want anything that reads as generated by an AI following default
design habits. Treat the following as banned unless she asks for them:

- Rows or grids of equal rounded cards. Tiles with a small caption above and below.
- Small uppercase monospace labels used as decoration, section numbers like 01 / 02.
- Gradients, glows, glass effects, soft shadows, pill buttons, emoji, stock icons.
- Centred hero with headline, subline and two buttons. Any landing page pattern.
- Explanatory microcopy. If something needs a sentence to explain it, redesign it.

What makes it hers instead: the real part outlines, the snap grid as the only layout
system, her own photographs and footage shown large and uncropped, and her own drawing
hand where illustration is needed. When unsure, remove rather than add.

### Type

| Role | Face | Weight |
|---|---|---|
| Wordmark, headlines | Sofia Sans Extra Condensed | 900 |
| Descriptive lines, body | Sofia Sans Extra Condensed | 500 |
| Part names, specs, prices, labels | Martian Mono | 400 |

- DECIDED: Instrument Serif is removed everywhere, including the web. The Type and colour
  board still shows it; the brief wins.
- Any repeated instance of the wordmark in one view uses one size, one weight and one
  letter spacing.

### Colour (DECIDED)

| Token | Hex | Use | Share |
|---|---|---|---|
| pitch | #0B0A0C | ground | about 68% |
| tar | #1B1A1D | raised surface | about 8% |
| ash | #8C8780 | spec text, hardware | about 6% |
| chalk | #EDEBE6 | parts, text | about 16% |
| neon | #9500FF | one accent | about 2% |

- Neon is exactly #9500FF. It must never drift toward pink or magenta.
- Neon marks one thing per composition. By default that thing is nai.
- Printed paper (hangtag, packaging card) is the exception: a full neon ground with
  pitch as the only ink. No white on neon.
- Do not set small text in neon on pitch. The contrast is about 3.4 to 1.

### Writing rules

- No em dashes and no en dashes anywhere, in copy or in UI.
- Short sentences. No exclamation marks. No marketing adjectives.
- Chinese and Japanese (DECIDED rule): every page title and every home section title carries
  one chinese and one japanese line directly beneath it. Body text, buttons, product names,
  captions and small subheads stay english only. Native speakers check them before launch.
- The name in Chinese and Japanese (founder, 15 Dec; native check before launch): Chinese 内耐挪
  (nèi nài nuó: inside, lasting, moved around), Japanese ネイナイノイ (katakana). Never 奶 or 乃 for nai.
  内 reads nei in Mandarin, nai in Japanese, noi in Cantonese: keep that story for press.
- Notes for the team are written [like this] on the preview and collected on app/guide.html
  and app/GUIDE.md. The site goes public only when none are left. No explanatory lines as copy.

## 4. The website

### Concept (DECIDED in direction)

The site behaves like the product. It is not an editorial scroll and not a portfolio grid.
The home page is a field of snap points on the pitch grid. Visitors drag nei, nai and noi
onto it and snap them together. Photographs, looks and text also hang from snap points.
One simple rule that becomes complex through use.

It should be the most unusual fashion site the visitor has seen: interactive, odd, and in
places not immediately obvious. Two things make that safe:

1. A plain text index is always one action away from any state. It lists looks, parts,
   prices, shipping and contact as ordinary links.
2. Cart and checkout are completely conventional.

### Sections

1. **Field (home).** The snap grid with loose parts. Building is the navigation.
2. **Looks.** Named configurations made by neinainoi. Each has a name, photographs and the kit
   that builds it (DECIDED 16 Dec: looks are not sold; kits are. A look shows its kit, never a price).
3. **Builder.** The visitor makes their own look on the grid, sees the live part count
   and price, and buys exactly that. This is the Field with a cart attached.
4. **Parts.** More parts, sold only in kits. DECIDED for now: a kit is a set of all three
   parts in equal numbers. Placeholder counts (founder, 16 Dec): 5, 10 and 15 of each part. Kits are
   named S, M, L in capitals (founder, 16 Dec): the one named exception to the lowercase rule, set in
   Geist, never in the display face. Internal keys stay s, m, l. Counts and names live in
   app/data.json (kits[].count, kits[].name). The home page shows per kit: the size, what it makes, its
   photographs and drawings, the price. Part counts and glyphs are on the shop only.
   No single parts. Kits by part type may come later, so keep the kit definition in data.
5. **The wall** (was Worn; worlds merged into it, 29 Nov). Photos and videos from posts that tag
   neinainoi, selected by the team. Filtered by who wears it: bold, playful, after dark (founder,
   15 Dec: where it is worn, over clothes or on skin, is said once in "what is neinainoi", not a filter). How posts get tagged is to be developed. No public upload.
6. **Index.** The plain text view described above.
7. **Collectibles (DECIDED name, 29 Nov).** Pieces made by brands, artists, architects and
   designers: colourways of the parts, objects for the snap, drawn parts. Each is a numbered,
   limited, sellable product, credited "by [name]". Own page; a small portion on home.
   Design the data model so a snap point can hold a third kind of object.

### Photography

- Shown as a numbered series that grows over time, not as seasonal campaigns.
- Backstage and work in progress footage is part of the series, not a separate area.

### What may be shown, and when (DECIDED)

The founder is not filing a design patent now. Her protection is timing: the system is
not shown until a press launch (design media such as designboom) that sends traffic to
the shop. Until she declares the launch:

- Public pages may show finished looks on a body. They may not show single parts laid
  flat, the connector in close up, assembly steps, or how the system works.
- The Field, the Builder and the Parts section therefore stay unpublished. Build them on
  a private preview URL only.
- Phase 0 is the only public page: a holding page at neinainoi.com with the wordmark,
  the descriptor, one cleared image and an email signup. Build this first.
- Phase 1 goes live on launch day, with the shop open.

### Location (DECIDED)

Brand copy never mentions where the company is registered, based or manufactured, and
never names a city or country as origin.

- DEFERRED: a shop selling to consumers in the EU must identify the seller and address in a
  legal notice. No entity or lawyer yet. Not needed before phase 1. Do not write it until the
  founder supplies the exact text. A registered seller is a launch dependency for Shopify.

## 5. Technical direction

- Hosting is static: Cloudflare Pages or Netlify. The domain is at Porkbun.
- Prefer a small stack: Vite, TypeScript, SVG for parts and the grid. Add a framework
  only when a concrete need appears, and say why.
- Parts are data. One definition per part (path, snap points, name, price) drives the
  Field, the Builder, look recipes and the cart.
- A look is a list of placed parts (part, position, rotation, which snaps are joined). The
  same structure serialises to a URL so any build can be shared and reopened.
  Built: app/field.js. Code format #b-... : per part a letter (i nei, u nai, y noi), quarter
  turns 0 to 3, then x and y on a half-unit grid as two base-36 digits each (value*2+600).
  build.py writes the same codes for drawings, looks and wall posts.
- Snapping is geometric: two snap points join when they coincide on the pitch grid.
- Must work with touch, mouse and keyboard. Must work on a phone.
- Respect reduced motion. Every image has alt text. The Index works without JavaScript.
- Commerce (DECIDED): Shopify used headless. This site is the front; Shopify handles cart,
  checkout, tax and orders. Integrate in phase 1, not before.
- Currency: EUR only. Shipping: Europe and UK. Language: English, with short secondary lines
  in Chinese and Japanese on key headings (app/build.py CJK). They must be checked by native
  speakers before launch.
- Prices shown to consumers include VAT and import duty (EU and UK law require tax-inclusive
  display). Shipping: OPEN. Recommended: free shipping built into the price; until decided the
  site says shipping is added at checkout. Goods ship from China.
  Rates are placeholders until a customs broker confirms the duty code.
- Email signup (DECIDED): no third party visible anywhere. The form posts to our own
  `/api/subscribe` (Cloudflare Pages Function, `lib/signup.js`). The list is stored in
  Cloudflare D1. Single step (DECIDED by the founder): signing up puts the address on the list
  and sends one welcome email. No confirmation click. Mail goes from hello@neinainoi.com through Resend, unbranded.
  Both emails point to instagram @nei.nai.noi. The list moves to Shopify at launch.
- Hosting: Cloudflare Pages. The private preview sits behind Cloudflare Access.
- Screen size of w: 24 px at phone width, growing with the viewport (`--w` in CSS).
- Manufacturing (DIRECTION, not yet confirmed): the founder is pushing for 3D knitting, each
  part knitted whole, no cut and sew. Copy about it stays marked [to confirm before launch]
  until she confirms it is real. No general environmental claims at any time.

## 6. How to work in this repository

- Ask before guessing. One clear recommendation, not a menu of options.
- Make small targeted edits. Do not rewrite files that work.
- Verify geometry and text fit by rendering and measuring, never by eye or estimate.
- Request source files (vector, PDF) before reconstructing any asset.
- Never rename a public identifier for a part once it is in use.

## 7. Repository layout

- `holding/` is the phase 0 page, plain static files, deployed to neinainoi.com. The founder
  asked for it to be as simple as a "coming soon" page: wordmark, descriptor, the film,
  signup. That request is the exception to the landing page ban for this page only.
- The private preview app (Field, Builder) will live in `app/`.
- `assets/source/` holds the founder's originals. Never edit them.

## 8. Assets the founder will provide

Place under `/assets/source/` and do not edit:

- The locked PDF with the three part outlines.
- Exports of the approved identity boards: logo, hangtag front and back, hard paper card,
  packaging card, connector caps A to F.
- Photoshoots, backstage footage, and the airport X-ray image of a suitcase full of parts.

## 9. Accounts and handles

- Instagram: @nei.nai.noi (https://www.instagram.com/nei.nai.noi/). Not @neinainoi.
- Email: hello@neinainoi.com, forwarded by Porkbun.
