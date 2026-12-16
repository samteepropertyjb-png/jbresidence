#!/usr/bin/env python3
"""
Build /projects/the-safira.html (The Safira, Jalan Mahmoodiah, JB city).

Layout follows The Kews project page: hero, stats, project intro with facts
and 6 selling points, home types grouped by category (each opens one window
with a black-and-white floor plan), interiors, brochure-style spreads,
facilities, location, FAQ with JSON-LD and WhatsApp CTA.

Only the main stock layouts are shown (B, E, A, C, D, D2). The one-off
special-floor penthouses and duplexes are mentioned briefly, not listed.
Floor plans are redrawn black-on-white from the developer's plans
(photos/the-safira/type-*-floor-plan.png).

Run:  python3 tools/build-the-safira-page.py jbresidence-site
"""
import re, sys, json, html
from urllib.parse import quote

SITE = sys.argv[1]
VER = '4.32'
WA = 'https://wa.me/601156348518?text='
P = '../photos/the-safira/'
R = '/img-r/photos/the-safira/'

def wa(msg):
    return WA + quote(msg, safe='')

def walink(msg, label, cls='rg-btn'):
    return f'<a class="{cls}" href="{wa(msg)}" target="_blank" rel="noopener">{label}</a>'

tpl = open(f'{SITE}/projects/the-kews-kew-green.html', encoding='utf-8').read()
CSS = re.search(r'<style>\n(.*?)\n  </style>', tpl, re.S).group(1)
CSS += """
    /* The Safira palette: sapphire and champagne */
    .sf { --rg-navy: #0f2340; --rg-blue: #2a5d9f; --rg-sky: #c9b48a; --b-sage: #1d3a63; --b-sage-d: #27466f; --b-clay: #8a6d3b; --b-char: #14223a; --b-sand: #e6dcc8; --b-cream: #f5f2ec; }
    .sf .kt-about .rg-eyebrow { color: #8a6d3b; }
    .sf .kt-about .kt-about-copy a { color: #2a5d9f !important; }
    .sf .kt-facts { background: #14223a; }
    .sf .kt-facts::before { background: linear-gradient(160deg, rgba(42,93,159,.25), rgba(10,20,36,.6)); }
    .sf .kt-facts dt { color: #c9b48a; }
    .sf .kt-point:nth-child(5) { background: #2a5d9f; }
    .sf .kt-point:nth-child(5)::before { display: none; }
    .sf-tower { display: block; width: 100%; margin: 0 0 18px; border-radius: 6px; aspect-ratio: 4 / 3; object-fit: cover; object-position: center 30%; box-shadow: 0 24px 50px rgba(15,35,64,.22); }
    .sf .kt-cards { grid-template-columns: repeat(3, 1fr); }
    .sf .kt-card-img { background: #fff; border-bottom: 1px solid #e3ebef; }
    .sf .kt-card-img img { object-fit: contain; padding: 10px; }
    .sf .kt-d-plan { background: #fff; }
    .sf-tag { display: inline-block; margin-top: 4px; padding: 3px 9px; border-radius: 999px; background: #eef2f8; color: #2a5d9f; font-size: .72rem; font-weight: 700; letter-spacing: .04em; width: fit-content; }
    .sf-special { display: grid; grid-template-columns: 1fr auto; gap: 18px 30px; align-items: center; margin-top: 34px; padding: 26px 30px; border: 1px dashed #c9b48a; border-radius: 14px; background: #fbf8f2; }
    .sf-special h3 { margin: 0; color: var(--rg-navy); font-family: 'Libre Baskerville', serif; font-size: 1.2rem; }
    .sf-special p { margin: 8px 0 0; color: var(--rg-muted); line-height: 1.7; font-size: .94rem; }
    .sf-interiors { display: grid; grid-template-columns: 1.4fr 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 12px; margin-top: 34px; }
    .sf-interiors figure { position: relative; margin: 0; overflow: hidden; border-radius: 12px; background: #e8eef1; min-height: 220px; }
    .sf-interiors figure:first-child { grid-row: span 2; }
    .sf-interiors img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
    .sf-interiors figcaption { position: absolute; left: 0; right: 0; bottom: 0; padding: 26px 14px 10px; background: linear-gradient(0deg, rgba(10,20,36,.75), transparent); color: #fff; font-size: .82rem; font-weight: 600; }
    .sf-fac { background: #0f2340; color: #fff; }
    .sf-fac .rg-eyebrow { color: #c9b48a; }
    .sf-fac .rg-intro { color: rgba(255,255,255,.74); }
    .sf-fac-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-top: 38px; }
    .sf-fac-grid figure { position: relative; margin: 0; overflow: hidden; border-radius: 12px; aspect-ratio: 4 / 3; background: #1d3a63; }
    .sf-fac-grid figure.wide { grid-column: span 2; aspect-ratio: auto; }
    .sf-fac-grid img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
    .sf-fac-grid figcaption { position: absolute; left: 0; right: 0; bottom: 0; padding: 30px 16px 12px; background: linear-gradient(0deg, rgba(8,18,34,.85), transparent); font-size: .86rem; font-weight: 700; }
    .sf-fac-grid figcaption span { display: block; color: #c9b48a; font-size: .7rem; letter-spacing: .12em; text-transform: uppercase; }
    .sf-levels { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin-top: 30px; }
    .sf-levels div { padding: 20px; border: 1px solid rgba(255,255,255,.14); border-radius: 14px; background: rgba(255,255,255,.05); }
    .sf-levels h3 { margin: 0; color: #c9b48a; font-family: 'Libre Baskerville', serif; font-size: 1.05rem; }
    .sf-levels ul { margin: 10px 0 0; padding-left: 18px; color: rgba(255,255,255,.82); font-size: .88rem; line-height: 1.75; }
    .sf-park { display: grid; grid-template-columns: .8fr 1.2fr; gap: 34px; align-items: center; margin-top: 34px; padding: 26px; border-radius: 16px; background: rgba(255,255,255,.06); }
    .sf-park img { width: 100%; display: block; border-radius: 10px; aspect-ratio: 1 / 1; object-fit: cover; }
    .sf-park h3 { margin: 0; font-family: 'Libre Baskerville', serif; font-size: 1.4rem; }
    .sf-park .rg-list li { color: rgba(255,255,255,.8); }
    .sf-park .rg-list li::before { color: #c9b48a; }
    .sf-fit { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 34px; }
    .sf-fit > div { padding: 28px 30px; border: 1px solid #d8e5ec; border-radius: 16px; background: #fff; }
    .sf-fit h3 { margin: 0 0 6px; color: var(--rg-navy); font-family: 'Libre Baskerville', serif; font-size: 1.25rem; }
    .sf-fit p { margin: 10px 0 0; color: var(--rg-muted); line-height: 1.7; font-size: .94rem; }
    .sf-fit a { color: var(--rg-blue); }
    @media (max-width: 1000px) {
      .sf .kt-cards { grid-template-columns: repeat(2, 1fr); }
      .sf-fac-grid, .sf-levels { grid-template-columns: repeat(2, 1fr); }
      .sf-park, .sf-fit { grid-template-columns: 1fr; }
      .sf-interiors { grid-template-columns: 1fr 1fr; grid-template-rows: auto; }
      .sf-interiors figure:first-child { grid-row: auto; grid-column: span 2; min-height: 280px; }
    }
    @media (max-width: 640px) {
      .sf-fac-grid, .sf-levels { grid-template-columns: 1fr; }
      .sf-fac-grid figure.wide { grid-column: auto; aspect-ratio: 4 / 3; }
      .sf-special { grid-template-columns: 1fr; padding: 22px; }
      .sf-interiors { grid-template-columns: 1fr; }
      .sf-interiors figure:first-child { grid-column: auto; }
      .sf-park img { aspect-ratio: 16 / 10; }
    }"""

