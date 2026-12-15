(function () {
  'use strict';

  function store(key, val) {
    try { if (val === undefined) return localStorage.getItem(key); localStorage.setItem(key, val); } catch (e) {}
    return null;
  }
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* Route line: light the journey from where you are to where you are going */
  var stns = $$('.route .stn');
  var routeEl = $('.route');
  function setRoute(from, to) {
    if (!routeEl) return;
    var codes = stns.map(function (a) { return a.getAttribute('data-c'); });
    var i = codes.indexOf(from), k = codes.indexOf(to);
    stns.forEach(function (a) { a.classList.remove('in', 'leg', 'end'); a.style.removeProperty('--d'); });
    routeEl.classList.remove('has-route');
    if (i < 0 || k < 0 || i === k) return;
    routeEl.classList.add('has-route');
    [i, k].forEach(function (n) { stns[n].classList.add('end'); });
  }
  window.ppRoute = setRoute;
  var bodyDest = document.body.getAttribute('data-country') || '';
  setRoute(store('pp_from') || '', bodyDest);

  /* Home picker: send people to the country page with their situation remembered */
  var picker = $('#picker');
  if (picker) {
    var pf = $('#pick-from'), pt = $('#pick-to');
    var syncPick = function () { setRoute(pf.value, pt.value); };
    pf.addEventListener('change', syncPick);
    pt.addEventListener('change', syncPick);
    syncPick();
    picker.addEventListener('submit', function (e) {
      e.preventDefault();
      var from = $('#pick-from').value;
      var to = $('#pick-to');
      var stage = $('#pick-stage').value;
      var slug = to.options[to.selectedIndex].getAttribute('data-slug');
      if (!slug) { $('#pick-note').textContent = 'Choose where you want to work.'; return; }
      store('pp_from', from);
      store('pp_stage', stage);
      var base = picker.getAttribute('data-base') || '';
      var GUIDES = {'UK>AU':'uk-to-australia','UK>NZ':'uk-to-new-zealand','UK>CA':'uk-to-canada','UK>IE':'uk-to-ireland','UK>US':'uk-to-united-states',
        'AU>UK':'australia-and-new-zealand-to-uk','NZ>UK':'australia-and-new-zealand-to-uk','IE>UK':'ireland-to-uk',
        'NZ>AU':'new-zealand-to-australia','AU>NZ':'australia-to-new-zealand',
        'AU>CA':'australia-and-new-zealand-to-canada','NZ>CA':'australia-and-new-zealand-to-canada','US>CA':'us-to-canada'};
      var guide = GUIDES[from + '>' + to.value];
      if (guide && stage !== 'grad') { window.location.href = base + 'routes/' + guide + '/'; return; }
      window.location.href = base + 'countries/' + slug + '/#from=' + encodeURIComponent(from) + '&stage=' + encodeURIComponent(stage);
    });
  }

  /* Country page: tailor the "for your situation" panel */
  var selFrom = $('#sel-from');
  var selStage = $('#sel-stage');
  if (selFrom && selStage) {
    var dest = document.body.getAttribute('data-country');
    var items = $$('.situation');
    var showAll = $('#show-all');
    var allShown = false;

    // drop the destination from the "coming from" list
    $$('option', selFrom).forEach(function (o) { if (o.value === dest) o.parentNode.removeChild(o); });

    function readHash() {
      var out = {};
      var h = (window.location.hash || '').replace(/^#/, '');
      if (h.indexOf('=') === -1) return out;
      h.split('&').forEach(function (p) {
        var kv = p.split('=');
        if (kv.length === 2) out[kv[0]] = decodeURIComponent(kv[1]);
      });
      return out;
    }
    function valid(sel, v) { return $$('option', sel).some(function (o) { return o.value === v; }); }

    /* Level lists per country of origin. Each level maps onto the older grad / qualified stage filter. */
    var LEVELS = {
      UK: [['grad','Newly qualified or graduate paramedic','grad'],['para','Paramedic','qualified'],['adv','Specialist or advanced paramedic','qualified']],
      IE: [['emt','EMT','any'],['para','Paramedic','qualified'],['ap','Advanced paramedic','qualified']],
      AU: [['grad','Graduate paramedic','grad'],['para','Paramedic','qualified'],['icp','Intensive care or critical care paramedic','qualified']],
      NZ: [['emt','EMT','any'],['para','Paramedic','qualified'],['icp','CCP, ICP or ECP','qualified']],
      CA: [['pcp','Primary Care Paramedic (PCP)','qualified'],['acp','Advanced Care Paramedic (ACP)','qualified'],['ccp','Critical Care Paramedic (CCP)','qualified']],
      US: [['emt','EMT or AEMT','any'],['para','Paramedic','qualified'],['cc','Critical care or flight paramedic','qualified']]
    };
    var DEFAULT_LEVELS = [['grad','New graduate','grad'],['qualified','Qualified paramedic','qualified']];
    var verdicts = {};
    var vdata = $('#verdicts');
    if (vdata) { try { verdicts = JSON.parse(vdata.textContent); } catch (e) {} }
    var vbox = null;
    var sitWrap = $('#situations');
    if (sitWrap) {
      vbox = document.createElement('div');
      vbox.className = 'verdict'; vbox.hidden = true; vbox.setAttribute('aria-live', 'polite');
      vbox.innerHTML = '<span class="label">Likely outcome for you</span><h3></h3><p></p>';
      sitWrap.parentNode.insertBefore(vbox, sitWrap);
    }
    function fillLevels(F, keep) {
      var list = LEVELS[F] || DEFAULT_LEVELS;
      selStage.innerHTML = '';
      var o0 = document.createElement('option'); o0.value = 'any'; o0.textContent = 'Not sure / any level'; selStage.appendChild(o0);
      list.forEach(function (l) { var o = document.createElement('option'); o.value = l[0]; o.textContent = l[1]; selStage.appendChild(o); });
      if (keep === 'qualified' || keep === 'grad') {
        var hit = list.filter(function (l) { return l[2] === keep; })[0];
        keep = hit ? hit[0] : 'any';
      }
      selStage.value = valid(selStage, keep) ? keep : 'any';
    }
    function stageOf(F, L) {
      if (L === 'any') return 'any';
      var hit = (LEVELS[F] || DEFAULT_LEVELS).filter(function (l) { return l[0] === L; })[0];
      return hit ? hit[2] : 'any';
    }

    var h = readHash();
    var f = h.from || store('pp_from') || '';
    var s = h.stage || store('pp_stage') || 'any';
    selFrom.value = valid(selFrom, f) ? f : '';
    fillLevels(selFrom.value, s);

    function apply() {
      var F = selFrom.value, L = selStage.value, S = stageOf(F, L);
      if (vbox) {
        var v = verdicts[F + ':' + L];
        vbox.hidden = !v;
        document.body.classList.toggle('has-verdict', !!v);
        if (v) {
          vbox.className = 'verdict verdict-' + (v.t || 'maybe');
          vbox.querySelector('h3').textContent = v.h;
          vbox.querySelector('p').textContent = v.p;
        }
      }
      var specific = [], generic = [], fallback = [], always = [];
      items.forEach(function (el) {
        var froms = (el.getAttribute('data-from') || '').split(' ');
        var stage = el.getAttribute('data-stage');
        var stageOk = (S === 'any') || stage === 'any' || stage === S;
        if (froms.indexOf('ALL') !== -1) { always.push(el); return; }
        if (froms.indexOf('*') !== -1) {
          if (stage === 'any') fallback.push(el);
          else if (S !== 'any' && stage === S) generic.push(el);
        } else if (F && froms.indexOf(F) !== -1 && stageOk) {
          specific.push(el);
        }
      });
      var show = specific.concat(generic);
      if (!specific.length) show = show.concat(fallback);
      if (!specific.length && !fallback.length && S === 'any') items.forEach(function (el) { if ((el.getAttribute('data-from') || '').split(' ').indexOf('*') !== -1 && show.indexOf(el) === -1) show.push(el); });
      show = show.concat(always);
      $$('.situation-common tr[data-from]').forEach(function (tr) {
        var codes = tr.getAttribute('data-from').split(' ');
        var key = (F && F !== 'OTHER') ? F : (F === 'OTHER' ? 'OTHER' : '');
        tr.hidden = !allShown && key !== '' && codes.indexOf(key) === -1;
      });
      items.forEach(function (el) { el.hidden = !allShown && show.indexOf(el) === -1; });
      if (showAll) {
        showAll.hidden = false;
        showAll.textContent = allShown ? 'Show only my situation' : 'Show all situations';
      }
      store('pp_from', F);
      store('pp_stage', L);
      setRoute(F, dest);
      try { history.replaceState(null, '', '#from=' + encodeURIComponent(F) + '&stage=' + encodeURIComponent(L)); } catch (e) {}
    }
    selFrom.addEventListener('change', function () { allShown = false; fillLevels(selFrom.value, stageOf(selFrom.value, selStage.value) === 'grad' ? 'grad' : 'any'); apply(); });
    selStage.addEventListener('change', function () { allShown = false; apply(); });
    if (showAll) showAll.addEventListener('click', function () { allShown = !allShown; apply(); });
    apply();
  }

  /* Jobs page: search and filters */
  var jForm = $('#jfilters');
  if (jForm) {
    var cards = $$('.job-item');
    var groups = $$('.jobgroup');
    var ids = { q: 'f-q', country: 'f-country', mode: 'f-mode', stage: 'f-stage', years: 'f-years', edu: 'f-edu', sector: 'f-sector', closes: 'f-closes', kind: 'f-kind' };
    var today = new Date(); today.setHours(0, 0, 0, 0);
    var MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
    cards = cards.filter(function (r) {
      var c = r.getAttribute('data-closes');
      if (!c) return true;
      var d = new Date(c + 'T23:59:59');
      if (isNaN(d)) return true;
      if (d < today) { r.hidden = true; r.setAttribute('data-expired', ''); return false; }
      var days = Math.round((d - today) / 864e5);
      r.setAttribute('data-days', days);
      return true;
    });
    var ctl = {};
    Object.keys(ids).forEach(function (k) { ctl[k] = document.getElementById(ids[k]); });
    var countEl = $('#jcount'), resetBtn = $('#jreset'), emptyEl = $('#jempty');
    function fromHash() {
      var h = (window.location.hash || '').replace(/^#/, '');
      if (!h) return;
      h.split('&').forEach(function (kv) {
        var p = kv.split('=');
        if (ctl[p[0]] && p[1] !== undefined) ctl[p[0]].value = decodeURIComponent(p[1]);
      });
    }
    function toHash() {
      var parts = [];
      Object.keys(ctl).forEach(function (k) { if (ctl[k].value) parts.push(k + '=' + encodeURIComponent(ctl[k].value)); });
      try { history.replaceState(null, '', parts.length ? '#' + parts.join('&') : window.location.pathname + window.location.search); } catch (e) {}
    }
    function has(list, v) { return !list || list.split(' ').indexOf(v) > -1; }
    function filter() {
      var q = ctl.q.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
      var yrs = ctl.years.value === '' ? null : parseInt(ctl.years.value, 10);
      var edu = ctl.edu.value === '' ? null : parseInt(ctl.edu.value, 10);
      var shown = 0, any = false;
      cards.forEach(function (r) {
        var d = function (n) { return r.getAttribute('data-' + n) || ''; };
        var ok = true;
        if (ctl.country.value && d('country') !== ctl.country.value) ok = false;
        if (ctl.kind.value && d('kind') !== ctl.kind.value) ok = false;
        if (ctl.sector.value && d('sector') !== ctl.sector.value) ok = false;
        if (ok && d('kind') === 'resource' && (ctl.stage.value || yrs !== null || edu !== null)) ok = false;
        if (ok && ctl.mode.value) { var m = d('mode'); if (!(m === ctl.mode.value || m === 'both')) ok = false; }
        if (ok && ctl.stage.value && d('stage') && !has(d('stage'), ctl.stage.value)) ok = false;
        if (ok && yrs !== null && d('years') !== '' && parseInt(d('years'), 10) > yrs) ok = false;
        if (ok && edu !== null && d('edu') !== '' && parseInt(d('edu'), 10) > edu) ok = false;
        if (ok && ctl.closes && ctl.closes.value) { var dd = d('days'); if (dd === '' || (ctl.closes.value === 'soon' && parseInt(dd, 10) > 30)) ok = false; }
        if (ok && q.length) { var t = d('text'); ok = q.every(function (w) { return t.indexOf(w) > -1; }); }
        r.hidden = !ok;
        if (ok) { shown++; any = true; }
      });
      groups.forEach(function (g) {
        var n = $$('.job-item', g).filter(function (r) { return !r.hidden; }).length;
        g.hidden = !n;
        var gc = $('.jgcount', g); if (gc) gc.textContent = '(' + n + ')';
        var jn = g.id ? document.querySelector('.jn[data-for="' + g.id + '"]') : null;
        if (jn) { jn.textContent = '(' + n + ')'; jn.parentNode.hidden = !n; }
      });
      var active = Object.keys(ctl).some(function (k) { return ctl[k].value; });
      countEl.textContent = 'Showing ' + shown + ' of ' + cards.length + ' listings.';
      resetBtn.hidden = !active;
      emptyEl.hidden = any;
      toHash();
    }
    Object.keys(ctl).forEach(function (k) {
      ctl[k].addEventListener(k === 'q' ? 'input' : 'change', filter);
    });
    resetBtn.addEventListener('click', function () {
      Object.keys(ctl).forEach(function (k) { ctl[k].value = ''; });
      filter();
    });
    fromHash();
    window.addEventListener('hashchange', function () { fromHash(); filter(); });
    filter();
  }

  /* Site search */
  var sq = document.getElementById('sq');
  if (sq) {
    var out = document.getElementById('sresults'), st = document.getElementById('sstatus'), data = null;
    var esc = function (t) { return t.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
    var run = function () {
      if (!data) return;
      var terms = sq.value.toLowerCase().split(/\s+/).filter(function (w) { return w.length > 1; });
      try { history.replaceState(null, '', terms.length ? '#q=' + encodeURIComponent(sq.value) : window.location.pathname); } catch (e) {}
      out.innerHTML = '';
      if (!terms.length) { st.textContent = ''; return; }
      var hits = [];
      data.forEach(function (e) {
        var x = e.x.toLowerCase(), h = (e.h + ' ' + e.t).toLowerCase(), score = 0;
        for (var i = 0; i < terms.length; i++) {
          var n = x.split(terms[i]).length - 1, hh = h.indexOf(terms[i]) > -1;
          if (!n && !hh) return;
          score += Math.min(n, 10) + (hh ? 15 : 0);
        }
        hits.push({ e: e, s: score });
      });
      hits.sort(function (a, b) { return b.s - a.s; });
      st.textContent = hits.length ? hits.length + (hits.length === 1 ? ' result' : ' results') : 'No results. Try fewer or simpler words.';
      hits.slice(0, 40).forEach(function (r) {
        var e = r.e, x = e.x, lx = x.toLowerCase(), at = lx.indexOf(terms[0]);
        var a = Math.max(0, at - 90), snip = (a > 0 ? '…' : '') + x.slice(a, a + 240) + (a + 240 < x.length ? '…' : '');
        var html = esc(snip);
        terms.forEach(function (t) { html = html.replace(new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi'), '<mark>$1</mark>'); });
        var li = document.createElement('li');
        li.innerHTML = '<span class="where">' + esc(e.t) + '</span><a href="../' + e.u + '">' + esc(e.h) + '</a><p>' + html + '</p>';
        out.appendChild(li);
      });
    };
    var m = (window.location.hash || '').match(/q=([^&]+)/);
    if (m) sq.value = decodeURIComponent(m[1]);
    fetch('../assets/search-index.json').then(function (r) { return r.json(); }).then(function (d) { data = d; run(); })
      .catch(function () { st.textContent = 'Search could not load. Please try again.'; });
    sq.addEventListener('input', run);
    sq.focus();
  }

  /* Forms: real submission on the live site, a plain notice in previews */
  // Forms stay off until a form service (e.g. Formspree) is connected; then set FORMS_ON = true and give each form an action URL.
  var FORMS_ON = false;
  $$('form[data-netlify]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      if (FORMS_ON) return;
      e.preventDefault();
      var note = $('.formnote', form);
      if (note) note.textContent = 'Thanks for wanting to help. This form is not switched on yet, so nothing was sent. It opens soon.';
    });
  });

  // compare page: choose countries
  (function () {
    var box = document.getElementById('cmp-chips');
    if (!box) return;
    var boxes = $$('input', box);
    function apply() {
      var on = boxes.filter(function (b) { return b.checked; }).map(function (b) { return b.value; });
      $$('.cmp-cell').forEach(function (c) { c.hidden = on.indexOf(c.getAttribute('data-c')) < 0; });
      try { localStorage.setItem('pp-compare', on.join(',')); } catch (e) {}
    }
    try {
      var saved = (localStorage.getItem('pp-compare') || '').split(',').filter(Boolean);
      var m = /countries=([A-Z,]+)/.exec(location.hash);
      if (m) saved = m[1].split(',');
      if (saved.length) boxes.forEach(function (b) { b.checked = saved.indexOf(b.value) >= 0; });
    } catch (e) {}
    boxes.forEach(function (b) { b.addEventListener('change', apply); });
    apply();
  })();

  /* Jobs: mark adverts whose closing date has passed, flag ones closing within a week */
  (function () {
    var cards = $$('.jcard[data-closes]');
    if (!cards.length) return;
    var d = new Date();
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var today = d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
    var soon = new Date(d.getTime() + 7 * 86400000);
    var soonStr = soon.getFullYear() + '-' + pad(soon.getMonth() + 1) + '-' + pad(soon.getDate());
    cards.forEach(function (c) {
      var cl = c.getAttribute('data-closes');
      if (!cl) return;
      var tag = null;
      if (cl < today) { c.classList.add('is-closed'); tag = 'Closed'; var b = $('.jfoot .btn', c); if (b) b.textContent = 'Check the employer page'; }
      else if (cl <= soonStr) { tag = 'Closing soon'; c.classList.add('is-soon'); }
      if (tag) { var top = $('.jtop', c); if (top) { var s = document.createElement('span'); s.className = 'closetag'; s.textContent = tag; top.insertBefore(s, top.lastChild); } }
    });
  })();
})();

/* subnav-spy: mark the section in view */
(function () {
  var nav = document.querySelector('.subnav');
  if (!nav || !('IntersectionObserver' in window)) return;
  var links = Array.prototype.slice.call(nav.querySelectorAll('a[href^="#"]'));
  var map = {};
  links.forEach(function (a) { var el = document.getElementById(a.getAttribute('href').slice(1)); if (el) map[el.id] = a; });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting && map[e.target.id]) {
        links.forEach(function (a) { a.classList.remove('is-current'); });
        map[e.target.id].classList.add('is-current');
      }
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
})();

/* subnav-stuck: tint the bar in the country colour once the intro has scrolled away */
(function () {
  var nav = document.querySelector('.subnav'), hero = document.querySelector('.country-hero');
  if (!nav || !hero || !('IntersectionObserver' in window)) return;
  new IntersectionObserver(function (e) { nav.classList.toggle('is-stuck', !e[0].isIntersecting); }).observe(hero);
})();

/* Back to top */
(function () {
  var b = document.createElement('button');
  b.type = 'button'; b.className = 'totop'; b.setAttribute('aria-label', 'Back to top'); b.hidden = true;
  b.innerHTML = '<span aria-hidden="true">&uarr;</span> Top';
  b.addEventListener('click', function () {
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
    var m = document.getElementById('main'); if (m) { m.setAttribute('tabindex', '-1'); m.focus({ preventScroll: true }); }
  });
  document.body.appendChild(b);
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () { b.hidden = window.scrollY < 900; ticking = false; });
  }, { passive: true });
})();
