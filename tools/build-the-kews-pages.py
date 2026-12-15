#!/usr/bin/env python3
"""
Build /projects/the-kews-kew-green.html and /projects/the-kews-kew-woods.html
in the same layout as /projects/riveria-garden-wawari.html.

To add a floor plan: save it as photos/the-kews/<name>-floor-plan.jpg, add
plan='<name>-floor-plan' to that house type below, then run:
    python3 tools/build-the-kews-pages.py jbresidence-site
"""
import re, sys, html
from urllib.parse import quote

SITE = sys.argv[1]
tpl = open(f'{SITE}/projects/riveria-garden-wawari.html', encoding='utf-8').read()
CSS = re.search(r'<style>\n(.*?)\n  </style>', tpl, re.S).group(1)
CSS += """
    .rg-phase { display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 16px; margin: 64px 0 0; padding-bottom: 14px; border-bottom: 2px solid var(--rg-navy); }
    .rg-phase h3 { margin: 0; color: var(--rg-navy); font-family: 'Libre Baskerville', serif; font-size: 1.45rem; }
    .rg-phase span { color: var(--rg-muted); font-size: .9rem; }
    .rg-phase + .rg-products { margin-top: 28px; }
    .rg-faq { max-width: 860px; margin: 40px auto 0; display: grid; gap: 12px; }
    .rg-faq details { border: 1px solid #d8e5ec; border-radius: 12px; background: #fff; padding: 18px 22px; }
    .rg-faq summary { cursor: pointer; color: var(--rg-navy); font-weight: 700; line-height: 1.5; }
    .rg-faq p { margin: 12px 0 0; color: var(--rg-muted); line-height: 1.7; }
    .rg-faq a, .rg-sam-copy a:not(.rg-btn), .rg-related a, .rg-product-note a { color: var(--rg-blue); }
    .rg-related { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 14px; margin-top: 34px; }
    .rg-related a { display: block; padding: 20px 22px; border: 1px solid #d8e5ec; border-radius: 12px; background: #fff; color: var(--rg-navy); font-weight: 700; text-decoration: none; line-height: 1.45; }
    .rg-plan-media { grid-column: 2; position: relative; display: flex; flex-direction: column; justify-content: center; gap: 16px; min-height: 440px; padding: 60px 28px 22px; background: #fff; border-left: 1px solid #d8e5ec; }
    .rg-plan-link { display: block; width: 100%; cursor: zoom-in; }
    .rg-plan-link img { width: 100%; height: auto; display: block; }
    .rg-plan-tag { position: absolute; top: 16px; left: 16px; padding: 6px 11px; border-radius: 999px; background: var(--rg-navy); color: #fff; font-size: .7rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }
    .rg-plan-foot { display: flex; align-items: center; justify-content: space-between; gap: 14px; }
    .rg-plan-thumb { width: 130px; flex: none; border-radius: 8px; box-shadow: 0 6px 18px rgba(16,40,63,.18); }
    .rg-plan-hint { color: var(--rg-muted); font-size: .78rem; }
    .rg-img-wrap { grid-column: 2; position: relative; }
    .rg-img-wrap .rg-product-image { grid-column: auto; height: 100%; }
    .rg-img-wrap .rg-plan-tag { background: rgba(16,40,63,.85); }
    @media (max-width: 900px) { .rg-plan-media, .rg-img-wrap { grid-column: 1; grid-row: 1; border-left: 0; border-bottom: 1px solid #d8e5ec; } .rg-plan-media { min-height: 0; padding: 56px 14px 16px; } }
    @media (max-width: 640px) { .rg-plan-thumb { width: 92px; } }
    .rg-siteplan { margin: 40px 0 0; padding: 22px; border: 1px solid #d8e5ec; border-radius: 16px; background: #fff; box-shadow: 0 18px 48px rgba(16,40,63,.08); }
    .rg-siteplan a { display: block; cursor: zoom-in; }
    .rg-siteplan img { width: 100%; height: auto; display: block; }
    .rg-siteplan figcaption { margin-top: 12px; color: var(--rg-muted); font-size: .84rem; }
    @media (max-width: 640px) { .rg-siteplan { padding: 10px; } }
    .rg-related a span { display: block; margin-top: 6px; color: var(--rg-muted); font-size: .84rem; font-weight: 400; }"""

WA = 'https://wa.me/601156348518?text='
def wa(msg): return WA + quote(msg, safe='')
def esc(s): return html.escape(s, quote=True)

def img(name, alt, hero=False):
    # 790px source images: one 720w WebP copy is made by tools/make-responsive-images.py
    src = f'../photos/the-kews/{name}.jpg'
    srcset = f'/img-r/photos/the-kews/{name}-720.webp 720w, {src} 790w'
    if hero:
        return f'<img class="rg-hero-media" fetchpriority="high" src="{src}" srcset="{srcset}" sizes="100vw" alt="{esc(alt)}">'
    return f'src="{src}" srcset="{srcset}" sizes="(max-width: 860px) 100vw, 860px" alt="{esc(alt)}" loading="lazy" decoding="async"'

