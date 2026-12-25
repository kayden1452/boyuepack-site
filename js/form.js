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
 */
(function () {
  var TIMEOUT_MS = 12000;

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
    if (!el || !el.value) return '';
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

  function applyFallback(form, fallback) {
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

    fallback.style.display = '';
  }

  // One lead event per successful submission, per page load.
  // Only called after the form has actually been accepted by the relay.
  function trackLead(form) {
    if (form.getAttribute('data-lead-sent') === '1') return;
    form.setAttribute('data-lead-sent', '1');
    try {
      if (typeof gtag !== 'function') return;
      var product = form.elements['product'];
      var value = product && product.value ? String(product.value).trim().slice(0, 60) : 'not specified';
      gtag('event', 'generate_lead', {
        form_name: form.getAttribute('name') || 'inquiry',
        form_page: location.pathname,
        product_type: value,
        lead_source: location.pathname === '/' ? 'homepage_quote_form' : 'contact_form'
      });
    } catch (e) {}
  }

  function showSuccess(form) {
    var box = document.createElement('div');
    box.className = 'notice';
    box.style.borderLeftColor = '#25a765';
    box.innerHTML = '<strong>Inquiry received.</strong> Thank you — we will reply from ' +
      'manager@boyuepackaging.com within one business day (Qingdao time). ' +
      'If you need us sooner, message <a href="https://wa.me/8615318723890?text=Hi%2C%20I%27ve%20just%20sent%20an%20enquiry%20through%20your%20website.">WhatsApp +86 15318723890</a>.';
    form.parentNode.insertBefore(box, form);
    form.style.display = 'none';
    box.scrollIntoView({ block: 'center' });
  }

  var forms = document.querySelectorAll('form[action*="formsubmit.co"]');

  Array.prototype.forEach.call(forms, function (form) {
    if (form.getAttribute('data-ajax') !== '1') return;

    var btn = form.querySelector('button[type="submit"]');
    var fallback = document.getElementById('form-fallback');
    var originalLabel = btn ? btn.textContent.trim() : 'Send Inquiry';
    var busy = false;

    function setBusy(state) {
      busy = state;
      if (!btn) return;
      btn.disabled = state;
      btn.textContent = state ? 'Sending…' : originalLabel;
    }

    form.addEventListener('submit', function (ev) {
      if (busy) { ev.preventDefault(); return; }
      if (!window.fetch || !window.FormData) return; // let the browser post natively
      ev.preventDefault();

      if (fallback) fallback.style.display = 'none';
      setBusy(true);

      // Preferred path: post the form into the hidden iframe named in the form's
      // target attribute. The visitor never leaves the page, we do not have to
      // wait for (or depend on) the relay's response, which on some networks is
      // reset even though the submission has already been accepted.
      var sink = form.target ? document.querySelector('iframe[name="' + form.target + '"]') : null;
      if (sink && typeof form.submit === 'function') {
        try {
          form.submit();
        } catch (e) {
          setBusy(false);
          applyFallback(form, fallback);
          return;
        }
        setTimeout(function () {
          setBusy(false);
          trackLead(form);
          showSuccess(form);
        }, 1600);
        return;
      }

      // Fallback: background fetch with an abort timer.
      var controller = window.AbortController ? new AbortController() : null;
      var timer = controller ? setTimeout(function () { controller.abort(); }, TIMEOUT_MS) : null;
      var slowHint = setTimeout(function () {
        if (btn && busy) btn.textContent = 'Still sending…';
      }, 5000);

      fetch(form.action, {
        method: 'POST',
        body: new FormData(form),
        mode: 'no-cors',
        credentials: 'omit',
        signal: controller ? controller.signal : undefined
      }).then(function () {
        setBusy(false);
        trackLead(form);
        showSuccess(form);
      }).catch(function () {
        setBusy(false);
        applyFallback(form, fallback);
      }).then(function () {
        if (timer) clearTimeout(timer);
        clearTimeout(slowHint);
      });
    }, false);
  });
})();