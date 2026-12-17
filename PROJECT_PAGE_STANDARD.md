# Project Page Standard & Parallel Redesign Spec (`thejbresidence.com`)

**Status:** Active Standard (v1.0 — 2026-12-16)  
**Purpose:** Standardize all **20 project landing pages** under `jbresidence-site/projects/` into ONE cohesive, lightweight, high-converting template that matches the redesigned `/projects` hub (`v4.40`), while splitting execution cleanly between **Claude Code (All 8 Landed Projects)** and **Antigravity (All 12 Condo Projects)** with zero merge conflicts.

---

## 1. Core Conversion Philosophy (Read First)

Per `SEO_STRATEGY.md`, the site funnel is:

> **SEO/GEO Article** (educate & rank) → **Project Page** (60–90 sec product overview) → **WhatsApp Sam** (live unit list, price list, eligibility check, viewing)

**Why we are rebuilding:**
- Previous pages ranged from 600 to 3,159 words across 5 different styles, with stacked brochure spreads and 1–13 inconsistent CTA buttons (gold, dark navy, ghost, plain text links).
- **Over-heavy pages defeat the purpose:** A project page is NOT a closing deck or a full brochure dump. It should let a buyer scan the project highlights, swipe through real photos, compare layouts cleanly via tabs, and feel a clear, concrete reason to WhatsApp Sam for the latest unit list and price list.

**Target per page:**
- **Visible body word count:** **700–1,000 English words** (hard ceiling ~1,100 words; complex multi-type site-plan pages like The Kews may be slightly higher only due to concise labels for 7–8 house types).
- **Zero vertical photo/brochure dumps:** All photos go into a single compact left/right **Photo Gallery Slider**; all floor plans go into **Clickable Layout Tabs** (or Interactive Site Plan on The Kews).

---

## 2. Shared Foundation & Track Split (Zero-Conflict Ownership)

### Shared Read-Only Assets (DO NOT MODIFY during project conversion)
Both agents load these shared files verbatim. Do **not** add custom inline `<style>` blocks per project (only exception: pin-position coordinates for the 2 Kews interactive site plans).

- `jbresidence-site/style.css?v=4.37` *(site base tokens, fonts, nav, footer, `.wa-float`)*
- `jbresidence-site/project-page.css?v=1.0` *(all `.pj-*` layout, gallery slider, layout tabs, CTA, lightbox styles)*
- `jbresidence-site/project-page.js?v=1.0` *(zero-dependency gallery slider, filter pills, touch swipe, layout tabs, inner-tab variant slider, lightbox zoom)*
- `jbresidence-site/js/main.js?v=4.40` *(shared nav toggle & GA4 `whatsapp_click` tracking)*

### Track A — Claude Code Owns (All 8 Landed Projects)
1. `jbresidence-site/projects/the-kews-kew-green.html` — *Complex multi-type (7 house types): KEEP Interactive Site Plan + single-window floor-plan modal inside Section 4; slim down brochure spreads into Section 3 Photo Slider + unified sections & green CTA.*
2. `jbresidence-site/projects/the-kews-kew-woods.html` — *Complex multi-type (8 house types): KEEP Interactive Site Plan + single-window floor-plan modal inside Section 4; slim down brochure spreads into Section 3 Photo Slider + unified sections & green CTA.*
3. `jbresidence-site/projects/sunway-sakura-residence.html` — *Standard Landed: 3 Layout Tabs (`Bungalow` / `Semi-D` / `Cluster`) + Photo Slider (site plan can sit in Gallery or a `Site Plan` tab).*
4. `jbresidence-site/projects/sanubari.html` — *Standard Landed: 4 Layout Tabs (`Phase 3A` / `Phase 3B` / `Phase 4A` / `Phase 4B`) + Photo Slider.*
5. `jbresidence-site/projects/riveria-garden-wawari.html` — *Standard Landed: 2 Layout Tabs (`20'×70' Terrace` / `32'×70' Cluster`) + Photo Slider.*
6. `jbresidence-site/projects/estuari-greens-parkhomes.html` — *Standard Landed: 2 Layout Tabs (`ParkHomes Terrace` / `Estuari Greens Semi-D`) + Photo Slider.*
7. `jbresidence-site/projects/ascent-park.html` — *Standard Landed: 2 Layout Tabs (`22'×70' Terrace` / `22'×75' Terrace`) + Photo Slider.*
8. `jbresidence-site/projects/forest-city-golf-villa.html` — *Standard Landed: 2 Layout Tabs (`V120` / `V160`) + Photo Slider.*

### Track B — Antigravity Owns (All 12 Condo / High-Rise Projects)
1. `jbresidence-site/projects/the-safira.html`
2. `jbresidence-site/projects/skypark-kepler.html`
3. `jbresidence-site/projects/country-garden-danga-bay.html`
4. `jbresidence-site/projects/mbw-city.html`
5. `jbresidence-site/projects/mbw-bay.html`
6. `jbresidence-site/projects/ctc-skyone.html`
7. `jbresidence-site/projects/aethera-residences.html`
8. `jbresidence-site/projects/rf-princess-cove.html`
9. `jbresidence-site/projects/bodaiju-residences.html`
10. `jbresidence-site/projects/summer-suites.html`
11. `jbresidence-site/projects/verte-medini.html`
12. `jbresidence-site/projects/forest-city-high-rise.html`