# ---------------- Home types ----------------
TYPES = [
  # key, title, group, tag, label, sqft, sqm, bed, bath, from_price, note
  dict(k='b', t='Type B', g='Family-size homes', tag='Spacious 2-bedroom', label='2 bedrooms · 2 bathrooms',
       sqft='1,183', sqm='110', bed='2', bath='2', price='RM1.33M',
       note='The roomiest 2-bedroom in The Safira. A long living and dining area, a walk-in wardrobe in the master bedroom and three balconies. I suggest it to couples who want real space, and to parents moving from a landed house who do not want to feel squeezed.'),
  dict(k='e', t='Type E', g='Family-size homes', tag='3-bedroom family home', label='3 bedrooms · 3 bathrooms',
       sqft='1,606', sqm='149', bed='3', bath='3', price='RM1.84M',
       note='A full family home: three bedrooms, three bathrooms, a kitchen plus a pantry and an outside pantry, and three balconies. In JB town most new condos stop at around 1,000 sq ft, so a 1,600 sq ft layout like this is hard to find.'),
  dict(k='a', t='Type A', g='Family-size homes', tag='Dual-key 2 + study', label='2 bedrooms + study · 2 bathrooms · dual-key',
       sqft='1,660', sqm='154', bed='2 + study', bath='2', price='RM1.89M',
       note='Two homes behind one shared foyer. The main side has its own living, dining, kitchen, bedroom and balcony. The second side is a bedroom suite with a study, its own kitchen, living area and balcony. Parents and adult children can live close but separately, or, where the permitted use allows, one side can be rented out.'),
  dict(k='c', t='Type C', g='Compact 2-bedroom', tag='Compact 2-bedroom', label='2 bedrooms · 2 bathrooms',
       sqft='789', sqm='73', bed='2', bath='2', price='RM897K',
       note='The most efficient layout and the entry point to The Safira. Both bedrooms have a window, and the master has its own bathroom. It suits a first home in the city or a rental unit near the hospital and CIQ.'),
  dict(k='d', t='Type D', g='Compact 2-bedroom', tag='Compact 2-bedroom', label='2 bedrooms · 2 bathrooms',
       sqft='856', sqm='79.5', bed='2', bath='2', price='RM973K',
       note='This is the updated layout. The former study is now a second bedroom, and the walk-in wardrobe has become a bathroom with a shower, so both bedrooms get more privacy. Buyers sign a letter of consent for this amendment, and I will walk you through it.'),
  dict(k='d2', t='Type D2', g='Compact 2-bedroom', tag='Compact 2-bedroom', label='2 bedrooms · 2 bathrooms',
       sqft='861', sqm='80', bed='2', bath='2', price='RM981K',
       note='A mirror of Type D with the same updated plan: two bedrooms, two bathrooms, a wide balcony off the living room and a separate yard behind the kitchen.'),
]
N = len(TYPES)

def card(i, x):
    return (f'<button class="kt-card" type="button" data-type="{x["k"]}" aria-label="Open the {x["t"]} floor plan">'
            f'<span class="kt-card-img"><img src="{P}type-{x["k"]}-floor-plan.png" alt="" loading="lazy" decoding="async"><span class="kt-num">{i+1}</span></span>'
            f'<span class="kt-card-body"><strong>{x["t"]}</strong><span class="sf-tag">{x["tag"]}</span><small>{x["label"]}</small>'
            f'<span class="kt-card-meta">{x["sqft"]} sq ft · from {x["price"]}</span><span class="kt-card-cta">View layout →</span></span></button>')

