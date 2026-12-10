# Improvement Plan & Local Handoff — The JB Residence (`thejbresidence.com`)

**Date:** 9 December 2026  
**Baseline Commit:** `eefd95a` (`main`)  
**Purpose:** Concise summary of the website audit, Search Console baseline review, and prioritized improvements to continue in Sam's local Antigravity workspace.

---

## 1. Current State Summary

- **Site inventory:** 103 HTML files (98 indexable URLs in `sitemap.xml`: 9 root/hub pages, 77 articles, 12 project conversion pages; 4 intentional non-indexable pages).
- **Technical baseline (9 Dec 2026):** 0 broken internal links, 0 missing titles/descriptions/canonicals, 0 bad H1 counts, 0 invalid JSON-LD schemas, 0 articles missing author box or WhatsApp CTA. Images already compressed (largest file is 658 KB), fonts self-hosted, GTM deferred, `/articles` prerendered.
- **Traffic & conversion reality (Sep–Nov 2026 baselines in `SEO_WORKLOG.md`):**
  - Search Console clicks grew **251 → 296** (+17.9% Sep → Oct; **727 clicks / 32.6k impressions / 2.2% CTR / pos 10.9** over 17 Aug–16 Nov).
  - **46.3%** of October clicks came from **Singapore**; **62.8%** from **mobile**.
  - **Core business problem (reported by Sam):** The website brought **no real leads through November** despite growing Singapore traffic. Technical "hacks" are not the main bottleneck — **content relevance, concrete answers for Singaporean buyers, and conversion offers** are.

---

## 2. Prioritized Improvement Roadmap

### Priority 1 — Content & Lead Conversion for Singaporean Buyers (Highest Impact)
**Why:** Google AI Overviews (AIO) already answer generic questions on the search results page. Pages that only give cautious disclaimers do not earn clicks or WhatsApp enquiries.

- **Concrete example audited:** `jbresidence-site/articles/singaporean-buying-property-jb-guide.html` (246 impressions, 1 click, pos 6.82) currently tells readers to *"ask a lawyer / lender / tax adviser"* 6 times without giving a single RM/SGD budget range, worked cost estimate, or concrete project option.
- **Action:**
  1. Collect Sam's **top 3–5 real questions** from Singaporean buyers and confirm the **2–3 focus products/areas** he wants Singaporean leads for (e.g., Forest City, R&F/CIQ/RTS condos, Horizon Hills / Eco Botanic subsale).
  2. Rebuild `singaporean-buying-property-jb-guide.html` (and then top Singapore-facing comparisons) with:
     - **Budget-to-reality guide (RM + approx. SGD):** What a Singaporean can and cannot legally buy at each budget tier (clearly labelled indicative / subject to current rules).
     - **Transparent worked "all-in cash needed" example:** Down payment + 8% foreign stamp duty + Johor state consent levy + legal fees (labelled as an estimate to confirm with a lawyer).
     - **Clear plain-English guidance on real buyer worries:** HDB/ABSD context (what to check with IRAS/HDB), real Causeway/Second Link commute reality, net rental yield after fees, and resale liquidity.
     - **Specific, low-pressure WhatsApp offer:** Replace generic *"Have questions? Chat with Sam"* with a concrete value offer (e.g., *"Send me your SGD budget + goal and I'll reply with 2–3 eligible options and a rough all-in cost sheet"*).

---

