/* MRR Painting Services: shared tracking helpers (loaded on every page).
   GTM itself is installed in each page <head>. This file never sends personal data:
   no name, phone, email, ZIP or free text ever goes to the dataLayer. */
(function () {
  'use strict';
  window.dataLayer = window.dataLayer || [];

  var KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'gbraid', 'wbraid'];
  var STORE = 'mrr_attr';

  /* Attribution: keep the ad click parameters for this browser session so the form can send them. */
  function read() {
    try { return JSON.parse(sessionStorage.getItem(STORE)) || {}; } catch (e) { return {}; }
  }
  try {
    var q = new URLSearchParams(location.search), found = {}, any = false;
    KEYS.forEach(function (k) {
      var v = q.get(k);
      if (v) { found[k] = v.slice(0, 200); any = true; }
    });
    var ref = '';
    try { ref = document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) {}
    if (ref === location.hostname) ref = '';
    if (any) {
      found.landing_page = location.pathname;
      if (ref) found.referrer_host = ref;
      sessionStorage.setItem(STORE, JSON.stringify(found));
    } else if (!sessionStorage.getItem(STORE)) {
      var first = { landing_page: location.pathname };
      if (ref) first.referrer_host = ref;
      sessionStorage.setItem(STORE, JSON.stringify(first));
    }
  } catch (e) {}

  var pageType = (document.body && document.body.getAttribute('data-page-type')) || 'page';

  window.MRRTrack = {
    attribution: read,
    pageType: pageType,
    push: function (obj) { window.dataLayer.push(obj); }
  };

  /* Phone clicks: a secondary signal only. A click is not a completed call. */
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href^="tel:"]') : null;
    if (!a) return;
    var where = a.getAttribute('data-loc') || ((a.closest('[id]') || {}).id) || 'page';
    window.dataLayer.push({ event: 'phone_click', link_location: where, page_type: pageType });
  });
})();
