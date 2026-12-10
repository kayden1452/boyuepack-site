/* BOYUE PACK — inquiry form submit state and stall fallback.
 * Static site (GitHub Pages) posts to a third-party form relay. This script:
 *  - disables the submit button and shows a "Sending…" state to prevent double sends,
 *  - starts a watchdog: if the browser has not left the page within the timeout,
 *    the relay is likely slow or unreachable, so a direct email / WhatsApp fallback
 *    is shown and the button is re-enabled for a retry.
 * Delivery still goes through the form backend; this file does not send mail itself.
 */
(function () {
  var WATCHDOG_MS = 15000;
  var forms = document.querySelectorAll('form[action*="formsubmit.co"]');

  Array.prototype.forEach.call(forms, function (form) {
    var btn = form.querySelector('button[type="submit"]');
    var fallback = form.parentNode.querySelector('#form-fallback');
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
        if (fallback) fallback.style.display = '';
      }, WATCHDOG_MS);
    }, false);

    window.addEventListener('pagehide', clearWatchdog);
    document.addEventListener('visibilitychange', function () {
      if (document.visibilityState === 'hidden') clearWatchdog();
    });
  });
})();