### Priority 2 — Pull Live December GSC & GA4 Data + Automate Weekly Reports (Local Task)
- Run `python jbresidence-site/tools/analytics_summary.py` locally (using Sam's existing OAuth token on his PC) or inspect live Search Console via local Chrome / built-in browser to compare **December 2026** against the **17 Aug–16 Nov** baseline.
- Check 5 key post-Nov-19 metrics:
  1. CTR lift on the 83 retitled pages (`Eco Botanic vs Sunway City vs Horizon Hills`, `Singaporean buying property in JB`, etc.).
  2. Indexing recovery for `/projects/ascent-park`, `/horizon-hills`, `/jb-investment-logic-2026`, and the 15 previously discovered-not-indexed URLs.
  3. Brand query position for `"sam tee"` after `/sam-tee` was set to `noindex`.
  4. Article → Project page navigation and `whatsapp_click` events on `Bandar Wawari`, `Ascent Park review`, and `Is Forest City worth buying?`.
  5. Real WhatsApp enquiries by source page (via the new page-specific opening messages).
- Optionally set up a **Google Cloud Service Account (read-only)** + weekly cron report so Sam automatically receives a weekly web performance summary.

---

### Priority 3 — Unblock AI Crawlers & China Search Engines in Cloudflare (GEO)
- **Verified live on 9 Dec 2026:** `https://thejbresidence.com/robots.txt` still has **Cloudflare Managed `robots.txt`** blocking `GPTBot`, `ClaudeBot`, `Claude-Web`, `Google-Extended`, `GoogleOther`, `Applebot-Extended`, `meta-externalagent`, `KimiBot`, `Baiduspider`, `PetalBot`, and `Bytespider`.
- **Action:** In Cloudflare Dashboard (*Security → Bots / Managed robots.txt*), allow the AI and search crawlers Sam wants recommending his site to Singapore, China, and foreign buyers.

---

### Priority 4 — Reconcile Remaining Foreign-Buyer Fact Conflicts
- `jbresidence-site/articles/jb-condo-vs-landed-investment-2026.html` (line 102) still claims foreigners *"can buy strata condominiums above RM 1 million without state approval"* — inaccurate/misleading for Johor.
- Review and align foreign-buyer threshold and state-approval wording across `iskandar-puteri-landed-property-guide-2026.html`, `horizon-hills-vs-eco-botanic-vs-east-ledang.html`, and `jb-condo-vs-landed-investment-2026.html` after confirming current Johor PTG rules.

---

### Priority 5 — Fix Orphan Articles & Under-Linked Project Pages
- **Under-linked Project Pages** (excluding `/projects` directory):
  - `/projects/verte-medini`: **0** contextual article links.
  - `/projects/aethera-residences`: **1** contextual article link.
  - `/projects/mbw-bay`: **1** contextual article link.
- **10 Articles with 0 contextual inbound links** (only linked from `/articles`):
  - `aethera-residences-vs-ctc-skyone`
  - `foreign-buyer-ciq-rts-condo-checklist`
  - `forest-city-sfz-mm2h-retirement-strategy`
  - `rts-vs-second-link-singaporean-lifestyle`
  - `jb-property-lifestyle-ciq-rts-vs-iskandar-puteri`
  - `can-singaporeans-retire-in-johor-bahru`
  - `iskandar-puteri-landed-property-salary`
  - `signature-home-sunway-city-iskandar-puteri`
  - `sunway-city-iskandar-puteri-retirees-guide`
  - `sunway-international-school-iskandar-puteri`
- **Action:** Add 2–3 natural contextual links from high-traffic articles and area hubs (`/iskandar-puteri`, `/jb-town`, `/forest-city`) into these pages.

---

### Priority 6 — Minor Technical & Policy Cleanup
1. **Consolidate legacy JS:** 10 pages still load `js/main-v3.98.js` (including `jb-investment-logic-2026.html`, `horizon-hills.html`, and `ascent-park-iskandar-puteri-review.html`). Migrate to `js/main.js` after testing.
2. **External link policy check:** Confirm whether to keep or remove the 2 PropertyGuru links on `about-sam-tee.html` and `articles/horizon-hills-cluster-new-vs-subsale-2026.html`.
3. **Housekeeping:** Add `/jb-investment-logic-2026` to `jbresidence-site/llms.txt` and update `LATEST_ARTICLE.md` (currently stale at 21 Oct 2026). Keep existing `2026` URLs unchanged, but keep all *new* URLs evergreen.

---

## 3. Quick Start Prompt for Your Local Session

> "Read `AGENTS.md`, `SEO_STRATEGY.md`, `SEO_WORKLOG.md`, and `SEO_IMPROVEMENT_PLAN_2026-12-09.md`. First, run `jbresidence-site/tools/analytics_summary.py` (or check my live Google Search Console in Chrome) so we have fresh December 2026 data. Then let's focus on Priority 1: improving our Singaporean buyer content so it actually generates WhatsApp leads."
