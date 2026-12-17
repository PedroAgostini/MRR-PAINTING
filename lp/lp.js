/* MRR Painting Services: landing page behavior.
   Forms post to /api/lead.php, which saves the lead and sends it to the CRM. A new lead is
   also emailed to the company through Web3Forms (key in data-w3f). If our server cannot be
   reached, Web3Forms alone carries the request. A conversion (generate_lead) is pushed once,
   only after a delivery is confirmed, then the visitor goes to /thanks/. No personal data
   ever goes to the dataLayer. */
(function () {
  'use strict';

  /* No orphans: bind the last two words of every text block with a non-breaking space */
  document.querySelectorAll('h1, h2, h3, p, li, dd, summary, label, .btn__label, .link-arrow, figcaption span').forEach(function (el) {
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), nodes = [], n;
    while ((n = w.nextNode())) { if (/\S/.test(n.nodeValue)) nodes.push(n); }
    var last = nodes[nodes.length - 1], prev = nodes[nodes.length - 2];
    if (!last) return;
    if (/\S\s+\S/.test(last.nodeValue)) last.nodeValue = last.nodeValue.replace(/[ \t\n]+(\S+\s*)$/, ' $1');
    else if (prev && /\s$/.test(prev.nodeValue) && last.parentNode !== el && getComputedStyle(last.parentNode).display === 'inline') prev.nodeValue = prev.nodeValue.replace(/[ \t\n]+$/, ' ');
  });

  var track = window.MRRTrack || { attribution: function () { return {}; }, push: function (o) { (window.dataLayer = window.dataLayer || []).push(o); } };
  var PAGE_TYPE = document.body.getAttribute('data-page-type') || 'service_landing_page';
  var THANKS = '/thanks/';
  var W3F = 'https://api.web3forms.com/submit';

  /* CTAs that point at a form: scroll there and put the cursor in the first field */
  document.querySelectorAll('a[data-to-form]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var target = document.querySelector(a.getAttribute('href'));
      if (!target) return;
      e.preventDefault();
      var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      target.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
      var first = Array.prototype.filter.call(target.querySelectorAll('input:not([type="hidden"]):not([tabindex="-1"]), select, textarea'), function (el) { return el.offsetParent; })[0];
      if (first) setTimeout(function () { first.focus({ preventScroll: true }); }, reduce ? 0 : 450);
    });
  });

  /* Mobile action bar: shows after the hero, hides while a form is on screen or a field has focus */
  var bar = document.querySelector('[data-mbar]');
  var hero = document.querySelector('[data-hero]');
  if (bar && hero && 'IntersectionObserver' in window) {
    var heroIn = true, typing = false, formsIn = [];
    var sync = function () { bar.classList.toggle('is-on', !heroIn && formsIn.length === 0 && !typing); };
    new IntersectionObserver(function (es) { heroIn = es[es.length - 1].isIntersecting; sync(); }, { threshold: 0.05 }).observe(hero);
    var fio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var i = formsIn.indexOf(e.target);
        if (e.isIntersecting && i < 0) formsIn.push(e.target);
        if (!e.isIntersecting && i > -1) formsIn.splice(i, 1);
      });
      sync();
    }, { threshold: 0.01 });
    document.querySelectorAll('[data-lead-form]').forEach(function (f) { fio.observe(f); });
    document.addEventListener('focusin', function (e) { if (e.target.matches('input, select, textarea')) { typing = true; sync(); } });
    document.addEventListener('focusout', function () { typing = false; setTimeout(sync, 50); });
  }

  /* ---------- forms ---------- */
  var MSG = {
    full_name: 'Please enter your name.',
    phone: 'Please enter a valid phone number.',
    email: 'Please enter a valid email address.',
    zip_code: 'Please enter a valid 5-digit ZIP code.',
    service: 'Please select a service.',
    timeline: 'Please select a timeframe.',
    project_details: 'Please remove the links from your message.'
  };
  var SENDING = 'Sending your request…';
  var FAIL = 'We couldn’t send your request. Please try again or call us directly at ';

  function phoneDigits(v) {
    var d = String(v || '').replace(/\D+/g, '');
    if (d.length === 11 && d.charAt(0) === '1') d = d.slice(1);
    return d;
  }
  var CHECK = {
    full_name: function (v) { v = v.trim(); return v.length >= 2 && /\p{L}/u.test(v) && !/https?:\/\/|www\./i.test(v); },
    phone: function (v) { return /^[2-9]\d{2}[2-9]\d{6}$/.test(phoneDigits(v)); },
    email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) && v.trim().length <= 254; },
    zip_code: function (v) { return /^\d{5}$/.test(v.trim()); },
    service: function (v) { return v !== ''; },
    timeline: function (v) { return v !== ''; },
    project_details: function (v) { return (v.match(/https?:\/\/|www\./gi) || []).length <= 1; }
  };

  function uuid() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    var b = new Uint8Array(16); (window.crypto || window.msCrypto).getRandomValues(b);
    return Array.prototype.map.call(b, function (x) { return ('0' + x.toString(16)).slice(-2); }).join('');
  }

  document.querySelectorAll('[data-lead-form]').forEach(function (form) {
    var formId = form.getAttribute('data-form-id');
    var btn = form.querySelector('[type="submit"]');
    var btnLabel = btn.querySelector('.btn__label');
    var idleLabel = btnLabel.textContent;
    var status = form.querySelector('[data-status]');
    var live = form.querySelector('[data-live]');
    var started = false, sending = false, tried = false;

    function hidden(name) { return form.querySelector('input[type="hidden"][name="' + name + '"]'); }
    function field(name) { return form.elements[name]; }
    function freshId() { hidden('submission_id').value = uuid(); }
    freshId();

    function start() {
      if (started) return;
      started = true;
      hidden('started_at').value = String(Date.now());
      track.push({ event: 'form_start', form_id: formId, page_type: PAGE_TYPE });
    }
    form.addEventListener('focusin', start);
    form.addEventListener('input', start);

    /* Empty selects look like placeholders */
    form.querySelectorAll('select').forEach(function (s) {
      var paint = function () { s.classList.toggle('is-empty', s.value === ''); };
      s.addEventListener('change', paint); paint();
    });

    /* Friendly phone format once the number is complete */
    var ph = field('phone');
    ph.addEventListener('blur', function () {
      var d = phoneDigits(ph.value);
      if (d.length === 10) ph.value = '(' + d.slice(0, 3) + ') ' + d.slice(3, 6) + '-' + d.slice(6);
    });
    var zp = field('zip_code');
    zp.addEventListener('input', function () { var c = zp.value.replace(/\D+/g, '').slice(0, 5); if (c !== zp.value) zp.value = c; });

    function setError(name, msg) {
      var el = field(name), err = form.querySelector('[data-err="' + name + '"]');
      if (!el || !err) return;
      if (msg) { el.setAttribute('aria-invalid', 'true'); err.textContent = msg; }
      else { el.removeAttribute('aria-invalid'); err.textContent = ''; }
    }
    function validate(names) {
      var bad = [];
      (names || Object.keys(CHECK)).forEach(function (name) {
        var el = field(name); if (!el) return;
        var ok = CHECK[name](el.value || '');
        setError(name, ok ? '' : MSG[name]);
        if (!ok) bad.push(el);
      });
      return bad;
    }
    /* After a first attempt, fix messages as the visitor corrects each field */
    Object.keys(CHECK).forEach(function (name) {
      var el = field(name); if (!el) return;
      /* Never nag about an empty field the visitor has not reached yet: blank fields are flagged on Continue or submit */
      var recheck = function () { if (tried && (el.value || el.getAttribute('aria-invalid') === 'true')) setError(name, CHECK[name](el.value || '') ? '' : MSG[name]); };
      el.addEventListener('blur', recheck);
      el.addEventListener('change', recheck);
    });

    /* Two steps: project first (quick choices), contact details second */
    var steps = form.querySelectorAll('[data-step]');
    var step = 1, stepSent = false;
    var namesIn = function (n) {
      return Object.keys(CHECK).filter(function (name) { var el = field(name); return el && el.closest('[data-step]') === steps[n - 1]; });
    };
    var progress = form.querySelector('[data-progress]');
    var progressLabel = form.querySelector('[data-progress-label]');
    var LABELS = ['Your Project', 'Your Contact Details'];
    function goTo(n, focus) {
      if (steps.length < 2) return;
      step = n;
      steps.forEach(function (s, i) {
        var on = i === n - 1;
        s.hidden = !on;
        s.classList.toggle('is-entering', on && focus);
      });
      form.querySelectorAll('.lpform__bars span').forEach(function (b, i) { b.classList.toggle('is-done', i < n); });
      progressLabel.textContent = 'Step ' + n + ' of 2 · ' + LABELS[n - 1];
      if (focus) {
        live.textContent = 'Step ' + n + ' of 2: ' + LABELS[n - 1];
        var r = form.getBoundingClientRect();
        if (r.top < 0) form.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
        var first = steps[n - 1].querySelector('input, select, textarea');
        if (first) first.focus({ preventScroll: true });
      }
    }
    function next() {
      tried = true;
      var bad = validate(namesIn(1));
      if (bad.length) { live.textContent = 'Please check the highlighted fields.'; bad[0].focus(); return; }
      start();
      if (!stepSent) { stepSent = true; track.push({ event: 'form_step', form_id: formId, step: 2, page_type: PAGE_TYPE }); }
      goTo(2, true);
    }
    if (steps.length > 1) {
      progress.hidden = false;
      form.querySelectorAll('[data-next], [data-back], [data-next-note]').forEach(function (b) { b.hidden = false; });
      form.querySelector('[data-next]').addEventListener('click', next);
      form.querySelector('[data-back]').addEventListener('click', function () { goTo(1, true); });
      goTo(1, false);
    }

    function busy(on) {
      sending = on;
      btn.disabled = on;
      btn.classList.toggle('is-loading', on);
      btnLabel.textContent = on ? SENDING : idleLabel;
      if (on) live.textContent = SENDING;
    }
    function fail(text) {
      busy(false);
      status.innerHTML = '';
      status.appendChild(document.createTextNode(text || FAIL));
      if (!text) {
        var a = document.createElement('a'); a.href = 'tel:+17747460720'; a.textContent = '(774) 746-0720'; a.setAttribute('data-loc', formId + '_error');
        status.appendChild(a); status.appendChild(document.createTextNode('.'));
      }
      status.hidden = false;
      live.textContent = status.textContent;
    }

    /* Readable copy of the request for the company inbox (Web3Forms) */
    function chosen(name) {
      var el = field(name);
      if (!el) return '';
      return el.tagName === 'SELECT' && el.selectedIndex > 0 ? el.options[el.selectedIndex].text : el.value;
    }
    function mail(leadId) {
      var key = form.getAttribute('data-w3f');
      if (!key) return Promise.resolve(false);
      var fd = new FormData();
      fd.append('access_key', key);
      fd.append('subject', 'New estimate request from mrrpainting.com (landing page)');
      fd.append('from_name', 'MRR Painting Website');
      fd.append('form_id', 'form01');
      fd.append('name', field('full_name').value.trim());
      fd.append('phone', field('phone').value.trim());
      fd.append('email', field('email').value.trim());
      fd.append('zip', field('zip_code').value.trim());
      fd.append('service', chosen('service'));
      fd.append('timeline', chosen('timeline'));
      fd.append('message', field('project_details').value.trim() || '(none)');
      fd.append('page', location.pathname);
      fd.append('lead_id', leadId);
      return fetch(W3F, { method: 'POST', body: fd, headers: { Accept: 'application/json' }, keepalive: true })
        .then(function (res) { return res.json().then(function (j) { return res.ok && j.success !== false; }); })
        .catch(function () { return false; });
    }
    /* Conversion, then /thanks/ once the email copy and the tag have had their moment (max 2.5 s) */
    function finish(leadId, mailing) {
      var gone = false;
      var go = function () {
        if (gone) return; gone = true;
        try { sessionStorage.setItem('mrr_thanks', '1'); } catch (err) {}
        location.assign(THANKS);
      };
      var waits = [mailing];
      if (leadId) {
        waits.push(new Promise(function (done) {
          track.push({
            event: 'generate_lead',
            lead_id: leadId,
            form_id: formId,
            service: field('service').value,
            page_type: PAGE_TYPE,
            eventCallback: done,
            eventTimeout: 1500
          });
        }));
      }
      Promise.all(waits).then(go, go);
      setTimeout(go, 2500);
    }
    /* Our server is down or unreachable: let Web3Forms carry the request on its own */
    function fallback() {
      var sid = hidden('submission_id').value || String(Date.now());
      mail('W-' + sid).then(function (ok) {
        if (ok) finish('W-' + sid, Promise.resolve());
        else fail('');
      });
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (sending) return;
      if (steps.length > 1 && step === 1) { next(); return; }
      tried = true;
      status.hidden = true;
      var bad = validate();
      if (bad.length && steps.length > 1 && namesIn(1).indexOf(bad[0].name) > -1) goTo(1, false);
      if (bad.length) {
        live.textContent = 'Please check the highlighted fields.';
        bad[0].focus();
        return;
      }
      start();
      var attr = track.attribution() || {};
      Object.keys(attr).forEach(function (k) { var h = hidden(k); if (h) h.value = String(attr[k]).slice(0, 200); });
      hidden('page').value = location.pathname;

      busy(true);
      fetch(form.action, {
        method: 'POST',
        body: new FormData(form),
        headers: { Accept: 'application/json' },
        credentials: 'same-origin'
      }).then(function (res) {
        return res.json().catch(function () { return {}; }).then(function (data) { return { res: res, data: data }; });
      }).then(function (r) {
        var data = r.data || {};
        if (r.res.ok && data.ok) {
          if (data.track && data.lead_id) {
            finish(data.lead_id, mail(data.lead_id));
          } else {
            finish(null, Promise.resolve());
          }
          return;
        }
        if (r.res.status === 422 && data.errors) {
          busy(false);
          var first = null;
          Object.keys(data.errors).forEach(function (name) {
            setError(name, data.errors[name]);
            if (!first && field(name)) first = field(name);
          });
          if (first && steps.length > 1 && namesIn(1).indexOf(first.name) > -1) goTo(1, false);
          live.textContent = 'Please check the highlighted fields.';
          if (first) first.focus();
          return;
        }
        if (r.res.status === 429 && data.message) { fail(data.message); return; }
        fallback();
      }).catch(fallback);
    });

    /* Coming back with the browser Back button: make the form usable again, never resend */
    window.addEventListener('pageshow', function (ev) {
      if (ev.persisted) { busy(false); freshId(); live.textContent = ''; goTo(1, false); }
    });
  });
})();
