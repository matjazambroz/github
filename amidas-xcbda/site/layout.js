/* Urejevalnik postavitve naslovnice.
   - Za vse obiskovalce: prebere /layout.json (če obstaja) in uporabi vrednosti.
   - Za urejanje: odpri /?uredi (ali Ctrl+Shift+L). Osnutek se shrani v brskalnik,
     gumb »Prenesi layout.json« ustvari datoteko za objavo.
   Vrednosti za namizje (>760 px) in telefon (<=760 px) so ločene. */
(function () {
  'use strict';
  var LS = 'xcbda-layout', SS = 'xcbda-uredi', BP = 760;
  var main = document.querySelector('main') || document.querySelector('.rt');
  if (!main) return;

  var LABELS = {
    hd: 'Hero (naslov in slika)', lg: 'Pasica logotipov', storitve: 'Storitve', dejstva: 'Pasica z dejstvi',
    zakaj: 'Izberite svojo panogo', potek: 'Potek naročila', cene: 'Cene', zgodbe: 'Zgodbe strank',
    onas: 'O nas', s6: 'Temna sekcija', s12: 'Zaključni poziv (CTA)', faq: 'Pogosta vprašanja', footer: 'Noga strani'
  };
  var secs = [];
  [].slice.call(main.children).forEach(function (el, i) {
    if (/^(SCRIPT|STYLE)$/.test(el.tagName)) return;
    var key = el.id || (el.classList[0]) || 's' + (i + 1);
    secs.push({ key: key, label: LABELS[key] || 'Sekcija ' + (i + 1) + (key.charAt(0) === 's' ? '' : ' (' + key + ')'), sel: 'main>:nth-child(' + (i + 1) + ')', el: el });
  });
  var ft = document.querySelector('footer');
  if (ft) secs.push({ key: 'footer', label: LABELS.footer, sel: 'footer', el: ft });
  // pravilni selektorji: vedno main > otrok
  secs.forEach(function (s) { if (s.key !== 'footer') s.sel = 'main>:nth-child(' + ([].indexOf.call(main.children, s.el) + 1) + ')'; });

  var cfg = { desktop: {}, mobile: {}, lg: {} };
  var style = document.createElement('style'); style.id = 'layout-css'; document.head.appendChild(style);
  var editing = /[?&]uredi\b/.test(location.search) || sessionStorage.getItem(SS) === '1';

  function merge(o) {
    var r = { desktop: {}, mobile: {}, lg: {} };
    if (!o) return r;
    ['desktop', 'mobile', 'lg'].forEach(function (m) { if (o[m]) for (var k in o[m]) r[m][k] = o[m][k]; });
    return r;
  }
  function px(v) { return Math.round(v) + 'px'; }

  function css() {
    var out = '';
    function block(mode) {
      var t = '';
      secs.forEach(function (s) {
        var c = cfg[mode][s.key]; if (!c) return;
        var d = '';
        if (c.pt != null) d += 'padding-top:' + px(c.pt) + '!important;';
        if (c.pb != null) d += 'padding-bottom:' + px(c.pb) + '!important;';
        if (c.mh != null) d += 'min-height:' + (c.mh > 0 ? px(c.mh) : '0') + '!important;';
        if (c.hide) d += 'display:none!important;';
        if (d) t += s.sel + '{' + d + '}';
      });
      return t;
    }
    var dk = block('desktop'), mb = block('mobile');
    if (dk) out += '@media(min-width:' + (BP + 1) + 'px){' + dk + '}';
    if (mb) out += '@media(max-width:' + BP + 'px){' + mb + '}';
    var l = cfg.lg;
    if (l.h) out += '.lg img{height:' + px(l.h) + '!important}.lg img.sq{height:' + px(l.h * 1.7) + '!important}';
    if (l.speed) {
      var u = document.querySelector('.lg-t ul'), w = u ? u.getBoundingClientRect().width : 0;
      if (w) out += '.lg-t{animation-duration:' + Math.max(5, Math.round(w / l.speed)) + 's!important}';
    }
    window.XCBDA_LG_MOBILE = l.mspeed || 70;
    style.textContent = out;
  }

  function load() {
    var base = fetch('/layout.json?t=' + Date.now(), { cache: 'no-store' })
      .then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; });
    return base.then(function (srv) {
      cfg = merge(srv);
      if (editing) { try { var l = JSON.parse(localStorage.getItem(LS)); if (l) cfg = merge(l); } catch (e) { } }
      css(); if (editing) panel();
    });
  }
  function save() { try { localStorage.setItem(LS, JSON.stringify(cfg)); } catch (e) { } css(); }

  /* ---------- urejevalnik ---------- */
  var P;
  function mode() { return innerWidth <= BP ? 'mobile' : 'desktop'; }
  function cur(sec, prop) {
    var c = cfg[mode()][sec.key]; if (c && c[prop] != null) return c[prop];
    var cs = getComputedStyle(sec.el);
    if (prop === 'pt') return parseFloat(cs.paddingTop) || 0;
    if (prop === 'pb') return parseFloat(cs.paddingBottom) || 0;
    return 0;
  }
  function el(t, a, h) { var e = document.createElement(t); for (var k in a || {}) e.setAttribute(k, a[k]); if (h != null) e.innerHTML = h; return e; }

  function row(label, min, max, step, get, set, unit) {
    var w = el('label', { class: 'ly-r' }), n = el('span', {}, label), v = el('input', { type: 'number', min: min, max: max, step: step }), r = el('input', { type: 'range', min: min, max: max, step: step });
    function sync(x) { v.value = Math.round(x); r.value = x; }
    sync(get());
    r.addEventListener('input', function () { sync(+r.value); set(+r.value); });
    v.addEventListener('change', function () { sync(+v.value); set(+v.value); });
    w.appendChild(n); w.appendChild(r); w.appendChild(v); w.appendChild(el('i', {}, unit || 'px'));
    w._sync = function () { sync(get()); };
    return w;
  }

  function panel() {
    if (P) return;
    var st = el('style', {}, '#ly{position:fixed;right:12px;bottom:12px;z-index:2147483000;width:min(340px,calc(100vw - 24px));max-height:78vh;overflow:auto;background:#fff;color:#1A1919;border:1px solid #cfcfcf;border-radius:16px;box-shadow:0 10px 40px rgba(0,0,0,.25);font:13px/1.35 "Exo 2",system-ui,sans-serif}' +
      '#ly *{box-sizing:border-box}#ly header{position:sticky;top:0;background:#1A1919;color:#fff;padding:10px 14px;display:flex;justify-content:space-between;align-items:center;font-weight:800;border-radius:16px 16px 0 0;z-index:1}' +
      '#ly header button{background:none;border:0;color:#fff;font-size:18px;cursor:pointer}#ly .b{padding:10px 12px}#ly details{border:1px solid #e3e3e3;border-radius:10px;margin:0 0 6px;padding:0 10px}' +
      '#ly summary{cursor:pointer;font-weight:700;padding:8px 0}#ly .ly-r{display:grid;grid-template-columns:78px 1fr 52px 18px;gap:6px;align-items:center;margin:4px 0}#ly .ly-r input[type=number]{width:52px;padding:2px 4px;border:1px solid #bbb;border-radius:6px;font:inherit}' +
      '#ly .ly-r input[type=range]{width:100%;accent-color:#e5007d}#ly .ly-r i{font-style:normal;color:#777;font-size:11px}#ly .hide{display:flex;gap:6px;align-items:center;margin:6px 0 8px}' +
      '#ly.mini{width:auto;max-height:none;overflow:hidden}#ly.mini .b,#ly.mini .bt{display:none}#ly.mini header{border-radius:16px;gap:14px}' +
      '#ly .bt{display:flex;flex-wrap:wrap;gap:6px;padding:10px 12px;border-top:1px solid #eee;position:sticky;bottom:0;background:#fff}#ly .bt button{flex:1 1 auto;font:inherit;font-weight:700;padding:7px 10px;border-radius:999px;border:2px solid #1A1919;background:#fff;cursor:pointer}' +
      '#ly .bt button.p{background:#1A1919;color:#fff}#ly small{color:#666;display:block;margin:0 0 8px}.ly-hl{outline:3px dashed #e5007d!important;outline-offset:-3px}');
    P = el('div', { id: 'ly' });
    P.appendChild(st);
    var hd = el('header', {}, '<span>Urejanje postavitve · <span id="ly-m"></span></span>');
    var mn = el('button', { type: 'button', title: 'Skrči ploščo' }, '–'); var x = el('button', { type: 'button', title: 'Zapri' }, '×');
    var bx = el('span', {}); bx.appendChild(mn); bx.appendChild(x); hd.appendChild(bx); P.appendChild(hd);
    function mini(on) { P.classList.toggle('mini', on); mn.textContent = on ? '+' : '–'; mn.title = on ? 'Razširi ploščo' : 'Skrči ploščo'; try { sessionStorage.setItem('xcbda-mini', on ? '1' : ''); } catch (e) { } }
    mn.addEventListener('click', function () { mini(!P.classList.contains('mini')); });
    var b = el('div', { class: 'b' });
    b.appendChild(el('small', {}, 'Vrednosti za namizje (nad 760 px) in telefon (do 760 px) so ločene: urejate tisto, ki ustreza širini okna. Sprememba se vidi takoj; shranjena je v tem brskalniku, za objavo prenesite layout.json.'));
    var rows = [];
    secs.forEach(function (s) {
      var d = el('details'), sm = el('summary', {}, s.label); d.appendChild(sm);
      function ensure() { var m = cfg[mode()]; return m[s.key] || (m[s.key] = {}); }
      var r1 = row('Zgornji odmik', 0, 300, 2, function () { return cur(s, 'pt'); }, function (v) { ensure().pt = v; save(); });
      var r2 = row('Spodnji odmik', 0, 300, 2, function () { return cur(s, 'pb'); }, function (v) { ensure().pb = v; save(); });
      var r3 = row('Najmanjša višina', 0, 1600, 10, function () { return cur(s, 'mh'); }, function (v) { ensure().mh = v; save(); });
      var hw = el('label', { class: 'hide' }), cb = el('input', { type: 'checkbox' }); hw.appendChild(cb); hw.appendChild(document.createTextNode('Skrij sekcijo'));
      cb.checked = !!(cfg[mode()][s.key] || {}).hide;
      cb.addEventListener('change', function () { ensure().hide = cb.checked; save(); });
      [r1, r2, r3, hw].forEach(function (n) { d.appendChild(n); });
      d.addEventListener('toggle', function () { if (d.open) { r1._sync(); r2._sync(); r3._sync(); s.el.scrollIntoView({ behavior: 'smooth', block: 'start' }); } });
      sm.addEventListener('mouseenter', function () { s.el.classList.add('ly-hl'); }); sm.addEventListener('mouseleave', function () { s.el.classList.remove('ly-hl'); });
      b.appendChild(d); rows.push([r1, r2, r3, cb, s]);
    });
    var dl = el('details'); dl.appendChild(el('summary', {}, 'Pasica logotipov: hitrost in velikost'));
    var lg = cfg.lg;
    dl.appendChild(row('Višina logotipa', 24, 120, 2, function () { return lg.h || parseFloat(getComputedStyle(document.querySelector('.lg img')).height) || 52; }, function (v) { cfg.lg.h = v; save(); }));
    dl.appendChild(row('Hitrost, namizje', 5, 120, 1, function () { return lg.speed || 24; }, function (v) { cfg.lg.speed = v; save(); }, 'px/s'));
    dl.appendChild(row('Hitrost, telefon', 10, 200, 5, function () { return lg.mspeed || 70; }, function (v) { cfg.lg.mspeed = v; save(); }, 'px/s'));
    b.appendChild(dl);
    P.appendChild(b);
    var bt = el('div', { class: 'bt' });
    function btn(t, f, c) { var e = el('button', { type: 'button', class: c || '' }, t); e.addEventListener('click', f); bt.appendChild(e); }
    btn('Prenesi layout.json', function () {
      var a = el('a', { href: URL.createObjectURL(new Blob([JSON.stringify(cfg, null, 2)], { type: 'application/json' })), download: 'layout.json' }); document.body.appendChild(a); a.click(); a.remove();
    }, 'p');
    btn('Kopiraj', function () { navigator.clipboard && navigator.clipboard.writeText(JSON.stringify(cfg)).then(function () { alert('Nastavitve so kopirane.'); }); });
    btn('Uvozi', function () { var t = prompt('Prilepite JSON nastavitev:'); if (!t) return; try { cfg = merge(JSON.parse(t)); save(); location.reload(); } catch (e) { alert('Neveljaven JSON.'); } });
    btn('Ponastavi', function () { if (confirm('Zavržem osnutek in vrnem objavljeno postavitev?')) { localStorage.removeItem(LS); location.reload(); } });
    P.appendChild(bt);
    x.addEventListener('click', function () { sessionStorage.removeItem(SS); localStorage.getItem(LS); location.href = location.pathname; });
    document.body.appendChild(P);
    if (sessionStorage.getItem('xcbda-mini') === '1') mini(true);
    var m = P.querySelector('#ly-m');
    function setM() { m.textContent = mode() === 'mobile' ? 'telefon' : 'namizje'; rows.forEach(function (r) { r[0]._sync(); r[1]._sync(); r[2]._sync(); r[3].checked = !!(cfg[mode()][r[4].key] || {}).hide; }); }
    setM(); addEventListener('resize', setM);
  }

  document.addEventListener('keydown', function (e) {
    if (e.ctrlKey && e.shiftKey && (e.key === 'L' || e.key === 'l')) { e.preventDefault(); sessionStorage.setItem(SS, '1'); location.reload(); }
  });
  // skrit dostop: 5 dotikov na logotip v 4 sekundah (ali #uredi v naslovu)
  var taps = [];
  function open() { sessionStorage.setItem(SS, '1'); location.hash = ''; location.reload(); }
  document.addEventListener('pointerup', function (e) {
    var t = e.target, l = t && t.closest ? t.closest('a') : null;
    var logo = (t && t.tagName === 'IMG' && /^AMIDAS/.test(t.alt || '')) || (l && l.querySelector('img[alt^="AMIDAS"]'));
    if (!logo) return;
    var n = Date.now(); taps = taps.filter(function (x) { return n - x < 4000; }); taps.push(n);
    if (taps.length >= 5) open();
  }, true);
  if (location.hash === '#uredi') { sessionStorage.setItem(SS, '1'); history.replaceState(null, '', location.pathname); editing = true; }
  if (editing) sessionStorage.setItem(SS, '1');
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', load); else load();
  window.addEventListener('load', function () { if (cfg.lg.speed) css(); });
})();