def product(p, precinct):
    specs = ''.join(f'<div class="rg-product-spec"><small>{k}</small><strong>{v}</strong></div>' for k, v in p['specs'] if 'price' not in k.lower())
    msg = f"Hi Sam, please send me the latest price, floor plan and available units for {precinct} {p['name']} at The Kews."
    alt = p["name"] + " at The Kews " + precinct
    if p.get('plan'):
        plan = f'../photos/the-kews/{p["plan"]}.jpg'
        media = (f'<div class="rg-plan-media"><span class="rg-plan-tag">Floor plan</span>'
                 f'<a class="rg-plan-link" href="{plan}" target="_blank" rel="noopener" aria-label="Open the {esc(p["name"])} floor plan in full size">'
                 f'<img src="{plan}" alt="{esc(alt)} ground and first floor plan" loading="lazy" decoding="async"></a>'
                 f'<div class="rg-plan-foot"><span class="rg-plan-hint">Tap the plan to enlarge. Exterior shown on the right.</span>'
                 f'<img class="rg-plan-thumb" src="/img-r/photos/the-kews/{p["img"]}-720.webp" alt="{esc(alt)} exterior, developer artist impression" loading="lazy" decoding="async"></div></div>')
    else:
        media = (f'<div class="rg-img-wrap"><img class="rg-product-image" {img(p["img"], alt + " - developer artist impression")}>'
                 f'<span class="rg-plan-tag">Floor plan on request</span></div>')
    return (f'<article class="rg-product">{media}<div class="rg-product-body">\n'
            f'          <span class="rg-product-label">{p["label"]}</span><h3>{p["name"]}</h3>\n'
            f'          <div class="rg-product-specs">{specs}</div>\n'
            f'          <p class="rg-product-note">{p["note"]}</p>\n'
            f'          <a class="rg-btn rg-btn-dark" href="{wa(msg)}" target="_blank" rel="noopener">Ask about {p["name"]}</a>\n'
            f'        </div></article>')

FAQ_COMMON_LOC = ('The Kews is at Tanjung Kupang, Gelang Patah, in the Iskandar Puteri city council area (MBIP), on the western side of Johor near the Second Link to Tuas. '
                  'The developer names Senibong Golf Club, the Sultan Abu Bakar CIQ Complex (Second Link), EduCity, Gleneagles Hospital Medini, Mall of Medini, Eco Galleria, Legoland Malaysia and Leisure Farm as nearby landmarks. '
                  'The developer\'s Kew Woods brochure gives straight distances from Kew Woods: Senibong Golf Club 100 m, Nusajaya Tech Park 5 km, EduCity 9 km, Gleneagles Hospital Medini and Legoland Malaysia 10 km, Puteri Harbour 15 km and Singapore 21 km. Drive times depend on traffic and the checkpoint queue, so test the drive at the times you will travel.')
FAQ_FOREIGN = ('Foreigners can buy landed homes in Johor, but each purchase needs Johor State Authority consent and must meet the state\'s minimum price rules for that property type. '
               'Rules are reviewed from time to time, so I check the exact unit before you book. See my <a href="/articles/singaporean-buying-property-jb-guide">Singaporean buyer guide to JB property</a> for the full cost and approval steps.')

