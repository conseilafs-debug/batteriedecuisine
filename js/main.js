/* Batterie de Cuisine — menu mobile et recherche interne côté client.
   Aucune dépendance. L'index de recherche (js/search-index.js) n'est chargé
   qu'à la première utilisation de la recherche. */
(function () {
  'use strict';

  var root = document.body.getAttribute('data-root') || '';

  /* ---------- Menu mobile ---------- */
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  /* ---------- Recherche ---------- */
  function norm(s) {
    return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
  }

  function loadIndex(cb) {
    if (window.SEARCH_INDEX) { cb(); return; }
    var s = document.createElement('script');
    s.src = root + 'js/search-index.js';
    s.onload = cb;
    document.head.appendChild(s);
  }

  function search(query, max) {
    var terms = norm(query).split(' ').filter(function (t) { return t.length > 1; });
    if (!terms.length) { return []; }
    var out = [];
    window.SEARCH_INDEX.forEach(function (e) {
      var title = norm(e.t), kw = norm(e.k), desc = norm(e.d), cat = norm(e.c), score = 0, all = true;
      terms.forEach(function (t) {
        var s = 0;
        if (title.indexOf(t) > -1) { s += 5; }
        if (kw.indexOf(t) > -1) { s += 3; }
        if (cat.indexOf(t) > -1) { s += 2; }
        if (desc.indexOf(t) > -1) { s += 1; }
        if (!s) { all = false; }
        score += s;
      });
      if (all && score) { out.push({ e: e, s: score }); }
    });
    out.sort(function (a, b) { return b.s - a.s; });
    return out.slice(0, max).map(function (x) { return x.e; });
  }

  function render(list, box, compact) {
    box.textContent = '';
    if (!list.length) {
      var none = document.createElement('p');
      none.className = 'sr-none';
      none.textContent = 'Aucun résultat. Essayez un autre mot (ex. « inox », « induction »).';
      box.appendChild(none);
      return;
    }
    var ul = document.createElement('ul');
    list.forEach(function (e) {
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = root + e.u;
      var c = document.createElement('span'); c.className = 'sr-cat'; c.textContent = e.c;
      var ti = document.createElement('span'); ti.className = 'sr-title'; ti.textContent = e.t;
      a.appendChild(c); a.appendChild(ti);
      if (!compact) {
        var d = document.createElement('span'); d.className = 'sr-desc'; d.textContent = e.d;
        a.appendChild(d);
      }
      li.appendChild(a);
      ul.appendChild(li);
    });
    box.appendChild(ul);
  }

  /* Recherche rapide (liste déroulante) */
  document.querySelectorAll('form[data-search]').forEach(function (form) {
    var input = form.querySelector('input[type="search"]');
    var box = form.parentNode.querySelector('.search-results');
    if (!input || !box) { return; }
    var run = function () {
      var q = input.value;
      if (norm(q).length < 2) { box.hidden = true; return; }
      loadIndex(function () { render(search(q, 6), box, true); box.hidden = false; });
    };
    input.addEventListener('input', run);
    input.addEventListener('focus', function () { loadIndex(function () {}); });
    document.addEventListener('click', function (ev) { if (!form.parentNode.contains(ev.target)) { box.hidden = true; } });
    input.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') { box.hidden = true; } });
  });

  /* Page de résultats */
  var page = document.getElementById('resultats');
  if (page) {
    var q = new URLSearchParams(window.location.search).get('q') || '';
    var inputs = document.querySelectorAll('input[type="search"]');
    inputs.forEach(function (i) { i.value = q; });
    var status = document.getElementById('resultats-statut');
    if (!norm(q)) {
      status.textContent = 'Saisissez un mot-clé pour rechercher dans les guides.';
    } else {
      loadIndex(function () {
        var res = search(q, 40);
        status.textContent = res.length + (res.length > 1 ? ' résultats' : ' résultat') + ' pour « ' + q + ' »';
        render(res, page, false);
      });
    }
  }
}());
