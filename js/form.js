/* BOYUE PACK — inquiry form submit state and stall fallback.
 * Static site (GitHub Pages) posts to a third-party form relay. This script:
 *  - disables the submit button and shows a "Sending…" state to prevent double sends,
 *  - starts a watchdog: if the browser has not left the page within the timeout,
 *    the relay is likely slow or unreachable, so a direct email / WhatsApp fallback
 *    pre-filled with everything the visitor already typed is shown.
 * Delivery still goes through the form backend; this file does not send mail itself.
 */
(function () {
  var WATCHDOG_MS = 15000;

  var LABELS = {
    name: 'Name',
    company: 'Company',
    email: 'Email',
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
      if (seen[label]) return; // skip when two fields map to the same label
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

  var forms = document.querySelectorAll('form[action*="formsubmit.co"]');

  Array.prototype.forEach.call(forms, function (form) {
    var btn = form.querySelector('button[type="submit"]');
    var fallback = document.getElementById('form-fallback');
    var originalLabel = btn ? btn.textContent.trim() : 'Send Inquiry';
    var timer = null;

    function clearWatchdog() {
      if (timer) { clearTimeout(timer); timer = null; }
    }

    form.addEventListener('submit', function () {
      if (btn) {
        btn.disabled = true;
        btn.textContent = 'Sending…';
      }
      if (fallback) fallback.style.display = 'none';
      clearWatchdog();

      timer = setTimeout(function () {
        // Still on the same page after the watchdog window: the relay likely stalled.
        if (btn) {
          btn.disabled = false;
          btn.textContent = originalLabel;
        }
        applyFallback(form, fallback);
      }, WATCHDOG_MS);
    }, false);

    window.addEventListener('pagehide', clearWatchdog);
    document.addEventListener('visibilitychange', function () {
      if (document.visibilityState === 'hidden') clearWatchdog();
    });
  });
})();