PROJECTS = {
 'kew-green': dict(
  slug='the-kews-kew-green', name='Kew Green', site_plan='kew-green-site-plan', site_cap='Kew Green site plan: Phase 1 link homes (Pine, Fir, Elm) and Phase 2 link, cluster and semi-D homes (Palm, Cassia, Birch, Oak).', other='Kew Woods', other_slug='the-kews-kew-woods',
  title='The Kews Kew Green - Freehold Link, Cluster &amp; Semi-D | Sam Tee',
  desc='The Kews Kew Green, Gelang Patah: freehold link, cluster and semi-D homes from RM1,063,000. Compare 9 house types, sizes and completion dates.',
  og_title='The Kews Kew Green - Freehold Landed Homes near Second Link',
  og_desc='Compare the 9 Kew Green house types: Pine, Fir, Elm, Palm, Cassia, Oak and Birch. Get current prices and floor plans from Sam Tee.',
  hero='kew-green-oak', hero_alt='Kew Green Oak semi-detached home at The Kews, developer artist impression',
  h1='Freehold landed homes, from first home to multi-generation.',
  hero_copy='Kew Green is the first precinct of The Kews by WM Senibong at Tanjung Kupang, Gelang Patah. Nine house types across two phases, from a 20\' × 70\' link home to a semi-D with a basement.',
  pills=['Freehold', 'Link · Cluster · Semi-D', '9 house types · 2 phases'],
  stats=[('RM1.06M – 3.81M', 'Price range, Phase 1 & 2'), ('Freehold', 'Land tenure'), ('2,003–4,975 sq ft', 'Built-up range'), ('2027 · 2028', 'Expected completion')],
  types_title='Nine house types. Two phases.',
  types_intro='Start with the space your family needs. Kew Green 1 is link homes only. Kew Green 2 adds a wider link home, cluster homes and semi-detached homes. Land size describes the lot; built-up describes the house. Tap a floor plan to enlarge it.',
  phases=[
   ('Kew Green 1', 'Pine, Fir & Elm · 171 link homes · RM1,063,000 – RM2,099,000 · expected completion October 2027', [
    dict(name='Pine', img='kew-green-pine', plan='kew-green-pine-floor-plan', label="20' × 70' · Double-storey link",
         specs=[('Published price', 'From RM1,063,000'), ('Land size', "20' × 70'"), ('Built-up', '2,003 sq ft'), ('Bedrooms / bathrooms', '4 / 4'), ('Units', '55')],
         note='The entry point to Kew Green. A ground-floor bedroom with its own bathroom sits beside the kitchen, useful for a parent or helper. Three bedrooms and a family area upstairs.'),
    dict(name='Fir', img='kew-green-fir', plan='kew-green-fir-floor-plan', label="22' × 80' · Double-storey link",
         specs=[('Price', 'Ask Sam'), ('Land size', "22' × 80'"), ('Built-up', '2,581 sq ft'), ('Bedrooms / bathrooms', '4 / 4'), ('Units', '77')],
         note="A wider and deeper lot than Pine. Bedroom 4 and its bathroom are on the ground floor near the foyer, with the kitchen and patio at the back. Three bedrooms and a family area upstairs."),
    dict(name='Elm', img='kew-green-elm', plan='kew-green-elm-floor-plan', label="22' × 90' · Three-storey link",
         specs=[('Price', 'Ask Sam'), ('Land size', "22' × 90'"), ('Built-up', '3,433 sq ft'), ('Bedrooms / bathrooms', '4 / 6'), ('Units', '39')],
         note='Three floors. Bedroom 4 is on the ground floor at the front. The master bedroom and two more bedrooms are on the first floor. The second floor is an entertainment area with its own bathroom and balcony.'),
   ]),
   ('Kew Green 2', 'Palm, Cassia, Oak & Birch · 160 units · RM1,397,000 – RM3,814,000 · expected completion September 2028', [
    dict(name='Palm', img='kew-green-palm', plan='kew-green-palm-floor-plan', label="24' × 70' · Double-storey link",
         specs=[('Published price', 'RM1,397,000 – RM1,891,000'), ('Land size', "24' × 70'"), ('Built-up', '2,497 sq ft'), ('Bedrooms / bathrooms', '4 / 4'), ('Units', '16')],
         note="A 24' frontage, wider than the Kew Green 1 link homes, with two store rooms, a patio and an upstairs balcony."),
    dict(name='Cassia', img='kew-green-cassia', plan='kew-green-cassia-floor-plan', label="34' × 75' · Double-storey cluster",
         specs=[('Published price', 'RM1,655,000 – RM2,198,000'), ('Land size', "34' × 75'"), ('Built-up', '2,710 sq ft (2,787 sq ft with balcony)'), ('Bedrooms / bathrooms', '4 / 5'), ('Units', '76 (60 + 16 with balcony)')],
         note='A cluster home with a wet and dry kitchen, two store rooms and a ground-floor bedroom with its own bathroom. The balcony version adds a balcony off the first floor.'),
    dict(name='Oak', img='kew-green-oak', plan='kew-green-oak-floor-plan', label="39'–45' × 90' · Three-storey semi-D",
         specs=[('Published price (Oak & Birch)', 'RM2,648,000 – RM3,814,000'), ('Land size', "39' / 40' / 45' × 90'"), ('Built-up', '4,679 sq ft (4,975 sq ft with basement)'), ('Bedrooms / bathrooms', '6 / 7 + powder room'), ('Units', '56 (50 + 6 with basement)')],
         note='The largest Kew Green home. Bedroom 5 is on the ground floor, four bedrooms are on the first floor, and a junior master suite with an entertainment area is on the second floor. In the 6 basement units, that suite sits on a lower ground floor that opens to a garden patio. <a href="../photos/the-kews/kew-green-oak-basement-floor-plan.jpg" target="_blank" rel="noopener">See the basement plan</a>.'),
    dict(name='Birch', img='kew-green-birch', plan='kew-green-birch-floor-plan', label="39' × 90'/120' · Double-storey semi-D",
         specs=[('Published price (Oak & Birch)', 'RM2,648,000 – RM3,814,000'), ('Land size', "39' × 90' or 39' × 120'"), ('Built-up', '3,660 – 4,091 sq ft'), ('Bedrooms / bathrooms', '5 / 6 + powder room'), ('Units', '12')],
         note='A two-storey semi-D on a 90 ft or 120 ft deep lot. Bedroom 5 is on the ground floor; the master bedroom and three more bedrooms are upstairs. The plan shows both versions.'),
   ]),
  ],
  fac_img='kew-green-guardhouse', fac_alt='Kew Green guarded entrance, developer artist impression',
  fac_title='Guarded entry and township facilities.',
  facilities=['Kew Green guarded entrance', 'Township clubhouse and swimming pool', 'Outdoor gym', 'Playgrounds and community pavilion', 'Open lawns and parks'],
  take_h='For families who want a new freehold landed home on the Second Link side of JB.',
  take=['Kew Green gives you a clear ladder of choices in one precinct: a link home from about RM1.06 million, wider cluster homes, and large semi-Ds for families who want space for parents or older children.',
        'It is worth a look if you or your family often drive through the Second Link to Tuas, or if you want a quieter residential setting away from the busier Medini and Eco Botanic commercial areas.'],
  tradeoff='This is a new launch with completion expected in October 2027 (Kew Green 1) and September 2028 (Kew Green 2). You will need a car for shopping, dining and school runs, and the surrounding area is still developing.',
  faq=[
   ('What is the tenure of Kew Green?', 'Freehold, for both Kew Green 1 and Kew Green 2.'),
   ('What is the starting price?', 'The published starting price is RM1,063,000 for a Pine link home in Kew Green 1. Prices, promotions and availability change, so ask me for the current price of the exact unit. The developer\'s price list also shows a 15% discount for Bumiputera buyers.'),
   ('When will Kew Green be completed?', 'Kew Green 1 (Pine, Fir, Elm) is expected to complete in October 2027. Kew Green 2 (Palm, Cassia, Oak, Birch) is expected in September 2028.'),
   ('Where is The Kews?', FAQ_COMMON_LOC),
   ('Can foreigners or Singaporeans buy at Kew Green?', FAQ_FOREIGN),
   ('What is the difference between Kew Green and Kew Woods?', 'Both are freehold precincts of The Kews by the same developer. Kew Green completes earlier (2027–2028) and has the lowest entry price plus semi-D homes. Kew Woods 1 completes in January 2029, and Kew Woods 2 adds cluster homes and a two-unit linked bungalow. <a href="/projects/the-kews-kew-woods">Compare Kew Woods</a>.'),
  ],
  wa_main="Hi Sam, I'm interested in The Kews Kew Green. My budget is RM____ and my goal is own stay / investment. Please send me the latest available units and prices.",
  cta_title='Which Kew Green home fits you?',
  price_range='From RM1,063,000', card_desc='Freehold link, cluster and semi-D homes by WM Senibong at Gelang Patah, near the Second Link.',
 ),
 'kew-woods': dict(
  slug='the-kews-kew-woods', name='Kew Woods', site_plan='kew-woods-site-plan', site_cap='Kew Woods site plan: Phase 1 Maple and Cedar link homes, and Phase 2 Cedar link homes, Acacia and Banyan cluster homes and the Redwood linked bungalow.', other='Kew Green', other_slug='the-kews-kew-green',
  title='The Kews Kew Woods - Freehold Terrace, Cluster &amp; Link Bungalow | Sam Tee',
  desc='The Kews Kew Woods, Gelang Patah: freehold terrace, cluster and link-bungalow homes from RM1,222,000. Compare 8 house types, sizes and completion dates.',
  og_title='The Kews Kew Woods - Freehold Landed Homes near Second Link',
  og_desc='Compare the 8 Kew Woods house types: Maple, Cedar, Acacia, Banyan and Redwood. Get current prices and floor plans from Sam Tee.',
  hero='kew-woods-banyan', hero_alt='Kew Woods Banyan three-storey cluster home at The Kews, developer artist impression',
  h1='Bigger freehold homes, with room for every generation.',
  hero_copy='Kew Woods is the second precinct of The Kews by WM Senibong at Tanjung Kupang, Gelang Patah. Eight house types across two phases, from a 20\' × 70\' terrace to a three-storey link bungalow with a private lift.',
  pills=['Freehold', 'Terrace · Cluster · Link Bungalow', '8 house types · 2 phases'],
  stats=[('From RM1.222M', 'Phase 1 starting price'), ('Freehold', 'Land tenure'), ('2,137–5,001 sq ft', 'Built-up range'), ('Jan 2029', 'Phase 1 completion')],
  types_title='Eight house types. Two phases.',
  types_intro='Kew Woods 1 is terrace homes. Kew Woods 2 adds a larger Cedar terrace, cluster homes and the two-unit Redwood link bungalow. Land size describes the lot; built-up describes the house. Tap a floor plan to enlarge it.',
  phases=[
   ('Kew Woods 1', 'Maple & Cedar terrace homes · 163 units · RM1,222,000 – RM2,538,000 · expected completion January 2029', [
    dict(name='Maple (Type A5)', img='kew-woods-maple-a5', plan='kew-woods-maple-a5-floor-plan', label="20' × 70' · Double-storey terrace",
         specs=[('Published price', 'RM1,222,000 – RM1,725,000'), ('Land size', "20' × 70'"), ('Built-up', '2,137 sq ft'), ('Bedrooms / bathrooms', '4 / 4'), ('Units', '62')],
         note='The entry point to Kew Woods. A ground-floor bedroom with its own bathroom beside the kitchen, and three bedrooms plus a family area upstairs.'),
    dict(name='Maple (Type A4)', img='kew-woods-maple-a4', plan='kew-woods-maple-a4-floor-plan', label="22' × 70' · Double-storey terrace",
         specs=[('Published price', 'RM1,344,000 – RM1,688,000'), ('Land size', "22' × 70'"), ('Built-up', '2,350 sq ft'), ('Bedrooms / bathrooms', '4 / 4'), ('Units', '28')],
         note="The wider version of Maple, with the same four-bedroom plan, more built-up space and a rear garden terrace."),
    dict(name='Cedar (Type A3)', img='kew-woods-cedar-a3', plan='kew-woods-cedar-a3-floor-plan', label="22' × 70' · Three-storey terrace",
         specs=[('Published price', 'RM1,599,000 – RM2,012,000'), ('Land size', "22' × 70'"), ('Built-up', '3,156 – 3,183 sq ft'), ('Bedrooms / bathrooms', '5 / 5'), ('Units', '53')],
         note='Three floors on a 22\' lot. A ground-floor bedroom beside the kitchen, three bedrooms and a family area on the first floor, and a second-floor junior master suite with a rumpus area.'),
    dict(name='Cedar (Type A1)', img='kew-woods-cedar-a1', plan='kew-woods-cedar-a1-floor-plan', label="22' × 100' · Three-storey terrace",
         specs=[('Published price', 'RM2,130,000 – RM2,538,000'), ('Land size', "22' × 100'"), ('Built-up', '4,256 – 4,311 sq ft'), ('Bedrooms / bathrooms', '5 / 5'), ('Units', '20')],
         note='The largest Cedar, on a deep 100 ft lot. A courtyard and wet and dry kitchen downstairs, and a private second-floor junior master suite with its own rumpus room and pantry.'),
   ]),
   ('Kew Woods 2', 'Cedar, Acacia, Banyan & Redwood · terrace, cluster and linked bungalow homes', [
    dict(name='Cedar (Type A2)', img='kew-woods-cedar-a2', label="22' × 80' · Three-storey terrace",
         specs=[('Published price', 'RM1,922,000 – RM2,295,000'), ('Land size', "22' × 80'"), ('Built-up', '3,659 – 3,702 sq ft'), ('Bedrooms / bathrooms', '5 / 5'), ('Units', '14')],
         note='The same three-level plan as Cedar A1 on a shorter 80 ft lot, with a second-floor junior master suite. The Phase 2 site plan also has some 22\' × 100\' Cedar homes.'),
    dict(name='Acacia', img='kew-woods-acacia', label="34' × 70' · Double-storey cluster",
         specs=[('Published price', 'RM1,925,000 – RM2,306,000'), ('Land size', "34' × 70'"), ('Built-up', '2,895 sq ft'), ('Bedrooms / bathrooms', '5 / 5'), ('Units', '32')],
         note='A cluster home with five bedrooms on two floors, a wet and dry kitchen, a store room and an upstairs balcony.'),
    dict(name='Banyan', img='kew-woods-banyan', label="34' × 70' · Three-storey cluster",
         specs=[('Published price', 'RM2,238,000 – RM2,528,000'), ('Land size', "34' × 70'"), ('Built-up', '3,868 sq ft'), ('Bedrooms / bathrooms', '5 / 6'), ('Units', '32')],
         note='Three floors on a cluster lot. A ground-floor bedroom, three bedrooms on the first floor and a private second-floor junior master suite with a pantry and rumpus room.'),
    dict(name='Redwood', img='kew-woods-redwood', label="45' × 70' · Three-storey link bungalow",
         specs=[('Published price', 'RM3,186,000 – RM3,390,000'), ('Land size', "45' × 70'"), ('Built-up', '4,865 – 5,001 sq ft'), ('Bedrooms / bathrooms', '6+1 / 7'), ('Units', '2 only')],
         note='The largest home at The Kews, with a private lift to every level and a basement junior master suite that opens to a garden patio. Only two units are being built.'),
   ]),
  ],
  fac_img='township-aerial', fac_alt='The Kews township park and pool, developer artist impression',
  fac_title='Shared township facilities.',
  facilities=['Guarded entry', 'Township clubhouse and swimming pool', 'Outdoor gym', 'Playgrounds and community pavilion', 'Open lawns and parks'],
  take_h='For bigger families who want more floors, more bedrooms and a freehold title.',
  take=['Kew Woods leans towards larger homes. Most types have five bedrooms, and the three-storey Cedar and Banyan plans give older children or parents a private top floor.',
        'If you drive through the Second Link to Tuas and want a large new landed home in a quieter part of Iskandar Puteri, it is worth comparing with Kew Green and other freehold landed launches.'],
  tradeoff='Kew Woods 1 is expected to complete in January 2029, and Kew Woods 2 later, so this is a long wait. You will need a car for daily errands, and the surrounding area is still developing.',
  faq=[
   ('What is the tenure of Kew Woods?', 'Freehold, for both Kew Woods 1 and Kew Woods 2.'),
   ('What is the starting price?', 'The published starting price is RM1,222,000 for a Maple (Type A5) terrace home in Kew Woods 1. Prices, promotions and availability change, so ask me for the current price of the exact unit. The developer\'s price list also shows a 15% discount for Bumiputera buyers.'),
   ('When will Kew Woods be completed?', 'Kew Woods 1 (Maple, Cedar A1 and A3) is expected to complete in January 2029, according to the developer\'s approved advertisement. Ask me for the latest Kew Woods 2 timeline.'),
   ('Where is The Kews?', FAQ_COMMON_LOC),
   ('Can foreigners or Singaporeans buy at Kew Woods?', FAQ_FOREIGN),
   ('What is the difference between Kew Woods and Kew Green?', 'Both are freehold precincts of The Kews by the same developer. Kew Green completes earlier (2027–2028), has a lower entry price and offers semi-D homes. Kew Woods 1 completes in January 2029, and Kew Woods 2 adds cluster homes and the two-unit Redwood linked bungalow. <a href="/projects/the-kews-kew-green">Compare Kew Green</a>.'),
  ],
  wa_main="Hi Sam, I'm interested in The Kews Kew Woods. My budget is RM____ and my goal is own stay / investment. Please send me the latest available units and prices.",
  cta_title='Which Kew Woods home fits you?',
  price_range='From RM1,222,000', card_desc='Freehold terrace, cluster and link-bungalow homes by WM Senibong at Gelang Patah, near the Second Link.',
 ),
}

