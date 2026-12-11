/* MRR Painting Services: page behavior. No dependencies. */
(function () {
  'use strict';

  /* No orphans: bind the last two words of every text block with a non-breaking space */
  document.querySelectorAll('h1, h2, h3, p, li, dd, dt, summary, blockquote, label, .btn__label, .link-arrow, .lost span').forEach(function (el) {
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), nodes = [], n;
    while ((n = w.nextNode())) { if (/\S/.test(n.nodeValue)) nodes.push(n); }
    var last = nodes[nodes.length - 1], prev = nodes[nodes.length - 2];
    if (!last) return;
    if (/\S\s+\S/.test(last.nodeValue)) last.nodeValue = last.nodeValue.replace(/[ \t\n]+(\S+\s*)$/, '\u00a0$1');
    else if (prev && /\s$/.test(prev.nodeValue) && last.parentNode !== el && getComputedStyle(last.parentNode).display === 'inline') prev.nodeValue = prev.nodeValue.replace(/[ \t\n]+$/, '\u00a0');
  });

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var PHONE = '(774) 746-0720';

  /* Real Google reviews go here, copied word for word from the Google Business Profile.
     Example shape: { name: 'First L.', text: 'Exact review text', stars: 5 }
     While the list is empty the section shows the link to Google instead. */
  var REVIEWS = [];

  /* Hero entrance */
  var hero = document.querySelector('[data-hero]');
  if (hero) requestAnimationFrame(function () { requestAnimationFrame(function () { hero.classList.add('is-ready'); }); });

  /* Reveal on scroll */
  var rises = document.querySelectorAll('.rise');
  if ('IntersectionObserver' in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rises.forEach(function (el) { io.observe(el); });
  } else {
    rises.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* Mobile drawer */
  var drawer = document.querySelector('[data-drawer]');
  var menuBtn = document.querySelector('[data-menu]');
  var closeBtn = document.querySelector('[data-menu-close]');
  function setDrawer(open, restoreFocus) {
    if (!drawer) return;
    drawer.classList.toggle('is-open', open);
    drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
    if (menuBtn) menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    document.body.style.overflow = open ? 'hidden' : '';
    if (open && closeBtn) closeBtn.focus();
    if (!open && restoreFocus && menuBtn) menuBtn.focus();
  }
  if (menuBtn) menuBtn.addEventListener('click', function () { setDrawer(true); });
  if (closeBtn) closeBtn.addEventListener('click', function () { setDrawer(false, true); });
  if (drawer) {
    drawer.addEventListener('click', function (e) { if (e.target.closest('a')) setDrawer(false, false); });
    drawer.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') setDrawer(false, true);
      if (e.key === 'Tab') {
        var f = drawer.querySelectorAll('a, button');
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  /* Mobile quick-contact bar appears after the hero */
  var mbar = document.querySelector('[data-mbar]');
  if (mbar && hero && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (entries) {
      mbar.classList.toggle('is-on', !entries[0].isIntersecting);
    }, { threshold: 0.15 }).observe(hero);
  }

  /* ZIP checker */
  var ZIPS = window.MRR_ZIPS || {};
  var dots = document.querySelectorAll('.zipdot');
  var ping = document.querySelector('[data-zipping]');
  var formZip = document.getElementById('f-zip');

  function plot(zip) {
    dots.forEach(function (d) { d.classList.toggle('is-hit', d.getAttribute('data-zip') === zip); });
    if (!ping) return;
    var p = ZIPS[zip];
    ping.classList.remove('is-on');
    if (p) {
      ping.setAttribute('cx', p[0]);
      ping.setAttribute('cy', p[1]);
      void ping.getBBox();
      ping.classList.add('is-on');
    }
  }

  function checkZip(raw) {
    var zip = String(raw || '').replace(/\D/g, '').slice(0, 5);
    if (zip.length !== 5) return { state: 'error', zip: zip, msg: 'Enter a 5-digit ZIP code, like 02664.' };
    if (ZIPS[zip]) return { state: 'in', zip: zip, msg: 'Good news. ' + zip + ' is inside our service area. Your estimate is free.' };
    return { state: 'out', zip: zip, msg: zip + ' is outside our usual area. Send the details anyway and we will tell you honestly if we can take it on.' };
  }

  document.querySelectorAll('[data-zipform]').forEach(function (zform) {
    var wrap = zform.parentElement;
    var input = zform.querySelector('input');
    var msg = wrap.querySelector('[data-zipmsg]');
    var next = wrap.querySelector('[data-zipnext]');
    input.addEventListener('input', function () { input.value = input.value.replace(/\D/g, '').slice(0, 5); });
    zform.addEventListener('submit', function (e) {
      e.preventDefault();
      var r = checkZip(input.value);
      msg.textContent = r.msg;
      msg.setAttribute('data-state', r.state);
      input.setAttribute('aria-invalid', r.state === 'error' ? 'true' : 'false');
      if (next) next.hidden = r.state === 'error';
      if (r.state !== 'error') {
        plot(r.zip);
        if (formZip) formZip.value = r.zip;
        document.querySelectorAll('[data-zipform] input').forEach(function (other) { if (other !== input) other.value = r.zip; });
      } else {
        input.focus();
      }
    });
  });

  /* Service links preselect the estimate form */
  var serviceMap = {
    'Interior painting': 's1', 'Exterior painting and power washing': 's2', 'Cabinets and doors': 's3',
    'Walls and ceilings': 's4', 'Stairs and spray finishes': 's5', 'Commercial painting': 's6'
  };
  document.querySelectorAll('[data-service]').forEach(function (a) {
    a.addEventListener('click', function () {
      var id = serviceMap[a.getAttribute('data-service')];
      var box = id && document.getElementById(id);
      if (box) box.checked = true;
    });
  });

  /* Reviews */
  var track = document.querySelector('[data-reviews]');
  if (track && REVIEWS.length) {
    var star = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3.2l2.7 5.6 6.1.8-4.5 4.2 1.1 6-5.4-2.9-5.4 2.9 1.1-6-4.5-4.2 6.1-.8z"/></svg>';
    REVIEWS.slice(0, 3).reverse().forEach(function (r) {
      var card = document.createElement('figure');
      card.className = 'rcard';
      var n = Math.max(0, Math.min(5, r.stars || 5));
      card.innerHTML = '<blockquote></blockquote><footer><span class="mono"></span><span class="stars" role="img" aria-label="' + n + ' out of 5 stars">' + new Array(n + 1).join(star) + '</span></footer>';
      card.querySelector('blockquote').textContent = '“' + r.text + '”';
      card.querySelector('.mono').textContent = r.name + ' · Google';
      track.insertBefore(card, track.firstChild);
    });
  }

  /* Estimate form: three steps */
  var form = document.querySelector('[data-estimate]');
  if (!form) return;
  var steps = form.querySelectorAll('[data-step]');
  var progress = document.querySelector('.est__progress');
  var bars = progress ? progress.querySelectorAll('span') : [];
  var back = form.querySelector('[data-back]');
  var nextBtn = form.querySelector('[data-next]');
  var nextLabel = form.querySelector('[data-next-label]');
  var status = form.querySelector('[data-status]');
  var announce = document.querySelector('[data-step-announce]');
  var done = document.querySelector('[data-done]');
  var current = 1;
  var total = steps.length;

  function show(n) {
    current = n;
    steps.forEach(function (s) { s.hidden = Number(s.getAttribute('data-step')) !== n; });
    Array.prototype.forEach.call(bars, function (b, i) { b.classList.toggle('is-done', i < n); });
    back.classList.toggle('is-hidden', n === 1);
    nextLabel.textContent = n === total ? 'Send My Request' : 'Continue';
    if (announce) announce.textContent = 'Step ' + n + ' of ' + total;
    var legend = steps[n - 1].querySelector('legend');
    if (legend) { legend.setAttribute('tabindex', '-1'); legend.focus({ preventScroll: true }); }
  }

  function field(name) { return form.querySelector('[name="' + name + '"]'); }

  function setErr(key, text) {
    var el = form.querySelector('[data-err="' + key + '"]');
    if (el) el.textContent = text || '';
    var input = field(key);
    if (input && input.type !== 'checkbox') input.setAttribute('aria-invalid', text ? 'true' : 'false');
  }

  function validate(n) {
    var firstBad = null;
    if (n === 1) {
      var any = form.querySelectorAll('input[name="services"]:checked').length > 0;
      setErr('services', any ? '' : 'Pick at least one service so we know what to look at.');
      if (!any) firstBad = field('services');
    }
    if (n === 2) {
      var zip = field('zip');
      zip.value = zip.value.replace(/\D/g, '').slice(0, 5);
      var zOk = zip.value.length === 5;
      setErr('zip', zOk ? '' : 'Enter the 5-digit ZIP code of the property.');
      if (!zOk) firstBad = zip;
    }
    if (n === 3) {
      var name = field('name'), phone = field('phone'), email = field('email');
      var nameOk = name.value.trim().length > 1;
      setErr('name', nameOk ? '' : 'Tell us your name so we know who to ask for.');
      if (!nameOk) firstBad = firstBad || name;
      var digits = phone.value.replace(/\D/g, '');
      var phoneOk = digits.length === 10 || (digits.length === 11 && digits.charAt(0) === '1');
      setErr('phone', phoneOk ? '' : 'Enter a 10-digit phone number, like (774) 555-0123.');
      if (!phoneOk) firstBad = firstBad || phone;
      var em = email.value.trim();
      var emOk = !em || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em);
      setErr('email', emOk ? '' : 'That email looks incomplete. Check it or leave it blank.');
      if (!emOk) firstBad = firstBad || email;
    }
    if (firstBad) firstBad.focus();
    return !firstBad;
  }

  back.addEventListener('click', function () { if (current > 1) show(current - 1); });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    status.hidden = true;
    if (!validate(current)) return;
    if (current < total) { show(current + 1); return; }

    var key = field('access_key').value;
    if (!key || key.indexOf('YOUR_') === 0) {
      status.textContent = 'Online requests are not switched on yet. Call or text ' + PHONE + ' and we will set up your estimate right away.';
      status.hidden = false;
      return;
    }

    var spam = window.MRRAntispam ? window.MRRAntispam.check(form) : { ok: true };
    if (!spam.ok) {
      if (spam.silent) {
        form.hidden = true;
        if (progress) progress.hidden = true;
        done.hidden = false;
      } else {
        status.textContent = spam.message;
        status.hidden = false;
      }
      return;
    }

    var data = new FormData(form);
    data.set('services', Array.prototype.map.call(form.querySelectorAll('input[name="services"]:checked'), function (c) { return c.value; }).join(', '));
    nextBtn.disabled = true;
    nextBtn.classList.add('is-loading');
    nextLabel.textContent = 'Sending';

    fetch(form.action, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
      .then(function (res) { return res.json().then(function (j) { return res.ok && j.success !== false; }); })
      .then(function (ok) {
        if (!ok) throw new Error('send failed');
        if (window.MRRAntispam) window.MRRAntispam.sent();
        form.hidden = true;
        if (progress) progress.hidden = true;
        done.hidden = false;
        done.focus();
      })
      .catch(function () {
        status.textContent = 'Your request did not go through. Check your connection and try again, or call or text ' + PHONE + '.';
        status.hidden = false;
      })
      .then(function () {
        nextBtn.disabled = false;
        nextBtn.classList.remove('is-loading');
        nextLabel.textContent = 'Send My Request';
      });
  });

})();
