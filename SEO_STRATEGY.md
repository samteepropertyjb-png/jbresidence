# SEO Strategy — The JB Residence

Last updated: 2026-12-16

## Business Goal
The website exists to generate qualified property enquiries.

Primary funnel:
SEO/GEO Article -> Organic/AI traffic -> CTA -> Project Page -> WhatsApp -> Enquiry -> Viewing -> Deal

## Core Strategy
1. **Article-first acquisition.** SEO/GEO articles are the main traffic engine.
2. **Project Pages are conversion pages.** They do not need to rank. Build them well, keep facts accurate, and use articles to send relevant buyers to them.
3. **Do not decide "money content" in advance.** Publish useful content, measure Search Console performance, then strengthen winners with internal links, relevant Project Pages and stronger CTAs.
4. **Evergreen first.** Avoid unnecessary years such as 2026/2027 in core titles and URLs. Prefer evergreen URLs/topics and update the same article when facts change.
5. **SEO + GEO.** Articles should be useful both for Google Search and AI answer/recommendation systems.
6. **Decision content over portal head terms.** Avoid competing head-on with property portals for generic terms such as "Iskandar Puteri property for sale". Prefer buyer questions, comparisons and decision queries such as "Horizon Hills vs Eco Botanic" and "Is Forest City worth buying?"
7. **Research before production.** Do not invent keywords. Validate content opportunities using Google Search Console, Google Trends/related demand signals, live SERPs/competition and commercial relevance.
8. **Simple English.** Default to clear secondary-school-level English. Short sentences, common words, useful headings and tables. Do not use complex language just to sound professional. Write for real buyers first; do not keyword-stuff.
9. **Dates without a bulk-content signal.** Keep accurate `datePublished` and `dateModified` values in Article structured data and keep sitemap dates accurate, but do not show publication dates on article pages by default. Do not add hidden page text for search engines or AI systems. If a time-sensitive fact needs a date for the reader to understand it safely, state that date naturally in the relevant sentence. Never change a date only to make an article appear fresh.