def build(d):
    url = f'https://thejbresidence.com/projects/{d["slug"]}'
    n = d['name']
    phases = ''
    for ph, sub, items in d['phases']:
        phases += f'\n      <div class="rg-phase"><h3>{ph}</h3><span>{sub}</span></div>\n      <div class="rg-products">\n        ' + '\n        '.join(product(p, n) for p in items) + '\n      </div>'
    stats = ''.join(f'<div class="rg-stat"><strong>{a}</strong><span>{b}</span></div>' for a, b in d['stats'])
    pills = ''.join(f'<span class="rg-pill">{p}</span>' for p in d['pills'])
    facs = ''.join(f'<li>{f}</li>' for f in d['facilities'])
    take = ''.join(f'<p>{t}</p>' for t in d['take'])
    faq = '\n        '.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in d['faq'])
    landmarks = ['Senibong Golf Club: 100 m', 'Nusajaya Tech Park: 5 km', 'EduCity: 9 km', 'Gleneagles Hospital Medini and Legoland Malaysia: 10 km', 'X Park Sunway Iskandar: 11 km', 'Puteri Harbour: 15 km', 'Port of Tanjung Pelepas: 16 km', 'Singapore: 21 km', 'Senai International Airport: 34 km']
    lm = ''.join(f'<li>{x}</li>' for x in landmarks)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <!-- Google Tag Manager -->
  <script>/* GTM loads on first interaction or 3s after page load, to keep the page fast */(function(w,d,i){{w.dataLayer=w.dataLayer||[];w.dataLayer.push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var done=0,ev=['scroll','pointerdown','keydown','touchstart'];function load(){{if(done)return;done=1;ev.forEach(function(e){{w.removeEventListener(e,load,true)}});var j=d.createElement('script');j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;d.head.appendChild(j)}}ev.forEach(function(e){{w.addEventListener(e,load,{{capture:true,passive:true}})}});if(d.readyState==='complete')setTimeout(load,3000);else w.addEventListener('load',function(){{setTimeout(load,3000)}})}})(window,document,'GTM-MZJ9L88');</script>
  <!-- End Google Tag Manager -->
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{d["title"]}</title>
  <meta name="description" content="{d["desc"]}">
  <link rel="canonical" href="{url}">
  <meta property="og:title" content="{d["og_title"]}">
  <meta property="og:description" content="{d["og_desc"]}">
  <meta property="og:image" content="https://thejbresidence.com/photos/the-kews/{d["hero"]}.jpg">
  <link rel="stylesheet" href="../style.css">
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Residence",
    "name": "The Kews {n}",
    "description": "{re.sub('<[^>]+>', '', d['card_desc'])}",
    "url": "{url}",
    "image": "https://thejbresidence.com/photos/the-kews/{d["hero"]}.jpg",
    "address": {{ "@type": "PostalAddress", "addressLocality": "Gelang Patah, Iskandar Puteri", "addressRegion": "Johor", "addressCountry": "MY" }},
    "broker": {{ "@type": "Person", "name": "Sam Tee", "jobTitle": "Property Advisor", "identifier": "REN 80322" }}
  }}
  </script>
  <script type="application/ld+json">
  {{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"Home","item":"https://thejbresidence.com/"}},{{"@type":"ListItem","position":2,"name":"Projects","item":"https://thejbresidence.com/projects"}},{{"@type":"ListItem","position":3,"name":"The Kews {n}","item":"{url}"}}]}}
  </script>
  <style>
{CSS}
  </style>
