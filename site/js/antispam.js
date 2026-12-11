/* MRR Painting Services: antispam checks for the estimate form. No dependencies.
   Layers, cheapest first:
   1. Honeypot: a hidden "botcheck" box that people never see. Bots tick it.
   2. Time trap: a real person needs a few seconds to fill three steps. Instant submits are bots.
   3. Link limit: project details rarely need links. Spam almost always carries them.
   4. Rate limit: one request per browser per minute stops repeat floods.
   Bots get a silent fake success so they do not retry. People get a plain message. */
(function () {
  'use strict';

  var MIN_FILL_MS = 4000;
  var RATE_MS = 60000;
  var MAX_LINKS = 1;
  var KEY = 'mrr-last-request';

  var started = 0;

  function watch(form) {
    if (!form) return;
    function mark() { if (!started) started = Date.now(); }
    form.addEventListener('focusin', mark);
    form.addEventListener('input', mark);
  }

  function lastSent() {
    try { return Number(localStorage.getItem(KEY)) || 0; } catch (e) { return 0; }
  }

  function check(form) {
    var hp = form.querySelector('[name="botcheck"]');
    if (hp && (hp.checked || (hp.value && hp.type !== 'checkbox'))) return { ok: false, silent: true };

    if (!started || Date.now() - started < MIN_FILL_MS) return { ok: false, silent: true };

    var text = Array.prototype.map.call(form.querySelectorAll('textarea, input[type="text"], input:not([type])'), function (f) { return f.value; }).join(' ');
    var links = (text.match(/https?:\/\/|www\.|\[url|<a\s/gi) || []).length;
    if (links > MAX_LINKS) return { ok: false, message: 'Please remove the links from your message and send it again. You can text photos to us after we reply.' };

    if (Date.now() - lastSent() < RATE_MS) return { ok: false, message: 'Your request is already on its way. If you need to add something, call or text (774) 746-0720.' };

    return { ok: true };
  }

  function sent() {
    try { localStorage.setItem(KEY, String(Date.now())); } catch (e) { /* private mode: skip the rate limit */ }
  }

  window.MRRAntispam = { watch: watch, check: check, sent: sent };
  watch(document.querySelector('[data-estimate]'));
})();
