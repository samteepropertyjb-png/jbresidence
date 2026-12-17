/* ============================================
   THE JB RESIDENCE — Standard Project Page JS
   Powers: Photo Gallery Slider, Layout Tabs,
   Inner-Tab Variant Slider, and Zoom Lightbox.
   Zero dependencies.
   ============================================ */

(function () {
  'use strict';

  /* ---------- Lightbox (singleton) ---------- */
  var lbEl, lbImg, lbCap, lbPrev, lbNext;
  var lbItems = [];
  var lbIndex = 0;

  function ensureLightbox() {
    if (lbEl) return;
    lbEl = document.createElement('div');
    lbEl.className = 'pj-lightbox';
    lbEl.setAttribute('role', 'dialog');
    lbEl.setAttribute('aria-modal', 'true');
    lbEl.setAttribute('aria-label', 'Image viewer');
    lbEl.innerHTML =
      '<button type="button" class="pj-lb-close" aria-label="Close">&times;</button>' +
      '<button type="button" class="pj-lb-prev" aria-label="Previous image">&#8249;</button>' +
      '<div class="pj-lb-inner"><img src="" alt=""><div class="pj-lb-caption"></div></div>' +
      '<button type="button" class="pj-lb-next" aria-label="Next image">&#8250;</button>';
    document.body.appendChild(lbEl);

    lbImg = lbEl.querySelector('img');
    lbCap = lbEl.querySelector('.pj-lb-caption');
    lbPrev = lbEl.querySelector('.pj-lb-prev');
    lbNext = lbEl.querySelector('.pj-lb-next');

    lbEl.querySelector('.pj-lb-close').addEventListener('click', closeLightbox);
    lbEl.addEventListener('click', function (e) {
      if (e.target === lbEl) closeLightbox();
    });
    lbPrev.addEventListener('click', function () { stepLightbox(-1); });
    lbNext.addEventListener('click', function () { stepLightbox(1); });

    document.addEventListener('keydown', function (e) {
      if (!lbEl.classList.contains('open')) return;
      if (e.key === 'Escape') closeLightbox();
      else if (e.key === 'ArrowLeft') stepLightbox(-1);
      else if (e.key === 'ArrowRight') stepLightbox(1);
    });
  }

  function renderLightbox() {
    var item = lbItems[lbIndex];
    if (!item) return;
    lbImg.src = item.src;
    lbImg.alt = item.alt || '';
    lbCap.textContent = item.caption || item.alt || '';
    var multi = lbItems.length > 1;
    lbPrev.style.display = multi ? 'grid' : 'none';
    lbNext.style.display = multi ? 'grid' : 'none';
  }

  function openLightbox(items, startIdx) {
    ensureLightbox();
    lbItems = items;
    lbIndex = startIdx || 0;
    renderLightbox();
    lbEl.classList.add('open');
    document.body.style.overflow = 'hidden';
  }

  function stepLightbox(delta) {
    if (lbItems.length < 2) return;
    lbIndex = (lbIndex + delta + lbItems.length) % lbItems.length;
    renderLightbox();
  }

  function closeLightbox() {
    if (!lbEl) return;
    lbEl.classList.remove('open');
    document.body.style.overflow = '';
  }

  /* ---------- Touch Swipe Helper ---------- */
  function attachSwipe(el, onLeft, onRight) {
    var startX = 0;
    var startY = 0;
    el.addEventListener('touchstart', function (e) {
      if (!e.touches.length) return;
      startX = e.touches[0].clientX;
      startY = e.touches[0].clientY;
    }, { passive: true });
    el.addEventListener('touchend', function (e) {
      if (!e.changedTouches.length) return;
      var dx = e.changedTouches[0].clientX - startX;
      var dy = e.changedTouches[0].clientY - startY;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) {
        if (dx < 0) onLeft();
        else onRight();
      }
    }, { passive: true });
  }

  /* ---------- 1. Photo Gallery Carousel ---------- */
  function initGalleries() {
    document.querySelectorAll('[data-pj-gallery]').forEach(function (root) {
      var allSlides = Array.prototype.slice.call(root.querySelectorAll('.pj-slide'));
      if (!allSlides.length) return;

      var filters = Array.prototype.slice.call(root.querySelectorAll('.pj-filter-pill'));
      var thumbsWrap = root.querySelector('.pj-thumbs');
      var captionEl = root.querySelector('.pj-slider-caption');
      var countEl = root.querySelector('.pj-slider-count');
      var prevBtn = root.querySelector('.pj-slide-prev');
      var nextBtn = root.querySelector('.pj-slide-next');
      var zoomBtn = root.querySelector('.pj-zoom-btn');
      var stage = root.querySelector('.pj-slider-stage');

      var activeList = allSlides.slice();
      var idx = 0;

      function getSlideMeta(slide) {
        var img = slide.querySelector('img');
        var full = (img && (img.dataset.full || img.getAttribute('src'))) || '';
        var alt = (img && img.getAttribute('alt')) || '';
        var cap = slide.dataset.caption || alt;
        return { src: full, alt: alt, caption: cap };
      }

      function buildThumbs() {
        if (!thumbsWrap) return;
        thumbsWrap.innerHTML = '';
        activeList.forEach(function (slide, i) {
          var img = slide.querySelector('img');
          var btn = document.createElement('button');
          btn.type = 'button';
          btn.className = 'pj-thumb' + (i === idx ? ' active' : '');
          btn.setAttribute('aria-label', 'Show photo ' + (i + 1));
          if (img) {
            var tImg = document.createElement('img');
            tImg.src = img.getAttribute('src');
            tImg.alt = '';
            tImg.loading = 'lazy';
            btn.appendChild(tImg);
          }
          btn.addEventListener('click', function () { show(i); });
          thumbsWrap.appendChild(btn);
        });
      }

      function show(newIdx) {
        if (!activeList.length) return;
        idx = (newIdx + activeList.length) % activeList.length;
        allSlides.forEach(function (s) { s.classList.remove('active'); });
        var cur = activeList[idx];
        cur.classList.add('active');

        var meta = getSlideMeta(cur);
        if (captionEl) captionEl.textContent = meta.caption;
        if (countEl) countEl.textContent = (idx + 1) + ' / ' + activeList.length;

        var multi = activeList.length > 1;
        if (prevBtn) prevBtn.style.display = multi ? 'grid' : 'none';
        if (nextBtn) nextBtn.style.display = multi ? 'grid' : 'none';

        if (thumbsWrap) {
          thumbsWrap.querySelectorAll('.pj-thumb').forEach(function (t, i) {
            t.classList.toggle('active', i === idx);
          });
        }
      }

      function applyFilter(cat) {
        activeList = cat === 'all'
          ? allSlides.slice()
          : allSlides.filter(function (s) { return (s.dataset.cat || 'all') === cat; });
        if (!activeList.length) activeList = allSlides.slice();
        idx = 0;
        buildThumbs();
        show(0);
      }

      filters.forEach(function (pill) {
        pill.addEventListener('click', function () {
          filters.forEach(function (p) {
            p.classList.toggle('active', p === pill);
            p.setAttribute('aria-pressed', p === pill ? 'true' : 'false');
          });
          applyFilter(pill.dataset.filter || 'all');
        });
      });

      if (prevBtn) prevBtn.addEventListener('click', function () { show(idx - 1); });
      if (nextBtn) nextBtn.addEventListener('click', function () { show(idx + 1); });

      function openCurrentInLightbox() {
        var items = activeList.map(getSlideMeta);
        openLightbox(items, idx);
      }

      if (zoomBtn) zoomBtn.addEventListener('click', openCurrentInLightbox);
      allSlides.forEach(function (s) {
        var img = s.querySelector('img');
        if (img) img.addEventListener('click', openCurrentInLightbox);
      });

      if (stage) {
        attachSwipe(stage, function () { show(idx + 1); }, function () { show(idx - 1); });
      }

      buildThumbs();
      show(0);
    });
  }

  /* ---------- 2. Layout Tabs + Inner Variant Slider ---------- */
  function initLayouts() {
    document.querySelectorAll('[data-pj-layouts]').forEach(function (root) {
      var tabs = Array.prototype.slice.call(root.querySelectorAll('.pj-tab'));
      var panels = Array.prototype.slice.call(root.querySelectorAll('.pj-layout-panel'));

      function selectTab(targetId) {
        tabs.forEach(function (t) {
          var on = t.dataset.tab === targetId;
          t.classList.toggle('active', on);
          t.setAttribute('aria-selected', on ? 'true' : 'false');
        });
        panels.forEach(function (p) {
          p.classList.toggle('active', p.dataset.panel === targetId);
        });
      }

      tabs.forEach(function (t) {
        t.addEventListener('click', function () { selectTab(t.dataset.tab); });
      });

      // Initialize inner variant slider & zoom for each layout panel
      panels.forEach(function (panel) {
        var slides = Array.prototype.slice.call(panel.querySelectorAll('.pj-plan-slide'));
        if (!slides.length) return;
        var pIdx = 0;
        var prevBtn = panel.querySelector('.pj-plan-prev');
        var nextBtn = panel.querySelector('.pj-plan-next');
        var counter = panel.querySelector('.pj-plan-counter');
        var zoomBtn = panel.querySelector('.pj-plan-zoom-link');
        var mediaBox = panel.querySelector('.pj-plan-media');

        function metaOf(s) {
          var img = s.querySelector('img');
          var capEl = s.querySelector('.pj-plan-slide-caption');
          return {
            src: (img && (img.dataset.full || img.getAttribute('src'))) || '',
            alt: (img && img.getAttribute('alt')) || '',
            caption: (capEl && capEl.textContent) || (img && img.getAttribute('alt')) || ''
          };
        }

        function showPlan(n) {
          pIdx = (n + slides.length) % slides.length;
          slides.forEach(function (s, i) { s.classList.toggle('active', i === pIdx); });
          if (counter) counter.textContent = (pIdx + 1) + ' / ' + slides.length;
          var multi = slides.length > 1;
          if (prevBtn) prevBtn.style.display = multi ? 'grid' : 'none';
          if (nextBtn) nextBtn.style.display = multi ? 'grid' : 'none';
          if (counter) counter.style.display = multi ? 'inline' : 'none';
        }

        if (prevBtn) prevBtn.addEventListener('click', function () { showPlan(pIdx - 1); });
        if (nextBtn) nextBtn.addEventListener('click', function () { showPlan(pIdx + 1); });

        function openPlanZoom() {
          openLightbox(slides.map(metaOf), pIdx);
        }

        if (zoomBtn) zoomBtn.addEventListener('click', openPlanZoom);
        slides.forEach(function (s) {
          var img = s.querySelector('img');
          if (img) img.addEventListener('click', openPlanZoom);
        });

        if (mediaBox && slides.length > 1) {
          attachSwipe(mediaBox, function () { showPlan(pIdx + 1); }, function () { showPlan(pIdx - 1); });
        }

        showPlan(0);
      });

      if (tabs.length) selectTab(tabs[0].dataset.tab);
    });
  }

  /* ---------- 3. Standalone Zoomable Images (e.g. Location Map) ---------- */
  function initStandaloneZoom() {
    document.querySelectorAll('[data-pj-zoom]').forEach(function (img) {
      img.addEventListener('click', function () {
        openLightbox([{
          src: img.dataset.full || img.getAttribute('src'),
          alt: img.getAttribute('alt') || '',
          caption: img.dataset.caption || img.getAttribute('alt') || ''
        }], 0);
      });
    });
  }

  function boot() {
    initGalleries();
    initLayouts();
    initStandaloneZoom();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