def detail(i, x):
    msg = f'Hi Sam, please send me the latest price and available units for The Safira {x["t"]} ({x["sqft"]} sq ft).'
    return (f'<article class="kt-detail" id="type-{x["k"]}" data-type="{x["k"]}" data-title="{x["t"]}">'
            f'<div class="kt-d-plan"><a href="{P}type-{x["k"]}-floor-plan.png" target="_blank" rel="noopener" aria-label="Open the {x["t"]} floor plan in full size">'
            f'<img src="{P}type-{x["k"]}-floor-plan.png" alt="The Safira {x["t"]} floor plan, {x["sqft"]} sq ft, {x["label"]}" loading="lazy" decoding="async"></a>'
            f'<p class="kt-d-hint">Tap the plan to open it full size. Floor plans are for illustration and follow the developer\'s approved plans.</p></div>'
            f'<div class="kt-d-info"><span class="kt-d-phase">{x["g"]} · Type {i+1} of {N}</span><h3>{x["t"]}</h3><p class="kt-d-label">{x["tag"]}</p>'
            f'<dl class="kt-d-specs"><div><dt>Built-up</dt><dd>{x["sqft"]} sq ft ({x["sqm"]} sqm)</dd></div><div><dt>Bedrooms</dt><dd>{x["bed"]}</dd></div>'
            f'<div><dt>Bathrooms</dt><dd>{x["bath"]}</dd></div><div><dt>Car park</dt><dd>1 bay</dd></div><div><dt>Starting price</dt><dd>from about {x["price"]}</dd></div></dl>'
            f'<p class="kt-d-note">{x["note"]}</p>{walink(msg, "Ask Sam about " + x["t"])}</div></article>')

fam = [(i, x) for i, x in enumerate(TYPES) if x['g'] == 'Family-size homes']
cmp_ = [(i, x) for i, x in enumerate(TYPES) if x['g'] == 'Compact 2-bedroom']
CARDS_FAM = ''.join(card(i, x) for i, x in fam)
CARDS_CMP = ''.join(card(i, x) for i, x in cmp_)
DETAILS = ''.join(detail(i, x) for i, x in enumerate(TYPES))
TABS = ''.join(f'<button class="kt-tab" type="button" data-type="{x["k"]}" aria-selected="false"><b>{i+1}</b>{x["t"]}</button>' for i, x in enumerate(TYPES))

# ---------------- FAQ ----------------
FAQ = [
 ('What is The Safira?', 'The Safira (Residensi Permata Biru) is a freehold serviced apartment development on Jalan Mahmoodiah in Johor Bahru city, next to Hospital Sultanah Aminah. It has 378 homes in two 50-storey towers, with 9 levels of car park, and completion is expected in September 2029.', None),
 ('Where exactly is The Safira?', 'Jalan Mahmoodiah, 80100 Johor Bahru, right beside Hospital Sultanah Aminah (about 300 m) and within about 1.5 km of the JB CIQ. JB Sentral, City Square, KOMTAR JBCC and the Bukit Chagar RTS Link station are all in the same city centre area. I can send you the location pin so you can test your own route.', None),
 ('Who is the developer?', 'The developer is Grand Active Sdn Bhd. The main builder is China Construction Yangtze River Sdn Bhd and the design architect is HUAY Architects of Singapore. The management team started as a construction and civil engineering contractor in Singapore in the 1980s, and its most recent delivery was a serviced apartment project on Joo Chiat Road, Singapore, completed in 2023.', None),
 ('What is the price range?', 'The developer\'s price range is RM897,298 to RM4,776,089. The compact 2-bedroom homes start from about RM897K, the 1,183 sq ft Type B from about RM1.33M, the 3-bedroom Type E from about RM1.84M and the dual-key Type A from about RM1.89M. The exact price depends on the floor, the facing and the current package, so ask me for the unit you like.', None),
 ('Can foreigners buy at The Safira?', 'Yes, for units priced above RM1 million, which is the threshold for foreign buyers here. Type B, Type E and Type A are all above that level. I can check whether a specific unit qualifies and send you the full cost breakdown.', '<a href="/articles/foreign-buyer-costs-johor-property-2026">foreign buyer cost guide</a>'),
 ('How many homes are there on each floor?', 'A typical residential floor has only 5 homes per tower. With 378 homes in total, The Safira is a low-density development for JB city: fewer neighbours, shorter lift waits and shared spaces that stay in good condition for longer.', None),
 ('What is the maintenance fee?', 'RM0.35 per sq ft per month, not including the sinking fund. For a 789 sq ft Type C, that is about RM276 a month before sinking fund.', None),
 ('What is a dual-key home?', 'A dual-key home has two separate living spaces behind one shared foyer. At The Safira, Type A (1,660 sq ft) is dual-key. Families use the second side for parents, adult children or guests, as a home office, or, where the permitted use allows, as a rental while living in the main side.', None),
 ('How does parking work?', 'There are 458 car park bays over 9 levels. Each Type A, B, C, D and E home comes with 1 bay. A two-way speed ramp takes you straight up or down to your parking level, so you do not drive around every floor, and EV charging stations are planned at the ground floor.', None),
 ('Is there a show unit?', 'The show unit is planned at Tower A, Level 9, and is expected in early 2027. Until then, I can show you the VR walk-through and the material samples at the sales gallery.', None),
]
def faq_html(q, a, link):
    extra = f' See my {link}.' if link else ''
    return f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}{extra}</p></details>'
FAQ_HTML = '\n        '.join(faq_html(*f) for f in FAQ)
FAQ_LD = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _ in FAQ]}, ensure_ascii=False)

MAIN_MSG = "Hi Sam, I'm interested in The Safira at Jalan Mahmoodiah, JB. My budget is RM____ and my goal is own stay / investment. Please send me the latest available units and prices."

def img(name, alt, sizes='(max-width: 900px) 100vw, 60vw', big=True, extra=''):
    srcset = f'{R}{name}-720.webp 720w, {R}{name}-1200.webp 1200w' if big else f'{R}{name}-720.webp 720w'
    return f'<img src="{R}{name}-720.webp" srcset="{srcset}, {P}{name}.jpg 1600w" sizes="{sizes}" alt="{alt}" loading="lazy" decoding="async"{extra}>'