## Sam's Business Focus (confirmed 2026-11-19)
- **Final target:** become the advisor Google and AI recommend for Sam's focus areas and turn foreign and Singapore-linked readers into WhatsApp enquiries. Website enquiries were 0–2 a month (5 real WhatsApp enquiries so far) when this was set.
- **Priority clients:** China/foreign buyers and Singapore-based buyers. English content is enough for these buyers.
- **Main question clients ask:** price and value. Lead key pages with a clear price-and-value answer.
- **Preferred next step:** WhatsApp. Every WhatsApp link should carry a short, warm, page-specific opening message.
- **Article contact boxes (Sam's rule, 2027-01-01):** no WhatsApp buttons inside articles or author boxes; the floating WhatsApp button (added to every page by `js/enquiry.js`) does that job and carries the article topic. End a contact box with a plain line, `<p class="cta-say">…</p>`, that points to the green button. Other links in the box are plain text.
- **New launches Sam can sell:** only the projects listed on the Projects tab (`/projects`). Ascent Park and Riveria Garden Wawari are the main landed new launches; Forest City units are the main foreign-buyer product. Check the current Projects tab before promoting any project.
- **Eco Botanic and Horizon Hills:** core landed focus areas, but Sam sells **subsale only** there (developers use their own agencies for new phases). Content for these areas should lead to subsale advice, price guidance and "tell me your budget" WhatsApp invitations, not new-launch sales.
- **East Ledang:** low priority. Keep existing ranking content; do not invest in new East Ledang content.
- **Comparison articles** are the main traffic engine (local agents rarely publish them). New comparisons should feature at least one area or project Sam can actually sell, and be validated with Search Console data first.
- **International schools article:** trust content. It attracts school-information seekers, not housing enquiries; keep it accurate but do not prioritise it for conversion.
- **Trust:** Sam is under one year in property. Do not state or imply years of experience. Build trust through REN 80322, own research, honest "who it suits" guidance, and real (anonymised) client cases supplied by Sam only. Sam prefers not to name the agency on the site.
- **First-person voice, no "Sam's View", and never discourage buyers (Sam, 2026-12-16; supersedes 2026-12-15 trade-off wording):**
  - Everything written on the site is already Sam's own view in natural first person (`I / me / my`), attributed simply as **Sam Tee**. Do **not** add separate "Sam's View" or "Sam's Take" headings/boxes, and do not write about Sam in the third person in body copy.
  - **Never discourage or talk buyers out of a project (不要劝退).** Do **not** use "trade-off", "cons", or downside callouts. Keep facts accurate and focus positively on each project's real strengths and who it suits. When routing readers to alternative projects, frame it neutrally by buyer category — e.g. **"Who may consider other projects"** (*if you fall into the categories below...*) — rather than calling anything a trade-off or flaw of the project.
  - **Project page template (updated 2026-12-17, see `PROJECT_PAGE_STANDARD.md`):** All project pages follow one unified, concise conversion template (`project-page.css` + `project-page.js`, ~700–1,000 visible words): Hero → Quick Facts Cards → Collapsible Horizontal Photo Gallery Slider (`[data-pj-gallery]`) → Tabbed Layouts & Floor Plans (`[data-pj-layouts]`, with inner arrows for multi-plan tabs and interactive site-plan pins allowed on complex landed pages like The Kews) → Key Features & Facilities → Dark-Navy Location & Verified Distances → Quick Fit Check (`Who this project suits` + neutral `Who may consider other projects`) → Unified Dark-Navy Conversion CTA Box with standardized green `#25D366` `.pj-wa-btn` buttons (Hero, Layout tabs, Bottom CTA + `.wa-float`). Do **not** include visible FAQ sections or `FAQPage` JSON-LD on Project Pages (keep deep Q&A in SEO articles), and do not include any "Sam's take" or "trade-off" block.
  - The author box stays headed "Sam Tee" with the intro: "Buying a home is one of life's big decisions. No project will score 100% on everything, but there is always one that fits you better than the rest. I'm here to help you find it. Understand First. Property Later." Do not claim Sam personally visited or researched every project.

## Primary Commercial Audience
Singapore-based and Singapore-linked buyers are a primary commercial audience. When it matches the reader's real question, cover cross-border travel, family relocation, international schools, Second Link, CIQ, RTS, landed versus condo living, foreign-buyer eligibility, budget and ownership horizon. Do not force Singapore or transport terms into unrelated content.

## Content Roles
Give each article one primary role before changing it:
- **Trust / Authority:** answer a useful question, build confidence and lead naturally to another guide or area hub.
- **Decision / Comparison:** help readers narrow real choices and move to the most useful next guide, hub or project page.
- **Commercial / Money:** support readers researching a specific property or project; stronger availability or WhatsApp CTAs are appropriate only after useful decision information.

Not every ranking article needs to be monetised. Every article needs a clear purpose.

## Area Hubs
`/iskandar-puteri` and `/jb-town` are content-discovery hubs, not property portals. They should group existing buyer guides, comparisons, lifestyle information and genuinely relevant projects so a reader can continue from an article to the next useful decision. Keep the layout easy to scan on mobile and use only real pages.

## Fact-Check Rule
Any factual claim that can change or materially affect a buyer's decision must be checked before publishing. Examples:
- project price, rebate and availability
- foreign-buyer rules and minimum purchase price
- tax, stamp duty, RPGT, financing or loan rules
- RTS/transport status and dates
- developer, tenure, completion date
- school/location/distance/commute claims
- rental, transaction and market-price data

Use reliable/current sources for research. If a material fact cannot be confirmed, do not guess. Flag it for verification before publishing.

## Link Policy — HARD RULE
- Default to **internal links only** on The JB Residence.
- Link articles to relevant The JB Residence articles, area pages and Project Pages.
- **Never add clickable external links** to developers, property portals, competitors, news sites, government sites or other third-party sites unless Sam explicitly approves it.
- External websites may be used for research and fact-checking.
- When attribution is useful, write the source name in plain text (for example, "Source: Johor State Government") without making it a clickable external link.
- Exception: Sam's own YouTube videos/channel may be linked or embedded when Sam provides or approves them.
- When improving an existing article, preserve useful internal links unless there is a clear reason to replace them.

Rule summary: **Research externally. Cite source names when needed. Link internally.**

## Improvement Framework
Classify existing articles as:
- KEEP — healthy; no urgent change
- IMPROVE — has search visibility but needs better intent match, CTR, structure or clarity
- EXPAND — good topic with room to cover related buyer questions
- MONETIZE — winner that should receive stronger CTA/project/internal-link treatment
- MERGE — overlapping/cannibalising content
- LOW PRIORITY — weak opportunity for now

Priority order:
1. Existing winners
2. Striking-distance pages/queries (roughly positions 5–20)
3. Content gaps in commercially important clusters
4. New content only after keyword/SERP validation

## Current Strategic Clusters
- **Iskandar Puteri Landed:** existing strength; maintain and expand decision/comparison content.
- **JB Town High-Rise:** currently weaker; build a decision-content cluster rather than generic "condo for sale" content.
- **Forest City / Foreign Buyer / Family & Schools:** authority/information topics that can attract both Search and AI discovery, then route relevant readers to internal pages.

## Measurement
Review approximately every two weeks using new Google Search Console exports.

Track:
Impressions -> Average Position -> Clicks -> CTR -> CTA/Project Page clicks -> WhatsApp enquiries -> Viewings -> Deals

Keep historical snapshots. Never overwrite prior baseline data. Compare period-to-period and record what changed.

## Winner Workflow
Publish/maintain -> Measure -> Identify winner -> Improve search intent/CTR -> Add useful depth/FAQ/GEO structure -> Add relevant internal links -> Add relevant Project Pages -> Improve CTA -> Measure again.