### Git Coordination & Parallel Branch Rule
- The shared foundation (`PROJECT_PAGE_STANDARD.md`, `jbresidence-site/project-page.css`, `jbresidence-site/project-page.js`) lives on `origin/main` as **read-only shared infrastructure**.
- Always `git fetch origin` first, then work on your dedicated track branch so both agents can run in parallel and merge cleanly with zero conflicts:
  - **Claude Code (Track A — 8 Landed):** `git checkout -b standardize-landed-pages origin/main`
  - **Antigravity (Track B — 12 Condo):** `git checkout -b standardize-condo-pages origin/main`
- Touch **ONLY** your own assigned HTML files in `jbresidence-site/projects/`. Do NOT edit the other track's HTML files, `projects.html`, `style.css`, `project-page.css`, or `project-page.js` unless Sam explicitly asks.
- Commit in clean logical batches (e.g., 2–4 projects per commit), push your track branch to `origin`, and never force-push. Both branches will merge cleanly into `main` once Sam approves.

### Phase 1 Priority: Layout First, Missing Visuals List Second
- **Goal of Phase 1:** Ship the clean, unified layout, concise copy, interactive gallery slider, layout tabs, and unified green CTA across all 20 pages first — even where a project currently lacks enough clean photos or individual floor plans.
- **Handling missing / low-quality visuals:**
  - **NEVER** repeat a mismatched floor plan across tabs, **NEVER** invent or generate fake property photos, and **NEVER** reuse a single image with a broken `srcset` (note: the old Aethera page had a JS bug that changed `img.src` without updating `img.srcset`, causing every tab to show Type A! Using separate `.pj-plan-slide` `<img>` tags eliminates this bug completely).
  - If a project has **< 2 unique project photos** (e.g., only a location map or hero), omit the `#gallery` slider cleanly for now instead of repeating the hero image.
  - If a layout tab currently has **no individual floor plan image** (e.g., Ascent Park, Riveria Garden), render `.pj-plan-placeholder` inside `.pj-plan-media`:
    ```html
    <div class="pj-plan-placeholder">
      <strong>Floor plan available on request</strong>
      <span>Tap the WhatsApp button to receive the official brochure floor plan for this layout.</span>
    </div>
    ```
  - If a project currently only has combined multi-layout brochure sheets (e.g., R&F Princess Cove), keep the best existing sheet temporarily in the matching tab **and flag it for Phase 2 replacement**.
  - **Required Deliverable:** At the end of your track, list every project that needs better photos or clean individual floor plans so Sam can supply them in Phase 2.

---

## 3. Permanent Content & Compliance Rules (Mandatory)

1. **Fact Preservation — ZERO Invention:**
   - Extract and reuse ONLY verified facts, price ranges, land/built-up sizes, bedroom/bathroom counts, permit numbers (if present), distances, and image paths from the existing project HTML page.
   - NEVER invent prices, rebates, discounts, ROI/yields, drive times, walking distances, or unverified specs.
   - NEVER write "SPA", "Nett", rebate %, cashback, or PropNex / agency branding. Show clean guide price ranges only (e.g., `From RM 1.0M` or `RM 630k – RM 1.15M`).
2. **Voice & No-Discouraging Rule (Sam, 2026-12-16):**
   - Write in clear, simple secondary-school-level English, natural first person (`I / me / my`) where advisor guidance appears.
   - **REMOVE all** `"Sam's View"`, `"Sam's Take"`, `"Trade-off"`, `"Pros and Cons"`, `"Not for everyone"`, and `"Who should look elsewhere"` headings/boxes.
   - Focus positively on each project's real strengths and who it suits. Route alternative buyers neutrally under **"Who may consider other projects"** with internal links only.
3. **Link Policy (HARD RULE):**
   - **Internal links only** (existing `/articles/...`, `/projects/...`, `/iskandar-puteri`, `/jb-town`, `/forest-city`, `/about-sam-tee`).
   - ZERO clickable third-party external links (developer sites, portals, news, gov). Plain-text source attribution only if needed.
   - Allowed exceptions: Sam's WhatsApp (`601156348518`) and Sam-approved YouTube embeds already present on the page.
4. **SEO Metadata & Schema:**
   - Preserve each page's `<title>`, `<meta name="description">`, extensionless `<link rel="canonical" href="https://thejbresidence.com/projects/<slug>">`, OG tags, and GTM snippet (`GTM-MZJ9L88`).
   - **No FAQ section by default** on Project Pages (keep FAQs in SEO articles). If an old page had a visible FAQ + `FAQPage` JSON-LD block, remove BOTH the visible FAQ and the `FAQPage` JSON-LD so structured data always matches visible HTML. Keep `BreadcrumbList` / `Residence` / `ApartmentComplex` / `Product` JSON-LD clean and valid.
5. **Responsive Images:**
   - Preserve existing `/img-r/...` `srcset` paths wherever they exist on the original page.
   - Put the high-res source path in `data-full="../photos/..."` on gallery and floor-plan `<img>` tags so tapping to zoom opens the full-resolution image.

---

## 4. Unified WhatsApp CTA Standard (Strict)