SPREADS = [
 ('freehold-city-view', 'kt-c-sage', 'Freehold in the heart of JB', 'A home to keep for generations.', 'Freehold land in Johor Bahru city centre is rare in new launches. The Safira is freehold with an estate in fee simple, in a mature city with hospitals, schools, malls and the Causeway all close by, so it is a home you can live in, rent out or pass on.', 'A mother and daughter on a high-floor balcony at The Safira looking over Johor Bahru, artist impression'),
 ('private-lift-lobby', 'kt-c-char', 'Low density', 'A quieter, higher standard of living.', 'Each typical floor has only 5 homes per tower. That means fewer neighbours, less waiting for the lift and lobbies, pools and gyms that stay comfortable and well kept. You come home to a calmer building after a long day.', 'A resident entering a lift lobby at The Safira, artist impression'),
 ('healthcare', 'kt-c-clay', 'Healthcare at your doorstep', 'The hospital is next door.', 'Hospital Sultanah Aminah is about 300 m away and Klinik Kesihatan Mahmoodiah is a short walk. KPJ Johor Specialist Hospital is about 1.6 to 3 km away. For retirees, for families caring for parents, and for medical staff who want a short commute, this location makes daily life simpler.', 'A doctor speaking with a mother and child, illustrating healthcare near The Safira, artist impression'),
 ('dual-key', 'kt-c-sage-d', 'Dual-key', 'One home, twice the possibilities.', 'Type A puts two living spaces behind one foyer. Parents, adult children or long-term guests get their own private side and you stay close. Use it as a home office or studio today, and change how you use it when your family changes.', 'A dual-key home at The Safira with two separate living areas, artist impression'),
 ('security', 'kt-c-char', '4-tier security', 'Four layers between the street and your door.', 'Guarded entry with RFID and number-plate recognition, card access at the lift lobby, a lift access card, and a home door with biometric, PIN, card or backup key access.', 'The secured lift lobby corridor at The Safira, artist impression'),
 ('double-glazed-glass', 'kt-c-sand', 'Double-glazed blue glass', 'Cooler, quieter and more private.', 'Double-glazed reflective blue glass cuts the heat from strong afternoon sun, reduces outside noise and makes it harder to see into your home. Your air-conditioning also works less to keep the room cool.', 'Double-glazed reflective blue glass window at The Safira, artist impression'),
]
SPREADS_HTML = ''.join(
    f'<article class="kt-spread"><div class="kt-spread-img">{img(n, alt)}<small>Artist\'s impression</small></div>'
    f'<div class="kt-spread-copy {c}"><p class="rg-eyebrow">{e}</p><h2>{h}</h2><p>{p}</p></div></article>'
    for n, c, e, h, p, alt in SPREADS)

FAC = [
 ('grand-entrance', 'Ground floor', 'Grand entrance &amp; lobby', True),
 ('infinity-pool', 'Level 9', 'Infinity-edge lap pool', True),
 ('kids-club', 'Level 11', "Kids' club", False),
 ('bouldering-gym', 'Level 32', 'Bouldering gym', False),
 ('strength-gym', 'Level 32', 'Strength &amp; cardio gym', False),
 ('function-room', 'Level 32', 'Function rooms', False),
 ('sky-deck', 'Level 32', 'Sky deck &amp; sky lounge', True),
]
FAC_HTML = ''.join(
    f'<figure class="{"wide" if w else ""}">{img(n, cap.replace("&amp;", "and") + " at The Safira, artist impression", "(max-width: 640px) 100vw, 50vw", big=(n != "sky-deck"))}'
    f'<figcaption><span>{lv}</span>{cap}</figcaption></figure>' for n, lv, cap, w in FAC)

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <!-- Google Tag Manager -->
  <script>/* GTM loads on first interaction or 3s after page load, to keep the page fast */(function(w,d,i){{w.dataLayer=w.dataLayer||[];w.dataLayer.push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var done=0,ev=['scroll','pointerdown','keydown','touchstart'];function load(){{if(done)return;done=1;ev.forEach(function(e){{w.removeEventListener(e,load,true)}});var j=d.createElement('script');j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;d.head.appendChild(j)}}ev.forEach(function(e){{w.addEventListener(e,load,{{capture:true,passive:true}})}});if(d.readyState==='complete')setTimeout(load,3000);else w.addEventListener('load',function(){{setTimeout(load,3000)}})}})(window,document,'GTM-MZJ9L88');</script>
  <!-- End Google Tag Manager -->
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>The Safira JB - Freehold Serviced Apartment next to Hospital Sultanah Aminah | Sam Tee</title>
  <meta name="description" content="The Safira, Jalan Mahmoodiah, JB city: freehold serviced apartments with only 5 homes per floor, next to Hospital Sultanah Aminah and near CIQ. 2-bedroom to dual-key layouts, from RM897K.">
  <link rel="canonical" href="https://thejbresidence.com/projects/the-safira">
  <meta property="og:title" content="The Safira - Freehold City Living next to Hospital Sultanah Aminah, JB">
  <meta property="og:description" content="Freehold, 378 homes in two towers, 5 homes per floor. Spacious 2-bedroom, 3-bedroom and dual-key layouts from 789 to 1,660 sq ft. Completion September 2029.">
  <meta property="og:image" content="https://thejbresidence.com/photos/the-safira/infinity-pool.jpg">
  <link rel="stylesheet" href="../style.css">
  <script type="application/ld+json">
  {{"@context":"https://schema.org","@type":"Residence","name":"The Safira","alternateName":"Residensi Permata Biru","description":"Freehold serviced apartments by Grand Active Sdn Bhd on Jalan Mahmoodiah, Johor Bahru city, next to Hospital Sultanah Aminah.","url":"https://thejbresidence.com/projects/the-safira","image":"https://thejbresidence.com/photos/the-safira/infinity-pool.jpg","address":{{"@type":"PostalAddress","streetAddress":"Jalan Mahmoodiah","postalCode":"80100","addressLocality":"Johor Bahru","addressRegion":"Johor","addressCountry":"MY"}},"broker":{{"@type":"Person","name":"Sam Tee","jobTitle":"Property Advisor","identifier":"REN 80322"}}}}
  </script>
  <script type="application/ld+json">
  {{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"Home","item":"https://thejbresidence.com/"}},{{"@type":"ListItem","position":2,"name":"Projects","item":"https://thejbresidence.com/projects"}},{{"@type":"ListItem","position":3,"name":"The Safira","item":"https://thejbresidence.com/projects/the-safira"}}]}}
  </script>
  <script type="application/ld+json">
  {FAQ_LD}
  </script>
  <style>
{CSS}
  </style>
