#!/usr/bin/env python3
"""
Build /projects/the-kews-kew-green.html and /projects/the-kews-kew-woods.html.

Layout: hero, project intro (developer, selling points, facts), an interactive
site plan with numbered pins and house-type buttons (each opens one window with
the floor plan and specs), facilities, location (official map, distances,
access, nearby places), Sam's take, FAQ and CTA. Base styles come from
/projects/riveria-garden-wawari.html.

Sources: developer brochures (Kew Green 1 & 2 loose sheet, Kew Woods main
brochure and Kew Woods fact sheets) and the developer website thekews.com.my.

To add or change a floor plan: save it as photos/the-kews/<name>-floor-plan.jpg,
set plan='<name>-floor-plan' on that house type below, then run:
    python3 tools/build-the-kews-pages.py jbresidence-site
Pins on the site plan are (type key, x %, y %) of the site plan image.
"""
import re, sys, html
from urllib.parse import quote

SITE = sys.argv[1]
tpl = open(f'{SITE}/projects/riveria-garden-wawari.html', encoding='utf-8').read()
CSS = re.search(r'<style>\n(.*?)\n  </style>', tpl, re.S).group(1)
CSS += """
    .rg-faq { max-width: 860px; margin: 40px auto 0; display: grid; gap: 12px; }
    .rg-faq details { border: 1px solid #d8e5ec; border-radius: 12px; background: #fff; padding: 18px 22px; }
    .rg-faq summary { cursor: pointer; color: var(--rg-navy); font-weight: 700; line-height: 1.5; }
    .rg-faq p { margin: 12px 0 0; color: var(--rg-muted); line-height: 1.7; }
    .rg-faq a, .rg-sam-copy a:not(.rg-btn), .rg-related a, .kt-about a:not(.rg-btn), .kt-d-note a { color: var(--rg-blue); }
    .rg-related { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 14px; margin-top: 34px; }
    .rg-related a { display: block; padding: 20px 22px; border: 1px solid #d8e5ec; border-radius: 12px; background: #fff; color: var(--rg-navy); font-weight: 700; text-decoration: none; line-height: 1.45; }
    .rg-related a span { display: block; margin-top: 6px; color: var(--rg-muted); font-size: .84rem; font-weight: 400; }
    .rg-hero-actions { display: flex; flex-wrap: wrap; gap: 12px; }
    .rg-btn-ghost { background: rgba(255,255,255,.14); color: #fff; border: 1px solid rgba(255,255,255,.55); box-shadow: none; }
    /* Project intro, brochure palette */
    .kt-b { --b-sage: #87917f; --b-sage-d: #6c7766; --b-clay: #86432f; --b-char: #3b3f42; --b-sand: #cdcbbd; --b-cream: #f2ece2; }
    .kt-serif { font-family: 'Cormorant Garamond', 'Libre Baskerville', serif; font-weight: 500; letter-spacing: -.01em; }
    .kt-about { background: var(--b-cream); }
    .kt-about .rg-eyebrow { color: var(--b-clay); }
    .kt-about .kt-about-copy a { color: var(--b-clay) !important; text-underline-offset: 3px; }
    .kt-about .rg-section-title { font-family: 'Cormorant Garamond', serif; font-weight: 500; font-size: clamp(2.3rem, 4.6vw, 3.9rem); line-height: 1.05; color: var(--b-char); }
    .kt-about-grid { display: grid; grid-template-columns: 1.25fr .75fr; gap: 56px; align-items: start; }
    .kt-about-copy p:not(.rg-eyebrow) { margin: 18px 0 0; color: #55524c; font-size: 1rem; line-height: 1.85; }
    .kt-facts { position: relative; overflow: hidden; padding: 30px 28px 20px; border-radius: 6px; background: #4a2f20 url('../photos/the-kews/brochure-wood-texture.jpg') center / cover; color: #f6efe4; box-shadow: 0 24px 50px rgba(59,40,28,.28); }
    .kt-facts::before { content: ''; position: absolute; inset: 0; background: linear-gradient(160deg, rgba(40,24,14,.55), rgba(40,24,14,.78)); }
    .kt-facts > * { position: relative; }
    .kt-facts h3 { margin: 0 0 10px; font-family: 'Cormorant Garamond', serif; font-weight: 500; font-size: 1.8rem; }
    .kt-facts dl { margin: 0; }
    .kt-facts div { padding: 12px 0; border-bottom: 1px solid rgba(246,239,228,.18); }
    .kt-facts div:last-child { border-bottom: 0; }
    .kt-facts dt { color: #e3c9a6; font-size: .66rem; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; }
    .kt-facts dd { margin: 4px 0 0; font-size: .95rem; line-height: 1.5; }
    .kt-points { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0; margin-top: 56px; border-radius: 6px; overflow: hidden; box-shadow: 0 24px 50px rgba(59,63,66,.14); }
    .kt-point { position: relative; padding: 34px 30px 32px; color: #f6efe4; min-height: 250px; }
    .kt-point:nth-child(1) { background: var(--b-sage); }
    .kt-point:nth-child(2) { background: var(--b-clay); }
    .kt-point:nth-child(3) { background: var(--b-char); }
    .kt-point:nth-child(4) { background: var(--b-sand); color: var(--b-char); }
    .kt-point:nth-child(5) { background: #4a2f20 url('../photos/the-kews/brochure-wood-texture.jpg') center / cover; }
    .kt-point:nth-child(5)::before { content: ''; position: absolute; inset: 0; background: rgba(40,24,14,.45); }
    .kt-point:nth-child(6) { background: var(--b-sage-d); }
    .kt-point > * { position: relative; }
    .kt-ico { display: grid; place-items: center; width: 54px; height: 54px; border: 1px solid currentColor; border-radius: 50%; opacity: .95; }
    .kt-ico svg { width: 28px; height: 28px; fill: none; stroke: currentColor; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; }
    .kt-point b { display: block; margin-top: 20px; font-family: 'Cormorant Garamond', serif; font-size: 2.6rem; font-weight: 500; line-height: 1; }
    .kt-point h3 { margin: 10px 0 0; font-size: .78rem; letter-spacing: .14em; text-transform: uppercase; }
    .kt-point p { margin: 10px 0 0; font-size: .9rem; line-height: 1.65; opacity: .88; }
    .kt-dev { display: grid; grid-template-columns: 1fr auto; gap: 24px 40px; align-items: center; margin-top: 24px; padding: 30px 32px; border-radius: 6px; background: var(--b-char); color: #f6efe4; }
    .kt-dev h3 { margin: 0; font-family: 'Cormorant Garamond', serif !important; font-weight: 500 !important; font-size: 1.7rem; }
    .kt-dev p { margin: 8px 0 0; color: rgba(246,239,228,.78); font-size: .92rem; line-height: 1.75; }
    .kt-dev .rg-btn { background: var(--b-sand); color: var(--b-char); box-shadow: none; }
    /* Brochure-style spreads */
    .kt-spreads { background: var(--b-cream); }
    .kt-spread { display: grid; grid-template-columns: 1.45fr 1fr; min-height: 520px; }
    .kt-spread:nth-child(even) { grid-template-columns: 1fr 1.45fr; }
    .kt-spread:nth-child(even) .kt-spread-img { order: 2; }
    .kt-spread-img { position: relative; overflow: hidden; background: #ddd; }
    .kt-spread-img img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
    .kt-spread-img small { position: absolute; left: 14px; bottom: 10px; color: rgba(255,255,255,.85); font-size: .7rem; text-shadow: 0 1px 4px rgba(0,0,0,.6); }
    .kt-spread-copy { display: flex; flex-direction: column; justify-content: center; padding: 64px clamp(28px, 5vw, 72px); color: #f6efe4; }
    .kt-spread-copy .rg-eyebrow { color: inherit; opacity: .75; }
    .kt-spread-copy h2 { margin: 0; font-family: 'Cormorant Garamond', serif; font-weight: 500; font-size: clamp(2.1rem, 3.6vw, 3.2rem); line-height: 1.05; }
    .kt-spread-copy p { margin: 18px 0 0; max-width: 460px; font-size: .98rem; line-height: 1.8; opacity: .9; }
    .kt-spread-copy img { width: min(100%, 420px); margin-top: 26px; border-radius: 2px; box-shadow: 0 14px 30px rgba(0,0,0,.25); }
    .kt-c-sage { background: var(--b-sage); } .kt-c-clay { background: var(--b-clay); } .kt-c-char { background: var(--b-char); } .kt-c-sage-d { background: var(--b-sage-d); }
    .kt-c-sand { background: var(--b-sand); color: var(--b-char) !important; }
    .kt-spread-note { margin: 0; padding: 18px 20px; text-align: center; color: #6b665d; font-size: .8rem; }
    .kt-b .rg-location { background: var(--b-char); }
    .kt-b .rg-location .rg-eyebrow, .kt-b .kt-dist strong { color: #e3c9a6; }
    .kt-b .rg-location .rg-section-title { font-family: 'Cormorant Garamond', serif; font-weight: 500; font-size: clamp(2.2rem, 4.2vw, 3.5rem); line-height: 1.08; }
    @media (max-width: 900px) {
      .kt-spread, .kt-spread:nth-child(even) { grid-template-columns: 1fr; min-height: 0; }
      .kt-spread:nth-child(even) .kt-spread-img { order: 0; }
      .kt-spread-img { aspect-ratio: 16 / 10; }
      .kt-spread-copy { padding: 36px 24px 40px; }
    }
    .kt-dev h3, .rg-location h3, .kt-nearby h3 { font-family: 'DM Sans', system-ui, sans-serif; font-weight: 700; letter-spacing: 0; }
    .rg-location h3 { font-size: 1.05rem; }
    /* Interactive site plan */
    .kt-explore { background: #fff; }
    .kt-map-scroll { margin-top: 34px; overflow-x: auto; border: 1px solid #d8e5ec; border-radius: 18px; background: #f6f3ec; box-shadow: 0 18px 48px rgba(16,40,63,.08); -webkit-overflow-scrolling: touch; }
    .kt-map { position: relative; min-width: 100%; }
    .kt-map > img { display: block; width: 100%; height: auto; }
    .kt-pin { position: absolute; transform: translate(-50%, -50%); width: 38px; height: 38px; padding: 0; border: 3px solid #fff; border-radius: 50%; background: var(--rg-navy); color: #fff; font: 700 .95rem/1 'DM Sans', system-ui, sans-serif; cursor: pointer; box-shadow: 0 6px 16px rgba(16,40,63,.35); transition: transform .15s ease, background .15s ease; }
    .kt-pin::after { content: ''; position: absolute; inset: -9px; border-radius: 50%; border: 2px solid rgba(16,40,63,.35); animation: kt-pulse 2.4s ease-out infinite; }
    .kt-pin:hover, .kt-pin:focus-visible, .kt-pin.is-hot { background: #25a95b; transform: translate(-50%, -50%) scale(1.18); outline: none; }
    .kt-pin span { position: absolute; left: 50%; bottom: calc(100% + 8px); transform: translateX(-50%); padding: 5px 10px; border-radius: 8px; background: var(--rg-navy); color: #fff; font-size: .74rem; white-space: nowrap; opacity: 0; pointer-events: none; transition: opacity .15s ease; }
    .kt-pin:hover span, .kt-pin:focus-visible span, .kt-pin.is-hot span { opacity: 1; }
    @keyframes kt-pulse { 0% { transform: scale(.7); opacity: 1; } 100% { transform: scale(1.35); opacity: 0; } }
    @media (prefers-reduced-motion: reduce) { .kt-pin::after { animation: none; } }
    .kt-map-cap { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px 20px; margin: 12px 4px 0; color: var(--rg-muted); font-size: .84rem; }
    .kt-map-cap a { color: var(--rg-blue); }
    .kt-swipe { display: none; }
    .kt-phase-head { display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 16px; margin: 44px 0 16px; padding-bottom: 12px; border-bottom: 2px solid var(--rg-navy); }
    .kt-phase-head h3 { margin: 0; color: var(--rg-navy); font-family: 'Libre Baskerville', serif; font-size: 1.35rem; }
    .kt-phase-head span { color: var(--rg-muted); font-size: .9rem; }
    .kt-cards { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
    .kt-card { display: flex; flex-direction: column; padding: 0; overflow: hidden; border: 1px solid #d8e5ec; border-radius: 14px; background: #fff; color: inherit; font: inherit; text-align: left; cursor: pointer; transition: transform .18s ease, box-shadow .18s ease, border-color .18s ease; }
    .kt-card:hover, .kt-card:focus-visible, .kt-card.is-hot { transform: translateY(-3px); border-color: var(--rg-blue); box-shadow: 0 16px 34px rgba(16,40,63,.14); outline: none; }
    .kt-card-img { position: relative; display: block; aspect-ratio: 16 / 10; background: #e8eef1; }
    .kt-card-img img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .kt-num { position: absolute; top: 10px; left: 10px; display: grid; place-items: center; width: 32px; height: 32px; border: 2px solid #fff; border-radius: 50%; background: var(--rg-navy); color: #fff; font-size: .85rem; font-weight: 700; }
    .kt-card-body { display: flex; flex-direction: column; gap: 4px; flex: 1; padding: 16px 18px 18px; }
    .kt-card-body strong { color: var(--rg-navy); font-family: 'Libre Baskerville', serif; font-size: 1.12rem; }
    .kt-card-body small { color: var(--rg-muted); font-size: .8rem; }
    .kt-card-meta { margin-top: 6px; color: var(--rg-ink); font-size: .86rem; font-weight: 600; }
    .kt-card-cta { margin-top: auto; padding-top: 12px; color: var(--rg-blue); font-size: .82rem; font-weight: 700; }
    .kt-details { display: none; }
    /* Layout window */
    .kt-modal { position: fixed; inset: 0; margin: auto; width: min(1240px, 96vw); max-width: none; height: min(880px, 94vh); max-height: none; padding: 0; border: 0; border-radius: 18px; background: #fff; color: var(--rg-ink); box-shadow: 0 30px 80px rgba(0,0,0,.35); overflow: hidden; }
    .kt-modal[open] { display: flex; flex-direction: column; }
    .kt-modal::backdrop { background: rgba(10,22,34,.72); }
    html.kt-lock { overflow: hidden; }
    .kt-modal-bar { display: flex; align-items: center; gap: 12px; padding: 12px 14px 12px 18px; border-bottom: 1px solid #e3ebef; }
    .kt-tabs { display: flex; gap: 8px; flex: 1; overflow-x: auto; scrollbar-width: thin; padding: 2px; }
    .kt-tab { flex: none; padding: 8px 14px; border: 1px solid #d8e5ec; border-radius: 999px; background: #fff; color: var(--rg-navy); font: 600 .8rem/1.2 'DM Sans', system-ui, sans-serif; cursor: pointer; white-space: nowrap; }
    .kt-tab b { margin-right: 6px; color: var(--rg-blue); }
    .kt-tab[aria-selected="true"] { background: var(--rg-navy); border-color: var(--rg-navy); color: #fff; }
    .kt-tab[aria-selected="true"] b { color: var(--rg-sky); }
    .kt-close { flex: none; width: 42px; height: 42px; border: 0; border-radius: 50%; background: #eef3f6; color: var(--rg-navy); font-size: 1.5rem; line-height: 1; cursor: pointer; }
    .kt-modal-body { flex: 1; min-height: 0; overflow: auto; }
    .kt-detail { display: grid; grid-template-columns: minmax(0, 1.65fr) minmax(300px, 1fr); min-height: 100%; }
    .kt-d-plan { display: flex; flex-direction: column; justify-content: center; gap: 10px; padding: 22px; background: #fbf8f3; }
    .kt-d-plan a { display: block; cursor: zoom-in; }
    .kt-d-plan img { display: block; width: 100%; height: auto; max-height: calc(min(880px, 94vh) - 190px); object-fit: contain; }
    .kt-d-hint { margin: 0; color: var(--rg-muted); font-size: .78rem; text-align: center; }
    .kt-d-info { padding: 26px 28px 28px; border-left: 1px solid #e3ebef; }
    .kt-d-phase { color: var(--rg-blue); font-size: .7rem; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; }
    .kt-d-info h3 { margin: 8px 0 0; color: var(--rg-navy); font-family: 'Libre Baskerville', serif; font-size: 1.9rem; }
    .kt-d-label { margin: 6px 0 0; color: var(--rg-muted); font-size: .9rem; }
    .kt-d-specs { margin: 18px 0 0; }
    .kt-d-specs div { display: flex; justify-content: space-between; gap: 16px; padding: 10px 0; border-bottom: 1px solid #e8eef1; font-size: .9rem; }
    .kt-d-specs dt { color: var(--rg-muted); }
    .kt-d-specs dd { margin: 0; color: var(--rg-ink); font-weight: 700; text-align: right; }
    .kt-d-note { margin: 16px 0 0; color: var(--rg-muted); font-size: .92rem; line-height: 1.7; }
    .kt-d-ext { display: block; width: 100%; margin-top: 16px; border-radius: 10px; aspect-ratio: 16 / 9; object-fit: cover; }
    .kt-d-info .rg-btn { width: 100%; margin-top: 18px; }
    .kt-modal-nav { display: flex; justify-content: space-between; gap: 12px; padding: 10px 14px; border-top: 1px solid #e3ebef; }
    .kt-modal-nav button { padding: 10px 16px; border: 1px solid #d8e5ec; border-radius: 999px; background: #fff; color: var(--rg-navy); font: 700 .82rem/1 'DM Sans', system-ui, sans-serif; cursor: pointer; }
    /* Location */
    .kt-loc-grid { display: grid; grid-template-columns: 1.2fr .8fr; gap: 40px; align-items: start; margin-top: 38px; }
    .kt-loc-map { margin: 0; padding: 10px; border-radius: 16px; background: #fff; }
    .kt-loc-map a { display: block; cursor: zoom-in; }
    .kt-loc-map img { display: block; width: 100%; height: auto; border-radius: 10px; }
    .kt-loc-map figcaption { margin: 10px 4px 2px; color: var(--rg-muted); font-size: .8rem; }
    .rg-location h3 { margin: 0 0 4px; font-size: 1.05rem; color: #fff; }
    .rg-location .rg-list { margin-top: 14px; }
    .rg-location .rg-list li { line-height: 1.6; }
    .kt-dist { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px; margin: 28px 0 0; padding: 0; list-style: none; }
    .kt-dist li { padding: 14px 16px; border-radius: 12px; background: rgba(255,255,255,.08); border: 1px solid rgba(255,255,255,.14); }
    .kt-dist strong { display: block; color: var(--rg-sky); font-family: 'Libre Baskerville', serif; font-size: 1.35rem; }
    .kt-dist span { display: block; margin-top: 4px; color: rgba(255,255,255,.85); font-size: .84rem; line-height: 1.4; }
    .kt-nearby { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-top: 34px; }
    .kt-nearby div { padding: 20px; border-radius: 14px; background: rgba(255,255,255,.06); border: 1px solid rgba(255,255,255,.12); }
    .kt-nearby ul { margin: 10px 0 0; padding-left: 18px; color: rgba(255,255,255,.82); font-size: .88rem; line-height: 1.75; }
    .kt-loc-note { margin: 22px 0 0; color: rgba(255,255,255,.7); font-size: .84rem; line-height: 1.6; }
    @media (max-width: 1000px) {
      .kt-about-grid, .kt-loc-grid { grid-template-columns: 1fr; gap: 32px; }
      .kt-points { grid-template-columns: repeat(2, 1fr); }
      .kt-point { min-height: 0; }
      .kt-cards { grid-template-columns: repeat(2, 1fr); }
      .kt-nearby { grid-template-columns: repeat(2, 1fr); }
      .kt-detail { grid-template-columns: 1fr; }
      .kt-d-info { border-left: 0; border-top: 1px solid #e3ebef; }
      .kt-d-plan img { max-height: none; }
    }
    @media (max-width: 640px) {
      .kt-points, .kt-nearby { grid-template-columns: 1fr; }
      .kt-cards { gap: 10px; }
      .kt-card-body { padding: 12px 12px 14px; }
      .kt-card-body strong { font-size: 1rem; }
      .kt-card-cta { padding-top: 8px; }
      .kt-dev { grid-template-columns: 1fr; padding: 22px; }
      .kt-map { width: 780px; }
      .kt-swipe { display: inline; }
      .kt-pin { width: 32px; height: 32px; font-size: .85rem; }
      .kt-modal { width: 100vw; height: 100dvh; max-height: 100dvh; border-radius: 0; }
      .kt-d-plan { padding: 12px; }
      .kt-d-info { padding: 20px 18px 24px; }
      .kt-d-info h3 { font-size: 1.55rem; }
      .rg-hero-actions .rg-btn { width: 100%; }
    }"""

