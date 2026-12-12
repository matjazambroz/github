/* Amidas — gibanje (Web Animations API) in obrazec, brez knjižnic. Brez JS je vsa vsebina vidna. */
(function () {
  'use strict';

  /* ---------- tema: sledi sistemu, ročni preklop velja le za ta ogled (izbira se shrani v localStorage; brez nje velja sistem) ---------- */
  var themeBtns = Array.prototype.slice.call(document.querySelectorAll('.theme-btn'));
  if (themeBtns.length) {
    var root = document.documentElement, mqDark = window.matchMedia('(prefers-color-scheme: dark)');
    var isDark = function () { var t = root.getAttribute('data-theme'); return t ? t === 'dark' : mqDark.matches; };
    var sync = function () {
      themeBtns.forEach(function (tb) { tb.setAttribute('aria-pressed', String(isDark())); });
      document.querySelectorAll('meta[name="theme-color"]').forEach(function (m) { m.setAttribute('content', isDark() ? '#15122A' : '#FFFFFF'); });
    };
    var toggle = function () {
      root.classList.add('theme-anim');
      var next = isDark() ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('amidas-theme', next); } catch (e) {}
      sync();
      void root.offsetWidth; /* vsi prehodi so za hip izklopljeni, barve se zamenjajo takoj */
      requestAnimationFrame(function () { requestAnimationFrame(function () { root.classList.remove('theme-anim'); }); });
    };
    themeBtns.forEach(function (tb) { tb.addEventListener('click', toggle); });
    if (mqDark.addEventListener) mqDark.addEventListener('change', sync);
    sync();
  }

  /* ---------- jezik: izbira obiskovalca se shrani, da samodejna izbira jezika ne prepiše njegove odločitve ---------- */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[data-lang]');
    if (a) document.cookie = 'amidas-lang=' + a.getAttribute('data-lang') + '; path=/; max-age=31536000; SameSite=Lax' + (location.protocol === 'https:' ? '; Secure' : '');
  });

  /* spustni izbor jezika v glavi: zapre se ob kliku zunaj in z Escape */
  document.addEventListener('click', function (e) { document.querySelectorAll('.lang-dd[open]').forEach(function (d) { if (!d.contains(e.target)) d.removeAttribute('open'); }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') document.querySelectorAll('.lang-dd[open]').forEach(function (d) { d.removeAttribute('open'); }); });

  /* ---------- ilustracije podmenijev: naložimo posebej, ko je brskalnik prost ---------- */
  var artSlots = document.querySelectorAll('[data-art]');
  if (artSlots.length) {
    var loadArt = function () {
      var sc = document.createElement('script');
      sc.src = '/assets/menu-art.js';
      sc.onload = function () {
        artSlots.forEach(function (el) { var a = window.AMIDAS_ART && window.AMIDAS_ART[el.getAttribute('data-art')]; if (a) el.innerHTML = a; });
      };
      document.head.appendChild(sc);
    };
    if ('requestIdleCallback' in window) requestIdleCallback(loadArt, { timeout: 2500 }); else setTimeout(loadArt, 1500);
  }

  /* ---------- podmeniji: gumb odpre/zapre, Esc zapre, klik zunaj zapre ---------- */
  var subs = Array.prototype.slice.call(document.querySelectorAll('.has-sub'));
  var closeSubs = function (except) {
    subs.forEach(function (li) {
      if (li === except) return;
      li.classList.remove('open');
      li.classList.add('closed');
      var b = li.querySelector('.sub-btn'); if (b) b.setAttribute('aria-expanded', 'false');
    });
  };
  subs.forEach(function (li) {
    var b = li.querySelector('.sub-btn');
    b.addEventListener('click', function () {
      var open = !li.classList.contains('open');
      closeSubs(li);
      li.classList.toggle('open', open);
      li.classList.toggle('closed', !open);
      b.setAttribute('aria-expanded', String(open));
    });
    li.addEventListener('mouseenter', function () { li.classList.remove('closed'); });
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { closeSubs(null); } });
  document.addEventListener('click', function (e) { if (!e.target.closest('.has-sub')) closeSubs(null); });

  /* ---------- meni na telefonu ---------- */
  var burger = document.querySelector('.burger');
  var nav = document.getElementById('nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', String(open));
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) { nav.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); }
    });
  }


  /* ---------- filter člankov (zbirna stran Znanje): iskanje + področje ---------- */
  var flt = document.getElementById('artfilter');
  if (flt) {
    var list = document.getElementById('artlist');
    var items = list ? Array.prototype.slice.call(list.children) : [];
    var q = document.getElementById('artq');
    var cnt = document.getElementById('artcnt');
    var none = document.querySelector('.none');
    var chips = Array.prototype.slice.call(flt.querySelectorAll('.fchips button'));
    var cat = '';
    var run = function () {
      var term = (q.value || '').trim().toLowerCase(), n = 0;
      items.forEach(function (li) {
        var ok = (!cat || li.getAttribute('data-cat') === cat) && (!term || li.getAttribute('data-q').indexOf(term) > -1);
        li.hidden = !ok;
        if (ok) n++;
      });
      cnt.textContent = flt.getAttribute('data-shown').replace('{n}', n).replace('{m}', items.length);
      if (none) none.hidden = n > 0;
    };
    chips.forEach(function (b) {
      b.addEventListener('click', function () {
        cat = b.getAttribute('data-f');
        chips.forEach(function (c) { c.setAttribute('aria-pressed', String(c === b)); });
        run();
      });
    });
    q.addEventListener('input', run);
    var kp = (location.search.match(/[?&]k=([^&]+)/) || [])[1];
    if (kp) {
      try { kp = decodeURIComponent(kp.replace(/\+/g, ' ')); } catch (e) {}
      chips.forEach(function (b) { if (b.getAttribute('data-f') === kp) b.click(); });
    }
  }

  /* ---------- plavajoči gumb za ponudbo (telefon): viden, ko hero in obrazec nista v pogledu ---------- */
  var fab = document.querySelector('.fab');
  var heroCta = document.querySelector('.cta-row');
  var contactSec = document.querySelector('.contact');
  if (fab && heroCta && contactSec && 'IntersectionObserver' in window) {
    var seen = { hero: true, contact: false };
    var upd = function () { fab.classList.toggle('show', !seen.hero && !seen.contact && !seen.foot); };
    new IntersectionObserver(function (en) { seen.hero = en[0].isIntersecting; upd(); }).observe(heroCta);
    new IntersectionObserver(function (en) { seen.contact = en[0].isIntersecting; upd(); }, { rootMargin: '0px 0px -20% 0px' }).observe(contactSec);
    var foot = document.querySelector('.site-footer');
    if (foot) new IntersectionObserver(function (en) { seen.contact = seen.contact || false; seen.foot = en[0].isIntersecting; upd(); }).observe(foot);
  }

  /* ---------- obrazec ---------- */
  var form = document.getElementById('quote');
  if (form) {
    var msg = form.querySelector('.form-msg');
    var btn = form.querySelector('button[type="submit"]');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      msg.className = 'form-msg';
      if (!form.checkValidity()) {
        msg.textContent = form.dataset.req;
        msg.classList.add('err');
        form.reportValidity();
        return;
      }
      var label = btn.firstChild.textContent;
      btn.disabled = true;
      btn.firstChild.textContent = form.dataset.sending + ' ';
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function () { msg.textContent = form.dataset.ok; msg.classList.add('ok'); form.reset(); })
        .catch(function () { msg.textContent = form.dataset.err; msg.classList.add('err'); })
        .finally(function () { btn.disabled = false; btn.firstChild.textContent = label; });
    });
  }

  /* ---------- kazalo članka: na telefonu zaprto, na namizju sledi branju ---------- */
  var toc = document.querySelector('.toc');
  if (toc) {
    if (window.matchMedia('(max-width: 860px)').matches) toc.removeAttribute('open');
    var tlinks = [].slice.call(toc.querySelectorAll('a'));
    var heads = tlinks.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
    if ('IntersectionObserver' in window) {
      var cur = null;
      var spy = new IntersectionObserver(function (en) {
        en.forEach(function (e) { if (e.isIntersecting) cur = e.target; });
        if (!cur) return;
        tlinks.forEach(function (a, i) { if (heads[i] === cur) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      }, { rootMargin: '-15% 0px -70% 0px' });
      heads.forEach(function (h) { if (h) spy.observe(h); });
    }
  }

  /* ---------- pozdravi ob številki jezikov: izmenjujejo se, če gibanje ni zmanjšano ---------- */
  var hi = document.querySelector('.fact-hi');
  if (hi && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var words = hi.getAttribute('data-hi').split('|'), wi = 0;
    setInterval(function () {
      if (document.hidden) return;
      hi.classList.add('out');
      setTimeout(function () { wi = (wi + 1) % words.length; hi.textContent = words[wi]; hi.classList.remove('out'); }, 260);
    }, 2400);
  }

  /* ---------- noga: razdelka Storitve in Področja sta na telefonu zloženi, drugje vedno odprta ---------- */
  var folds = document.querySelectorAll('.foot-fold');
  if (folds.length && window.matchMedia) {
    var fmq = window.matchMedia('(max-width: 560px)');
    var fsync = function () { folds.forEach(function (d) { d.open = !fmq.matches; }); };
    fsync();
    if (fmq.addEventListener) fmq.addEventListener('change', fsync);
    folds.forEach(function (d) { d.addEventListener('toggle', function () { if (!fmq.matches && !d.open) d.open = true; }); });
  }

  /* ---------- service worker: samo za stran »Ni povezave« in stran za napako strežnika ---------- */
  if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) {
    window.addEventListener('load', function () { navigator.serviceWorker.register('/sw.js').catch(function () {}); });
  }

  /* ---------- gibanje: Web Animations API + IntersectionObserver, brez knjižnic ---------- */
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !Element.prototype.animate || !('IntersectionObserver' in window)) return;

  var qa = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var one = function (s) { return document.querySelector(s); };
  var clamp = function (x) { return x < 0 ? 0 : x > 1 ? 1 : x; };
  var raf = window.requestAnimationFrame.bind(window);
  var E = { p2: 'cubic-bezier(.25,.46,.45,.94)', p3: 'cubic-bezier(.215,.61,.355,1)', back: 'cubic-bezier(.34,1.56,.64,1)', sine: 'cubic-bezier(.37,0,.63,1)', io: 'cubic-bezier(.45,0,.55,1)' };
  var F = { p2: function (t) { return 1 - (1 - t) * (1 - t); }, io: function (t) { return .5 - .5 * Math.cos(Math.PI * t); } };

  /* tween: preprosto štetje po času (številke, povezava med koraki) */
  function tween(ms, fn, ef, delay) {
    var t0 = null;
    (function step(now) {
      if (t0 === null) t0 = now + (delay || 0);
      var k = (now - t0) / ms;
      if (k < 0) { raf(step); return; }
      if (k >= 1) { fn(1); return; }
      fn(ef ? ef(k) : k); raf(step);
    })(performance.now());
  }

  /* drsenje: en poslušalec za vse stvari, ki sledijo drsenju */
  var scrollers = [], pend = false;
  var onScroll = function (fn) { scrollers.push(fn); };
  var onScrollLate = onScroll;
  var offScroll = function (fn) { scrollers = scrollers.filter(function (f) { return f !== fn; }); };
  var req = function () { if (!pend) { pend = true; raf(function () { pend = false; scrollers.forEach(function (f) { f(); }); }); } };

  /* glava: zmanjšanje in senca ob drsenju, skrije se pri drsenju navzdol, vrne pri drsenju navzgor */
  (function () {
    var hd = document.querySelector('.site-header');
    if (!hd) return;
    var last = window.pageYOffset || 0;
    onScroll(function () {
      var y = window.pageYOffset || 0, nav = document.querySelector('.nav.open, .burger[aria-expanded="true"]');
      hd.classList.toggle('is-scrolled', y > 24);
      if (nav || y < 160 || Math.abs(y - last) < 8) { if (nav || y < 160) hd.classList.remove('hdr-hide'); last = y; return; }
      hd.classList.toggle('hdr-hide', y > last);
      last = y;
    });
  })();
  window.addEventListener('scroll', req, { passive: true });
  window.addEventListener('resize', req);
  window.addEventListener('load', req);

  /* počasna povezava: če se skripta izvede, ko je stran že prikazana, vsebine, ki je že v pogledu, ne skrijemo in ne animiramo znova (brez utripanja) */
  var late = performance.now() > 1200;
  var seen = function (el) { var r = el.getBoundingClientRect(); return late && r.height > 0 && r.top < window.innerHeight && r.bottom > 0; };

  /* view: sproži enkrat, ko element vstopi v pogled (ali je že nad njim); sprožitve v istem trenutku dobijo zaporedno številko.
     IntersectionObserver ne sporoči elementa, ki ga hitro drsenje (tipka End, sidro, močan zamah) preskoči iz »pod pogledom« naravnost v »nad pogledom«,
     zato ob velikem skoku preverimo vse čakajoče elemente sami. */
  var ios = {}, waiting = [];
  function fire(ws) {
    ws.sort(function (a, b) { return a.el.getBoundingClientRect().top - b.el.getBoundingClientRect().top; });
    ws.forEach(function (w, i) {
      var k = waiting.indexOf(w);
      if (k < 0) return;
      waiting.splice(k, 1);
      w.io.unobserve(w.el);
      w.cb(i);
    });
  }
  function view(el, margin, cb) {
    var io = ios[margin];
    if (!io) {
      io = ios[margin] = new IntersectionObserver(function (en) {
        var hits = en.filter(function (e) { return e.isIntersecting || (e.rootBounds && e.boundingClientRect.height > 0 && e.boundingClientRect.top < e.rootBounds.top); });
        fire(waiting.filter(function (w) { return w.io === io && hits.some(function (e) { return e.target === w.el; }); }));
      }, { rootMargin: margin });
    }
    waiting.push({ el: el, io: io, cb: cb });
    io.observe(el);
  }
  var lastY = window.pageYOffset;
  onScrollLate(function () {
    var y = window.pageYOffset, jump = Math.abs(y - lastY) > window.innerHeight * .6;
    lastY = y;
    if (!jump || !waiting.length) return;
    var vh = window.innerHeight;
    fire(waiting.filter(function (w) { var r = w.el.getBoundingClientRect(); return r.height > 0 && r.top < vh * .92; }));
  });
  /* hold: pokaže začetno stanje, do sprožitve; po koncu se vrne na naravni slog elementa */
  function hold(el, a, b, d, e, delay) {
    var an = el.animate([a, b], { duration: d, delay: delay || 0, easing: e || 'linear', fill: 'both' });
    an.onfinish = function () { an.cancel(); };
    return an;
  }
  function arm(trigger, margin, anims, stagger) {
    if (seen(trigger)) { anims.forEach(function (a) { a.cancel(); }); return; }
    anims.forEach(function (a) { a.pause(); });
    view(trigger, margin, function (i) {
      anims.forEach(function (a) {
        a.effect.updateTiming({ delay: a.effect.getTiming().delay + i * (stagger || 0) });
        a.play();
      });
    });
  }
  var up = function (y) { return { opacity: 0, transform: 'translateY(' + y + 'px)' }; };
  var rest = { opacity: 1, transform: 'none' };
  /* razkritje posameznega elementa */
  function reveal(sel, y, d, e, margin, stagger) {
    qa(sel).forEach(function (el) {
      if (el._rv) return;
      el._rv = 1;
      arm(el, margin, [hold(el, up(y), rest, d, e)], stagger);
    });
  }
  /* skupina elementov, ki vstopa po vrsti, ko je viden njihov skupni element */
  function group(els, trigger, y, d, e, step, margin) {
    if (!els.length || !trigger) return;
    arm(trigger, margin, els.map(function (el, j) { return hold(el, up(y), rest, d, e, j * step); }));
  }
  /* številka šteje do vrednosti */
  function count(el, to, suf, ms, margin) {
    if (seen(el)) return;
    el.textContent = '0' + suf;
    view(el, margin, function () { tween(ms, function (k) { el.textContent = Math.round(to * k) + suf; }, F.p2); });
  }
  /* ilustracija se nariše: črte, nato se barvne ploskve pomaknejo na mesto */
  function draw(svg, margin) {
    var inks = qa('.ink', svg), tints = qa('.tint', svg);
    if (!inks.length) return;
    var an = [], endInk = 1100 + (inks.length - 1) * 50;
    inks.forEach(function (p, i) {
      p.style.strokeDasharray = 1;
      an.push(p.animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: 1100, delay: i * 50, easing: E.p2, fill: 'both' }));
    });
    tints.forEach(function (t) {
      var m = /translate\(\s*(-?[\d.]+)[\s,]+(-?[\d.]+)/.exec(t.getAttribute('transform') || ''), x = m ? +m[1] : 0, y = m ? +m[2] : 0;
      an.push(t.animate([{ opacity: 0, transform: 'translate(' + (x - 6) + 'px,' + (y - 6) + 'px)' }, { opacity: 1, transform: 'translate(' + x + 'px,' + y + 'px)' }], { duration: 500, delay: endInk - 500, easing: E.back, fill: 'both' }));
    });
    an.forEach(function (a) { a.onfinish = function () { a.cancel(); }; });
    arm(svg, margin, an);
  }
  var m10 = '0px 0px -10% 0px', m8 = '0px 0px -8% 0px', m12 = '0px 0px -12% 0px';

  /* ---------- podstrani ---------- */
  if (document.body.classList.contains('subpage')) {
    /* glava (drobtinice, naslov po besedah, uvod, dejstva, gumbi) animira CSS ob prvem izrisu */
    /* ilustracije: narišejo se, glava ilustracija pa nato rahlo lebdi */
    qa('.ph-art .spot, .ph-art .globe, .ph-art .plane, .ph-art .seal, .la .spot, .la .globe, .la .plane, .la .seal').forEach(function (s) { draw(s, '0px 0px -10% 0px'); });
    var pa = one('.ph-art');
    if (pa) pa.animate([{ translate: '0 0', rotate: '0deg' }, { translate: '0 -8px', rotate: '-1.2deg' }], { duration: 3200, delay: 1500, easing: E.sine, direction: 'alternate', iterations: Infinity });

    /* številke štejejo */
    qa('.stats dd').forEach(function (el) {
      var m = el.textContent.match(/^(\d[\d.]*)(.*)$/);
      if (m) count(el, parseFloat(m[1]), m[2], 1500, '0px 0px -8% 0px');
    });
    var st = one('.stats');
    if (st) group(qa('.stats > div'), st, 22, 700, E.p2, 100, '0px 0px -8% 0px');

    /* razdelki: odstavki in bloki se razkrijejo; vrstice vstopajo po vrsti */
    reveal('.ps-t h2, .ps-b > p, .ps-b > h2, .ps-b > h3, .ps-b > .act, .ps-b > .tbl, .ps-b > .mv, .ps-b > .flt, .ps-b > .stats, .bq-fig, .cta-band > *, .pager', 28, 850, E.p3, m10);
    ['.rows > li', '.lrows li', '.faq details', '.tl > li', '.checks li', '.lang-list li'].forEach(function (sel) { reveal(sel, 26, 700, E.p2, m8, 80); });
    /* številke vrstic se prižgejo */
    qa('.rn, .ln').forEach(function (el) {
      var an = el.animate({ color: ['transparent', getComputedStyle(el).color] }, { duration: 600, fill: 'backwards' });
      arm(el, m10, [an]);
    });
    /* članki: tanek pokazatelj branja */
    var bar = one('.read-bar'), main = document.getElementById('main');
    if (bar && main) {
      onScroll(function () {
        var top = main.getBoundingClientRect().top + window.pageYOffset, len = main.offsetHeight - window.innerHeight;
        bar.style.transform = 'scaleX(' + (len > 0 ? clamp((window.pageYOffset - top) / len) : 0) + ')';
      });
      req();
    }
    return;
  }

  /* ---------- domača stran ---------- */

  /* 1. Hero: uvodno gibanje (naslov po vrsticah, uvod, oblački, črta) animira CSS ob prvem izrisu */
  /* oblački lebdijo, rahlo sledijo miški; pozdravi se spremenijo v zahvale (namizje: samo po času, telefon: ob drsenju) */
  var route = one('.route'), hero = one('.hero-art-wrap'), bubs = qa('.bubble');
  if (hero && bubs.length) {
    var bt = bubs.map(function (b) { return { b: b, t1: b.querySelector('.bt1'), t2: b.querySelector('.bt2') }; });
    var N = bubs.length, TOT = (N - 1) * .55 + .85, T0 = performance.now(), last = -1;
    var deskMq = window.matchMedia('(min-width: 1001px)');
    var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    var mxs = bubs.map(function () { return 0; }), txs = bubs.map(function () { return 0; });
    var swapApply = function (p) {
      var tt = p * TOT;
      bt.forEach(function (o, i) {
        var at = i * .55, a = clamp((tt - at) / .5), a2 = clamp((tt - at - .35) / .5), sc = clamp((tt - at - .25) / .5);
        if (o.t1) { o.t1.style.opacity = 1 - a; o.t1.style.translate = '0 ' + (-14 * a).toFixed(2) + 'px'; }
        if (o.t2) { o.t2.style.opacity = a2; o.t2.style.translate = '0 ' + (14 * (1 - a2)).toFixed(2) + 'px'; }
        o.b.style.scale = (1 + .07 * (1 - Math.abs(2 * sc - 1))).toFixed(4);
      });
      if (route) route.style.opacity = 1 - .75 * clamp(tt);
    };
    var frame = function (now) {
      var s = (now - T0) / 1000, p;
      bt.forEach(function (o, i) {
        var d = s - 1.4 - i * .1, y = 0, r = 0;
        if (d > 0) { var k = (1 - Math.cos(Math.PI * d / (2.6 + i * .35))) / 2; y = (i % 2 ? -1 : 1) * (6 + (i % 3) * 3) * k; r = (i % 2 ? 1 : -1) * 1.5 * k; }
        mxs[i] += (txs[i] - mxs[i]) * .08;
        o.b.style.translate = mxs[i].toFixed(2) + 'px ' + y.toFixed(2) + 'px';
        o.b.style.rotate = r.toFixed(2) + 'deg';
      });
      if (deskMq.matches) p = clamp((s - 3.2) / (TOT / 1.5));
      else { var rc = hero.getBoundingClientRect(), vh = window.innerHeight; p = clamp((.75 * vh - rc.top) / (.4 * vh + rc.height)); }
      if (p !== last) { last = p; swapApply(p); }
    };
    var running = false;
    var loop = function (now) { if (!running) return; frame(now); raf(loop); };
    new IntersectionObserver(function (en) {
      var v = en[0].isIntersecting;
      if (v && !running) { running = true; raf(loop); } else if (!v && running) { running = false; raf(frame); }
    }).observe(hero);
    if (fine) {
      hero.addEventListener('mousemove', function (e) {
        var r = hero.getBoundingClientRect(), nx = (e.clientX - r.left) / r.width - .5;
        txs.forEach(function (_, i) { txs[i] = nx * (i % 3 + 1) * 5 * (i % 2 ? -1 : 1); });
      });
      hero.addEventListener('mouseleave', function () { txs.forEach(function (_, i) { txs[i] = 0; }); });
    }
  }

  /* 2. Številke štejejo, dejstva vstopajo */
  qa('.count').forEach(function (el) { count(el, +el.dataset.to, '', 1600, m10); });
  group(qa('.fact'), one('.facts'), 24, 700, E.p2, 100, m10);

  /* ilustracije se narišejo ob vstopu v pogled */
  qa('.spot, .globe, .plane, .seal').filter(function (s) { return !s.closest('.site-header, .sub'); }).forEach(function (s) { draw(s, m12); });

  /* 3. Razkritje blokov */
  reveal('.sec-head, .who-col, .iso, .case, .partner, .about-grid > *, .contact-info, .quote, .fields li', 36, 900, E.p3, m12);
  reveal('.svc-f, .svc-c, .proof-badges, .proof-text', 22, 700, E.p2, m8);

  /* 4. Kakovost: na namizju se sekcija pripne, črta se riše, koraki se prižgejo; na telefonu se povezava nariše navzdol */
  var pin = one('.quality-pin'), qMq = window.matchMedia('(max-width: 860px)'), qOff = null;
  var setupQuality = function () {
    if (qOff) { qOff(); qOff = null; }
    if (!pin) return;
    var steps = qa('.step'), line = one('.steps-line'), n = steps.length;
    var nums = steps.map(function (s) { return s.querySelector('.step-n'); });
    if (qMq.matches) {
      steps.forEach(function (s, i) {
        if (seen(s)) { s.style.setProperty('--ln', 1); if (nums[i]) nums[i].classList.add('lit'); return; }
        var deco = qa('.step-n, .spot-wrap', s);
        s.style.setProperty('--ln', 0);
        var an = deco.map(function (d) { return d.animate([{ opacity: .5 }, { opacity: 1 }], { duration: 350, easing: E.p2, fill: 'both' }); });
        an.forEach(function (a) { a.onfinish = function () { a.cancel(); }; });
        arm(s, '0px 0px -22% 0px', an);
        view(s, '0px 0px -22% 0px', function () {
          if (nums[i]) nums[i].classList.add('lit');
          tween(600, function (k) { s.style.setProperty('--ln', k); }, F.io, 100);
          an.forEach(function (a) { a.play(); });
        });
      });
      return;
    }
    var wrap = document.createElement('div');
    wrap.className = 'pin-spacer';
    pin.parentNode.insertBefore(wrap, pin);
    wrap.appendChild(pin);
    var tooTall = false, TOTQ = n - .4;
    var size = function () {
      var vh = window.innerHeight;
      tooTall = pin.offsetHeight > vh * .9;
      wrap.style.height = tooTall ? '' : Math.round(pin.offsetHeight + .9 * vh) + 'px';
      pin.style.position = tooTall ? '' : 'sticky';
      pin.style.top = tooTall ? '' : '14vh';
    };
    var paint = function (p) {
      var tt = p * TOTQ;
      steps.forEach(function (s, i) { s.style.opacity = (.88 + .12 * clamp((tt - i) / .3)).toFixed(3); if (nums[i]) nums[i].classList.toggle('lit', tt >= i + .1); });
      if (line) { line.style.transformOrigin = '0 50%'; line.style.transform = 'scaleX(' + p.toFixed(4) + ')'; }
    };
    var upd = function () {
      var vh = window.innerHeight;
      if (tooTall) { paint(1); return; }
      paint(clamp((.14 * vh - wrap.getBoundingClientRect().top) / (.9 * vh)));
    };
    var onResize = function () { size(); upd(); };
    size(); upd();
    onScroll(upd);
    window.addEventListener('resize', onResize);
    qOff = function () {
      offScroll(upd);
      window.removeEventListener('resize', onResize);
      wrap.parentNode.insertBefore(pin, wrap); wrap.remove();
      pin.style.position = ''; pin.style.top = '';
      steps.forEach(function (s, i) { s.style.opacity = ''; if (nums[i]) nums[i].classList.remove('lit'); });
      if (line) line.style.transform = '';
    };
  };
  setupQuality();
  if (qMq.addEventListener) qMq.addEventListener('change', setupQuality);

  /* 5. Jeziki: dva pasova v nasprotni smeri glede na drsenje */
  var ribbon = one('.ribbon'), tracks = qa('.ribbon-track');
  if (ribbon && tracks.length) {
    onScroll(function () {
      var rc = ribbon.getBoundingClientRect(), vh = window.innerHeight, p = clamp((vh - rc.top) / (vh + rc.height));
      tracks.forEach(function (tk, i) {
        var dist = tk.scrollWidth / 2, x = i % 2 === 0 ? -dist * .6 * p : -dist + dist * .6 * p;
        tk.style.transform = 'translate3d(' + x.toFixed(1) + 'px,0,0)';
      });
    });
    req();
  }
})();

/* Kronologija: aktiven je element, ki je najbližje sredini zaslona */
(function () {
  var items = document.querySelectorAll('.tl > li');
  if (!items.length) return;
  var sec = items[0].closest('.ps'); if (sec) sec.classList.add('ps-tl');
  var ticking = false;
  function upd() {
    ticking = false;
    var mid = window.innerHeight * 0.5, best = null, bd = 1e9;
    items.forEach(function (li) {
      var r = li.getBoundingClientRect(), d = Math.abs((r.top + r.bottom) / 2 - mid);
      if (r.bottom > 0 && r.top < window.innerHeight && d < bd) { bd = d; best = li; }
    });
    items.forEach(function (li) { li.classList.toggle('is-active', li === best); });
    if (best && sec) sec.style.setProperty('--bgh', getComputedStyle(best).getPropertyValue('--h').trim());
  }
  function req() { if (!ticking) { ticking = true; requestAnimationFrame(upd); } }
  window.addEventListener('scroll', req, { passive: true });
  window.addEventListener('resize', req);
  upd();
})();