</head>
<body>
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MZJ9L88" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
  <nav class="nav">
    <a href="/" class="nav-brand">THE JB RESIDENCE <span>| Property Guide</span></a>
    <ul class="nav-links"><li><a href="/">Home</a></li><li><a href="/projects" class="active">Projects</a></li><li><a href="/articles">Guides</a></li><li><a href="/about-sam-tee">About Sam</a></li></ul>
    <button class="nav-toggle" aria-label="Open menu">☰</button>
  </nav>
  <header class="rg-hero">
    {img(d["hero"], d["hero_alt"], hero=True)}
    <div class="rg-wrap"><div class="rg-hero-content">
      <p class="rg-eyebrow">The Kews {n} · Gelang Patah, Iskandar Puteri</p>
      <h1 class="rg-title">{d["h1"]}</h1>
      <p class="rg-hero-copy">{d["hero_copy"]}</p>
      <div class="rg-hero-pills">{pills}</div>
      <a class="rg-btn" href="{wa(d["wa_main"])}" target="_blank" rel="noopener">Ask for latest prices &amp; available units</a>
    </div></div>
  </header>
  <section class="rg-stats" aria-label="The Kews {n} project highlights"><div class="rg-wrap rg-stats-grid">
    {stats}
  </div></section>
  <main>
    <section class="rg-section" id="homes"><div class="rg-wrap">
      <p class="rg-eyebrow">Choose your home</p><h2 class="rg-section-title">{d["types_title"]}</h2><p class="rg-intro">{d["types_intro"]}</p>{phases}
      <figure class="rg-siteplan"><a href="../photos/the-kews/{d['site_plan']}.jpg" target="_blank" rel="noopener" aria-label="Open the {n} site plan in full size"><img src="../photos/the-kews/{d['site_plan']}.jpg" alt="The Kews {n} site plan showing Phase 1 and Phase 2" loading="lazy" decoding="async"></a><figcaption>{d['site_cap']} Tap to enlarge.</figcaption></figure>
    </div></section>
    <section class="rg-lifestyle"><img {img("township-clubhouse-pool", "The Kews township clubhouse and swimming pool, developer artist impression")}><div class="rg-wrap"><div class="rg-lifestyle-content"><p class="rg-eyebrow">The Kews township</p><h2 class="rg-section-title">A freehold garden township with pools, parks and lawns.</h2><p class="rg-intro">{n} is one of two residential precincts at The Kews. Both share the township clubhouse, pool, playgrounds and open green spaces.</p></div></div></section>
    <section class="rg-section"><div class="rg-wrap rg-split">
      <div class="rg-split-media"><img {img(d["fac_img"], d["fac_alt"])}></div>
      <div><p class="rg-eyebrow">Facilities</p><h2 class="rg-section-title">{d["fac_title"]}</h2><ul class="rg-list">{facs}</ul><p class="rg-intro">Final facility designs, locations and access rules follow the developer's approved plans.</p></div>
    </div></section>
    <section class="rg-section rg-closer"><div class="rg-wrap">
      <aside class="rg-sam-take" aria-label="Sam's take on The Kews {n}"><div class="rg-sam-mark"><span>Sam's take</span><strong>Who is {n} for?</strong></div><div class="rg-sam-copy"><h3>{d["take_h"]}</h3>{take}<p class="rg-tradeoff"><strong>The trade-off:</strong> {d["tradeoff"]}</p><p>Still deciding on the area? Read my guide: <a href="/articles/the-kews-iskandar-puteri-landed-near-second-link">The Kews vs Eco Botanic vs Sunway Iskandar</a>.</p><a class="rg-btn rg-btn-dark" href="{wa(f"Hi Sam, can you help me choose the right house type at The Kews {n}? My budget is RM____ and my household size is ____.")}" target="_blank" rel="noopener">Ask Sam which house type fits me</a></div></aside>
    </div></section>
    <section class="rg-section rg-location"><div class="rg-wrap rg-split">
      <div><p class="rg-eyebrow">Location</p><h2 class="rg-section-title">Tanjung Kupang, on the Second Link side of Johor.</h2><p class="rg-intro">Distances from Kew Woods, as listed in the developer's brochure. Drive times depend on traffic and checkpoint queues, so test the drive at the times you will travel.</p><ul class="rg-list">{lm}</ul></div>
      <div class="rg-split-media"><img {img("township-playground-pavilion", "The Kews township playground and pavilion, developer artist impression")}></div>
    </div></section>
    <section class="rg-section"><div class="rg-wrap">
      <div class="rg-closer-head"><p class="rg-eyebrow">FAQ</p><h2 class="rg-section-title">Questions buyers ask about {n}</h2></div>
      <div class="rg-faq">
        {faq}
      </div>
      <div class="rg-related">
        <a href="/projects/{d["other_slug"]}">The Kews {d["other"]}<span>The other freehold precinct at The Kews</span></a>
        <a href="/articles/the-kews-iskandar-puteri-landed-near-second-link">The Kews: is this landed location right for you?<span>Compared with Eco Botanic and Sunway Iskandar</span></a>
        <a href="/articles/iskandar-puteri-landed-property-by-budget-2026">Iskandar Puteri landed property by budget<span>Set your price range first</span></a>
      </div>
    </div></section>
    <section class="rg-cta"><div class="rg-wrap rg-cta-inner"><p class="rg-eyebrow">Latest project information</p><h2 class="rg-section-title">{d["cta_title"]}</h2><p>Tell me your budget and your goal (own stay or investment). I will send you 2–3 house types that fit, the current price and a rough all-in cost breakdown.</p><a class="rg-btn" href="{wa(d["wa_main"])}" target="_blank" rel="noopener">Ask for latest prices &amp; available units</a><p class="rg-fineprint">Prices, sizes, unit counts and completion dates are based on published project information and are indicative only. Availability, promotions and final pricing must be confirmed against the developer's latest price list and sale and purchase agreement. Developer: WM Senibong (developing company Kews Senibong Sdn Bhd). Kew Green 1, Kew Green 2 and Kew Woods 1 details follow the developer's approved brochures (advertisement and sales permits 30871-1/12-2027/1107(N)-(S), 30871-2/10-2028/0822(N)-(S) and 30871-3/02-2029/0144(N)-(S)). Images and floor plans are developer material for illustration only.</p></div></section>
  </main>
  <footer class="footer"><div class="wrap"><div class="footer-top"><div><div class="footer-brand">THE JB RESIDENCE <span>| Property Guide</span></div><p class="footer-tagline">Helping families choose a Johor home that fits the way they actually live.</p></div><div class="footer-cols"><div class="footer-col"><div class="footer-col-head">Areas</div><a href="/jb-town">JB Town</a><a href="/iskandar-puteri">Iskandar Puteri</a><a href="/forest-city">Forest City</a></div><div class="footer-col"><div class="footer-col-head">Explore</div><a href="/projects">Projects</a><a href="/articles">Buyer Guides</a><a href="/about-sam-tee">About Sam</a></div><div class="footer-col"><div class="footer-col-head">Contact</div><a href="{wa(f"Hi Sam, I'm interested in The Kews {n}. Can we have a chat?")}" target="_blank" rel="noopener">WhatsApp Sam</a><a href="https://www.youtube.com/@SamTeeJBProperty" target="_blank" rel="noopener">YouTube</a><a href="https://www.facebook.com/samteejb/" target="_blank" rel="noopener">Facebook</a></div></div></div><div class="footer-bottom"><span>&copy; The JB Residence. Sam Tee, Property Advisor · REN 80322.</span></div></div></footer>
  <a class="rg-float" href="{wa(f"Hi Sam, I'm interested in The Kews {n}.")}" target="_blank" rel="noopener" aria-label="Ask Sam about The Kews {n} on WhatsApp">WA</a>
  <script src="../js/main.js?v=4.24"></script>
</body>
</html>
'''

for key, d in PROJECTS.items():
    open(f'{SITE}/projects/{d["slug"]}.html', 'w', encoding='utf-8').write(build(d))
    print('wrote', d['slug'])