JS = r"""
<script>
(function () {
  var dlg = document.querySelector('.kt-modal');
  if (!dlg) return;
  var body = dlg.querySelector('.kt-modal-body');
  var tabs = dlg.querySelector('.kt-tabs');
  var order = Array.prototype.map.call(document.querySelectorAll('.kt-detail'), function (d) { return d.getAttribute('data-type'); });
  var current = null, opener = null;
  function hot(type, on) {
    document.querySelectorAll('[data-type="' + type + '"].kt-pin, [data-type="' + type + '"].kt-card').forEach(function (el) { el.classList.toggle('is-hot', on); });
  }
  function show(type) {
    var src = document.getElementById('type-' + type);
    if (!src) return;
    current = type;
    var copy = src.cloneNode(true);
    copy.removeAttribute('id');
    body.innerHTML = '';
    body.appendChild(copy);
    body.scrollTop = 0;
    tabs.querySelectorAll('.kt-tab').forEach(function (t) {
      var sel = t.getAttribute('data-type') === type;
      t.setAttribute('aria-selected', sel ? 'true' : 'false');
      if (sel && t.scrollIntoView) t.scrollIntoView({ block: 'nearest', inline: 'center' });
    });
    dlg.setAttribute('aria-label', src.getAttribute('data-title') + ' floor plan and details');
    if (history.replaceState) history.replaceState(null, '', '#type-' + type);
  }
  function open(type, from) {
    opener = from || null;
    show(type);
    if (!dlg.open) { if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', ''); }
    document.documentElement.classList.add('kt-lock');
  }
  function step(n) { var i = order.indexOf(current); show(order[(i + n + order.length) % order.length]); }
  document.querySelectorAll('.kt-pin, .kt-card').forEach(function (el) {
    var t = el.getAttribute('data-type');
    el.addEventListener('click', function () { open(t, el); });
    el.addEventListener('mouseenter', function () { hot(t, true); });
    el.addEventListener('mouseleave', function () { hot(t, false); });
    el.addEventListener('focus', function () { hot(t, true); });
    el.addEventListener('blur', function () { hot(t, false); });
  });
  tabs.addEventListener('click', function (e) { var t = e.target.closest('.kt-tab'); if (t) show(t.getAttribute('data-type')); });
  dlg.querySelector('.kt-prev').addEventListener('click', function () { step(-1); });
  dlg.querySelector('.kt-next').addEventListener('click', function () { step(1); });
  dlg.querySelector('.kt-close').addEventListener('click', function () { dlg.close ? dlg.close() : dlg.removeAttribute('open'); onClose(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') step(1); else if (e.key === 'ArrowLeft') step(-1); });
  function onClose() {
    document.documentElement.classList.remove('kt-lock');
    if (history.replaceState) history.replaceState(null, '', location.pathname + location.search);
    if (opener && opener.focus) opener.focus();
  }
  dlg.addEventListener('close', onClose);
  var m = location.hash.match(/^#type-([a-z0-9-]+)$/);
  if (m && order.indexOf(m[1]) > -1) open(m[1]);
})();
</script>"""

