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

  /* Hero entrance */
  var hero = document.querySelector('[data-hero]');
  if (hero) requestAnimationFrame(function () { requestAnimationFrame(function () { hero.classList.add('is-ready'); }); });

  /* Section headings: wrap each word so it can rise into place. Words joined by a
     non-breaking space (the no-orphans rule above) stay together. */
  function splitWords(el) {
    var i = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (c) {
        if (c.nodeType === 1) { walk(c); return; }
        if (c.nodeType !== 3 || !/\S/.test(c.nodeValue)) return;
        var frag = document.createDocumentFragment();
        c.nodeValue.split(/([ \t\n]+)/).forEach(function (part) {
          if (!part) return;
          if (/^[ \t\n]+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
          var w = document.createElement('span'), inner = document.createElement('span');
          w.className = 'w';
          inner.textContent = part;
          inner.style.setProperty('--i', i++);
          w.appendChild(inner);
          frag.appendChild(w);
        });
        node.replaceChild(frag, c);
      });
    })(el);
    el.classList.add('split');
  }
  if (!reduceMotion) document.querySelectorAll('main .h2').forEach(splitWords);

  /* Photos in a group reveal one after another */
  document.querySelectorAll('.gal').forEach(function (g) {
    g.querySelectorAll('.wipe').forEach(function (el, i) { el.style.setProperty('--i', i % 4); });
  });

  /* Reveal on scroll */
  var rises = document.querySelectorAll('.rise, .wipe, .split, [data-count]');
  if ('IntersectionObserver' in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add('is-in');
        if (e.target.hasAttribute('data-count')) countUp(e.target);
        io.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rises.forEach(function (el) { io.observe(el); });
  } else {
    rises.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* Numbers count up the first time they are seen */
  function countUp(el) {
    var to = Number(el.getAttribute('data-count')), start = null;
    if (!to) return;
    function step(t) {
      if (start === null) start = t;
      var p = Math.min(1, (t - start) / 1400);
      el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    }
    el.textContent = '0';
    requestAnimationFrame(step);
  }

  /* Moving services list: pause button (it also pauses on hover) */
  var ticker = document.querySelector('[data-ticker]');
  var tickerBtn = document.querySelector('[data-ticker-toggle]');
  if (ticker && tickerBtn) {
    tickerBtn.addEventListener('click', function () {
      var paused = ticker.classList.toggle('is-paused');
      tickerBtn.setAttribute('aria-pressed', paused ? 'true' : 'false');
    });
  }

  /* Gallery tabs: Interior first, Exterior second */
  var gtabs = document.querySelector('[data-gtabs]');
  if (gtabs) {
    var tabs = Array.prototype.slice.call(gtabs.querySelectorAll('[role="tab"]'));
    var pill = gtabs.querySelector('.gtabs__pill');
    var movePill = function (tab) {
      if (!pill) return;
      pill.style.width = tab.offsetWidth + 'px';
      pill.style.transform = 'translateX(' + tab.offsetLeft + 'px)';
    };
    var selectTab = function (tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        var panel = document.getElementById(t.getAttribute('aria-controls'));
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        if (!panel) return;
        panel.hidden = !on;
        if (on && focus !== undefined) {
          panel.querySelectorAll('.wipe').forEach(function (w) { w.classList.add('is-in'); });
          if (!reduceMotion) {
            panel.querySelectorAll('.shot').forEach(function (sh, i) { sh.style.setProperty('--i', i); });
            panel.classList.remove('is-entering');
            void panel.offsetWidth;
            panel.classList.add('is-entering');
          }
        }
      });
      movePill(tab);
      if (focus) tab.focus();
    };
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { selectTab(t, false); });
      t.addEventListener('keydown', function (e) {
        var n = null;
        if (e.key === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
        if (e.key === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (e.key === 'Home') n = tabs[0];
        if (e.key === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); selectTab(n, true); }
      });
    });
    if (pill) pill.style.transition = 'none';
    selectTab(tabs[0]);
    if (pill) requestAnimationFrame(function () { pill.style.transition = ''; });
    window.addEventListener('resize', function () {
      var cur = gtabs.querySelector('[aria-selected="true"]');
      if (cur) movePill(cur);
    });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { movePill(gtabs.querySelector('[aria-selected="true"]')); });
  }

  /* Lightbox: tap a gallery photo to see it large, then move through the set */
  var lb = document.querySelector('[data-lightbox]');
  if (lb && typeof lb.showModal === 'function') {
    var lbImg = lb.querySelector('[data-lb-img]'), lbCap = lb.querySelector('[data-lb-cap]'), lbCount = lb.querySelector('[data-lb-count]');
    var lbList = [], lbIdx = 0, lbOpener = null, touchX = null;
    var lbShow = function (i) {
      lbIdx = (i + lbList.length) % lbList.length;
      var src = lbList[lbIdx];
      lbImg.classList.remove('is-swap');
      lbImg.src = src.getAttribute('src');
      lbImg.alt = src.alt;
      lbCap.textContent = src.alt;
      lbCount.textContent = (lbIdx + 1) + ' / ' + lbList.length;
      if (!reduceMotion) { void lbImg.offsetWidth; lbImg.classList.add('is-swap'); }
    };
    document.addEventListener('click', function (e) {
      var b = e.target.closest('[data-zoom]');
      if (!b) return;
      var set = b.closest('.gal') || document;
      lbList = Array.prototype.slice.call(set.querySelectorAll('[data-zoom] img'));
      lbOpener = b;
      lbShow(lbList.indexOf(b.querySelector('img')));
      lb.showModal();
      document.body.style.overflow = 'hidden';
    });
    lb.querySelector('[data-lb-close]').addEventListener('click', function () { lb.close(); });
    lb.querySelector('[data-lb-prev]').addEventListener('click', function () { lbShow(lbIdx - 1); });
    lb.querySelector('[data-lb-next]').addEventListener('click', function () { lbShow(lbIdx + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('lightbox__fig')) lb.close(); });
    lb.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); lbShow(lbIdx + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); lbShow(lbIdx - 1); }
    });
    lb.addEventListener('touchstart', function (e) { touchX = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) {
      if (touchX === null) return;
      var dx = e.changedTouches[0].clientX - touchX;
      touchX = null;
      if (Math.abs(dx) > 50) lbShow(lbIdx + (dx < 0 ? 1 : -1));
    });
    lb.addEventListener('close', function () {
      document.body.style.overflow = '';
      if (lbOpener) lbOpener.focus();
    });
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
      /* The card can sit right at the bottom edge of the screen: bring the answer into view */
      var last = next && !next.hidden ? next : msg;
      requestAnimationFrame(function () {
        var box = last.getBoundingClientRect();
        if (box.bottom > window.innerHeight - 8 || box.top < 0) {
          last.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'nearest' });
        }
      });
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

  /* Google reviews: rating and latest reviews from /api/reviews.php (Google Places, cached on the server).
     If the endpoint is off or fails, the section keeps its link to Google. */
  var track = document.querySelector('[data-reviews]');
  var ratingBox = document.querySelector('[data-rating]');
  function safeUrl(u) { return /^https:\/\//.test(u || '') ? u : ''; }
  function starRow(n, label) {
    var span = document.createElement('span');
    span.className = 'stars';
    span.setAttribute('role', 'img');
    span.setAttribute('aria-label', label);
    span.innerHTML = new Array(n + 1).join('<svg aria-hidden="true"><use href="#i-star"/></svg>');
    return span;
  }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }
  function reviewCard(r) {
    var card = el('figure', 'rcard');
    card.appendChild(el('blockquote', '', '\u201C' + r.text + '\u201D'));
    var foot = el('footer');
    var who = el('div', 'rcard__who');
    who.appendChild(el('span', 'rcard__av', (r.name || '?').trim().charAt(0).toUpperCase())).setAttribute('aria-hidden', 'true');
    var meta = el('figcaption');
    var nameEl = el('strong');
    var link = safeUrl(r.author_url);
    if (link) { var a = el('a', '', r.name); a.href = link; a.target = '_blank'; a.rel = 'noopener'; nameEl.appendChild(a); }
    else nameEl.textContent = r.name;
    meta.appendChild(nameEl);
    meta.appendChild(el('small', '', (r.when ? r.when + ' · ' : '') + 'Google'));
    who.appendChild(meta);
    foot.appendChild(who);
    var n = Math.max(1, Math.min(5, r.stars || 5));
    foot.appendChild(starRow(n, n + ' out of 5 stars'));
    card.appendChild(foot);
    return card;
  }
  function renderReviews(d) {
    if (!d || !d.ok) return;
    var url = safeUrl(d.url), writeUrl = safeUrl(d.write_url);
    if (ratingBox && d.rating && d.count) {
      ratingBox.textContent = '';
      ratingBox.appendChild(el('span', 'rating__num', Number(d.rating).toFixed(1)));
      var meta = el('span', 'rating__meta');
      meta.appendChild(starRow(Math.round(d.rating), 'Rated ' + Number(d.rating).toFixed(1) + ' out of 5 on Google'));
      var count = el(url ? 'a' : 'span', '', 'Based on ' + d.count + ' Google review' + (d.count === 1 ? '' : 's'));
      if (url) { count.href = url; count.target = '_blank'; count.rel = 'noopener'; }
      meta.appendChild(count);
      ratingBox.appendChild(meta);
      ratingBox.hidden = false;
    }
    var list = (d.reviews || []).filter(function (r) { return r && r.text; });
    if (!track || !list.length) return;
    var marq = el('div', 'rmarq');
    var col = el('div', 'rmarq__col');
    list.forEach(function (r) { col.appendChild(reviewCard(r)); });
    if (list.length >= 3 && !reduceMotion) {
      list.forEach(function (r) {
        var clone = reviewCard(r);
        clone.setAttribute('aria-hidden', 'true');
        clone.querySelectorAll('a').forEach(function (a) { a.tabIndex = -1; });
        col.appendChild(clone);
      });
      col.style.setProperty('--dur', (list.length * 11) + 's');
    } else {
      marq.classList.add('rmarq--static');
    }
    marq.appendChild(col);
    var foot = el('div', 'rfoot');
    var src = el('p', 'rfoot__src');
    var g = track.querySelector('.gpanel__logo svg, .rfoot__src svg');
    if (g) src.appendChild(g.cloneNode(true));
    src.appendChild(document.createTextNode('Reviews from Google'));
    foot.appendChild(src);
    var links = el('p', 'rfoot__links');
    [[url, 'See All Reviews'], [writeUrl, 'Write a Review']].forEach(function (l) {
      if (!l[0]) return;
      var a = el('a', 'link-arrow', l[1]);
      a.href = l[0]; a.target = '_blank'; a.rel = 'noopener';
      a.insertAdjacentHTML('beforeend', '<svg aria-hidden="true"><use href="#i-arrow"/></svg>');
      links.appendChild(a);
    });
    foot.appendChild(links);
    track.textContent = '';
    track.appendChild(marq);
    track.appendChild(foot);
    track.closest('.reviews').classList.add('has-reviews');
  }
  var staticReviews = document.getElementById('reviews-static');
  if (track && staticReviews) {
    try { renderReviews(JSON.parse(staticReviews.textContent)); } catch (err) { /* keep the link to Google */ }
  }
  if (track && window.fetch) {
    fetch('/api/reviews.php', { headers: { Accept: 'application/json' } })
      .then(function (res) { return res.ok ? res.json() : null; })
      .then(renderReviews)
      .catch(function () {});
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
  form.addEventListener('focusin', function startOnce() {
    form.removeEventListener('focusin', startOnce);
    (window.dataLayer = window.dataLayer || []).push({ event: 'form_start', form_id: 'home_estimate', page_type: 'home' });
  });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    status.hidden = true;
    if (!validate(current)) return;
    if (current < total) { show(current + 1); return; }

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

    /* Two deliveries at once: Web3Forms emails the company, /api/lead.php saves the lead and
       sends it to the CRM. The request counts as sent when either one gets through. */
    var services = Array.prototype.map.call(form.querySelectorAll('input[name="services"]:checked'), function (c) { return c.value; }).join(', ');
    var checked = function (name) { var c = form.querySelector('input[name="' + name + '"]:checked'); return c ? c.value : ''; };
    var key = field('access_key').value;
    var sid = (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : String(Date.now()) + '-' + Math.random().toString(16).slice(2, 10);

    var mail = new FormData(form);
    mail.set('services', services);
    var toMail = (key && key.indexOf('YOUR_') !== 0)
      ? fetch(form.action, { method: 'POST', body: mail, headers: { Accept: 'application/json' } })
          .then(function (res) { return res.json().then(function (j) { return res.ok && j.success !== false; }); })
          .catch(function () { return false; })
      : Promise.resolve(false);

    var lead = new FormData();
    var put = function (k, v) { lead.append(k, v == null ? '' : String(v)); };
    put('form_id', 'home_estimate');
    put('page', location.pathname);
    put('submission_id', sid);
    put('full_name', field('name').value.trim());
    put('phone', field('phone').value);
    put('email', field('email').value.trim());
    put('zip_code', field('zip').value);
    put('services', services);
    put('timeline', checked('timeline'));
    put('contact_pref', checked('contact_pref'));
    put('project_details', field('details').value.trim());
    put('company_website', '');
    var attr = window.MRRTrack ? window.MRRTrack.attribution() : {};
    Object.keys(attr || {}).forEach(function (k) { put(k, String(attr[k]).slice(0, 200)); });
    var toApi = fetch('/api/lead.php', { method: 'POST', body: lead, headers: { Accept: 'application/json' }, credentials: 'same-origin' })
      .then(function (res) { return res.json().then(function (j) { return { ok: res.ok && !!j.ok, data: j }; }); })
      .catch(function () { return { ok: false, data: {} }; });

    nextBtn.disabled = true;
    nextBtn.classList.add('is-loading');
    nextLabel.textContent = 'Sending';

    Promise.all([toMail, toApi])
      .then(function (r) {
        var mailed = r[0], saved = r[1];
        if (!mailed && !saved.ok) throw new Error('send failed');
        if (window.MRRAntispam) window.MRRAntispam.sent();
        if (saved.ok && saved.data.track && saved.data.lead_id) {
          (window.dataLayer = window.dataLayer || []).push({ event: 'generate_lead', lead_id: saved.data.lead_id, form_id: 'home_estimate', service: services, page_type: 'home' });
        }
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