- **Number:** `601156348518`
- **Button Style:** EVERY WhatsApp button on every project page MUST use `<a class="pj-wa-btn" ...>` (`#25D366` green, `#052E16` bold text, inline WhatsApp SVG icon). Never use gold, navy, ghost, or plain links for WhatsApp.
- **Exact Placements (3 in-page + 1 floating):**
  1. **Hero Primary CTA:** `Get Latest Unit List & Prices` *(paired with secondary scroll button `<a class="pj-sec-btn" href="#layouts">View Floor Plans &darr;</a>`)*
  2. **Inside Each Layout Tab (`.pj-plan-info`):** `Check Available [Layout Name] Units`
  3. **Bottom Conversion Box (`.pj-cta-box`):**
     - Heading: `Get the Latest [Project Name] Price List & Available Units`
     - Subtitle: `I keep live unit availability and current developer packages updated privately on WhatsApp.`
     - **3 Concrete Reason Cards (`.pj-cta-reasons`):**
       1. `Live Unit List & Prices` — `See which stacks, floors, and units are currently open.`
       2. `Layout & Budget Match` — `Get the exact floor plan and facing that fits your family or budget.`
       3. `Eligibility & Viewing` — `Check foreign-buyer / loan rules and book a private gallery or unit visit.`
     - Button text: `WhatsApp Sam for [Project Name] Unit List & Prices`
  4. **Floating Bottom-Right Button:** Standard `<a class="wa-float" ...>` identical to `projects.html`.
- **WhatsApp Prefilled Message Formula (URL-encoded):**
  - Hero & Bottom: `Hi Sam, I'm looking at [Project Name] on The JB Residence. Please share the latest price list and available units.`
  - Layout Tab: `Hi Sam, I'm interested in [Project Name] ([Layout Name]). Could you share available units and the latest price?`

---

## 5. Exact 8-Section Page Architecture

Every project page follows this exact order. Omit optional blocks cleanly if a project does not have that asset (e.g., no facilities block if there is no clubhouse; no gallery filter pills if there are ≤5 photos).

| # | Section ID | CSS Wrapper | Required? | Content Rules |
|---|---|---|---|---|
| 1 | *(Hero)* | `<header class="pj-hero">` | Yes | Breadcrumb (`Home / [Area] / [Project]`), gold badge (matching `/projects` card badge), `<h1>` Project Name, 1–2 sentence hook explaining what makes it special, Green WA CTA + `View Floor Plans ↓`. |
| 2 | `#facts` | `<section class="pj-facts-section">` | Yes | **6–8 Quick-Fact Cards** (`.pj-facts-grid`): Developer, Tenure & Title, Property Type, Land / Built-up Size, Guide Price Range, Completion / Status, plus 1–2 key project facts (e.g. Total Units / Density, Foreign Eligibility). |
| 3 | `#gallery` | `<section class="pj-section">` | Yes *(if ≥2 photos)* | **Horizontal Photo Gallery Slider** (`[data-pj-gallery]`): `‹` `›` buttons, mobile swipe, `1 / N` counter, thumbnail strip, tap-to-zoom lightbox. Add `.pj-gallery-filters` pills (`All`, `Exterior`, `Show Unit`, `Facilities`) when there are 6+ photos across categories. |
| 4 | `#layouts` | `<section class="pj-section pj-section-white">` | Yes | **Standard (18 pages):** Clickable `.pj-tab` switcher (`[data-pj-layouts]`), even for 2–3 layouts! Each `.pj-layout-panel` shows floor plan image (supports multiple `.pj-plan-slide` items with `‹` `›` inside the tab if a category has multiple variants) + 4 mini specs + 2–3 short bullets + Green WA CTA.<br>**The Kews Only (2 pages):** Interactive Site Plan with numbered pins + single-window floor-plan modal (restyled with `.pj-wa-btn` inside the modal). |
| 5 | `#features` | `<section class="pj-section">` | Yes | **4–6 Key Highlight Cards** (`.pj-features-grid`, short heading + 1–2 concise lines each) + **Optional Facilities Box** (`.pj-facilities-box`, omit cleanly if no clubhouse/facilities). |
| 6 | `#location` | `<section class="pj-section pj-section-dark">` | Yes | Dark Navy section: Left = zoomable location/aerial map (`data-pj-zoom`), Right = 2–3 grouped verified distance cards (Border/Transport, Daily Needs/Malls, Schools/Healthcare). |
| 7 | `#fit` | `<section class="pj-section">` | Yes | 2 side-by-side white cards (≤120 words total): **Who this project suits** (3–4 positive bullets) + **Who may consider other projects** (neutral buyer-category routing with internal links) + `.pj-related-pills` links to related guides/projects. |
| 8 | `#contact` | `<section class="pj-cta-section">` | Yes | Unified dark-navy conversion card (`.pj-cta-box`) with 3 concrete reasons + big Green `.pj-wa-btn` + 1-line factual disclaimer (plus permit number if originally disclosed). |

---

