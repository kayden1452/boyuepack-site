/* BOYUE PACK — GA4 event tracking.
 *
 * Rules this file enforces:
 *  - A form click is never a lead. `generate_lead` is fired by form.js only
 *    after the relay has accepted the submission.
 *  - Outbound WhatsApp and email clicks are counted once per click, with a
 *    short de-dupe window so a touch device cannot double count them.
 *  - A click on a "Request a quote" link is navigation intent, recorded as
 *    quote_cta_click, not as a lead.
 */
(function () {
  function send(name, params) {
    try {
      if (typeof gtag !== 'function') return;
      params = params || {};
      params.transport_type = 'beacon';
      gtag('event', name, params);
    } catch (e) {}
  }

  // Guard against one physical click being counted twice (pointer + click on
  // touch devices, or a listener re-bound after a bfcache restore).
  var lastClick = { key: '', at: 0 };
  function once(key) {
    var now = Date.now();
    if (lastClick.key === key && now - lastClick.at < 700) return false;
    lastClick.key = key;
    lastClick.at = now;
    return true;
  }

  document.addEventListener('click', function (ev) {
    var el = ev.target;
    var a = null;
    while (el && el !== document) {
      if (el.tagName === 'A') { a = el; break; }
      el = el.parentNode;
    }
    if (!a) return;
    var href = a.getAttribute('href') || '';
    if (href.indexOf('wa.me') > -1 || href.indexOf('api.whatsapp.com') > -1) {
      if (!once('wa:' + href)) return;
      send('whatsapp_click', { page_path: location.pathname, source: 'floating_or_page' });
    } else if (href.indexOf('mailto:') > -1) {
      if (!once('mail:' + href)) return;
      send('email_click', { page_path: location.pathname });
    } else if (href.indexOf('contact.html') > -1) {
      if (!once('cta:' + href)) return;
      send('quote_cta_click', {
        page_path: location.pathname,
        label: (a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 40)
      });
    }
  }, true);

  try {
    if (location.search.indexOf('utm_') > -1) {
      send('utm_landing', { page_path: location.pathname });
    }
  } catch (e) {}
})();