WA = 'https://wa.me/601156348518?text='
def wa(msg): return WA + quote(msg, safe='')
def esc(s): return html.escape(s, quote=True)
def strip(s): return re.sub('<[^>]+>', '', s)

def img(name, alt, hero=False):
    # 790px source images: one 720w WebP copy is made by tools/make-responsive-images.py
    src = f'../photos/the-kews/{name}.jpg'
    srcset = f'/img-r/photos/the-kews/{name}-720.webp 720w, {src} 790w'
    if hero:
        return f'<img class="rg-hero-media" fetchpriority="high" src="{src}" srcset="{srcset}" sizes="100vw" alt="{esc(alt)}">'
    return f'src="{src}" srcset="{srcset}" sizes="(max-width: 860px) 100vw, 860px" alt="{esc(alt)}" loading="lazy" decoding="async"'

def spec(p, key):
    return next((v for k, v in p['specs'] if k == key), '')

def card(p):
    bb = spec(p, 'Bedrooms / bathrooms').split(' / ')
    meta = f"{bb[0]} bed · {bb[1]} bath · {spec(p, 'Built-up').split(' (')[0]}"
    return (f'<button class="kt-card" type="button" data-type="{p["key"]}" aria-label="Open the {esc(p["name"])} floor plan">'
            f'<span class="kt-card-img"><img src="/img-r/photos/the-kews/{p["img"]}-720.webp" alt="" loading="lazy" decoding="async"><span class="kt-num">{p["num"]}</span></span>'
            f'<span class="kt-card-body"><strong>{p["name"]}</strong><small>{p["label"]}</small>'
            f'<span class="kt-card-meta">{meta}</span><span class="kt-card-cta">View layout →</span></span></button>')

def spread(color, eyebrow, title, image, alt, text, inset=None):
    ins = ''
    if inset:
        ins = f'<img src="/img-r/photos/the-kews/{inset[0]}-720.webp" alt="{esc(inset[1])}" loading="lazy" decoding="async">'
    big = f'../photos/the-kews/{image}.jpg'
    return (f'<article class="kt-spread"><div class="kt-spread-img"><img src="/img-r/photos/the-kews/{image}-720.webp" srcset="/img-r/photos/the-kews/{image}-720.webp 720w, {big} 1600w" sizes="(max-width: 900px) 100vw, 60vw" alt="{esc(alt)}" loading="lazy" decoding="async"><small>Artist\'s impression</small></div>'
            f'<div class="kt-spread-copy kt-c-{color}"><p class="rg-eyebrow">{eyebrow}</p><h2>{title}</h2><p>{text}</p>{ins}</div></article>')

def detail(p, precinct, total):
    specs = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in p['specs'] if 'price' not in k.lower())
    msg = f"Hi Sam, please send me the latest price, floor plan and available units for {precinct} {p['name']} at The Kews."
    alt = f'{p["name"]} at The Kews {precinct}'
    plan = f'../photos/the-kews/{p["plan"]}.jpg'
    return (f'<article class="kt-detail" id="type-{p["key"]}" data-type="{p["key"]}" data-title="{esc(p["name"])}">'
            f'<div class="kt-d-plan"><a href="{plan}" target="_blank" rel="noopener" aria-label="Open the {esc(p["name"])} floor plan in full size">'
            f'<img src="{plan}" alt="{esc(alt)} floor plan, developer brochure" loading="lazy" decoding="async"></a>'
            f'<p class="kt-d-hint">Tap the plan to open it full size.</p></div>'
            f'<div class="kt-d-info"><span class="kt-d-phase">{p["phase"]} · Type {p["num"]} of {total}</span><h3>{p["name"]}</h3><p class="kt-d-label">{p["label"]}</p>'
            f'<dl class="kt-d-specs">{specs}</dl><p class="kt-d-note">{p["note"]}</p>'
            f'<img class="kt-d-ext" src="/img-r/photos/the-kews/{p["img"]}-720.webp" alt="{esc(alt)} exterior, developer artist impression" loading="lazy" decoding="async">'
            f'<a class="rg-btn" href="{wa(msg)}" target="_blank" rel="noopener">Ask Sam about {p["name"]}</a></div></article>')