</head>
<body class="kt-b sf">
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MZJ9L88" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
  <nav class="nav">
    <a href="/" class="nav-brand">THE JB RESIDENCE <span>| Property Guide</span></a>
    <ul class="nav-links"><li><a href="/">Home</a></li><li><a href="/projects" class="active">Projects</a></li><li><a href="/articles">Guides</a></li><li><a href="/about-sam-tee">About Sam</a></li></ul>
    <button class="nav-toggle" aria-label="Open menu">☰</button>
  </nav>
  <header class="rg-hero">
    <img class="rg-hero-media" fetchpriority="high" src="{R}infinity-pool-1200.webp" srcset="{R}infinity-pool-720.webp 720w, {R}infinity-pool-1200.webp 1200w, {P}infinity-pool.jpg 1600w" sizes="100vw" alt="The Safira infinity-edge lap pool on Level 9 at sunset, artist impression">
    <div class="rg-wrap"><div class="rg-hero-content">
      <p class="rg-eyebrow">The Safira · Jalan Mahmoodiah, JB City</p>
      <h1 class="rg-title">Freehold city living, next to the hospital and close to the Causeway.</h1>
      <p class="rg-hero-copy">The Safira is a freehold serviced apartment development in Johor Bahru city, right beside Hospital Sultanah Aminah. Two 50-storey towers, only 378 homes and just 5 homes per floor, with family-size layouts that are hard to find in JB town.</p>
      <div class="rg-hero-pills"><span class="rg-pill">Freehold</span><span class="rg-pill">5 homes per floor</span><span class="rg-pill">2-bedroom to dual-key</span><span class="rg-pill">Completion 2029</span></div>
      <div class="rg-hero-actions"><a class="rg-btn" href="#homes">See the layouts</a>{walink(MAIN_MSG, "Ask Sam for the price list", "rg-btn rg-btn-ghost")}</div>
    </div></div>
  </header>
  <section class="rg-stats" aria-label="The Safira project highlights"><div class="rg-wrap rg-stats-grid">
    <div class="rg-stat"><strong>RM897K – 4.78M</strong><span>Price range</span></div><div class="rg-stat"><strong>Freehold</strong><span>Land tenure</span></div><div class="rg-stat"><strong>5 homes</strong><span>Per tower, typical floor</span></div><div class="rg-stat"><strong>Sept 2029</strong><span>Expected completion</span></div>
  </div></section>
  <main>
    <section class="rg-section kt-about" id="about"><div class="rg-wrap">
      <div class="kt-about-grid">
        <div class="kt-about-copy"><p class="rg-eyebrow">About the project</p><h2 class="rg-section-title">A freehold address in the heart of Johor Bahru.</h2><p>The Safira sits on Jalan Mahmoodiah, in the established centre of Johor Bahru, right next to Hospital Sultanah Aminah. It is a compact 1.2-acre site with two 50-storey towers: 9 levels of car park, then 40 levels of homes and facilities. There are only 378 homes in total.</p><p>What I like most is the combination. Freehold land in the city, a low-density building with 5 homes per typical floor, and layouts that go well beyond the usual JB town condo. Most new launches here top out at around 1,000 sq ft, while The Safira has a 1,183 sq ft 2-bedroom, a 1,606 sq ft 3-bedroom and a 1,660 sq ft dual-key home.</p><p>It suits families who want space in the city, retirees and parents who want a hospital next door, and buyers who cross to Singapore and want to stay close to the CIQ and the coming <a href="/articles/rts-link-testing-johor-bahru-property-2026">RTS Link</a>.</p></div>
        <aside><img class="sf-tower" src="{R}tower-exterior-720.webp" srcset="{R}tower-exterior-720.webp 720w, {P}tower-exterior.jpg 1199w" sizes="(max-width: 1000px) 100vw, 40vw" alt="The Safira tower exterior at dusk, artist impression" loading="lazy" decoding="async"><div class="kt-facts" aria-label="The Safira project facts"><h3>Project facts</h3><dl><div><dt>Developer</dt><dd>Grand Active Sdn Bhd</dd></div><div><dt>Location</dt><dd>Jalan Mahmoodiah, 80100 Johor Bahru, next to Hospital Sultanah Aminah</dd></div><div><dt>Tenure</dt><dd>Freehold (estate in fee simple), serviced apartment</dd></div><div><dt>Development</dt><dd>2 towers of 50 storeys, 378 homes on about 1.2 acres</dd></div><div><dt>Home sizes</dt><dd>789 – 1,660 sq ft (main layouts)</dd></div><div><dt>Maintenance fee</dt><dd>RM0.35 per sq ft, plus sinking fund</dd></div><div><dt>Car park</dt><dd>458 bays, 1 bay per home for main layouts</dd></div><div><dt>Expected completion</dt><dd>September 2029</dd></div></dl></div></aside>
      </div>
      <div class="kt-points"><div class="kt-point"><span class="kt-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 11 12 4l8 7v9H4z"/><path d="M9.5 20v-5.5h5V20"/></svg></span><b>Freehold</b><h3>Freehold in JB city</h3><p>Freehold land in the city centre, a home you can keep for the next generation.</p></div><div class="kt-point"><span class="kt-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/></svg></span><b>5 per floor</b><h3>Low density</h3><p>Only 378 homes in two towers, and 5 homes per tower on a typical floor.</p></div><div class="kt-point"><span class="kt-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3v18M3 12h18"/><rect x="3" y="3" width="18" height="18" rx="3"/></svg></span><b>300 m</b><h3>Hospital next door</h3><p>Hospital Sultanah Aminah is about 300 m away, with more clinics and specialist hospitals nearby.</p></div><div class="kt-point"><span class="kt-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M2 17h20M2 10.5c4 0 6-4.5 10-4.5s6 4.5 10 4.5M5 17v-6M19 17v-6M9 17v-8M15 17v-8M12 17V7"/></svg></span><b>~1.5 km</b><h3>Close to JB CIQ</h3><p>Within about 1.5 km of the JB CIQ, with the RTS Link to Woodlands North due in 2027.</p></div><div class="kt-point"><span class="kt-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3 5 6v5.5c0 4.6 3 7.8 7 9.5 4-1.7 7-4.9 7-9.5V6z"/><path d="m9 12 2.2 2.2L15.5 10"/></svg></span><b>4-tier</b><h3>Security</h3><p>Guarded RFID entry, lift lobby access, lift access card and a smart lock at your door.</p></div><div class="kt-point"><span class="kt-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 18c2 1 4 1 6 0s4-1 6 0 4 1 6 0"/><path d="M7 15V6a2 2 0 0 1 4 0M13 15V6a2 2 0 0 1 4 0M7 9h6M7 12h6"/></svg></span><b>20+</b><h3>Facilities on 4 levels</h3><p>Pool deck on Level 9, clubhouse and kids' club on Levels 10–11, gyms and sky deck on Level 32.</p></div></div>
      <div class="kt-dev"><div><h3>The developer and builder</h3><p>The developer is <strong>Grand Active Sdn Bhd</strong>, incorporated in Malaysia in 1996. Its management team began as a construction and civil engineering contractor for Singapore government agencies in the 1980s and has delivered projects in Singapore, Malaysia and China, including a serviced apartment project on Joo Chiat Road, Singapore, completed in 2023. The Safira is designed by HUAY Architects (Singapore) and built by China Construction Yangtze River Sdn Bhd.</p></div>{walink("Hi Sam, I'd like to visit the sales gallery for The Safira and see the VR walk-through. When are you free?", "Book a gallery visit with Sam", "rg-btn rg-btn-dark")}</div>
    </div></section>
    <section class="rg-section kt-explore" id="homes"><div class="rg-wrap">
      <p class="rg-eyebrow">Layouts &amp; floor plans</p><h2 class="rg-section-title">Choose by how much space you need.</h2><p class="rg-intro">I have grouped The Safira into two simple choices: family-size homes from 1,183 sq ft, and compact 2-bedroom homes under 900 sq ft. Tap any layout to open its floor plan, size and starting price in one window.</p>
      <div class="kt-phase-head"><h3>Family-size homes</h3><span>1,183 – 1,660 sq ft · from about RM1.33M · open to foreign buyers</span></div>
      <div class="kt-cards">{CARDS_FAM}</div>
      <div class="kt-phase-head"><h3>Compact 2-bedroom</h3><span>789 – 861 sq ft · from about RM897K</span></div>
      <div class="kt-cards">{CARDS_CMP}</div>
      <div class="sf-special"><div><h3>Special-floor penthouses and duplexes</h3><p>On a few special floors there is a small number of one-off homes: duplex penthouses, larger dual-key layouts and 4-bedroom penthouses of up to 3,349 sq ft. There are only one or two of each, so ask me which ones are still open.</p></div>{walink("Hi Sam, please tell me which penthouse or duplex units at The Safira are still available, with sizes and prices.", "Ask about penthouses", "rg-btn rg-btn-dark")}</div>
      <div class="kt-details">{DETAILS}</div>
      <div class="sf-interiors" aria-label="Interior design of The Safira homes">
        <figure>{img("living-room", "Living and dining room interior at The Safira, artist impression", "(max-width: 1000px) 100vw, 45vw")}<figcaption>Living &amp; dining</figcaption></figure>
        <figure>{img("bedroom", "Master bedroom interior at The Safira, artist impression", "(max-width: 1000px) 50vw, 28vw")}<figcaption>Master bedroom</figcaption></figure>
        <figure>{img("kitchen", "Kitchen interior at The Safira, artist impression", "(max-width: 1000px) 50vw, 28vw")}<figcaption>Kitchen</figcaption></figure>
        <figure>{img("bathroom", "Bathroom interior at The Safira, artist impression", "(max-width: 1000px) 50vw, 28vw", big=False)}<figcaption>Bathroom</figcaption></figure>
        <figure>{img("level-9-view", "View over Johor Bahru from Level 9 at The Safira", "(max-width: 1000px) 50vw, 28vw")}<figcaption>View from Level 9</figcaption></figure>
      </div>
    </div></section>
    <section class="kt-spreads" aria-label="Why The Safira">{SPREADS_HTML}<p class="kt-spread-note">Images are developer artist's impressions. Final designs, finishes and access systems follow the developer's approved plans.</p></section>
    <section class="rg-section sf-fac" id="facilities"><div class="rg-wrap">
      <p class="rg-eyebrow">Facilities</p><h2 class="rg-section-title" style="color:#fff">Five levels, one complete lifestyle.</h2><p class="rg-intro">More than 20 facilities, spread over the ground floor, the Level 9 to 11 podium and a Level 32 sky floor linked by a sky bridge between the two towers.</p>
      <div class="sf-fac-grid">{FAC_HTML}</div>
      <div class="sf-levels"><div><h3>Ground floor</h3><ul><li>Grand entrance &amp; drop-off</li><li>Café</li><li>Sitting lounge</li><li>Management office</li><li>EV charging</li></ul></div><div><h3>Level 9</h3><ul><li>Infinity-edge lap pool</li><li>Wading pool &amp; jacuzzi</li><li>Pool deck &amp; loungers</li><li>BBQ pavilions</li><li>Children's playground</li><li>Hammock garden</li><li>Clubhouse lounge</li><li>Surau</li></ul></div><div><h3>Levels 10 – 11</h3><ul><li>Clubhouse lounge</li><li>Videoke rooms</li><li>Game room</li><li>Kids' club</li></ul></div><div><h3>Level 32</h3><ul><li>Cardio &amp; strength gyms</li><li>Bouldering &amp; boxing</li><li>Function rooms</li><li>Sky bridge</li><li>Wellness lawn, yoga &amp; viewing deck</li><li>Sky terrace &amp; sky lounge</li></ul></div></div>
      <div class="sf-park">{img("car-park-podium", "The Safira car park podium with timber-look screen, artist impression", "(max-width: 1000px) 100vw, 35vw")}<div><h3>Parking without the spiral.</h3><ul class="rg-list"><li>458 bays over 9 car park levels, with 1 bay for every Type A, B, C, D and E home.</li><li>A two-way speed ramp takes you straight to your parking level, so you do not drive around every floor.</li><li>Two entry and exit points make it easier to get in and out at peak hours.</li><li>EV charging stations are planned at the ground floor.</li></ul></div></div>
    </div></section>
    <section class="rg-section rg-location" id="location"><div class="rg-wrap">
      <p class="rg-eyebrow">Location &amp; accessibility</p><h2 class="rg-section-title">Jalan Mahmoodiah: hospital next door, Causeway close by.</h2><p class="rg-intro">The Safira is in the old, established centre of Johor Bahru, where the hospitals, the top mission schools, the shopping malls and the Causeway are all within a short drive. The Inner Ring Road and the Eastern Dispersal Link (EDL) help you get to the JB CIQ without crossing the busiest city roads.</p>
      <div class="kt-loc-grid">
        <figure class="kt-loc-map"><a href="{P}site-aerial.jpg" target="_blank" rel="noopener" aria-label="Open the aerial site photo in full size">{img("site-aerial", "Aerial view of The Safira site on Jalan Mahmoodiah, Johor Bahru, towards the Straits of Johor", "(max-width: 1000px) 100vw, 55vw")}</a><figcaption>The Safira site on Jalan Mahmoodiah, looking towards the Straits of Johor. Tap to enlarge.</figcaption></figure>
        <div><h3>Getting around</h3><ul class="rg-list"><li><strong>To Singapore:</strong> within about 1.5 km of the JB CIQ (Bangunan Sultan Iskandar). The Second Link CIQ is reached through the Coastal Highway.</li><li><strong>RTS Link:</strong> the Bukit Chagar station is in the same city centre. The 4 km line to Woodlands North takes about 5–6 minutes and is due to open in 2027.</li><li><strong>Roads:</strong> Inner Ring Road, Eastern Dispersal Link (EDL), Jalan Tun Abdul Razak, Tebrau Highway and the Coastal Highway.</li><li><strong>Transport hubs:</strong> JB Sentral and the Berjaya Waterfront ferry terminal.</li></ul></div>
      </div>
      <ul class="kt-dist" aria-label="Distances from The Safira"><li><strong>0.3 km</strong><span>Hospital Sultanah Aminah</span></li><li><strong>0.3–0.5 km</strong><span>Klinik Kesihatan Mahmoodiah</span></li><li><strong>~1.5 km</strong><span>JB CIQ</span></li><li><strong>1.6–3 km</strong><span>KPJ Johor Specialist Hospital</span></li><li><strong>4 km</strong><span>RTS Link route to Woodlands North</span></li><li><strong>4.4 km</strong><span>KPJ Puteri Specialist Hospital</span></li></ul>
      <p class="kt-loc-note">Distances are approximate and taken from the developer's materials. Drive times depend on traffic and checkpoint queues, so test the route at the times you will travel.</p>
      <div class="kt-nearby"><div><h3>Healthcare</h3><ul><li>Hospital Sultanah Aminah</li><li>Klinik Kesihatan Mahmoodiah</li><li>KPJ Johor Specialist Hospital</li><li>KPJ Puteri Specialist Hospital</li></ul></div><div><h3>Schools</h3><ul><li>Maktab Sultan Abu Bakar (English College)</li><li>Convent Primary &amp; Secondary School</li><li>St. Joseph Primary School</li><li>Foon Yew High School</li><li>Real International School</li><li>Monash University Clinical School</li></ul></div><div><h3>Shopping &amp; lifestyle</h3><ul><li>KOMTAR JBCC</li><li>City Square</li><li>Persada Johor</li><li>Galleria@Kotaraya</li><li>The Zon</li><li>Johor Bahru city centre</li></ul></div><div><h3>Leisure</h3><ul><li>Taman Merdeka</li><li>Istana Besar &amp; Botanical Gardens</li><li>Danga Bay</li><li>Johor Golf &amp; Country Club</li><li>Puteri Harbour</li><li>Legoland Malaysia</li></ul></div></div>
    </div></section>
    <section class="rg-section"><div class="rg-wrap">
      <div class="rg-closer-head"><p class="rg-eyebrow">Buyer guide · Sam Tee</p><h2 class="rg-section-title">Is The Safira right for you?</h2></div>
      <div class="sf-fit">
        <div><h3>The Safira suits you if…</h3><p><strong>You want a bigger home in JB city.</strong> Type B (1,183 sq ft), Type E (1,606 sq ft) and the dual-key Type A (1,660 sq ft) give you space that most new JB town condos do not.</p><p><strong>You want healthcare close by.</strong> Retirees, families looking after parents and medical professionals benefit most from a hospital next door. Read my <a href="/articles/retiree-checklist-buying-johor-property">retiree checklist for buying in Johor</a>.</p><p><strong>You value freehold and a quieter building.</strong> Freehold title and 5 homes per floor are hard to find together in the city centre.</p></div>
        <div><h3>Who may consider other projects</h3><p>If you fall into one of the categories below, you may also want to look at these Johor Bahru options:</p><p><strong>Want to walk to the Bukit Chagar RTS station?</strong> Look at <a href="/projects/ctc-skyone">CTC SkyOne</a> or <a href="/projects/aethera-residences">Aethera Residences</a>.</p><p><strong>Prefer a city-fringe condo near schools along the Inner Ring Road?</strong> Compare <a href="/projects/mbw-city">MBW City</a>.</p><p><strong>Want a sea view on the JB waterfront?</strong> See <a href="/projects/rf-princess-cove">R&amp;F Princess Cove</a> or <a href="/projects/country-garden-danga-bay">Country Garden Danga Bay</a>.</p></div>
      </div>
    </div></section>
    <section class="rg-section" style="padding-top:0"><div class="rg-wrap">
      <div class="rg-closer-head"><p class="rg-eyebrow">FAQ</p><h2 class="rg-section-title">Questions buyers ask about The Safira</h2></div>
      <div class="rg-faq">
        {FAQ_HTML}
      </div>
      <div class="rg-related">
        <a href="/jb-town">JB Town area guide<span>Schools, hospitals, CIQ and RTS in one place</span></a>
        <a href="/articles/foreign-buyer-ciq-rts-condo-checklist">Foreign buyer CIQ &amp; RTS condo checklist<span>What to check before you book</span></a>
        <a href="/articles/can-singaporeans-retire-in-johor-bahru">Can Singaporeans retire in Johor Bahru?<span>Costs, healthcare and visas</span></a>
      </div>
    </div></section>
    <section class="rg-cta"><div class="rg-wrap rg-cta-inner"><p class="rg-eyebrow">Latest project information</p><h2 class="rg-section-title">Which Safira home fits you?</h2><p>Tell me your budget and your goal (own stay, for your parents, or investment). I will send you the available units that fit, the current price and package, and a simple breakdown of the upfront cost and monthly instalment.</p>{walink(MAIN_MSG, "Ask for latest prices &amp; available units")}<p class="rg-fineprint">Prices, sizes and completion dates are based on the developer's published project information and are indicative only. Starting prices refer to the lowest listed floors and change with floor, facing and package. Availability and final pricing must be confirmed against the developer's latest price list and sale and purchase agreement. Developer: Grand Active Sdn Bhd (developer's licence 31156/09-2030/0212(A), advertising permit 31156-1/09-2029/0732(A)-(S)). Approving authority: Majlis Bandaraya Johor Bahru. Images are artist's impressions; floor plans are redrawn for clarity from the developer's plans and are subject to the approved building plans.</p></div></section>
  </main>
  <dialog class="kt-modal" aria-label="Floor plan and details">
    <div class="kt-modal-bar"><div class="kt-tabs" role="tablist" aria-label="Home types">{TABS}</div><button class="kt-close" type="button" aria-label="Close">×</button></div>
    <div class="kt-modal-body"></div>
    <div class="kt-modal-nav"><button class="kt-prev" type="button">← Previous type</button><button class="kt-next" type="button">Next type →</button></div>
  </dialog>
  <footer class="footer"><div class="wrap"><div class="footer-top"><div><div class="footer-brand">THE JB RESIDENCE <span>| Property Guide</span></div><p class="footer-tagline">Helping families choose a Johor home that fits the way they actually live.</p></div><div class="footer-cols"><div class="footer-col"><div class="footer-col-head">Areas</div><a href="/jb-town">JB Town</a><a href="/iskandar-puteri">Iskandar Puteri</a><a href="/forest-city">Forest City</a></div><div class="footer-col"><div class="footer-col-head">Explore</div><a href="/projects">Projects</a><a href="/articles">Buyer Guides</a><a href="/about-sam-tee">About Sam</a></div><div class="footer-col"><div class="footer-col-head">Contact</div><a href="{wa("Hi Sam, I'm interested in The Safira. Can we have a chat?")}" target="_blank" rel="noopener">WhatsApp Sam</a><a href="https://www.youtube.com/@SamTeeJBProperty" target="_blank" rel="noopener">YouTube</a><a href="https://www.facebook.com/samteejb/" target="_blank" rel="noopener">Facebook</a></div></div></div><div class="footer-bottom"><span>&copy; The JB Residence. Sam Tee, Property Advisor · REN 80322.</span></div></div></footer>
  <a class="rg-float" href="{wa("Hi Sam, I'm interested in The Safira.")}" target="_blank" rel="noopener" aria-label="Ask Sam about The Safira on WhatsApp">WA</a>
  <script src="../js/main.js?v={VER}"></script>
'''

# Reuse the exact modal script from The Kews page
SCRIPT = re.search(r'(<script>\n\(function \(\) \{\n  var dlg.*?</script>)', tpl, re.S).group(1)
PAGE += SCRIPT + '\n</body>\n</html>\n'

open(f'{SITE}/projects/the-safira.html', 'w', encoding='utf-8', newline='\n').write(PAGE)
print('wrote', f'{SITE}/projects/the-safira.html', len(PAGE), 'bytes')
