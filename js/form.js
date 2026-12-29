/* BOYUE PACK — inquiry form submission.
 *
 * Why this file exists: the site is static (GitHub Pages) and posts to a
 * third-party form relay. A plain HTML form makes the browser navigate to that
 * relay, and on some networks that top-level navigation dies (connection reset)
 * so the visitor sees a hang even though the submission reached the relay.
 *
 * This script submits in the background with fetch() instead, keeps the visitor
 * on the page, and only falls back to a pre-filled email / WhatsApp message when
 * the request genuinely fails. If JavaScript is unavailable the form still posts
 * natively to the same endpoint.
 *
 * 2026-12-28 changes:
 *  - The "taking longer than expected" notice is hidden by default and only
 *    appears when a submission is still unanswered after 8 s, or errors.
 *  - A successful submission pushes generate_lead to dataLayer (GTM / Ads)
 *    with product_type, quantity and country so high-value leads can be
 *    separated from small sample requests.
 */
(function () {
  // Where the form actually posts. Two supported shapes:
  //   {ok:true}            — self-hosted BOYUE endpoint (supports attachments)
  //   {success:"true"}     — a third-party relay (no attachments)
  // Switch by changing this one line.
  var ENDPOINT = 'https://43-129-27-113.sslip.io/form'; // self-hosted, supports attachments
  var TIMEOUT_MS = 8000;      // show the direct-contact fallback after this
  var SLOW_HINT_MS = 3500;    // only the button label changes before that

  var LABELS = {
    name: 'Name',
    company: 'Company',
    email: 'Email',
    whatsapp: 'WhatsApp / Phone',
    country: 'Destination country',
    product: 'Product type',
    bag_size: 'Bag size',
    size: 'Bag size / fill weight',
    material: 'Material',
    quantity: 'Quantity',
    designs: 'Number of designs',
    thickness: 'Thickness',
    printing: 'Printing',
    market: 'Target market',
    requirements: 'Requirements',
    message: 'Message'
  };

  function fieldValue(form, key) {
    var el = form.elements[key];
    if (!el) return '';
    if (!el.value) return '';
    return String(el.value).replace(/\s+/g, ' ').trim();
  }

  function buildBrief(form) {
    var lines = [];
    var seen = {};
    Object.keys(LABELS).forEach(function (key) {
      var v = fieldValue(form, key);
      if (!v) return;
      var label = LABELS[key];
      if (seen[label]) return;
      seen[label] = true;
      lines.push(label + ': ' + v);
    });
    return lines.join('\n');
  }

  function fallbackBox(form) {
    var sel = form.getAttribute('data-fallback');
    if (sel) {
      var el = document.querySelector(sel);
      if (el) return el;
    }
    return document.getElementById('form-fallback');
  }

  function applyFallback(form, fallback, reason) {
    if (!fallback) return;
    var brief = buildBrief(form);
    var email = fieldValue(form, 'email');
    var product = fieldValue(form, 'product');
    var subject = 'Packaging quote request' + (product ? ' — ' + product : '');
    var body = 'Hi BOYUE PACK,\n\nI would like a quotation for the following:\n\n' +
      (brief || 'Product type:\nBag size:\nQuantity:\nDestination country:') +
      '\n\nPlease reply to this email.\n';
    if (email) body += '\nMy email: ' + email + '\n';

    var mail = fallback.querySelector('a[data-fallback="email"]');
    if (mail) {
      mail.href = 'mailto:manager@boyuepackaging.com?subject=' +
        encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    }

    var wa = fallback.querySelector('a[data-fallback="whatsapp"]');
    if (wa) {
      var text = 'Hi BOYUE PACK, I would like a packaging quote.\n\n' +
        (brief || '') + '\nPage: ' + location.origin + location.pathname;
      wa.href = 'https://wa.me/8615318723890?text=' + encodeURIComponent(text);
    }

    var reasonEl = fallback.querySelector('[data-fallback-reason]');
    if (reasonEl) {
      reasonEl.textContent = reason === 'timeout' ?
        'The request is taking longer than 8 seconds to send.' :
        'The form could not reach our server.';
    }

    fallback.style.display = '';
  }

  // One lead event per successful submission, per page load.
  // Only called after the form has actually been accepted by the relay.
  function trackLead(form) {
    if (form.getAttribute('data-lead-sent') === '1') return;
    form.setAttribute('data-lead-sent', '1');

    var product = fieldValue(form, 'product') || 'not_specified';
    var quantity = fieldValue(form, 'quantity') || 'not_specified';
    var country = fieldValue(form, 'country') || fieldValue(form, 'market') || 'not_specified';
    var page = location.pathname;
    var payload = {
      event: 'generate_lead',
      form_name: form.getAttribute('name') || form.getAttribute('data-form-name') || 'inquiry',
      product_type: product,
      quantity: quantity,
      country: country,
      form_page: page,
      lead_source: page === '/' ? 'homepage_quote_form'
        : (page.indexOf('/lp-') === 0 ? 'ads_landing_page' : 'contact_form')
    };
    // No named Ads conversion label is configured for these forms, so the event
    // goes to both the GTM dataLayer and the GA4 / AW stream.
    try {
      if (window.dataLayer) window.dataLayer.push(payload);
      if (typeof gtag === 'function') gtag('event', 'generate_lead', payload);
    } catch (e) {}
  }

  function showSuccess(form) {
    var box = document.createElement('div');
    box.className = 'notice';
    box.style.borderLeftColor = '#25a765';
    box.innerHTML = '<strong>Inquiry received.</strong> Thank you — we will reply from ' +
      'manager@boyuepackaging.com within 12–24 business hours (Qingdao time). ' +
      'If you need us sooner, message <a href="https://wa.me/8615318723890?text=Hi%2C%20I%27ve%20just%20sent%20an%20enquiry%20through%20your%20website.">WhatsApp +86 15318723890</a>.';
    form.parentNode.insertBefore(box, form);
    form.style.display = 'none';
    box.scrollIntoView({ block: 'center' });
  }

  var forms = document.querySelectorAll('form[action*="formsubmit.co"]');

  Array.prototype.forEach.call(forms, function (form) {
    if (form.getAttribute('data-ajax') !== '1') return;

    var btn = form.querySelector('button[type="submit"]');
    var fallback = fallbackBox(form);
    var originalLabel = btn ? btn.textContent.trim() : 'Send Inquiry';
    var busy = false;

    function setBusy(state, label) {
      busy = state;
      if (!btn) return;
      btn.disabled = state;
      btn.textContent = label || (state ? 'Sending…' : originalLabel);
    }

    form.addEventListener('submit', function (ev) {
      if (busy) { ev.preventDefault(); return; }
      if (!window.fetch || !window.FormData || !window.AbortController) return; // native post

      ev.preventDefault();
      if (fallback) fallback.style.display = 'none';
      setBusy(true);

      var controller = new AbortController();
      var settled = false;
      var slowHint = setTimeout(function () {
        if (busy) setBusy(true, 'Still sending…');
      }, SLOW_HINT_MS);
      var timer = setTimeout(function () {
        if (settled) return;
        settled = true;
        try { controller.abort(); } catch (e) {}
        setBusy(false);
        applyFallback(form, fallback, 'timeout');
      }, TIMEOUT_MS);

      var target = ENDPOINT || form.action;
      fetch(target, {
        method: 'POST',
        body: new FormData(form),
        headers: { 'Accept': 'application/json' },
        mode: 'cors',
        credentials: 'omit',
        redirect: 'follow',
        signal: controller.signal
      }).then(function (res) {
        return res.text().then(function (body) {
          var data = null;
          try { data = JSON.parse(body); } catch (e) {}
          var accepted = res.ok && data &&
            (data.ok === true || data.success === true || data.success === 'true');
          if (!accepted) throw new Error('relay rejected');
          return data;
        });
      }).then(function () {
        if (settled) return;
        settled = true;
        clearTimeout(timer);
        clearTimeout(slowHint);
        setBusy(false);
        trackLead(form);
        showSuccess(form);
      }).catch(function () {
        if (settled) return;
        settled = true;
        clearTimeout(timer);
        clearTimeout(slowHint);
        setBusy(false);
        applyFallback(form, fallback, 'error');
      });
    }, false);
  });
})();