DEV = ('The developer is <strong>WM Senibong</strong> with Walker Corporation, and the developing company is Kews Senibong Sdn Bhd. Its brochure says it is a multiple award-winning developer of master-planned communities in southern Malaysia, including Senibong Cove, Crest@Austin and Centennial ParcVista. It manages a landbank of more than 2,000 acres with a projected gross development value of over RM30 billion. '
       'The Kews Sales Gallery is at KM 36, Mukim Tanjung Kupang, 81550 Gelang Patah. The developer lists its hours as 8:30am–5:30pm on weekdays and 10am–4pm on weekends.')

LOC_INTRO = ('The Kews is on the western side of Johor Bahru, in Iskandar Puteri, right next to Senibong Golf Club. '
             'The developer\'s brochure map shows about 5 km of road to the Second Link customs checkpoint through the Coastal Highway Southern Link.')
ACCESS = [
    '<strong>Drive times:</strong> about 10 minutes to the Second Link CIQ; about 15 minutes to Eco Botanic, Legoland, Gleneagles Hospital Medini, EduCity, Mall of Medini and Sunway Big Box; about 20 minutes to AEON Mall Bukit Indah, Puteri Harbour, Raffles American School and Marlborough College. These are the sales team\'s estimates and depend on traffic.',
    '<strong>Second Link to Singapore:</strong> about 5 km to the Sultan Abu Bakar CIQ through the Coastal Highway Southern Link, based on the brochure map. Singapore is listed at 21 km.',
    '<strong>Highways:</strong> the Second Link Expressway runs north to the North–South Expressway and Senai International Airport (34 km).',
    '<strong>Coastal Highway:</strong> connects Iskandar Puteri with Puteri Harbour, Kota Iskandar and Johor Bahru city along the Straits of Johor.',
    '<strong>RTS Link:</strong> the RTS station is at Bukit Chagar in JB city centre, on the other side of JB. For trips to western Singapore, the Second Link is the nearer crossing from The Kews.',
]
DISTANCES = [('100 m', 'Senibong Golf Club'), ('5 km', 'Nusajaya Tech Park'), ('9 km', 'EduCity'), ('10 km', 'Gleneagles Hospital Medini and Legoland Malaysia'),
             ('11 km', 'X Park Sunway Iskandar'), ('15 km', 'Puteri Harbour'), ('16 km', 'Port of Tanjung Pelepas'), ('21 km', 'Singapore'), ('34 km', 'Senai International Airport')]
NEARBY = [
    ('Schools &amp; universities', ['EduCity', 'University of Southampton Malaysia', 'Marlborough College Malaysia', 'Raffles American School', 'Sunway International School', 'Invictus International School']),
    ('Healthcare', ['Gleneagles Hospital Medini', 'Columbia Asia Hospital']),
    ('Shopping &amp; leisure', ['Bazar Mydin', 'Eco Botanic', 'AEON Mall Bukit Indah', 'Mall of Medini (Jaya Grocer)', 'Sunway Big Box Retail Park', 'Eco Galleria (Jaya Grocer)', 'Legoland Malaysia', 'X Park Sunway Iskandar', 'Puteri Harbour', 'Leisure Farm']),
    ('Work &amp; transport', ['Second Link CIQ', 'Nusajaya Tech Park', 'Nusa Cemerlang Industrial Park', 'Setia Business Park', 'Kota Iskandar', 'Port of Tanjung Pelepas']),
]

FAQ_COMMON_LOC = ('The Kews is at Tanjung Kupang, Gelang Patah, in the Iskandar Puteri city council area (MBIP), on the western side of Johor near the Second Link to Tuas. '
                  'Kew Green and Kew Woods are neighbouring precincts, so they share the same location. The developer\'s brochure lists these distances: Senibong Golf Club 100 m, Nusajaya Tech Park 5 km, EduCity 9 km, Gleneagles Hospital Medini and Legoland Malaysia 10 km, Puteri Harbour 15 km, Singapore 21 km and Senai International Airport 34 km. Its map also shows about 5 km to the Second Link checkpoint through the Coastal Highway Southern Link. Drive times depend on traffic and the checkpoint queue, so test the drive at the times you will travel.')
FAQ_DEV = ('WM Senibong with Walker Corporation, through the developing company Kews Senibong Sdn Bhd. Its brochure says it has built master-planned communities such as Senibong Cove, Crest@Austin and Centennial ParcVista, and it manages more than 2,000 acres of land in southern Malaysia.')
FAQ_FOREIGN = ('Foreigners can buy landed homes in Johor, but each purchase needs Johor State Authority consent and must meet the state\'s minimum price rules for that property type. '
               'Rules are reviewed from time to time, so I check the exact unit before you book. See my <a href="/articles/singaporean-buying-property-jb-guide">Singaporean buyer guide to JB property</a> for the full cost and approval steps.')

ICONS = {
    'home': '<path d="M4 11 12 4l8 7v9H4z"/><path d="M9.5 20v-5.5h5V20"/>',
    'golf': '<path d="M8 20V3l9 4-9 4"/><ellipse cx="11" cy="20.5" rx="7" ry="1.5"/>',
    'bridge': '<path d="M2 17h20M2 10.5c4 0 6-4.5 10-4.5s6 4.5 10 4.5M5 17v-6M19 17v-6M9 17v-8M15 17v-8M12 17V7"/>',
    'shield': '<path d="M12 3 5 6v5.5c0 4.6 3 7.8 7 9.5 4-1.7 7-4.9 7-9.5V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
    'family': '<circle cx="6.5" cy="7" r="2.3"/><circle cx="17.5" cy="7" r="2.3"/><circle cx="12" cy="11.5" r="1.8"/><path d="M2.5 20c0-3.3 1.8-6 4-6s4 2.7 4 6M13.5 20c0-3.3 1.8-6 4-6s4 2.7 4 6M9.8 20c0-2.2 1-3.8 2.2-3.8s2.2 1.6 2.2 3.8"/>',
    'tree': '<path d="M12 3c-3.2 0-5.5 2.6-5.5 5.6S8.8 14 12 14s5.5-2.4 5.5-5.4S15.2 3 12 3z"/><path d="M12 14v4.5"/><path d="M3 20.5c1.5 1 3 1 4.5 0s3-1 4.5 0 3 1 4.5 0 3-1 4.5 0"/>',
}
def icon(k): return f'<span class="kt-ico" aria-hidden="true"><svg viewBox="0 0 24 24">{ICONS[k]}</svg></span>'

def points(fac_title, fac_text):
    return [
        ('home', 'Freehold', 'Freehold title', 'Every home in both phases is freehold, according to the developer\'s approved advertisements.'),
        ('golf', '100 m', 'Next to Senibong Golf Club', 'The golf club is listed at 100 m away, so the township has a green, open setting.'),
        ('bridge', '5 km', 'Near the Second Link', 'The brochure map shows about 5 km to the Second Link checkpoint through the Coastal Highway Southern Link.'),
        ('shield', 'Gated', 'Gated &amp; guarded', 'A gated and guarded community. The developer says secure entry points manage local traffic, visitor registration and neighbourhood surveillance.'),
        ('family', '3 gen', 'Built for multi-generation families', 'Most house types have a bedroom on the ground floor for parents or a helper, and the 3-storey plans give a whole floor to a junior master or master suite.'),
        ('tree', 'Club', fac_title, fac_text),
    ]

