// ============================================================
// Shared enquiry form + WhatsApp button for every page.
// Loaded by js/main.js and js/main-v3.98.js, so a new page or
// article needs nothing extra. Change the form here only.
//
// The form shows only while WEB3FORMS_KEY is filled in. Clear it to
// hide the form everywhere. /ask-sam opens the form straight away.
// The key is made to be public (it can only send to Sam's inbox).
// ============================================================
(function () {
  if (window.__jbEnquiry) return;
  window.__jbEnquiry = true;

  const WEB3FORMS_KEY = '00f2a1df-6fd0-4517-9cbe-169cb30da958';
  const WHATSAPP = '601156348518';
  const ON_ASK_PAGE = /^\/ask-sam(\.html|\/)?$/.test(location.pathname); // short address for testing
  const ICON = '<svg viewBox="0 0 32 32" fill="white" aria-hidden="true"><path d="M16.001 3C9.108 3 3.5 8.609 3.5 15.502c0 2.61.788 5.038 2.131 7.066L4 29l6.61-1.598a12.39 12.39 0 0 0 5.39 1.245h.001c6.892 0 12.499-5.609 12.499-12.502C28.5 9.252 22.892 3 16.001 3zm0 22.7h-.001a10.18 10.18 0 0 1-5.196-1.43l-.373-.222-3.892.942.97-3.83-.243-.394a10.16 10.16 0 0 1-1.567-5.464c0-5.628 4.587-10.205 10.305-10.205 2.752 0 5.34 1.073 7.286 3.021a10.235 10.235 0 0 1 3.014 7.287c0 5.627-4.692 10.295-10.303 10.295zm5.633-7.713c-.309-.155-1.827-.901-2.11-1.005-.282-.103-.488-.155-.694.155-.205.31-.797 1.005-.977 1.211-.18.206-.36.232-.668.078-.309-.155-1.302-.48-2.481-1.532-.917-.817-1.536-1.826-1.716-2.134-.18-.31-.02-.477.16-.633.155-.155.36-.41.539-.617.18-.206.232-.36.36-.6.13-.232.065-.438-.04-.617-.103-.18-.694-1.677-.952-2.296-.258-.617-.523-.51-.719-.52-.18-.012-.388-.012-.594-.012-.205 0-.539.077-.822.387-.283.31-1.077 1.057-1.077 2.58s1.103 2.992 1.257 3.198c.155.206 2.146 3.278 5.2 4.466 3.054 1.188 3.054.793 3.606.742.553-.052 1.827-.747 2.084-1.468.257-.72.257-1.338.18-1.468-.077-.13-.283-.206-.591-.36z"/></svg>';

  // Chinese if the reader switched to 中文, or the page itself is written in Chinese
  // (main.js resets the lang attribute on load, so the heading is checked too).
  const isZh = () => /^zh/i.test(document.documentElement.lang || '') ||
    /[\u4e00-\u9fff]{2}/.test((document.querySelector('h1') || {}).textContent || '');
  const pageName = () => {
    const h1 = document.querySelector('h1');
    return ((h1 && h1.textContent) || document.title).replace(/\s+/g, ' ').trim();
  };

  const TEXT = {
    en: {
      open: 'Ask Sam a question', title: "Hi, I'm Sam. What would you like to know?", role: 'Property Advisor · REN 80322',
      intro: 'Buying a home is a big decision, so ask me anything. No question is too small.',
      question: 'Your question', example: 'For example: Can a foreigner buy this project? What is the price now?',
      next: 'Next', back: 'Change question',
      title2: 'Thanks for asking. Who am I speaking to?', why: 'I only need your name and email so I can reply to you myself.',
      name: 'Your name', email: 'Your email', phone: 'Phone number (optional)',
      send: 'Send my question', sending: 'Sending...', close: 'Close',
      badPhone: 'Please enter a full phone number, for example +65 9123 4567, or leave it empty.',
      ok: 'Thank you. I have your question and will reply to you myself.',
      preview: 'This is a preview, so nothing was sent.',
      fail: 'Sorry, that did not send. Please try again, or use the green WhatsApp button.'
    },
    zh: {
      open: '向 Sam 提问', title: '您好，我是 Sam。您想了解什么？', role: '房产顾问 · REN 80322',
      intro: '买房是大事，有什么想问的都可以问我，小问题也没关系。',
      question: '您的问题', example: '例如：外国人可以买这个项目吗？现在价格多少？',
      next: '下一步', back: '修改问题',
      title2: '谢谢您的提问，请问怎么称呼您？', why: '留个姓名和邮箱，只为了让我亲自回复您。',
      name: '您的姓名', email: '您的邮箱', phone: '电话号码（可不填）',
      send: '发送问题', sending: '发送中...', close: '关闭',
      badPhone: '请输入完整的电话号码，例如 +65 9123 4567，或者留空。',
      ok: '谢谢您，我已收到您的问题，会亲自回复您。',
      preview: '这是预览，问题没有发送。',
      fail: '抱歉，发送失败。请再试一次，或点击绿色 WhatsApp 按钮。'
    }
  };

  function addWhatsappButton() {
    if (document.querySelector('.wa-float')) return;
    const msg = isZh()
      ? `Hi Sam，我从 The JB Residence 网站联系您，想了解：${pageName()}`
      : `Hi Sam, I'm enquiring from The JB Residence website. I was reading: ${pageName()}`;
    const a = document.createElement('a');
    a.className = 'wa-float';
    a.href = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(msg)}`;
    a.target = '_blank';
    a.rel = 'noopener';
    a.setAttribute('aria-label', 'Chat on WhatsApp');
    a.innerHTML = ICON;
    document.body.appendChild(a);
  }

  const CSS = `
  .enq-open{position:fixed;right:18px;bottom:84px;z-index:199;min-height:44px;padding:0 18px;border:1px solid rgba(255,255,255,.35);border-radius:22px;background:#0A1B2E;color:#fff;font:600 15px 'Jost',sans-serif;box-shadow:0 6px 20px rgba(0,0,0,.25);cursor:pointer}
  @media(min-width:769px){.enq-open{right:28px;bottom:100px}}
  .enq-box{width:calc(100vw - 24px);max-width:440px;max-height:calc(100vh - 24px);max-height:calc(100dvh - 24px);overflow:auto;box-sizing:border-box;margin:auto;padding:26px 22px 22px;border:0;border-radius:12px;background:#fff;color:#1C1C1A;font:400 16px/1.5 'Jost',sans-serif}
  .enq-box.enq-old{display:none}
  .enq-box.enq-old[open]{display:block;position:fixed;top:12px;left:0;right:0;z-index:1000;box-shadow:0 0 0 100vmax rgba(6,15,26,.7)}
  .enq-box::backdrop{background:rgba(6,15,26,.7)}
  .enq-box h2{margin:0 40px 6px 0;font:600 1.6rem/1.2 'Cormorant Garamond',serif;color:#0A1B2E}
  .enq-box p{margin:0 0 14px;color:#5C5B57}
  .enq-box label{display:block;margin:0 0 14px;font-weight:600;color:#0A1B2E}
  .enq-box input,.enq-box textarea{display:block;width:100%;box-sizing:border-box;min-height:48px;margin-top:5px;padding:0 12px;border:1px solid #8a8984;border-radius:6px;background:#fff;color:#1C1C1A;font:400 16px/1.45 'Jost',sans-serif}
  .enq-box textarea{min-height:92px;padding:10px 12px;resize:vertical}
  .enq-box :focus-visible,.enq-open:focus-visible{outline:3px solid #C9933A;outline-offset:2px}
  .enq-box [hidden]{display:none}
  .enq-box h2:focus{outline:none}
  .enq-who{display:flex;align-items:center;gap:12px;margin:0 44px 18px 0}
  .enq-who img{width:52px;height:52px;border-radius:50%;object-fit:cover}
  .enq-who strong{display:block;color:#0A1B2E}
  .enq-who span{font-size:14px;color:#5C5B57}
  .enq-q{margin:0;padding:10px 12px;border-radius:6px;background:#F7F5F1;white-space:pre-wrap;overflow-wrap:anywhere;max-height:96px;overflow:auto}
  .enq-back{min-height:44px;margin:0 0 6px;padding:0;border:0;background:none;color:#0A1B2E;font:600 15px 'Jost',sans-serif;text-decoration:underline;cursor:pointer}
  .enq-send{width:100%;min-height:50px;border:0;border-radius:6px;background:#0A1B2E;color:#fff;font:600 16px 'Jost',sans-serif;cursor:pointer}
  .enq-send[disabled]{opacity:.6}
  .enq-box .enq-note{margin:12px 0 0;font-size:14px}
  .enq-box .enq-msg{margin:12px 0 0;font-weight:600;color:#0A1B2E}
  .enq-box .enq-msg:empty{display:none}
  .enq-x{position:absolute;top:12px;right:12px;width:44px;height:44px;border:0;background:none;color:#0A1B2E;font-size:28px;line-height:1;cursor:pointer}
  .enq-hp{position:absolute!important;left:-9999px}`;

  function addForm(preview) {
    const style = document.createElement('style');
    style.textContent = CSS;
    document.head.appendChild(style);

    const open = document.createElement('button');
    open.type = 'button';
    open.className = 'enq-open';
    const box = document.createElement('dialog');
    box.className = 'enq-box';
    box.setAttribute('aria-labelledby', 'enq-title');
    document.body.appendChild(open);
    document.body.appendChild(box);
    // Older phones (for example iPhones before iOS 15.4) have no built-in dialog.
    if (!box.showModal) {
      box.classList.add('enq-old');
      box.setAttribute('role', 'dialog');
      box.showModal = () => box.setAttribute('open', '');
      box.close = () => box.removeAttribute('open');
      document.addEventListener('keydown', e => { if (e.key === 'Escape') box.close(); });
    }

    const label = () => { open.textContent = TEXT[isZh() ? 'zh' : 'en'].open; };
    label();
    new MutationObserver(label).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });

    let shownFor = '';
    open.addEventListener('click', () => {
      const lang = isZh() ? 'zh' : 'en';
      const t = TEXT[lang];
      // Closing keeps what the visitor typed: reopen the same form.
      if (shownFor === lang) { box.showModal(); return; }
      shownFor = lang;
      box.innerHTML = `
        <div class="enq-who"><img src="/sam-avatar.jpg" alt="" width="52" height="52"><div><strong>Sam Tee</strong><span>${t.role}</span></div></div>
        <button type="button" class="enq-x" aria-label="${t.close}">&times;</button>
        <form autocomplete="on">
          <div data-step="1">
            <h2 id="enq-title" tabindex="-1" autofocus>${t.title}</h2>
            <p>${t.intro}</p>
            <label>${t.question}<textarea name="question" rows="4" maxlength="1000" placeholder="${t.example}" required></textarea></label>
            <button class="enq-send">${t.next}</button>
          </div>
          <div data-step="2" hidden>
            <h2 tabindex="-1">${t.title2}</h2>
            <p>${t.why}</p>
            <blockquote class="enq-q"></blockquote>
            <button type="button" class="enq-back">${t.back}</button>
            <label>${t.name}<input id="enq-name" name="name" type="text" autocomplete="name" maxlength="80" required></label>
            <label>${t.email}<input id="enq-email" name="email" type="email" autocomplete="email" maxlength="120" required></label>
            <label>${t.phone}<input id="enq-phone" name="phone" type="tel" autocomplete="tel" maxlength="30" placeholder="+65 / +60"></label>
            <button class="enq-send">${t.send}</button>
          </div>
          <input class="enq-hp" type="checkbox" name="botcheck" tabindex="-1" aria-hidden="true">
          <p class="enq-msg" role="status"></p>
        </form>`;
      const form = box.querySelector('form');
      const msg = box.querySelector('.enq-msg');
      const steps = box.querySelectorAll('[data-step]');
      const btn = steps[1].querySelector('.enq-send');
      let step = 1;
      form.noValidate = true;
      const show = n => {
        step = n;
        steps.forEach((el, i) => { el.hidden = i !== n - 1; });
        // Let step one pass while the step two boxes are still empty. They stay
        // enabled, so browsers can offer to fill in name, email and phone.
        form.noValidate = n === 1;
        box.querySelector('.enq-q').textContent = form.elements.question.value.trim();
        msg.textContent = '';
        steps[n - 1].querySelector(n === 1 ? 'textarea' : 'input').focus();
      };
      box.querySelector('.enq-x').addEventListener('click', () => box.close());
      box.querySelector('.enq-back').addEventListener('click', () => show(1));

      form.addEventListener('submit', async e => {
        e.preventDefault();
        if (!form.elements.question.value.trim()) { form.elements.question.value = ''; form.elements.question.reportValidity(); return; }
        if (step === 1) { show(2); return; }
        const v = new FormData(form);
        if (v.get('botcheck')) return;
        const phone = String(v.get('phone')).trim();
        if (phone && phone.replace(/\D/g, '').length < 8) { msg.textContent = t.badPhone; form.elements.phone.focus(); return; }
        if (preview) { shownFor = ''; form.innerHTML = `<p class="enq-msg" role="status">${t.ok}</p><p class="enq-note">${t.preview}</p>`; return; }
        btn.disabled = true; btn.textContent = t.sending; msg.textContent = '';
        try {
          const r = await fetch('https://api.web3forms.com/submit', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
            body: JSON.stringify({
              access_key: WEB3FORMS_KEY,
              subject: `Website enquiry: ${pageName()}`,
              from_name: 'The JB Residence website',
              message: v.get('question'), name: v.get('name'), email: v.get('email'), replyto: v.get('email'), phone: phone || 'Not given',
              article: pageName(), page: location.origin + location.pathname
            })
          });
          const j = await r.json();
          if (!r.ok || !j.success) throw new Error('not sent');
          shownFor = ''; form.innerHTML = `<p class="enq-msg" role="status">${t.ok}</p>`;
          window.dataLayer = window.dataLayer || [];
          (function () { window.dataLayer.push(arguments); })('event', 'enquiry_form_sent', { send_to: 'G-326ZP9VNEX' });
        } catch (err) {
          btn.disabled = false; btn.textContent = t.send; msg.textContent = t.fail;
        }
      });
      box.showModal();
    });
    // Close on a real click on the dark background only. Dragging to highlight
    // text and letting go outside the window must not close it.
    const outside = e => {
      const r = box.getBoundingClientRect();
      return e.target === box && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom);
    };
    let pressedOutside = false;
    box.addEventListener('mousedown', e => { pressedOutside = outside(e); });
    box.addEventListener('click', e => { if (pressedOutside && outside(e)) box.close(); pressedOutside = false; });
    if (preview || ON_ASK_PAGE) open.click(); // show the form straight away
  }

  function start() {
    addWhatsappButton();
    const preview = !WEB3FORMS_KEY && (ON_ASK_PAGE || location.search.indexOf('enquiry-preview') > -1);
    if (WEB3FORMS_KEY || preview) addForm(preview);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