## 6. Copy-Paste HTML Reference Template

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <!-- Google Tag Manager (preserve existing GTM-MZJ9L88 snippet) -->
  <script>(function(w,d,i){w.dataLayer=w.dataLayer||[];w.dataLayer.push({'gtm.start':new Date().getTime(),event:'gtm.js'});var done=0,ev=['scroll','pointerdown','keydown','touchstart'];function load(){if(done)return;done=1;ev.forEach(function(e){w.removeEventListener(e,load,true)});var j=d.createElement('script');j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;d.head.appendChild(j)}ev.forEach(function(e){w.addEventListener(e,load,{capture:true,passive:true})});if(d.readyState==='complete')setTimeout(load,3000);else w.addEventListener('load',function(){setTimeout(load,3000)})})(window,document,'GTM-MZJ9L88');</script>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>[Preserve Existing Title]</title>
  <meta name="description" content="[Preserve Existing Meta Description]">
  <link rel="canonical" href="https://thejbresidence.com/projects/[slug]">
  <!-- Preserve OG / Twitter meta tags & clean JSON-LD (no FAQPage if FAQ removed) -->
  <link rel="stylesheet" href="../style.css?v=4.37">
  <link rel="stylesheet" href="../project-page.css?v=1.0">
</head>
<body class="pj-page">
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MZJ9L88" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>

  <!-- Unified Site Nav (matches projects.html) -->
  <nav class="nav">
    <a href="/" class="nav-brand">THE JB RESIDENCE <span>| Property Guide</span></a>
    <ul class="nav-links">
      <li><a href="/">Home</a></li>
      <li class="nav-dropdown">
        <a href="#" class="nav-dropdown-toggle">Areas &#9660;</a>
        <div class="nav-mega-panel">
          <div class="nav-mega-col">
            <div class="nav-mega-heading">Areas</div>
            <a href="/jb-town">Johor Bahru Town</a>
            <a href="/iskandar-puteri">Iskandar Puteri</a>
            <a href="/forest-city">Forest City</a>
          </div>
        </div>
      </li>
      <li><a href="/projects" class="active">Projects</a></li>
      <li><a href="/articles">Guides</a></li>
      <li><a href="/about-sam-tee">About Sam</a></li>
    </ul>
    <button class="nav-toggle" aria-label="Open menu">&#9776;</button>
  </nav>

  <!-- 1. HERO -->
  <header class="pj-hero">
    <img class="pj-hero-bg" src="../photos/[slug]/hero.webp" alt="[Project Name] exterior">
    <div class="pj-wrap">
      <div class="pj-hero-inner">
        <div class="pj-breadcrumb">
          <a href="/">Home</a> <span>/</span>
          <a href="/projects">Projects</a> <span>/</span>
          <span>[Project Name]</span>
        </div>
        <span class="pj-badge">[Area · Key Positioning Badge]</span>
        <h1>[Project Name]</h1>
        <p class="pj-hero-lead">[1–2 crisp sentences explaining what makes this project special.]</p>
        <div class="pj-hero-actions">
          <a class="pj-wa-btn" href="https://wa.me/601156348518?text=Hi%20Sam%2C%20I%27m%20looking%20at%20[PROJECT_ENCODED]%20on%20The%20JB%20Residence.%20Please%20share%20the%20latest%20price%20list%20and%20available%20units." target="_blank" rel="noopener">
            <svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16.001 3C9.108 3 3.5 8.609 3.5 15.502c0 2.61.788 5.038 2.131 7.066L4 29l6.61-1.598a12.39 12.39 0 0 0 5.39 1.245h.001c6.892 0 12.499-5.609 12.499-12.502C28.5 9.252 22.892 3 16.001 3zm0 22.7h-.001a10.18 10.18 0 0 1-5.196-1.43l-.373-.222-3.892.942.97-3.83-.243-.394a10.16 10.16 0 0 1-1.567-5.464c0-5.628 4.587-10.205 10.305-10.205 2.752 0 5.34 1.073 7.286 3.021a10.235 10.235 0 0 1 3.014 7.287c0 5.627-4.692 10.295-10.303 10.295zm5.633-7.713c-.309-.155-1.827-.901-2.11-1.005-.282-.103-.488-.155-.694.155-.205.31-.797 1.005-.977 1.211-.18.206-.36.232-.668.078-.309-.155-1.302-.48-2.481-1.532-.917-.817-1.536-1.826-1.716-2.134-.18-.31-.02-.477.16-.633.155-.155.36-.41.539-.617.18-.206.232-.36.36-.6.13-.232.065-.438-.04-.617-.103-.18-.694-1.677-.952-2.296-.258-.617-.523-.51-.719-.52-.18-.012-.388-.012-.594-.012-.205 0-.539.077-.822.387-.283.31-1.077 1.057-1.077 2.58s1.103 2.992 1.257 3.198c.155.206 2.146 3.278 5.2 4.466 3.054 1.188 3.054.793 3.606.742.553-.052 1.827-.747 2.084-1.468.257-.72.257-1.338.18-1.468-.077-.13-.283-.206-.591-.36z"/></svg>
            Get Latest Unit List &amp; Prices
          </a>
          <a class="pj-sec-btn" href="#layouts">View Floor Plans &darr;</a>
        </div>
      </div>
    </div>
  </header>

  <main>
    <!-- 2. QUICK FACTS CARDS (6–8 cards) -->
    <section class="pj-facts-section" id="facts" aria-label="Project quick facts">
      <div class="pj-wrap">
        <div class="pj-facts-grid">
          <div class="pj-fact-card"><span class="pj-fact-label">Developer</span><strong class="pj-fact-value">[Developer Name]</strong></div>
          <div class="pj-fact-card"><span class="pj-fact-label">Tenure &amp; Title</span><strong class="pj-fact-value">[Freehold · Individual / Strata]</strong></div>
          <div class="pj-fact-card"><span class="pj-fact-label">Property Type</span><strong class="pj-fact-value">[e.g. 2-Storey Terrace &amp; Cluster]</strong></div>
          <div class="pj-fact-card"><span class="pj-fact-label">Size Range</span><strong class="pj-fact-value">[Land / Built-up sq ft]</strong></div>
          <div class="pj-fact-card"><span class="pj-fact-label">Guide Price</span><strong class="pj-fact-value">[From RM X / RM X – Y]</strong></div>
          <div class="pj-fact-card"><span class="pj-fact-label">Status</span><strong class="pj-fact-value">[Completed / Est. 202X]</strong></div>
          <!-- Optional 7th & 8th cards: Density / Total Units, Foreign Buyer Eligibility -->
        </div>
      </div>
    </section>

    <!-- 3. PHOTO GALLERY SLIDER (Left/Right Carousel) -->
    <section class="pj-section" id="gallery">
      <div class="pj-wrap" data-pj-gallery>
        <div class="pj-head">
          <span class="pj-eyebrow">Project Visuals</span>
          <h2 class="pj-h2">Browse the exterior, interiors &amp; surroundings</h2>
        </div>

        <!-- Optional filter pills (include only if 6+ photos across categories) -->
        <div class="pj-gallery-filters" role="group" aria-label="Filter photos">
          <button type="button" class="pj-filter-pill active" data-filter="all" aria-pressed="true">All Photos</button>
          <button type="button" class="pj-filter-pill" data-filter="exterior" aria-pressed="false">Exterior</button>
          <button type="button" class="pj-filter-pill" data-filter="interior" aria-pressed="false">Show Unit</button>
          <button type="button" class="pj-filter-pill" data-filter="facilities" aria-pressed="false">Facilities</button>
        </div>

        <div class="pj-slider">
          <div class="pj-slider-stage">
            <figure class="pj-slide active" data-cat="exterior" data-caption="[Short caption]">
              <img src="../photos/[slug]/photo1.webp" data-full="../photos/[slug]/photo1.webp" alt="[Descriptive alt]" loading="eager">
            </figure>
            <figure class="pj-slide" data-cat="interior" data-caption="[Short caption]">
              <img src="../photos/[slug]/photo2.webp" data-full="../photos/[slug]/photo2.webp" alt="[Descriptive alt]" loading="lazy">
            </figure>
            <button type="button" class="pj-slide-btn pj-slide-prev" aria-label="Previous photo">&#8249;</button>
            <button type="button" class="pj-slide-btn pj-slide-next" aria-label="Next photo">&#8250;</button>
          </div>
          <div class="pj-slider-bar">
            <span class="pj-slider-caption"></span>
            <div class="pj-slider-meta">
              <span class="pj-slider-count">1 / 2</span>
              <button type="button" class="pj-zoom-btn">Enlarge &#x2922;</button>
            </div>
          </div>
          <div class="pj-thumbs" aria-label="Photo thumbnails"></div>
        </div>
      </div>
    </section>

    <!-- 4. LAYOUTS & FLOOR PLANS (Tabs + Inner Variant Slider) -->
    <section class="pj-section pj-section-white" id="layouts">
      <div class="pj-wrap" data-pj-layouts>
        <div class="pj-head">
          <span class="pj-eyebrow">Layouts &amp; Floor Plans</span>
          <h2 class="pj-h2">Switch tabs to compare each layout</h2>
          <p class="pj-sub">Tap any floor plan to zoom in. Message me for live stack availability and exact pricing.</p>
        </div>

        <div class="pj-tab-bar" role="tablist" aria-label="Floor plan types">
          <button type="button" class="pj-tab active" role="tab" aria-selected="true" data-tab="t1">
            Type A <small>463 sq ft · 1+1 Bed</small>
          </button>
          <button type="button" class="pj-tab" role="tab" aria-selected="false" data-tab="t2">
            Type B <small>667 sq ft · 2 Bed</small>
          </button>
        </div>

        <!-- Panel 1 (add multiple .pj-plan-slide inside .pj-plan-media if this tab has multiple plan variants) -->
        <div class="pj-layout-panel active" role="tabpanel" data-panel="t1">
          <div class="pj-plan-media">
            <div class="pj-plan-slide active">
              <img src="../photos/[slug]/plan-a.webp" data-full="../photos/[slug]/plan-a.webp" alt="Type A floor plan" loading="lazy">
              <div class="pj-plan-slide-caption">Type A · 463 sq ft</div>
            </div>
            <div class="pj-plan-nav">
              <div class="pj-plan-nav-btns">
                <button type="button" class="pj-plan-arrow pj-plan-prev" aria-label="Previous plan">&#8249;</button>
                <span class="pj-plan-counter">1 / 1</span>
                <button type="button" class="pj-plan-arrow pj-plan-next" aria-label="Next plan">&#8250;</button>
              </div>
              <button type="button" class="pj-plan-zoom-link">Zoom floor plan &#x2922;</button>
            </div>
          </div>
          <div class="pj-plan-info">
            <div>
              <span class="pj-plan-tag">Option 1</span>
              <h3 class="pj-plan-title">Type A — Compact 1+1 Bedroom</h3>
              <div class="pj-plan-specs">
                <div class="pj-plan-spec"><span>Built-up</span><strong>463 sq ft</strong></div>
                <div class="pj-plan-spec"><span>Rooms</span><strong>1+1 Bed · 1 Bath</strong></div>
                <div class="pj-plan-spec"><span>Parking</span><strong>1 Car Park</strong></div>
                <div class="pj-plan-spec"><span>Guide Price</span><strong>Ask for live list</strong></div>
              </div>
              <ul class="pj-plan-points">
                <li>Practical layout for singles, couples, or frequent border commuters.</li>
                <li>Separate study/flex alcove beside the living space.</li>
              </ul>
            </div>
            <a class="pj-wa-btn" href="https://wa.me/601156348518?text=Hi%20Sam%2C%20I%27m%20interested%20in%20[PROJECT_ENCODED]%20(Type%20A).%20Could%20you%20share%20available%20units%20and%20the%20latest%20price%3F" target="_blank" rel="noopener">
              <svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16.001 3C9.108 3 3.5 8.609 3.5 15.502c0 2.61.788 5.038 2.131 7.066L4 29l6.61-1.598a12.39 12.39 0 0 0 5.39 1.245h.001c6.892 0 12.499-5.609 12.499-12.502C28.5 9.252 22.892 3 16.001 3zm0 22.7h-.001a10.18 10.18 0 0 1-5.196-1.43l-.373-.222-3.892.942.97-3.83-.243-.394a10.16 10.16 0 0 1-1.567-5.464c0-5.628 4.587-10.205 10.305-10.205 2.752 0 5.34 1.073 7.286 3.021a10.235 10.235 0 0 1 3.014 7.287c0 5.627-4.692 10.295-10.303 10.295zm5.633-7.713c-.309-.155-1.827-.901-2.11-1.005-.282-.103-.488-.155-.694.155-.205.31-.797 1.005-.977 1.211-.18.206-.36.232-.668.078-.309-.155-1.302-.48-2.481-1.532-.917-.817-1.536-1.826-1.716-2.134-.18-.31-.02-.477.16-.633.155-.155.36-.41.539-.617.18-.206.232-.36.36-.6.13-.232.065-.438-.04-.617-.103-.18-.694-1.677-.952-2.296-.258-.617-.523-.51-.719-.52-.18-.012-.388-.012-.594-.012-.205 0-.539.077-.822.387-.283.31-1.077 1.057-1.077 2.58s1.103 2.992 1.257 3.198c.155.206 2.146 3.278 5.2 4.466 3.054 1.188 3.054.793 3.606.742.553-.052 1.827-.747 2.084-1.468.257-.72.257-1.338.18-1.468-.077-.13-.283-.206-.591-.36z"/></svg>
              Check Available Type A Units
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. KEY FEATURES & FACILITIES -->
    <section class="pj-section" id="features">
      <div class="pj-wrap">
        <div class="pj-head">
          <span class="pj-eyebrow">What Stands Out</span>
          <h2 class="pj-h2">Key highlights of [Project Name]</h2>
        </div>
        <div class="pj-features-grid">
          <div class="pj-feature-card"><span class="pj-feature-num">01</span><h3>[Feature 1]</h3><p>[1–2 crisp lines.]</p></div>
          <div class="pj-feature-card"><span class="pj-feature-num">02</span><h3>[Feature 2]</h3><p>[1–2 crisp lines.]</p></div>
          <div class="pj-feature-card"><span class="pj-feature-num">03</span><h3>[Feature 3]</h3><p>[1–2 crisp lines.]</p></div>
          <!-- 4 to 6 cards total -->
        </div>
        <!-- Optional: omit .pj-facilities-box completely if project has no clubhouse/facilities -->
        <div class="pj-facilities-box">
          <h3>Facilities &amp; Resident Amenities</h3>
          <ul class="pj-facilities-list">
            <li>Swimming pool &amp; sun deck</li>
            <li>Gymnasium</li>
            <li>24-hour gated &amp; guarded security</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 6. LOCATION & KEY DISTANCES -->
    <section class="pj-section pj-section-dark" id="location">
      <div class="pj-wrap">
        <div class="pj-head">
          <span class="pj-eyebrow">Location &amp; Connectivity</span>
          <h2 class="pj-h2">[Short location headline]</h2>
          <p class="pj-sub">[1 concise sentence on area context.]</p>
        </div>
        <div class="pj-loc-grid">
          <figure class="pj-loc-map">
            <img src="../photos/[slug]/location-map.webp" data-pj-zoom data-full="../photos/[slug]/location-map.webp" data-caption="[Project Name] location map" alt="[Project Name] location map" loading="lazy">
            <figcaption>Tap map to enlarge. Distances are approximate and should be verified on your preferred route.</figcaption>
          </figure>
          <div class="pj-dist-groups">
            <div class="pj-dist-group">
              <h3>Singapore &amp; Transport</h3>
              <ul class="pj-dist-list">
                <li>Second Link / CIQ / RTS <span>[Verified distance]</span></li>
              </ul>
            </div>
            <div class="pj-dist-group">
              <h3>Schools, Healthcare &amp; Daily Needs</h3>
              <ul class="pj-dist-list">
                <li>[Verified landmark] <span>[Verified distance]</span></li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 7. BUYER FIT & INTERNAL ROUTING (No Sam's Take / No Trade-off) -->
    <section class="pj-section" id="fit">
      <div class="pj-wrap">
        <div class="pj-head">
          <span class="pj-eyebrow">Quick Fit Check</span>
          <h2 class="pj-h2">Is [Project Name] a match for your plans?</h2>
        </div>
        <div class="pj-fit-grid">
          <div class="pj-fit-card">
            <h3>Who this project suits</h3>
            <ul class="pj-fit-list">
              <li>[Positive buyer profile 1]</li>
              <li>[Positive buyer profile 2]</li>
              <li>[Positive buyer profile 3]</li>
            </ul>
          </div>
          <div class="pj-fit-card">
            <h3>Who may consider other projects</h3>
            <ul class="pj-fit-list">
              <li>If you prefer [alternative priority], compare <a href="/projects/[other-slug]">[Other Project]</a>.</li>
              <li>If you are still choosing areas, read <a href="/articles/[guide-slug]">[Guide Title]</a>.</li>
            </ul>
            <div class="pj-related-pills">
              <a class="pj-pill-link" href="/iskandar-puteri">Iskandar Puteri Hub</a>
              <a class="pj-pill-link" href="/projects">All Projects</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 8. UNIFIED CONVERSION CTA -->
    <section class="pj-cta-section" id="contact">
      <div class="pj-wrap">
        <div class="pj-cta-box">
          <span class="pj-eyebrow">Direct Guidance · Sam Tee (REN 80322)</span>
          <h2>Get the Latest [Project Name] Price List &amp; Available Units</h2>
          <p>I keep live availability, floor plans, and current buyer options updated privately on WhatsApp.</p>
          <div class="pj-cta-reasons">
            <div class="pj-cta-reason">
              <strong>1. Live Unit List &amp; Prices</strong>
              <span>See which stacks, floors, and unit types are currently available.</span>
            </div>
            <div class="pj-cta-reason">
              <strong>2. Layout &amp; Budget Match</strong>
              <span>Tell me your budget and stay plan — I will narrow down the best-fit options.</span>
            </div>
            <div class="pj-cta-reason">
              <strong>3. Eligibility &amp; Viewing</strong>
              <span>Confirm foreign-buyer or loan requirements and book a gallery or unit visit.</span>
            </div>
          </div>
          <a class="pj-wa-btn" href="https://wa.me/601156348518?text=Hi%20Sam%2C%20I%27m%20looking%20at%20[PROJECT_ENCODED]%20on%20The%20JB%20Residence.%20Please%20share%20the%20latest%20price%20list%20and%20available%20units." target="_blank" rel="noopener">
            <svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16.001 3C9.108 3 3.5 8.609 3.5 15.502c0 2.61.788 5.038 2.131 7.066L4 29l6.61-1.598a12.39 12.39 0 0 0 5.39 1.245h.001c6.892 0 12.499-5.609 12.499-12.502C28.5 9.252 22.892 3 16.001 3zm0 22.7h-.001a10.18 10.18 0 0 1-5.196-1.43l-.373-.222-3.892.942.97-3.83-.243-.394a10.16 10.16 0 0 1-1.567-5.464c0-5.628 4.587-10.205 10.305-10.205 2.752 0 5.34 1.073 7.286 3.021a10.235 10.235 0 0 1 3.014 7.287c0 5.627-4.692 10.295-10.303 10.295zm5.633-7.713c-.309-.155-1.827-.901-2.11-1.005-.282-.103-.488-.155-.694.155-.205.31-.797 1.005-.977 1.211-.18.206-.36.232-.668.078-.309-.155-1.302-.48-2.481-1.532-.917-.817-1.536-1.826-1.716-2.134-.18-.31-.02-.477.16-.633.155-.155.36-.41.539-.617.18-.206.232-.36.36-.6.13-.232.065-.438-.04-.617-.103-.18-.694-1.677-.952-2.296-.258-.617-.523-.51-.719-.52-.18-.012-.388-.012-.594-.012-.205 0-.539.077-.822.387-.283.31-1.077 1.057-1.077 2.58s1.103 2.992 1.257 3.198c.155.206 2.146 3.278 5.2 4.466 3.054 1.188 3.054.793 3.606.742.553-.052 1.827-.747 2.084-1.468.257-.72.257-1.338.18-1.468-.077-.13-.283-.206-.591-.36z"/></svg>
            WhatsApp Sam for [Project Name] Unit List &amp; Prices
          </a>
          <p class="pj-cta-fine">Prices, unit availability, specifications, and eligibility rules are subject to current developer documents and final confirmation before booking.</p>
        </div>
      </div>
    </section>
  </main>

  <!-- Unified Footer (matches projects.html) -->
  <footer>
    <div class="wrap">
      <div class="footer-top">
        <div class="footer-brand-block">
          <div class="footer-brand">THE JB RESIDENCE <span>| Property Guide</span></div>
          <p class="footer-tagline">The independent property knowledge base for Johor Bahru.</p>
        </div>
        <div class="footer-cols">
          <div class="footer-col">
            <h4>Areas</h4>
            <a href="/jb-town">Johor Bahru Town</a>
            <a href="/iskandar-puteri">Iskandar Puteri</a>
            <a href="/forest-city">Forest City</a>
          </div>
          <div class="footer-col">
            <h4>Guides</h4>
            <a href="/articles?topic=mm2h">MM2H</a>
            <a href="/articles?topic=js-sez">JS-SEZ</a>
            <a href="/articles?topic=golf">Golf Communities</a>
            <a href="/articles?topic=retirement">Retirement</a>
          </div>
          <div class="footer-col">
            <h4>Contact</h4>
            <a href="https://wa.me/601156348518?text=Hi%20Sam%2C%20I%20found%20your%20website%20and%20would%20like%20to%20chat%20about%20Johor%20property." target="_blank" rel="noopener">WhatsApp</a>
            <p>REN 80322</p>
          </div>
        </div>
      </div>
      <div class="footer-bottom">
        <span>&copy; The JB Residence. Sam Tee, Property Advisor.</span>
        <span>Johor Bahru, Malaysia</span>
      </div>
    </div>
  </footer>

  <!-- Unified Floating WhatsApp Button -->
  <a href="https://wa.me/601156348518?text=Hi%20Sam%2C%20I%27m%20looking%20at%20[PROJECT_ENCODED]%20on%20The%20JB%20Residence.%20Please%20share%20the%20latest%20price%20list%20and%20available%20units." target="_blank" rel="noopener" class="wa-float" aria-label="Chat on WhatsApp">
    <svg viewBox="0 0 32 32" fill="white"><path d="M16.001 3C9.108 3 3.5 8.609 3.5 15.502c0 2.61.788 5.038 2.131 7.066L4 29l6.61-1.598a12.39 12.39 0 0 0 5.39 1.245h.001c6.892 0 12.499-5.609 12.499-12.502C28.5 9.252 22.892 3 16.001 3zm0 22.7h-.001a10.18 10.18 0 0 1-5.196-1.43l-.373-.222-3.892.942.97-3.83-.243-.394a10.16 10.16 0 0 1-1.567-5.464c0-5.628 4.587-10.205 10.305-10.205 2.752 0 5.34 1.073 7.286 3.021a10.235 10.235 0 0 1 3.014 7.287c0 5.627-4.692 10.295-10.303 10.295zm5.633-7.713c-.309-.155-1.827-.901-2.11-1.005-.282-.103-.488-.155-.694.155-.205.31-.797 1.005-.977 1.211-.18.206-.36.232-.668.078-.309-.155-1.302-.48-2.481-1.532-.917-.817-1.536-1.826-1.716-2.134-.18-.31-.02-.477.16-.633.155-.155.36-.41.539-.617.18-.206.232-.36.36-.6.13-.232.065-.438-.04-.617-.103-.18-.694-1.677-.952-2.296-.258-.617-.523-.51-.719-.52-.18-.012-.388-.012-.594-.012-.205 0-.539.077-.822.387-.283.31-1.077 1.057-1.077 2.58s1.103 2.992 1.257 3.198c.155.206 2.146 3.278 5.2 4.466 3.054 1.188 3.054.793 3.606.742.553-.052 1.827-.747 2.084-1.468.257-.72.257-1.338.18-1.468-.077-.13-.283-.206-.591-.36z"/></svg>
  </a>

  <script src="../js/main.js?v=4.40"></script>
  <script src="../project-page.js?v=1.0"></script>
</body>
</html>
```

---

## 7. Pre-Commit Verification Checklist (Required for Every Page)

Before committing any redesigned project page, verify:
- [ ] Visible body word count is **700–1,000 words** (no brochure bloat).
- [ ] Loads `../style.css?v=4.37`, `../project-page.css?v=1.0`, `../js/main.js?v=4.40`, and `../project-page.js?v=1.0` with **no custom inline `<style>`** (except site-plan pin coordinates on The Kews).
- [ ] **Photo Gallery Slider** (`[data-pj-gallery]`) switches photos via `‹`/`›`, thumbnails, and zoom lightbox with zero broken `<img>` paths.
- [ ] **Layout Tabs** (`[data-pj-layouts]`) switch cleanly between every layout (and inner `‹`/`›` arrows work if a tab has multiple plans; The Kews interactive site-plan pins & modal work cleanly).
- [ ] **All 3 in-page WhatsApp buttons** use `.pj-wa-btn` (unified `#25D366` green) + standard `.wa-float`, all pointing to `601156348518` with project-specific prefilled text.
- [ ] **Zero prohibited strings:** no `"Sam's Take"`, `"Sam's View"`, `"trade-off"`, `"not for everyone"`, `"who should look elsewhere"`, `"SPA"`, `"Nett"`, `"PropNex"`, or clickable third-party external links.
- [ ] Tested on **desktop (1440px)** and **mobile (390px)**: zero horizontal overflow, zero JS console errors, JSON-LD valid.