PROJECTS = {
 'kew-green': dict(
  slug='the-kews-kew-green', name='Kew Green', other='Kew Woods', other_slug='the-kews-kew-woods',
  title='The Kews Kew Green - Freehold Link, Cluster &amp; Semi-D | Sam Tee',
  desc='The Kews Kew Green, Gelang Patah: freehold link, cluster and semi-D homes by WM Senibong. See the site plan, every floor plan, location and price range.',
  og_title='The Kews Kew Green - Freehold Landed Homes near Second Link',
  og_desc='Explore the Kew Green site plan and floor plans: Pine, Fir, Elm, Palm, Cassia, Oak and Birch. Price range RM1.06M to RM3.81M.',
  hero='kew-green-oak', hero_alt='Kew Green Oak semi-detached home at The Kews, developer artist impression',
  h1='Freehold landed homes, from first home to multi-generation.',
  hero_copy='Kew Green is a precinct of The Kews, a freehold township by WM Senibong at Tanjung Kupang, Gelang Patah, next to Senibong Golf Club. Seven house types in two phases, from a 20\' × 70\' link home to a semi-D with a basement.',
  pills=['Freehold', 'Link · Cluster · Semi-D', '7 house types · 2 phases'],
  stats=[('RM1.06M – 3.81M', 'Price range, Phase 1 & 2'), ('Freehold', 'Land tenure'), ('2,003–4,975 sq ft', 'Built-up range'), ('2027 · 2028', 'Expected completion')],
  about_title='A freehold precinct inside The Kews township.',
  about=['Kew Green is one of two landed precincts at The Kews, a freehold township of about 260 acres by WM Senibong at Tanjung Kupang, Gelang Patah, in Iskandar Puteri. Its neighbour, right next door, is <a href="/projects/the-kews-kew-woods">Kew Woods</a>, by the same developer. Kew Green has link, cluster and semi-detached homes, and it completes first: Phase 1 is expected in October 2027 and Phase 2 in September 2028.',
         'The developer describes The Kews as a resort-style address surrounded by greenery, designed for multi-generation families. You can see this in the plans. Most Kew Green homes have a bedroom on the ground floor for parents or a helper, and the 3-storey Elm and Oak give a whole floor to older children or grandparents.',
         'The township sits right beside Senibong Golf Club and close to the Second Link, so it is worth a look if your family often travels to the Tuas side of Singapore.'],
  facts=[('Developer', 'WM Senibong with Walker Corporation (Kews Senibong Sdn Bhd)'), ('Location', 'Tanjung Kupang, Gelang Patah, Iskandar Puteri, next to Senibong Golf Club'), ('Tenure &amp; title', 'Freehold, strata title'), ('Township', 'About 260 acres in total'), ('Security', 'Gated and guarded'), ('Homes', '331 units in 2 phases (171 + 160) on about 37 acres'), ('Maintenance fee', 'About RM0.15 per sq ft of built-up (estimate)'), ('House types', 'Link, cluster and semi-detached'), ('Price range', 'RM1,063,000 – RM3,814,000'), ('Expected completion', 'October 2027 (Phase 1) · September 2028 (Phase 2)')],
  fac_point=('Clubhouse facilities', 'A swimming pool, gym, function room, BBQ area, landscaped garden and children\'s playground, plus parks and a community pavilion.'),
  site_plan='kew-green-site-plan', site_alt='Kew Green site plan with Phase 1 and Phase 2 house types',
  site_cap='Kew Green site plan from the developer. Colours follow the legend at the top right.',
  pins=[('pine', 30, 24), ('fir', 55, 38.5), ('elm', 42, 52), ('palm', 83.5, 54), ('cassia', 30, 68), ('cassia', 91, 77), ('oak', 25, 81), ('oak', 10.5, 70), ('birch', 79, 71.5), ('birch', 40.4, 66)],
  types_title='Tap a number on the site plan to see the layout.',
  types_intro='Every house type opens in one window with its floor plan, size and room count. Use the tabs or the arrows to move between types, with no scrolling. The numbers on the site plan match the house types below.',
  phases=[
   ('Kew Green 1', 'Pine, Fir & Elm · 171 link homes · RM1,063,000 – RM2,099,000 · expected completion October 2027', [
    dict(key='pine', name='Pine', img='kew-green-pine', plan='kew-green-pine-floor-plan', label="20' × 70' · Double-storey link",
         specs=[('Land size', "20' × 70'"), ('Built-up', '2,003 sq ft'), ('Bedrooms / bathrooms', '4 / 4'), ('Units', '55')],
         note='The entry point to Kew Green. A ground-floor bedroom with its own bathroom sits beside the kitchen, useful for a parent or helper. Three bedrooms and a family area are upstairs.'),
    dict(key='fir', name='Fir', img='kew-green-fir', plan='kew-green-fir-floor-plan', label="22' × 80' · Double-storey link",
         specs=[('Land size', "22' × 80'"), ('Built-up', '2,581 sq ft'), ('Bedrooms / bathrooms', '4 / 4'), ('Units', '77')],
         note='A wider and deeper lot than Pine. Bedroom 4 and its bathroom are on the ground floor near the foyer, with the kitchen and patio at the back. Three bedrooms and a family area are upstairs.'),
    dict(key='elm', name='Elm', img='kew-green-elm', plan='kew-green-elm-floor-plan', label="22' × 90' · Three-storey link",
         specs=[('Land size', "22' × 90'"), ('Built-up', '3,433 sq ft'), ('Bedrooms / bathrooms', '4 / 6'), ('Units', '39')],
         note='Three floors. Bedroom 4 is on the ground floor at the front. The master bedroom and two more bedrooms are on the first floor. The second floor is an entertainment area with its own bathroom and balcony.'),
   ]),
   ('Kew Green 2', 'Palm, Cassia, Oak & Birch · 160 units · RM1,397,000 – RM3,814,000 · expected completion September 2028', [
    dict(key='palm', name='Palm', img='kew-green-palm', plan='kew-green-palm-floor-plan', label="24' × 70' · Double-storey link",
         specs=[('Land size', "24' × 70'"), ('Built-up', '2,497 sq ft'), ('Bedrooms / bathrooms', '4 / 4'), ('Units', '16')],
         note="A 24' frontage, wider than the Kew Green 1 link homes, with two store rooms, a patio and an upstairs balcony."),
    dict(key='cassia', name='Cassia', img='kew-green-cassia', plan='kew-green-cassia-floor-plan', label="34' × 75' · Double-storey cluster",
         specs=[('Land size', "34' × 75'"), ('Built-up', '2,710 sq ft (2,787 sq ft with balcony)'), ('Bedrooms / bathrooms', '4 / 5'), ('Units', '76 (60 + 16 with balcony)')],
         note='A cluster home with a wet and dry kitchen, two store rooms and a ground-floor bedroom with its own bathroom. The balcony version adds a balcony off the first floor.'),
    dict(key='oak', name='Oak', img='kew-green-oak', plan='kew-green-oak-floor-plan', label="39'–45' × 90' · Three-storey semi-D",
         specs=[('Land size', "39' / 40' / 45' × 90'"), ('Built-up', '4,679 sq ft (4,975 sq ft with basement)'), ('Bedrooms / bathrooms', '6 / 7 + powder room'), ('Units', '56 (50 + 6 with basement)')],
         note='The largest Kew Green home. Bedroom 5 is on the ground floor, four bedrooms are on the first floor, and a junior master suite with an entertainment area is on the second floor. In the 6 basement units, that suite sits on a lower ground floor that opens to a garden patio. <a href="../photos/the-kews/kew-green-oak-basement-floor-plan.jpg" target="_blank" rel="noopener">See the basement plan</a>.'),
    dict(key='birch', name='Birch', img='kew-green-birch', plan='kew-green-birch-floor-plan', label="39' × 90'/120' · Double-storey semi-D",
         specs=[('Land size', "39' × 90' or 39' × 120'"), ('Built-up', '3,660 – 4,091 sq ft'), ('Bedrooms / bathrooms', '5 / 6 + powder room'), ('Units', '12')],
         note='A two-storey semi-D on a 90 ft or 120 ft deep lot. Bedroom 5 is on the ground floor; the master bedroom and three more bedrooms are upstairs. The plan shows both versions.'),
   ]),
  ],
  spreads=[
   ('sage', 'Township life', 'Inspired by living well.', 'kews-vision-lifestyle', 'The Kews lake, pool and clubhouse surrounded by homes, developer artist impression',
    'The Kews is planned around an easy, healthy outdoor life. The clubhouse has a swimming pool, gym, function room, BBQ area, landscaped garden and children\'s playground, and the township adds parks, open lawns and a community pavilion.'),
   ('char', 'Security', 'A safe and connected community.', 'kews-vision-safety', 'The Kews security gatehouse at the entrance, developer artist impression',
    'Secure entry points manage local traffic, visitor registration and neighbourhood surveillance, so children can play outside and you can leave home with peace of mind.'),
   ('sand', 'Parks', 'Calm green spaces, minutes from the city.', 'kews-vision-convenience', 'The Kews park with lawns, flower beds and a playground, developer artist impression',
    'Parks with winding paths, lawns and a playground give the township a calm feel. Medini, EduCity and the Second Link are still a short drive away.'),
   ('clay', 'Sustainability', 'Designed for a sustainable future.', 'kews-vision-sustainable', 'The Kews pond and park between rows of homes, developer artist impression',
    'The developer plans green spaces and eco-friendly housing designs across The Kews, for a healthier and greener place to live.'),
  ],
  fac_img='kew-green-guardhouse', fac_alt='Kew Green guarded entrance, developer artist impression',
  fac_title='Guarded entry and township facilities.',
  facilities=['Guarded entrance with secure entry points', 'Clubhouse and swimming pools', 'Outdoor gym', 'Playgrounds and a community pavilion', 'Open lawns, parks and green spaces'],
  take_h='For families who want a new freehold landed home on the Second Link side of JB.',
  take=['Kew Green gives you a clear ladder of choices in one precinct: a link home from about RM1.06 million, wider cluster homes, and large semi-Ds for families who want space for parents or older children.',
        'It is worth a look if you or your family often drive through the Second Link to Tuas, or if you want a quieter residential setting away from the busier Medini and Eco Botanic commercial areas.'],
  tradeoff='This is a new launch with completion expected in October 2027 (Kew Green 1) and September 2028 (Kew Green 2). You will need a car for shopping, dining and school runs, and the surrounding area is still developing.',
  faq=[
   ('What is the tenure of Kew Green?', 'Freehold, for both Kew Green 1 and Kew Green 2.'),
   ('What is the price range?', 'The developer\'s approved advertisements show RM1,063,000 to RM2,099,000 for Kew Green 1 and RM1,397,000 to RM3,814,000 for Kew Green 2. Prices, promotions and availability change, so ask me for the current price of the exact unit. The developer also lists a 15% discount for Bumiputera buyers.'),
   ('When will Kew Green be completed?', 'Kew Green 1 (Pine, Fir, Elm) is expected to complete in October 2027. Kew Green 2 (Palm, Cassia, Oak, Birch) is expected in September 2028.'),
   ('Who is the developer of The Kews?', FAQ_DEV),
   ('Where is The Kews?', FAQ_COMMON_LOC),
   ('Can foreigners or Singaporeans buy at Kew Green?', FAQ_FOREIGN),
   ('What is the difference between Kew Green and Kew Woods?', 'They are neighbouring freehold precincts of The Kews, side by side and by the same developer, so the location is the same. Kew Green completes earlier (2027–2028) and has the lowest entry price plus semi-D homes. Kew Woods completes in 2029 and has terrace homes, cluster homes and a two-unit link bungalow. <a href="/projects/the-kews-kew-woods">Compare Kew Woods</a>.'),
  ],
  wa_main="Hi Sam, I'm interested in The Kews Kew Green. My budget is RM____ and my goal is own stay / investment. Please send me the latest available units and prices.",
  cta_title='Which Kew Green home fits you?',
  card_desc='Freehold link, cluster and semi-D homes by WM Senibong at Gelang Patah, near the Second Link.',
  permits='Kew Green 1 and Kew Green 2 details follow the developer\'s approved brochures (advertisement and sales permits 30871-1/12-2027/1107(N)-(S) and 30871-2/10-2028/0822(N)-(S)).',
 ),
 'kew-woods': dict(
  slug='the-kews-kew-woods', name='Kew Woods', other='Kew Green', other_slug='the-kews-kew-green',
  title='The Kews Kew Woods - Freehold Terrace, Cluster &amp; Link Bungalow | Sam Tee',
  desc='The Kews Kew Woods, Gelang Patah: freehold terrace, cluster and link-bungalow homes by WM Senibong. See the site plan, every floor plan, location and price range.',
  og_title='The Kews Kew Woods - Freehold Landed Homes near Second Link',
  og_desc='Explore the Kew Woods site plan and floor plans: Maple, Cedar, Acacia, Banyan and Redwood. Price range RM1.22M to RM3.39M.',
  hero='kew-woods-banyan', hero_alt='Kew Woods Banyan three-storey cluster home at The Kews, developer artist impression',
  h1='Bigger freehold homes, with room for every generation.',
  hero_copy='Kew Woods is a precinct of The Kews, a freehold township by WM Senibong at Tanjung Kupang, Gelang Patah, next to Senibong Golf Club. Eight house types in two phases, from a 20\' × 70\' terrace to a three-storey link bungalow.',
  pills=['Freehold', 'Terrace · Cluster · Link Bungalow', '8 house types · 2 phases'],
  stats=[('RM1.22M – 3.39M', 'Price range, Phase 1 & 2'), ('Freehold', 'Land tenure'), ('2,137–4,574 sq ft', 'Built-up range'), ('Jan · Apr 2029', 'Expected completion')],
  about_title='Your retreat in the woods, inside The Kews township.',
  about=['Kew Woods is one of two landed precincts at The Kews, a freehold township of about 260 acres by WM Senibong at Tanjung Kupang, Gelang Patah, in Iskandar Puteri. Its neighbour, right next door, is <a href="/projects/the-kews-kew-green">Kew Green</a>, by the same developer. Kew Woods offers 2- and 3-storey terrace homes, 2- and 3-storey cluster homes and 3-storey link bungalows.',
         'A central park runs through the middle of the precinct, with walking paths, pavilions and a children\'s playground in about two acres of woodland. Beside it is the clubhouse, with a swimming pool and a fully equipped gym that looks over the pool. Some homes face a pond, and a guarded main entrance controls who comes in.',
         'The homes are planned for multi-generation families. Most types have a bedroom on the ground floor, and the 3-storey Cedar, Banyan and Redwood plans give a whole floor to a junior master or master suite.'],
  facts=[('Developer', 'WM Senibong with Walker Corporation (Kews Senibong Sdn Bhd)'), ('Location', 'Tanjung Kupang, Gelang Patah, Iskandar Puteri, next to Senibong Golf Club'), ('Tenure &amp; title', 'Freehold, strata title'), ('Township', 'About 260 acres in total'), ('Security', 'Gated and guarded'), ('Homes', '260 units in 2 phases (163 + 97)'), ('House types', 'Terrace, cluster and link bungalow'), ('Price range', 'RM1,222,000 – RM3,390,000'), ('Expected completion', 'January 2029 (Phase 1) · April 2029 (Phase 2)')],
  fac_point=('Central park and clubhouse', 'About two acres of woodland with paths, pavilions and a playground, next to a clubhouse with a pool and gym.'),
  site_plan='kew-woods-site-plan-map', site_alt='Kew Woods site plan with Phase 1 and Phase 2 house types',
  site_cap='Kew Woods site plan from the developer\'s brochure. Phase 2 is on the left, Phase 1 on the right, with the clubhouse in the middle.',
  pins=[('maple-a5', 88.5, 45), ('maple-a4', 77, 40), ('cedar-a3', 65, 72), ('cedar-a1', 57.5, 40), ('cedar-a1', 44.5, 45), ('cedar-a2', 5, 68), ('acacia', 26.5, 68), ('banyan', 22.5, 49), ('redwood', 24.5, 38.5)],
  types_title='Tap a number on the site plan to see the layout.',
  types_intro='Every house type opens in one window with its floor plan, size and room count. Use the tabs or the arrows to move between types, with no scrolling. The numbers on the site plan match the house types below.',
  phases=[
   ('Kew Woods 1', 'Maple & Cedar terrace homes · 163 units · RM1,222,000 – RM2,538,000 · expected completion January 2029', [
    dict(key='maple-a5', name='Maple (Type A5)', img='kew-woods-maple-a5', plan='kew-woods-maple-a5-floor-plan', label="20' × 70' · Double-storey terrace",
         specs=[('Land size', "20' × 70'"), ('Built-up', '2,137 sq ft'), ('Bedrooms / bathrooms', '4 / 4'), ('Units', '62')],
         note='The entry point to Kew Woods. A ground-floor bedroom with its own bathroom sits beside the kitchen, and three bedrooms plus a family area are upstairs.'),
    dict(key='maple-a4', name='Maple (Type A4)', img='kew-woods-maple-a4', plan='kew-woods-maple-a4-floor-plan', label="22' × 70' · Double-storey terrace",
         specs=[('Land size', "22' × 70'"), ('Built-up', '2,350 sq ft'), ('Bedrooms / bathrooms', '4 / 4'), ('Units', '28')],
         note='The wider version of Maple, with the same four-bedroom plan, more built-up space and a rear garden terrace.'),
    dict(key='cedar-a3', name='Cedar (Type A3)', img='kew-woods-cedar-a3', plan='kew-woods-cedar-a3-floor-plan', label="22' × 70' · Three-storey terrace",
         specs=[('Land size', "22' × 70'"), ('Built-up', '3,156 – 3,183 sq ft'), ('Bedrooms / bathrooms', '5 / 5'), ('Units', '53')],
         note='Three floors on a 22\' lot. A ground-floor bedroom beside the kitchen, three bedrooms and a family area on the first floor, and a second-floor junior master suite with a rumpus area.'),
    dict(key='cedar-a1', name='Cedar (Type A1)', img='kew-woods-cedar-a1', plan='kew-woods-cedar-a1-floor-plan', label="22' × 100' · Three-storey terrace",
         specs=[('Land size', "22' × 100'"), ('Built-up', '4,256 – 4,311 sq ft'), ('Bedrooms / bathrooms', '5 / 5'), ('Units', '37 (20 in Phase 1 + 17 in Phase 2)')],
         note='The largest Cedar, on a deep 100 ft lot. A courtyard and a wet and dry kitchen downstairs, and a private second-floor junior master suite with its own rumpus area and pantry. Cedar A1 is built in both phases.'),
   ]),
   ('Kew Woods 2', 'Cedar, Acacia, Banyan & Redwood · 97 units · RM1,922,000 – RM3,390,000 · expected completion April 2029', [
    dict(key='cedar-a2', name='Cedar (Type A2)', img='kew-woods-cedar-a2', plan='kew-woods-cedar-a2-floor-plan', label="22' × 80' · Three-storey terrace",
         specs=[('Land size', "22' × 80'"), ('Built-up', '3,659 – 3,702 sq ft'), ('Bedrooms / bathrooms', '5 / 5'), ('Units', '14')],
         note='A three-storey Cedar on an 80 ft lot. A ground-floor bedroom, courtyard and wet and dry kitchen, three bedrooms and a family area on the first floor, and a second-floor junior master suite with a rumpus area, pantry and balcony.'),
    dict(key='acacia', name='Acacia', img='kew-woods-acacia', plan='kew-woods-acacia-floor-plan', label="34' × 70' · Double-storey cluster",
         specs=[('Land size', "34' × 70'"), ('Built-up', '2,895 sq ft'), ('Bedrooms / bathrooms', '4 / 5'), ('Units', '32')],
         note='A wide cluster home with a garden on the side. Downstairs there is a bedroom with its own bathroom, a wet and dry kitchen, two store rooms and a terrace. The master bedroom and two more bedrooms are upstairs, with two balconies.'),
    dict(key='banyan', name='Banyan', img='kew-woods-banyan', plan='kew-woods-banyan-floor-plan', label="34' × 70' · Three-storey cluster",
         specs=[('Land size', "34' × 70'"), ('Built-up', '3,868 sq ft'), ('Bedrooms / bathrooms', '5 / 6'), ('Units', '32')],
         note='Three floors on a cluster lot. A ground-floor bedroom, the master bedroom and two more bedrooms on the first floor, and a private second-floor junior master suite with a pantry, rumpus area and balcony.'),
    dict(key='redwood', name='Redwood', img='kew-woods-redwood', plan='kew-woods-redwood-floor-plan', label="45' × 70' · Three-storey link bungalow",
         specs=[('Land size', "45' × 70'"), ('Built-up', '4,574 sq ft'), ('Bedrooms / bathrooms', '5 / 7'), ('Units', '2 only')],
         note='The largest home at Kew Woods, with gardens on both sides. Downstairs: a bedroom with its own bathroom, a powder room and a wet and dry kitchen. Two bedrooms, a junior master suite and a family area are on the first floor, and the whole second floor is the master suite with a rumpus area, pantry and balcony. Only two units are being built.'),
   ]),
  ],
  spreads=[
   ('char', 'Arrival', 'The Main Entrance.', 'brochure-main-entrance', 'Kew Woods main entrance and guardhouse, developer artist impression',
    'Kew Woods has its own guarded main entrance, designed with clean lines and natural textures. The developer says secure entry points manage traffic, visitor registration and neighbourhood surveillance.'),
   ('clay', 'Facilities', 'The Clubhouse.', 'brochure-clubhouse-pool', 'Kew Woods clubhouse and swimming pool, developer artist impression',
    'The clubhouse sits beside a swimming pool at the heart of Kew Woods. Inside is a fully equipped gym with floor-to-ceiling windows that look over the pool.', ('brochure-clubhouse-gym', 'Kew Woods clubhouse gym overlooking the pool, developer artist impression')),
   ('sage', 'Nature', 'By The Pond.', 'brochure-by-the-pond', 'Kew Woods three-storey homes facing the pond, developer artist impression',
    'Some homes face a pond, with walking paths and planting along the water. It is a quiet place to relax and unwind at the end of the day.'),
   ('sand', 'Parks', 'Parks &amp; Recreation.', 'brochure-central-park', 'Kew Woods central park with paths, pavilion and clubhouse, developer artist impression',
    'A central park runs through the middle of the precinct. It has walking paths, pavilions and a children\'s playground, set in about two acres of woodland.'),
   ('sage-d', 'Inside the home', 'Peace, Privacy &amp; Privilege.', 'brochure-living-room', 'Kew Woods living and dining area opening to the garden, developer artist impression',
    'The interiors are designed for space, light and nature. Large openings bring in natural light and cross ventilation, and the living areas open to the greenery outside.'),
  ],
  fac_img='township-aerial', fac_alt='The Kews township park and pool, developer artist impression',
  fac_title='A central park, clubhouse and guarded entrance.',
  facilities=['Central park with walking paths, pavilions and a children\'s playground', 'Clubhouse with a swimming pool', 'Fully equipped gym that overlooks the pool', 'Pond-side homes and green spaces', 'Guarded main entrance'],
  take_h='For bigger families who want more floors, more bedrooms and a freehold title.',
  take=['Kew Woods leans towards larger homes. Most types have five bedrooms, and the three-storey Cedar, Banyan and Redwood plans give older children or parents a private top floor.',
        'If you drive through the Second Link to Tuas and want a large new landed home in a quieter part of Iskandar Puteri, it is worth comparing with Kew Green and other freehold landed launches.'],
  tradeoff='Kew Woods 1 is expected to complete in January 2029 and Kew Woods 2 in April 2029, so this is a long wait. You will need a car for daily errands, and the surrounding area is still developing.',
  faq=[
   ('What is the tenure of Kew Woods?', 'Freehold, for both Kew Woods 1 and Kew Woods 2.'),
   ('What is the price range?', 'The developer\'s approved advertisements show RM1,222,000 to RM2,538,000 for Kew Woods 1 and RM1,922,000 to RM3,390,000 for Kew Woods 2. Prices, promotions and availability change, so ask me for the current price of the exact unit. The developer also lists a 15% discount for Bumiputera buyers.'),
   ('When will Kew Woods be completed?', 'Kew Woods 1 (Maple, Cedar A1 and A3) is expected to complete in January 2029. Kew Woods 2 (Cedar A1 and A2, Acacia, Banyan and Redwood) is expected in April 2029, according to the developer\'s approved advertisements.'),
   ('Who is the developer of The Kews?', FAQ_DEV),
   ('Where is The Kews?', FAQ_COMMON_LOC),
   ('Can foreigners or Singaporeans buy at Kew Woods?', FAQ_FOREIGN),
   ('What is the difference between Kew Woods and Kew Green?', 'They are neighbouring freehold precincts of The Kews, side by side and by the same developer, so the location is the same. Kew Green completes earlier (2027–2028), has a lower entry price and offers semi-D homes. Kew Woods completes in 2029 and adds cluster homes and the two-unit Redwood link bungalow. <a href="/projects/the-kews-kew-green">Compare Kew Green</a>.'),
  ],
  wa_main="Hi Sam, I'm interested in The Kews Kew Woods. My budget is RM____ and my goal is own stay / investment. Please send me the latest available units and prices.",
  cta_title='Which Kew Woods home fits you?',
  card_desc='Freehold terrace, cluster and link-bungalow homes by WM Senibong at Gelang Patah, near the Second Link.',
  permits='Kew Woods 1 and Kew Woods 2 details follow the developer\'s approved brochures and fact sheets (advertisement and sales permits 30871-3/02-2029/0144(N)-(S) and 30871-4/06-2029/0395(N)-(S)).',
 ),
}

