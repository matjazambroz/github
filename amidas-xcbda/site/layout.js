/* Urejevalnik postavitve in videza (vse strani).
   - Obiskovalci: prebere /layout.json in uporabi globalni videz + nastavitve te strani.
   - Urejanje: /?uredi, #uredi, Ctrl+Shift+L ali 5 dotikov na logotip. Osnutek je v brskalniku,
     »Prenesi layout.json« ustvari datoteko za objavo.
   Oblika: { v:2, global:{ colors:{"#rrggbb":"#rrggbb"}, fonts:{h:"",b:""} },
             pages:{ "/": { desktop:{}, mobile:{}, lg:{} }, "/kontakt/": {...} } } */
(function () {
  'use strict';
  var LS = 'xcbda-layout', SS = 'xcbda-uredi', BP = 760;
  var main = document.querySelector('main');
  if (!main) return;

  var PATH = location.pathname.replace(/index\.html$/, ''); if (PATH.slice(-1) !== '/') PATH += '/';
  var PAGES = [['/', 'Naslovnica'], ['/storitve/', 'Storitve'], ['/prevajanje/', 'Prevajanje'], ['/sodni-prevodi/', 'Sodni prevodi'], ['/lektoriranje/', 'Lektoriranje'],
    ['/strojno-prevajanje/', 'Strojno prevajanje'], ['/lokalizacija/', 'Lokalizacija'], ['/tolmacenje/', 'Tolmačenje'], ['/o-nas/', 'O nas'], ['/kontakt/', 'Kontakt']];
  var FONTS = ['Outfit', 'Exo 2', 'Inter', 'Poppins', 'Montserrat', 'DM Sans', 'Manrope', 'Nunito', 'Open Sans', 'Roboto', 'Source Sans 3', 'Playfair Display', 'Lora'];
  var LABELS = { hd: 'Hero (naslov in slika)', lg: 'Pasica logotipov', storitve: 'Storitve', dejstva: 'Pasica z dejstvi', zakaj: 'Izberite svojo panogo', potek: 'Potek naročila', cene: 'Cene', zgodbe: 'Zgodbe strank', onas: 'O nas', faq: 'Pogosta vprašanja', footer: 'Noga strani' };

  /* ---------- sekcije te strani ---------- */
  var secs = [], seen = {}, kids = [].slice.call(main.children).filter(function (e) { return !/^(SCRIPT|STYLE)$/.test(e.tagName); });
  kids.forEach(function (e) { var b = e.id || e.classList[0] || 's'; seen[b] = (seen[b] || 0) + 1; });
  kids.forEach(function (e, n) {
    var i = [].indexOf.call(main.children, e), b = e.id || e.classList[0] || 's', key = (seen[b] > 1 || b === 's') ? b + '-' + (i + 1) : b;
    var h = e.querySelector('h1,h2,h3'), t = h ? h.textContent.replace(/\s+/g, ' ').trim() : '';
    var label = LABELS[key] || (t ? (t.length > 34 ? t.slice(0, 33) + '…' : t) : 'Sekcija ' + (n + 1));
    secs.push({ key: key, label: (n + 1) + '. ' + label, sel: 'main>:nth-child(' + (i + 1) + ')', el: e });
  });
  var ft = document.querySelector('footer');
  if (ft) secs.push({ key: 'footer', label: LABELS.footer, sel: 'footer', el: ft });

  /* ---------- nastavitve ---------- */
  var cfg = norm(null);
  function norm(o) {
    var r = { v: 2, global: { colors: {}, fonts: {} }, pages: {} };
    if (!o) return r;
    if (o.global) { for (var k in (o.global.colors || {})) r.global.colors[k] = o.global.colors[k]; for (var f in (o.global.fonts || {})) r.global.fonts[f] = o.global.fonts[f]; }
    var pg = o.pages || ((o.desktop || o.mobile || o.lg) ? { '/': { desktop: o.desktop, mobile: o.mobile, lg: o.lg } } : {});
    for (var p in pg) r.pages[p] = { desktop: pg[p].desktop || {}, mobile: pg[p].mobile || {}, lg: pg[p].lg || {} };
    return r;
  }
  function pc() { return cfg.pages[PATH] || (cfg.pages[PATH] = { desktop: {}, mobile: {}, lg: {} }); }
  var layoutStyle = document.createElement('style'); layoutStyle.id = 'layout-css'; document.head.appendChild(layoutStyle);
  var editing = /[?&]uredi\b/.test(location.search) || location.hash === '#uredi' || sessionStorage.getItem(SS) === '1';
  if (location.hash === '#uredi') history.replaceState(null, '', location.pathname + location.search);
  if (editing) sessionStorage.setItem(SS, '1');
  function px(v) { return Math.round(v) + 'px'; }

  /* ---------- barve: skeniranje in zamenjava ---------- */
  var CPROPS = [['color', 'color'], ['backgroundColor', 'background-color'], ['borderTopColor', 'border-top-color'], ['borderRightColor', 'border-right-color'], ['borderBottomColor', 'border-bottom-color'], ['borderLeftColor', 'border-left-color'], ['fill', 'fill'], ['stroke', 'stroke']];
  var tracked = [], usage = {}, scanned = false;
  function hex(c) {
    var m = /^rgb\((\d+), (\d+), (\d+)\)$/.exec(c); if (!m) return null;
    return '#' + [1, 2, 3].map(function (i) { return ('0' + (+m[i]).toString(16)).slice(-2); }).join('');
  }
  function scan() {
    if (scanned) return; scanned = true;
    var all = document.querySelectorAll('body *');
    for (var i = 0; i < all.length; i++) {
      var e = all[i]; if (/^(SCRIPT|STYLE|LINK|META|NOSCRIPT)$/.test(e.tagName) || (e.closest && e.closest('#ly'))) continue;
      var cs = getComputedStyle(e), rec = null;
      for (var j = 0; j < CPROPS.length; j++) {
        var p = CPROPS[j], v = cs[p[0]]; if (!v) continue;
        if (p[0].indexOf('border') === 0 && parseFloat(cs[p[0].replace('Color', 'Width')]) === 0) continue;
        if ((p[0] === 'fill' || p[0] === 'stroke') && !(e instanceof SVGElement)) continue;
        var h = hex(v); if (!h) continue;
        if (p[0] === 'fill' && h === '#000000') continue;
        (rec || (rec = { el: e, p: {} })).p[p[1]] = h; usage[h] = (usage[h] || 0) + 1;
      }
      if (rec) tracked.push(rec);
    }
  }
  function applyColors() {
    var map = cfg.global.colors;
    if (!Object.keys(map).length && !scanned) return;
    scan();
    tracked.forEach(function (r) {
      for (var cp in r.p) {
        var to = map[r.p[cp]];
        if (!r.o) r.o = {};
        if (to) {
          if (!(cp in r.o)) r.o[cp] = [r.el.style.getPropertyValue(cp), r.el.style.getPropertyPriority(cp)];
          r.el.style.setProperty(cp, to, 'important');
        } else if (cp in r.o) {
          if (r.o[cp][0]) r.el.style.setProperty(cp, r.o[cp][0], r.o[cp][1]); else r.el.style.removeProperty(cp);
          delete r.o[cp];
        }
      }
    });
  }

  /* ---------- pisave ---------- */
  var fontLink = document.createElement('link'); fontLink.rel = 'stylesheet'; fontLink.id = 'layout-fonts';
  function fonts() {
    var f = cfg.global.fonts, use = [], out = '';
    function fam(n) { return "'" + n + "',system-ui,sans-serif"; }
    if (f.b) { use.push(f.b); out += 'html body,html body *{font-family:' + fam(f.b) + '!important}'; }
    if (f.h) { use.push(f.h); out += 'html body h1,html body h2,html body h3,html body h4,html body h5,html body summary,html body blockquote{font-family:' + fam(f.h) + '!important}'; }
    use = use.filter(function (x, i) { return use.indexOf(x) === i && x !== 'Outfit'; });
    if (use.length) {
      fontLink.href = 'https://fonts.googleapis.com/css2?' + use.map(function (n) { return 'family=' + n.replace(/ /g, '+') + ':wght@300;400;600;700;800'; }).join('&') + '&display=swap';
      if (!fontLink.parentNode) document.head.appendChild(fontLink);
    }
    return out;
  }

  /* ---------- postavitev strani ---------- */
  function css() {
    var out = fonts(), c = pc();
    function block(mode) {
      var t = '';
      secs.forEach(function (s) {
        var o = c[mode][s.key]; if (!o) return; var d = '';
        if (o.pt != null) d += 'padding-top:' + px(o.pt) + '!important;';
        if (o.pb != null) d += 'padding-bottom:' + px(o.pb) + '!important;';
        if (o.mh != null) d += 'min-height:' + (o.mh > 0 ? px(o.mh) : '0') + '!important;';
        if (o.hide) d += 'display:none!important;';
        if (d) t += s.sel + '{' + d + '}';
      });
      return t;
    }
    var dk = block('desktop'), mb = block('mobile');
    if (dk) out += '@media(min-width:' + (BP + 1) + 'px){' + dk + '}';
    if (mb) out += '@media(max-width:' + BP + 'px){' + mb + '}';
    var l = c.lg;
    if (l.h) out += '.lg img{height:' + px(l.h) + '!important}.lg img.sq{height:' + px(l.h * 1.7) + '!important}';
    if (l.speed) { var u = document.querySelector('.lg-t ul'), w = u ? u.getBoundingClientRect().width : 0; if (w) out += '.lg-t{animation-duration:' + Math.max(5, Math.round(w / l.speed)) + 's!important}'; }
    window.XCBDA_LG_MOBILE = l.mspeed || 70;
    layoutStyle.textContent = out;
    applyColors();
  }

  function load() {
    return fetch('/layout.json?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; })
      .then(function (srv) {
        cfg = norm(srv);
        if (editing) { try { var l = JSON.parse(localStorage.getItem(LS)); if (l) cfg = norm(l); } catch (e) { } }
        css(); if (editing) panel();
      });
  }
  function save() { try { localStorage.setItem(LS, JSON.stringify(cfg)); } catch (e) { } css(); }

  /* ---------- plošča ---------- */
  var P, rowsSync = [];
  function mode() { return innerWidth <= BP ? 'mobile' : 'desktop'; }
  function cur(sec, prop) {
    var o = pc()[mode()][sec.key]; if (o && o[prop] != null) return o[prop];
    var cs = getComputedStyle(sec.el);
    if (prop === 'pt') return parseFloat(cs.paddingTop) || 0;
    if (prop === 'pb') return parseFloat(cs.paddingBottom) || 0;
    return 0;
  }
  function el(t, a, h) { var e = document.createElement(t); for (var k in a || {}) e.setAttribute(k, a[k]); if (h != null) e.innerHTML = h; return e; }
  function row(label, min, max, step, get, set, unit) {
    var w = el('label', { class: 'ly-r' }), v = el('input', { type: 'number', min: min, max: max, step: step }), r = el('input', { type: 'range', min: min, max: max, step: step });
    function sync(x) { v.value = Math.round(x); r.value = x; }
    sync(get());
    r.addEventListener('input', function () { sync(+r.value); set(+r.value); });
    v.addEventListener('change', function () { sync(+v.value); set(+v.value); });
    w.appendChild(el('span', {}, label)); w.appendChild(r); w.appendChild(v); w.appendChild(el('i', {}, unit || 'px'));
    w._sync = function () { sync(get()); }; rowsSync.push(w._sync);
    return w;
  }

  function pageTab() {
    var b = el('div', { class: 'b' });
    var sel = el('select', { class: 'ly-sel' });
    PAGES.forEach(function (p) { var o = el('option', { value: p[0] }, p[1]); if (p[0] === PATH) o.selected = true; sel.appendChild(o); });
    if (!PAGES.some(function (p) { return p[0] === PATH; })) { var o = el('option', { value: PATH }, PATH); o.selected = true; sel.appendChild(o); }
    sel.addEventListener('change', function () { location.href = sel.value; });
    b.appendChild(el('small', {}, 'Stran, ki jo urejate:')); b.appendChild(sel);
    b.appendChild(el('small', {}, 'Vrednosti za namizje (nad 760 px) in telefon (do 760 px) so ločene; urejate tisto, ki ustreza širini okna.'));
    secs.forEach(function (s) {
      var d = el('details'), sm = el('summary', {}, s.label); d.appendChild(sm);
      function ens() { var m = pc()[mode()]; return m[s.key] || (m[s.key] = {}); }
      var r1 = row('Zgornji odmik', 0, 300, 2, function () { return cur(s, 'pt'); }, function (v) { ens().pt = v; save(); });
      var r2 = row('Spodnji odmik', 0, 300, 2, function () { return cur(s, 'pb'); }, function (v) { ens().pb = v; save(); });
      var r3 = row('Najmanjša višina', 0, 1600, 10, function () { return cur(s, 'mh'); }, function (v) { ens().mh = v; save(); });
      var hw = el('label', { class: 'hide' }), cb = el('input', { type: 'checkbox' }); hw.appendChild(cb); hw.appendChild(document.createTextNode('Skrij sekcijo'));
      function sc() { cb.checked = !!(pc()[mode()][s.key] || {}).hide; } sc(); rowsSync.push(sc);
      cb.addEventListener('change', function () { ens().hide = cb.checked; save(); });
      [r1, r2, r3, hw].forEach(function (n) { d.appendChild(n); });
      d.addEventListener('toggle', function () { if (d.open) { r1._sync(); r2._sync(); r3._sync(); s.el.scrollIntoView({ behavior: 'smooth', block: 'start' }); } });
      sm.addEventListener('mouseenter', function () { s.el.classList.add('ly-hl'); }); sm.addEventListener('mouseleave', function () { s.el.classList.remove('ly-hl'); });
      b.appendChild(d);
    });
    if (document.querySelector('.lg')) {
      var dl = el('details'); dl.appendChild(el('summary', {}, 'Pasica logotipov: hitrost in velikost'));
      var l = pc().lg;
      dl.appendChild(row('Višina logotipa', 24, 120, 2, function () { return l.h || parseFloat(getComputedStyle(document.querySelector('.lg img')).height) || 52; }, function (v) { pc().lg.h = v; save(); }));
      dl.appendChild(row('Hitrost, namizje', 5, 120, 1, function () { return l.speed || 24; }, function (v) { pc().lg.speed = v; save(); }, 'px/s'));
      dl.appendChild(row('Hitrost, telefon', 10, 200, 5, function () { return l.mspeed || 70; }, function (v) { pc().lg.mspeed = v; save(); }, 'px/s'));
      b.appendChild(dl);
    }
    return b;
  }

  function globalTab() {
    var b = el('div', { class: 'b' });
    b.appendChild(el('small', {}, 'Globalne nastavitve veljajo za vse strani.'));
    var fd = el('details'); fd.open = true; fd.appendChild(el('summary', {}, 'Pisave'));
    [['h', 'Naslovi'], ['b', 'Besedilo']].forEach(function (x) {
      var w = el('label', { class: 'ly-f' }), s = el('select', { class: 'ly-sel' });
      w.appendChild(el('span', {}, x[1]));
      s.appendChild(el('option', { value: '' }, 'Privzeto (Outfit)'));
      FONTS.forEach(function (n) { var o = el('option', { value: n }, n); if (cfg.global.fonts[x[0]] === n) o.selected = true; s.appendChild(o); });
      s.addEventListener('change', function () { if (s.value) cfg.global.fonts[x[0]] = s.value; else delete cfg.global.fonts[x[0]]; save(); });
      w.appendChild(s); fd.appendChild(w);
    });
    fd.appendChild(el('small', {}, 'Pisave se nalagajo iz Google Fonts.'));
    b.appendChild(fd);
    var cd = el('details'); cd.open = true; cd.appendChild(el('summary', {}, 'Barve (uporabljene na tej strani)'));
    scan();
    var list = Object.keys(usage).sort(function (a, c) { return usage[c] - usage[a]; }).slice(0, 18);
    var grid = el('div', { class: 'ly-c' });
    list.forEach(function (h) {
      var cell = el('div', { class: 'ly-cc' }), inp = el('input', { type: 'color', value: cfg.global.colors[h] || h }), rs = el('button', { type: 'button', title: 'Ponastavi' }, '↺');
      var cap = el('span', {}, h.toUpperCase() + ' <b>' + usage[h] + '×</b>');
      inp.addEventListener('input', function () { cfg.global.colors[h] = inp.value; save(); });
      rs.addEventListener('click', function () { delete cfg.global.colors[h]; inp.value = h; save(); });
      cell.appendChild(inp); cell.appendChild(cap); cell.appendChild(rs); grid.appendChild(cell);
    });
    cd.appendChild(grid); cd.appendChild(el('small', {}, 'Zamenja barvo povsod, kjer nastopa (besedilo, ozadja, obrobe, ikone), na vseh straneh. Seznam kaže barve trenutne strani.'));
    b.appendChild(cd);
    return b;
  }

  function panel() {
    if (P) return;
    var st = el('style', {}, '#ly{position:fixed;right:12px;bottom:12px;z-index:2147483000;width:min(360px,calc(100vw - 24px));max-height:82vh;overflow:auto;background:#fff;color:#1A1919;border:1px solid #cfcfcf;border-radius:16px;box-shadow:0 10px 40px rgba(0,0,0,.25);font:13px/1.35 system-ui,sans-serif}' +
      '#ly *{box-sizing:border-box;font-family:inherit!important}#ly header{position:sticky;top:0;background:#1A1919;color:#fff;padding:10px 14px;display:flex;justify-content:space-between;align-items:center;font-weight:800;border-radius:16px 16px 0 0;z-index:1}' +
      '#ly header button{background:none;border:0;color:#fff;font-size:18px;cursor:pointer}#ly .b{padding:10px 12px}#ly .tabs{display:flex;gap:6px;padding:8px 12px 0}#ly .tabs button{flex:1;font-weight:700;padding:6px;border-radius:999px;border:2px solid #1A1919;background:#fff;color:#1A1919;cursor:pointer;font-size:12px}#ly .tabs button.on{background:#1A1919;color:#fff}' +
      '#ly details{border:1px solid #e3e3e3;border-radius:10px;margin:0 0 6px;padding:0 10px}#ly summary{cursor:pointer;font-weight:700;padding:8px 0}' +
      '#ly .ly-r{display:grid;grid-template-columns:78px 1fr 52px 18px;gap:6px;align-items:center;margin:4px 0}#ly .ly-r input[type=number]{width:52px;padding:2px 4px;border:1px solid #bbb;border-radius:6px;font:inherit}#ly .ly-r input[type=range]{width:100%;accent-color:#e5007d}#ly .ly-r i{font-style:normal;color:#777;font-size:11px}' +
      '#ly .hide{display:flex;gap:6px;align-items:center;margin:6px 0 8px}#ly .ly-sel{width:100%;padding:6px;border:1px solid #bbb;border-radius:8px;font:inherit;margin:0 0 8px;background:#fff;color:#1A1919}#ly .ly-f{display:grid;grid-template-columns:70px 1fr;gap:6px;align-items:center;margin:6px 0 0}#ly .ly-f .ly-sel{margin:0}' +
      '#ly .ly-c{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:6px 0}#ly .ly-cc{display:grid;grid-template-columns:34px 1fr 22px;gap:6px;align-items:center;border:1px solid #eee;border-radius:8px;padding:4px}#ly .ly-cc input{width:34px;height:28px;padding:0;border:0;background:none;cursor:pointer}#ly .ly-cc span{font-size:11px;line-height:1.2}#ly .ly-cc b{color:#888;font-weight:600}#ly .ly-cc button{border:0;background:none;cursor:pointer;font-size:15px;color:#1A1919}' +
      '#ly.mini{width:auto;max-height:none;overflow:hidden}#ly.mini .b,#ly.mini .bt,#ly.mini .tabs{display:none}#ly.mini header{border-radius:16px;gap:14px}' +
      '#ly .bt{display:flex;flex-wrap:wrap;gap:6px;padding:10px 12px;border-top:1px solid #eee;position:sticky;bottom:0;background:#fff}#ly .bt button{flex:1 1 auto;font:inherit;font-weight:700;padding:7px 10px;border-radius:999px;border:2px solid #1A1919;background:#fff;color:#1A1919;cursor:pointer}#ly .bt button.p{background:#1A1919;color:#fff}' +
      '#ly small{color:#666;display:block;margin:0 0 8px}.ly-hl{outline:3px dashed #e5007d!important;outline-offset:-3px}');
    P = el('div', { id: 'ly' }); P.appendChild(st);
    var hd = el('header', {}, '<span>Urejanje · <span id="ly-m"></span></span>');
    var mn = el('button', { type: 'button', title: 'Skrči ploščo' }, '–'), x = el('button', { type: 'button', title: 'Zapri' }, '×'), bx = el('span', {}); bx.appendChild(mn); bx.appendChild(x); hd.appendChild(bx); P.appendChild(hd);
    function mini(on) { P.classList.toggle('mini', on); mn.textContent = on ? '+' : '–'; mn.title = on ? 'Razširi ploščo' : 'Skrči ploščo'; try { sessionStorage.setItem('xcbda-mini', on ? '1' : ''); } catch (e) { } }
    mn.addEventListener('click', function () { mini(!P.classList.contains('mini')); });
    var tabs = el('div', { class: 'tabs' }), t1 = el('button', { type: 'button', class: 'on' }, 'Ta stran'), t2 = el('button', { type: 'button' }, 'Globalno (vse strani)');
    tabs.appendChild(t1); tabs.appendChild(t2); P.appendChild(tabs);
    var holder = el('div'); P.appendChild(holder);
    function show(which) { holder.innerHTML = ''; rowsSync = []; holder.appendChild(which === 1 ? pageTab() : globalTab()); t1.className = which === 1 ? 'on' : ''; t2.className = which === 2 ? 'on' : ''; try { sessionStorage.setItem('xcbda-tab', which); } catch (e) { } }
    t1.addEventListener('click', function () { show(1); }); t2.addEventListener('click', function () { show(2); });
    var bt = el('div', { class: 'bt' });
    function btn(t, f, c) { var e = el('button', { type: 'button', class: c || '' }, t); e.addEventListener('click', f); bt.appendChild(e); }
    btn('Prenesi layout.json', function () { var a = el('a', { href: URL.createObjectURL(new Blob([JSON.stringify(cfg, null, 2)], { type: 'application/json' })), download: 'layout.json' }); document.body.appendChild(a); a.click(); a.remove(); }, 'p');
    btn('Kopiraj', function () { navigator.clipboard && navigator.clipboard.writeText(JSON.stringify(cfg)).then(function () { alert('Nastavitve so kopirane.'); }); });
    btn('Uvozi', function () { var t = prompt('Prilepite JSON nastavitev:'); if (!t) return; try { cfg = norm(JSON.parse(t)); save(); location.reload(); } catch (e) { alert('Neveljaven JSON.'); } });
    btn('Ponastavi', function () { if (confirm('Zavržem osnutek (vse strani) in vrnem objavljeno postavitev?')) { localStorage.removeItem(LS); location.reload(); } });
    P.appendChild(bt);
    x.addEventListener('click', function () { sessionStorage.removeItem(SS); location.href = location.pathname; });
    document.body.appendChild(P);
    var m = P.querySelector('#ly-m');
    function setM() { m.textContent = mode() === 'mobile' ? 'telefon' : 'namizje'; rowsSync.forEach(function (f) { f(); }); }
    show(sessionStorage.getItem('xcbda-tab') === '2' ? 2 : 1); setM(); addEventListener('resize', setM);
    if (sessionStorage.getItem('xcbda-mini') === '1') mini(true);
  }

  /* ---------- vhodi ---------- */
  document.addEventListener('keydown', function (e) { if (e.ctrlKey && e.shiftKey && (e.key === 'L' || e.key === 'l')) { e.preventDefault(); sessionStorage.setItem(SS, '1'); location.reload(); } });
  var taps = [];
  document.addEventListener('pointerup', function (e) {
    var t = e.target, l = t && t.closest ? t.closest('a') : null;
    var logo = (t && t.tagName === 'IMG' && /^AMIDAS/.test(t.alt || '')) || (l && l.querySelector('img[alt^="AMIDAS"]'));
    if (!logo) return;
    var n = Date.now(); taps = taps.filter(function (x) { return n - x < 4000; }); taps.push(n);
    if (taps.length >= 5) { sessionStorage.setItem(SS, '1'); location.reload(); }
  }, true);

  function go() { load().then(function () { window.addEventListener('load', function () { if (pc().lg.speed) css(); }); }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
