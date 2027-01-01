// ============================================================
// Shared enquiry form + WhatsApp button for every page.
// Loaded by js/main.js and js/main-v3.98.js, so a new page or
// article needs nothing extra. Change the form here only.
//
// The form stays hidden until WEB3FORMS_KEY is filled in.
// To preview it before that, add ?enquiry-preview=1 to any page
// address. In preview nothing is sent.
// The key is made to be public (it can only send to Sam's inbox).
// ============================================================
(function () {
  if (window.__jbEnquiry) return;
  window.__jbEnquiry = true;

  const WEB3FORMS_KEY = '';
  const WHATSAPP = '601156348518';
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
      open: 'Ask Sam a question', title: 'Ask about JB property',
      intro: 'Tell me what you want to know, and I will reply to you personally.',
      question: 'What would you like to know?', example: 'For example: Can a foreigner buy this project? What is the price now?',
      name: 'Name', phone: 'Phone number (with country code)', budget: 'Budget (optional)',
      budgets: ['Not sure yet', 'Below RM500,000', 'RM500,000 to RM1 million', 'RM1 million to RM1.5 million', 'RM1.5 million to RM2 million', 'Above RM2 million'],
      send: 'Send enquiry', sending: 'Sending...', close: 'Close',
      privacy: 'I will only use your details to reply to your enquiry.',
      badPhone: 'Please enter a full phone number, for example +65 9123 4567.',
      ok: 'Thank you. I have received your enquiry and will reply to you soon.',
      preview: 'This is a preview, so nothing was sent.',
      fail: 'Sorry, that did not send. Please try again, or use the green WhatsApp button.'
    },
    zh: {
      open: '向 Sam 提问', title: '咨询新山房产',
      intro: '告诉我您想了解什么，我会亲自回复您。',
      question: '您想了解什么？', example: '例如：外国人可以买这个项目吗？现在价格多少？',
      name: '姓名', phone: '电话号码（请加国家区号）', budget: '预算（可不填）',
      budgets: ['还不确定', 'RM50万以下', 'RM50万至RM100万', 'RM100万至RM150万', 'RM150万至RM200万', 'RM200万以上'],
      send: '发送咨询', sending: '提交中...', close: '关闭',
      privacy: '您的资料只用于回复这次咨询。',
      badPhone: '请输入完整的电话号码，例如 +65 9123 4567。',
      ok: '谢谢，我已收到您的咨询，会尽快回复您。',
      preview: '这是预览，资料没有发送。',
      fail: '抱歉，提交失败。请再试一次，或点击绿色 WhatsApp 按钮。'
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
  .enq-box{width:min(440px,calc(100vw - 24px));max-width:none;max-height:calc(100dvh - 24px);overflow:auto;box-sizing:border-box;margin:auto;padding:26px 22px 22px;border:0;border-radius:12px;background:#fff;color:#1C1C1A;font:400 16px/1.5 'Jost',sans-serif}
  .enq-box::backdrop{background:rgba(6,15,26,.7)}
  .enq-box h2{margin:0 40px 6px 0;font:600 1.6rem/1.2 'Cormorant Garamond',serif;color:#0A1B2E}
  .enq-box p{margin:0 0 14px;color:#5C5B57}
  .enq-box label{display:block;margin:0 0 14px;font-weight:600;color:#0A1B2E}
  .enq-box input,.enq-box select,.enq-box textarea{display:block;width:100%;box-sizing:border-box;min-height:48px;margin-top:5px;padding:0 12px;border:1px solid #8a8984;border-radius:6px;background:#fff;color:#1C1C1A;font:400 16px 'Jost',sans-serif}
  .enq-box textarea{min-height:92px;padding:10px 12px;resize:vertical}
  .enq-box :focus-visible,.enq-open:focus-visible{outline:3px solid #C9933A;outline-offset:2px}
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
    document.body.append(open, box);

    const label = () => { open.textContent = TEXT[isZh() ? 'zh' : 'en'].open; };
    label();
    new MutationObserver(label).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });

    open.addEventListener('click', () => {
      const t = TEXT[isZh() ? 'zh' : 'en'];
      box.innerHTML = `
        <button type="button" class="enq-x" aria-label="${t.close}">&times;</button>
        <h2 id="enq-title">${t.title}</h2>
        <p>${t.intro}</p>
        <form>
          <label>${t.question}<textarea name="question" rows="3" maxlength="1000" placeholder="${t.example}" required></textarea></label>
          <label>${t.name}<input name="name" autocomplete="name" maxlength="80" required></label>
          <label>${t.phone}<input name="phone" type="tel" autocomplete="tel" maxlength="30" placeholder="+65 / +60" required></label>
          <label>${t.budget}<select name="budget">${t.budgets.map(b => `<option>${b}</option>`).join('')}</select></label>
          <input class="enq-hp" type="checkbox" name="botcheck" tabindex="-1" aria-hidden="true">
          <button class="enq-send">${t.send}</button>
          <p class="enq-msg" role="status"></p>
          <p class="enq-note">${t.privacy}</p>
        </form>`;
      const form = box.querySelector('form');
      const msg = box.querySelector('.enq-msg');
      const btn = box.querySelector('.enq-send');
      box.querySelector('.enq-x').addEventListener('click', () => box.close());

      form.addEventListener('submit', async e => {
        e.preventDefault();
        const v = new FormData(form);
        if (v.get('botcheck')) return;
        if (String(v.get('phone')).replace(/\D/g, '').length < 8) { msg.textContent = t.badPhone; form.phone.focus(); return; }
        if (preview) { form.innerHTML = `<p class="enq-msg" role="status">${t.ok}</p><p class="enq-note">${t.preview}</p>`; return; }
        btn.disabled = true; btn.textContent = t.sending; msg.textContent = '';
        try {
          const r = await fetch('https://api.web3forms.com/submit', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
            body: JSON.stringify({
              access_key: WEB3FORMS_KEY,
              subject: `Website enquiry: ${pageName()}`,
              from_name: 'The JB Residence website',
              question: v.get('question'), name: v.get('name'), phone: v.get('phone'), budget: v.get('budget'),
              article: pageName(), page: location.origin + location.pathname
            })
          });
          const j = await r.json();
          if (!r.ok || !j.success) throw new Error('not sent');
          form.innerHTML = `<p class="enq-msg" role="status">${t.ok}</p>`;
          window.dataLayer = window.dataLayer || [];
          (function () { window.dataLayer.push(arguments); })('event', 'enquiry_form_sent', { send_to: 'G-326ZP9VNEX' });
        } catch (err) {
          btn.disabled = false; btn.textContent = t.send; msg.textContent = t.fail;
        }
      });
      box.showModal();
    });
    box.addEventListener('click', e => { if (e.target === box) box.close(); });
    if (preview) open.click(); // preview links show the form straight away
  }

  function start() {
    addWhatsappButton();
    const preview = !WEB3FORMS_KEY && new URLSearchParams(location.search).has('enquiry-preview');
    if (WEB3FORMS_KEY || preview) addForm(preview);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