def build(d):
    url = f'https://thejbresidence.com/projects/{d["slug"]}'
    n = d['name']
    items, num = [], 0
    for ph, sub, ps in d['phases']:
        for p in ps:
            num += 1
            p['num'], p['phase'] = num, ph
            items.append(p)
    total = len(items)
    nums = {p['key']: p['num'] for p in items}
    names = {p['key']: p['name'] for p in items}
    groups = ''.join(f'\n      <div class="kt-phase-head"><h3>{ph}</h3><span>{sub}</span></div>\n      <div class="kt-cards">' + ''.join(card(p) for p in ps) + '</div>' for ph, sub, ps in d['phases'])
    pins = ''.join(f'<button class="kt-pin" type="button" data-type="{k}" style="left:{x}%;top:{y}%" aria-label="{esc(names[k])}: open the floor plan">{nums[k]}<span>{esc(names[k])}</span></button>' for k, x, y in d['pins'])
    details = ''.join(detail(p, n, total) for p in items)
    tabs = ''.join(f'<button class="kt-tab" type="button" data-type="{p["key"]}" aria-selected="false"><b>{p["num"]}</b>{p["name"]}</button>' for p in items)
    stats = ''.join(f'<div class="rg-stat"><strong>{a}</strong><span>{b}</span></div>' for a, b in d['stats'])
    pills = ''.join(f'<span class="rg-pill">{p}</span>' for p in d['pills'])
    about = ''.join(f'<p>{t}</p>' for t in d['about'])
    facts = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in d['facts'])
    pts = ''.join(f'<div class="kt-point">{icon(i)}<b>{a}</b><h3>{b}</h3><p>{c}</p></div>' for i, a, b, c in points(*d['fac_point']))
    spreads = ''.join(spread(*x) for x in d['spreads'])
    facs = ''.join(f'<li>{f}</li>' for f in d['facilities'])
    take = ''.join(f'<p>{t}</p>' for t in d['take'])
    faq = '\n        '.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in d['faq'])
    access = ''.join(f'<li>{x}</li>' for x in ACCESS)
    dist = ''.join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a, b in DISTANCES)
    near = ''.join(f'<div><h3>{h}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul></div>' for h, xs in NEARBY)
    faq_ld = ','.join('{"@type":"Question","name":' + json_str(q) + ',"acceptedAnswer":{"@type":"Answer","text":' + json_str(strip(a)) + '}}' for q, a in d['faq'])
    visit = wa(f"Hi Sam, I'd like to visit The Kews sales gallery to see {n}. When are you free to bring me?")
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
    "description": "{strip(d['card_desc'])}",
    "url": "{url}",
    "image": "https://thejbresidence.com/photos/the-kews/{d["hero"]}.jpg",
    "address": {{ "@type": "PostalAddress", "addressLocality": "Gelang Patah, Iskandar Puteri", "addressRegion": "Johor", "addressCountry": "MY" }},
    "broker": {{ "@type": "Person", "name": "Sam Tee", "jobTitle": "Property Advisor", "identifier": "REN 80322" }}
  }}
  </script>
  <script type="application/ld+json">
  {{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"Home","item":"https://thejbresidence.com/"}},{{"@type":"ListItem","position":2,"name":"Projects","item":"https://thejbresidence.com/projects"}},{{"@type":"ListItem","position":3,"name":"The Kews {n}","item":"{url}"}}]}}
  </script>
  <script type="application/ld+json">
  {{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{faq_ld}]}}
  </script>
  <style>
{CSS}
  </style>
</head>
<body class="kt-b">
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
      <div class="rg-hero-actions"><a class="rg-btn" href="#homes">See site plan &amp; floor plans</a><a class="rg-btn rg-btn-ghost" href="{wa(d["wa_main"])}" target="_blank" rel="noopener">Ask Sam for the price list</a></div>
    </div></div>
  </header>
  <section class="rg-stats" aria-label="The Kews {n} project highlights"><div class="rg-wrap rg-stats-grid">
    {stats}
  </div></section>
  <main>
    <section class="rg-section kt-about" id="about"><div class="rg-wrap">
      <div class="kt-about-grid">
        <div class="kt-about-copy"><p class="rg-eyebrow">About the project</p><h2 class="rg-section-title">{d["about_title"]}</h2>{about}</div>
        <aside class="kt-facts" aria-label="The Kews {n} project facts"><h3>Project facts</h3><dl>{facts}</dl></aside>
      </div>
      <div class="kt-points">{pts}</div>
      <div class="kt-dev"><div><h3>The developer and sales gallery</h3><p>{DEV}</p></div><a class="rg-btn rg-btn-dark" href="{visit}" target="_blank" rel="noopener">Book a gallery visit with Sam</a></div>
    </div></section>
    <section class="rg-section kt-explore" id="homes"><div class="rg-wrap">
      <p class="rg-eyebrow">Site plan &amp; floor plans</p><h2 class="rg-section-title">{d["types_title"]}</h2><p class="rg-intro">{d["types_intro"]}</p>
      <div class="kt-map-scroll"><div class="kt-map"><img src="../photos/the-kews/{d["site_plan"]}.jpg" alt="{d["site_alt"]}" loading="lazy" decoding="async">{pins}</div></div>
      <p class="kt-map-cap"><span>{d["site_cap"]} <span class="kt-swipe">Swipe sideways to see the whole plan.</span></span><a href="../photos/the-kews/{d["site_plan"]}.jpg" target="_blank" rel="noopener">Open the site plan in full size</a></p>{groups}
      <div class="kt-details">{details}</div>
    </div></section>
    <section class="kt-spreads" aria-label="Life at The Kews {n}">{spreads}<p class="kt-spread-note">Images are developer artist's impressions. Final facility designs, locations and access rules follow the developer's approved plans.</p></section>
    <section class="rg-section rg-location" id="location"><div class="rg-wrap">
      <p class="rg-eyebrow">Location &amp; accessibility</p><h2 class="rg-section-title">Tanjung Kupang, about 5 km from the Second Link checkpoint.</h2><p class="rg-intro">{LOC_INTRO}</p>
      <div class="kt-loc-grid">
        <figure class="kt-loc-map"><a href="../photos/the-kews/the-kews-location-map.jpg" target="_blank" rel="noopener" aria-label="Open the location map in full size"><img src="../photos/the-kews/the-kews-location-map.jpg" alt="Location map of The Kews (Kew Green and Kew Woods) with the Second Link, Coastal Highway, Medini, EduCity and Johor Bahru" loading="lazy" decoding="async"></a><figcaption>Location map from the developer's brochure. Kew Green is right next to Kew Woods. Tap to enlarge.</figcaption></figure>
        <div><h3>Getting around</h3><ul class="rg-list">{access}</ul></div>
      </div>
      <ul class="kt-dist" aria-label="Distances from The Kews, developer brochure">{dist}</ul>
      <p class="kt-loc-note">Distances are from the developer's brochure. Kew Green and Kew Woods sit side by side, so the same figures apply to both. Drive times depend on traffic and checkpoint queues, so test the drive at the times you will travel.</p>
      <div class="kt-nearby">{near}</div>
    </div></section>
    <section class="rg-section rg-closer"><div class="rg-wrap">
      <aside class="rg-sam-take" aria-label="Sam's take on The Kews {n}"><div class="rg-sam-mark"><span>Sam's take</span><strong>Who is {n} for?</strong></div><div class="rg-sam-copy"><h3>{d["take_h"]}</h3>{take}<p class="rg-tradeoff"><strong>The trade-off:</strong> {d["tradeoff"]}</p><p>Still deciding on the area? Read my guide: <a href="/articles/the-kews-iskandar-puteri-landed-near-second-link">The Kews vs Eco Botanic vs Sunway Iskandar</a>.</p><a class="rg-btn rg-btn-dark" href="{wa(f"Hi Sam, can you help me choose the right house type at The Kews {n}? My budget is RM____ and my household size is ____.")}" target="_blank" rel="noopener">Ask Sam which house type fits me</a></div></aside>
    </div></section>
    <section class="rg-section"><div class="rg-wrap">
      <div class="rg-closer-head"><p class="rg-eyebrow">FAQ</p><h2 class="rg-section-title">Questions buyers ask about {n}</h2></div>
      <div class="rg-faq">
        {faq}
      </div>
      <div class="rg-related">
        <a href="/projects/{d["other_slug"]}">The Kews {d["other"]}<span>The neighbouring precinct, right next door</span></a>
        <a href="/articles/the-kews-iskandar-puteri-landed-near-second-link">The Kews: is this landed location right for you?<span>Compared with Eco Botanic and Sunway Iskandar</span></a>
        <a href="/articles/iskandar-puteri-landed-property-by-budget-2026">Iskandar Puteri landed property by budget<span>Set your price range first</span></a>
      </div>
    </div></section>
    <section class="rg-cta"><div class="rg-wrap rg-cta-inner"><p class="rg-eyebrow">Latest project information</p><h2 class="rg-section-title">{d["cta_title"]}</h2><p>Tell me your budget and your goal (own stay or investment). I will send you 2–3 house types that fit, the current price and a rough all-in cost breakdown.</p><a class="rg-btn" href="{wa(d["wa_main"])}" target="_blank" rel="noopener">Ask for latest prices &amp; available units</a><p class="rg-fineprint">Prices, sizes, unit counts and completion dates are based on published project information and are indicative only. Availability, promotions and final pricing must be confirmed against the developer's latest price list and sale and purchase agreement. Developer: WM Senibong (developing company Kews Senibong Sdn Bhd). {d["permits"]} Images, site plans, floor plans and the location map are developer material for illustration only.</p></div></section>
  </main>
  <dialog class="kt-modal" aria-label="Floor plan and details">
    <div class="kt-modal-bar"><div class="kt-tabs" role="tablist" aria-label="House types">{tabs}</div><button class="kt-close" type="button" aria-label="Close">×</button></div>
    <div class="kt-modal-body"></div>
    <div class="kt-modal-nav"><button class="kt-prev" type="button">← Previous type</button><button class="kt-next" type="button">Next type →</button></div>
  </dialog>
  <footer class="footer"><div class="wrap"><div class="footer-top"><div><div class="footer-brand">THE JB RESIDENCE <span>| Property Guide</span></div><p class="footer-tagline">Helping families choose a Johor home that fits the way they actually live.</p></div><div class="footer-cols"><div class="footer-col"><div class="footer-col-head">Areas</div><a href="/jb-town">JB Town</a><a href="/iskandar-puteri">Iskandar Puteri</a><a href="/forest-city">Forest City</a></div><div class="footer-col"><div class="footer-col-head">Explore</div><a href="/projects">Projects</a><a href="/articles">Buyer Guides</a><a href="/about-sam-tee">About Sam</a></div><div class="footer-col"><div class="footer-col-head">Contact</div><a href="{wa(f"Hi Sam, I'm interested in The Kews {n}. Can we have a chat?")}" target="_blank" rel="noopener">WhatsApp Sam</a><a href="https://www.youtube.com/@SamTeeJBProperty" target="_blank" rel="noopener">YouTube</a><a href="https://www.facebook.com/samteejb/" target="_blank" rel="noopener">Facebook</a></div></div></div><div class="footer-bottom"><span>&copy; The JB Residence. Sam Tee, Property Advisor · REN 80322.</span></div></div></footer>
  <a class="rg-float" href="{wa(f"Hi Sam, I'm interested in The Kews {n}.")}" target="_blank" rel="noopener" aria-label="Ask Sam about The Kews {n} on WhatsApp">WA</a>
  <script src="../js/main.js?v=4.24"></script>{JS}
</body>
</html>
'''

import json
def json_str(s): return json.dumps(html.unescape(s), ensure_ascii=False)

for key, d in PROJECTS.items():
    open(f'{SITE}/projects/{d["slug"]}.html', 'w', encoding='utf-8').write(build(d))
    print('wrote', d['slug'])
