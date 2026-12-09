/* Amidas — gibanje (GSAP + ScrollTrigger) in obrazec. Brez JS je vsa vsebina vidna. */
(function () {
  'use strict';

  /* ---------- tema: sledi sistemu, ročni preklop velja le za ta ogled (izbira se shrani v localStorage; brez nje velja sistem) ---------- */
  var themeBtn = document.querySelector('.theme-btn');
  if (themeBtn) {
    var root = document.documentElement, mqDark = window.matchMedia('(prefers-color-scheme: dark)');
    var isDark = function () { var t = root.getAttribute('data-theme'); return t ? t === 'dark' : mqDark.matches; };
    var sync = function () {
      themeBtn.setAttribute('aria-pressed', String(isDark()));
      document.querySelectorAll('meta[name="theme-color"]').forEach(function (m) { m.setAttribute('content', isDark() ? '#15122A' : '#FFFFFF'); });
    };
    themeBtn.addEventListener('click', function () {
      root.classList.add('theme-anim');
      var next = isDark() ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('amidas-theme', next); } catch (e) {}
      sync();
      setTimeout(function () { root.classList.remove('theme-anim'); }, 400);
    });
    if (mqDark.addEventListener) mqDark.addEventListener('change', sync);
    sync();
  }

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

  /* ---------- gibanje ---------- */
  if (!window.gsap || !window.ScrollTrigger) return;
  var gsap = window.gsap, ScrollTrigger = window.ScrollTrigger;
  gsap.registerPlugin(ScrollTrigger);

  var mm = gsap.matchMedia();

  /* ---------- podstrani: glava, številke, ilustracije, razkritje vrstic ---------- */
  if (document.body.classList.contains('subpage')) {
    mm.add('(prefers-reduced-motion: no-preference)', function () {
      var qs = gsap.utils.selector(document);
      var draw = function (svg) {
        var inks = svg.querySelectorAll('.ink'), tints = Array.prototype.slice.call(svg.querySelectorAll('.tint'));
        if (!inks.length) return;
        gsap.set(inks, { strokeDasharray: 1, strokeDashoffset: 1 });
        var home = tints.map(function (t) { return { x: +gsap.getProperty(t, 'x'), y: +gsap.getProperty(t, 'y') }; });
        tints.forEach(function (t, i) { gsap.set(t, { opacity: 0, x: home[i].x - 6, y: home[i].y - 6 }); });
        var tl = gsap.timeline({ scrollTrigger: { trigger: svg, start: 'top 90%', once: true } });
        tl.to(inks, { strokeDashoffset: 0, duration: 1.1, ease: 'power2.out', stagger: .05 });
        tints.forEach(function (t, i) { tl.to(t, { opacity: 1, x: home[i].x, y: home[i].y, duration: .5, ease: 'back.out(2)' }, '-=.5'); });
      };

      /* glava: drobtinice, naslov po besedah, uvod, dejstva, gumbi */
      var h1 = document.querySelector('.ph h1');
      var intro = gsap.timeline({ defaults: { ease: 'power3.out' } });
      if (document.querySelector('.crumbs')) intro.from(qs('.crumbs'), { opacity: 0, y: 10, duration: .5 });
      if (h1 && !h1.children.length) {
        var words = h1.textContent.trim().split(/\s+/);
        h1.setAttribute('aria-label', h1.textContent.trim());
        h1.innerHTML = words.map(function (w) { return '<span class="w-mask" aria-hidden="true"><span class="w-in">' + w + '</span></span>'; }).join(' ');
        intro.from(qs('.w-in'), { yPercent: 115, duration: .9, stagger: .06 }, '-=.2');
      } else if (h1) { intro.from(h1, { opacity: 0, y: 24, duration: .8 }, '-=.2'); }
      if (document.querySelector('.ph-lead, .ph-facts, .ph .cta-row')) intro.from(qs('.ph-lead, .ph-facts, .ph .cta-row'), { opacity: 0, y: 18, duration: .7, stagger: .1 }, '-=.5');

      /* ilustracije: narišejo se, glava ilustracija pa nato rahlo lebdi */
      gsap.utils.toArray('.ph-art .spot, .ph-art .globe, .ph-art .plane, .ph-art .seal, .la .spot, .la .globe, .la .plane, .la .seal').forEach(draw);
      var pa = document.querySelector('.ph-art');
      if (pa) gsap.to(pa, { y: -8, rotation: -1.2, duration: 3.2, ease: 'sine.inOut', yoyo: true, repeat: -1, delay: 1.5 });

      /* številke štejejo */
      qs('.stats dd').forEach(function (el) {
        var m = el.textContent.match(/^(\d[\d.]*)(.*)$/);
        if (!m) return;
        var to = parseFloat(m[1]), suf = m[2], o = { v: 0 };
        el.textContent = '0' + suf;
        gsap.to(o, { v: to, duration: 1.5, ease: 'power2.out', onUpdate: function () { el.textContent = Math.round(o.v) + suf; },
          scrollTrigger: { trigger: el, start: 'top 92%', once: true } });
      });
      if (document.querySelector('.stats')) gsap.from(qs('.stats > div'), { opacity: 0, y: 22, duration: .7, stagger: .1, ease: 'power2.out', scrollTrigger: { trigger: '.stats', start: 'top 92%', once: true } });

      /* razdelki: naslov zdrsne, odstavki in bloki se razkrijejo */
      gsap.utils.toArray('.ps-t h2, .ps-b > p, .ps-b > h2, .ps-b > h3, .ps-b > .act, .ps-b > .tbl, .ps-b > .mv, .ps-b > .flt, .ps-b > .stats, .bq-fig, .cta-band > *, .pager').forEach(function (el) {
        gsap.from(el, { opacity: 0, y: 28, duration: .85, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
      });
      /* vrstice (kartice, povezave, vprašanja, časovnica, kljukice) vstopajo po vrsti */
      ['.rows > li', '.lrows li', '.faq details', '.tl > li', '.checks li', '.lang-list li'].forEach(function (sel) {
        var els = qs(sel);
        if (!els.length) return;
        gsap.set(els, { opacity: 0, y: 26 });
        ScrollTrigger.batch(els, { start: 'top 92%', once: true,
          onEnter: function (b) { gsap.to(b, { opacity: 1, y: 0, duration: .7, ease: 'power2.out', stagger: .08, overwrite: true }); } });
      });
      /* številke vrstic se prižgejo */
      qs('.rn, .ln').forEach(function (el) {
        gsap.from(el, { color: 'transparent', duration: .6, scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
      });
      /* članki: tanek pokazatelj branja */
      var bar = document.querySelector('.read-bar');
      if (bar) gsap.fromTo(bar, { scaleX: 0 }, { scaleX: 1, ease: 'none', transformOrigin: '0 50%', scrollTrigger: { trigger: '#main', start: 'top top', end: 'bottom bottom', scrub: .3 } });
      /* filter: po spremembi se seznam ne sme skriti */
      var fl = document.getElementById('artfilter');
      if (fl) fl.addEventListener('input', function () { gsap.set('#artlist li', { opacity: 1, y: 0 }); });
      if (fl) fl.addEventListener('click', function () { gsap.set('#artlist li', { opacity: 1, y: 0 }); });
      window.addEventListener('load', function () { ScrollTrigger.refresh(); });
    });
    return;
  }

  mm.add('(prefers-reduced-motion: no-preference)', function () {
    var q = gsap.utils.selector(document);

    /* 1. Hero: naslov po vrsticah, oblački, pot */
    var tl = gsap.timeline({ defaults: { ease: 'power3.out' } });
    tl.from(q('.eyebrow'), { opacity: 0, y: 14, duration: .6 })
      .from(q('.line-in'), { yPercent: 110, duration: 1, stagger: .12 }, '-=.3')
      .from(q('.hero .lead, .cta-row, .note'), { opacity: 0, y: 20, duration: .7, stagger: .1 }, '-=.5')
      .from(q('.bubble'), { scale: 0, opacity: 0, rotation: -12, duration: .8, ease: 'back.out(1.8)', stagger: .09, transformOrigin: '50% 50%' }, 0.35);

    gsap.from(q('.scribble'), { scaleX: 0, transformOrigin: '0% 50%', duration: .9, delay: 1.2, ease: 'power2.out' });
    gsap.from(q('.hero-trust'), { opacity: 0, y: 16, duration: .7, delay: 1.3, ease: 'power2.out' });

    var route = document.querySelector('.route');
    if (route) {
      var len = route.getTotalLength ? route.getTotalLength() : 0;
      if (len) {
        // črtkana pot: skrijemo z maskirnim "draw" trikom prek clip (dasharray je že črtkan, zato rišemo z opacity)
        gsap.fromTo(route, { opacity: 0 }, { opacity: 1, duration: 1.2, delay: 1.1 });
      }
    }

    // lebdenje oblačkov
    q('.bubble').forEach(function (b, i) {
      gsap.to(b, { y: (i % 2 ? -1 : 1) * (6 + (i % 3) * 3), rotation: (i % 2 ? 1 : -1) * 1.5, duration: 2.6 + i * .35, ease: 'sine.inOut', repeat: -1, yoyo: true, delay: 1.4 + i * .1 });
    });
    /* rahel odziv oblačkov na miško (samo kazalec z natančnim premikanjem) */
    if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
      var artWrap = document.querySelector('.hero-art-wrap');
      var bs = q('.bubble').map(function (b, i) { return { to: gsap.quickTo(b, 'x', { duration: .8, ease: 'power3.out' }), k: (i % 3 + 1) * 5 }; });
      if (artWrap) {
        artWrap.addEventListener('mousemove', function (e) {
          var r = artWrap.getBoundingClientRect(), nx = (e.clientX - r.left) / r.width - .5;
          bs.forEach(function (o, i) { o.to(nx * o.k * (i % 2 ? -1 : 1)); });
        });
        artWrap.addEventListener('mouseleave', function () { bs.forEach(function (o) { o.to(0); }); });
      }
    }
    /* Hero: pozdravi se ob drsenju spremenijo v zahvale (pripeto na namizju) */
    var swap = function (scrollTrigger) {
      var t = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: scrollTrigger });
      q('.bubble').forEach(function (b, i) {
        var at = i * 0.55;
        t.to(b.querySelector('.bt1'), { opacity: 0, y: -14, duration: .5 }, at)
          .fromTo(b.querySelector('.bt2'), { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: .5 }, at + .35)
          .fromTo(b, { scale: 1 }, { scale: 1.07, duration: .25, yoyo: true, repeat: 1, transformOrigin: '50% 50%' }, at + .25);
      });
      t.to(q('.route'), { opacity: .25, duration: 1 }, 0);
      return t;
    };
    var heroMq = gsap.matchMedia();
    heroMq.add('(min-width: 1001px)', function () {
      // namizje: brez pripenjanja; pozdravi se sami spremenijo v zahvale po uvodni animaciji
      var t = swap(null);
      t.pause(0).timeScale(1.5);
      gsap.delayedCall(3.2, function () { t.play(); });
    });
    heroMq.add('(max-width: 1000px)', function () {
      swap({ trigger: '.hero-art-wrap', start: 'top 75%', end: 'bottom 35%', scrub: .6 });
    });

    /* 2. Številke štejejo */
    q('.count').forEach(function (el) {
      var to = +el.dataset.to, o = { v: 0 };
      el.textContent = '0';
      gsap.to(o, { v: to, duration: 1.6, ease: 'power2.out', onUpdate: function () { el.textContent = Math.round(o.v); },
        scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
    });
    gsap.from(q('.fact'), { opacity: 0, y: 24, duration: .7, stagger: .1, ease: 'power2.out', scrollTrigger: { trigger: '.facts', start: 'top 90%', once: true } });

    /* Ilustracije se narišejo ob vstopu v pogled */
    gsap.utils.toArray('.spot, .globe, .plane, .seal').filter(function (svg) { return !svg.closest('.site-header, .sub'); }).forEach(function (svg) {
      var inks = svg.querySelectorAll('.ink'), tints = Array.prototype.slice.call(svg.querySelectorAll('.tint'));
      gsap.set(inks, { strokeDasharray: 1, strokeDashoffset: 1 });
      var home = tints.map(function (t) { return { x: +gsap.getProperty(t, 'x'), y: +gsap.getProperty(t, 'y') }; });
      tints.forEach(function (t, i) { gsap.set(t, { opacity: 0, x: home[i].x - 6, y: home[i].y - 6 }); });
      var tl = gsap.timeline({ scrollTrigger: { trigger: svg, start: 'top 88%', once: true } });
      tl.to(inks, { strokeDashoffset: 0, duration: 1.1, ease: 'power2.out', stagger: .05 });
      tints.forEach(function (t, i) {
        tl.to(t, { opacity: 1, x: home[i].x, y: home[i].y, duration: .5, ease: 'back.out(2)' }, '-=.5');
      });
    });

    /* 3. Razkritje blokov */
    gsap.utils.toArray('.sec-head, .who-col, .iso, .case, .partner, .about-grid > *, .contact-info, .quote, .fields li').forEach(function (el) {
      gsap.from(el, { opacity: 0, y: 36, duration: .9, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
    });
    gsap.utils.toArray('.svc-f, .svc-c, .proof-badges, .proof-text').forEach(function (el) {
      gsap.from(el, { opacity: 0, y: 22, duration: .7, ease: 'power2.out', scrollTrigger: { trigger: el, start: 'top 92%', once: true } });
    });

    /* 4. Kakovost: pripeta sekcija, črta se riše, koraki se prižgejo (samo namizje) */
    var mmq = gsap.matchMedia();
    mmq.add('(min-width: 861px)', function () {
      var steps = q('.step');
      var line = document.querySelector('.steps-line');
      gsap.set(steps, { opacity: .88 });
      if (line) gsap.set(line, { scaleX: 0, transformOrigin: '0 50%' });
      var t = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: '.quality-pin', start: 'top 14%', end: '+=90%', scrub: .6, pin: true, anticipatePin: 1 } });
      steps.forEach(function (s, i) {
        t.to(s, { opacity: 1, duration: .3 }, i * 1)
          .to(s.querySelector('.step-n'), { backgroundColor: '#FBBC09', duration: .2 }, i * 1);
      });
      if (line) t.to(line, { scaleX: 1, duration: steps.length - .4 }, 0);
    });

    /* Kakovost na telefonu: povezava med koraki se nariše navzdol, številka se prižge */
    mmq.add('(max-width: 860px)', function () {
      var st = q('.step');
      st.forEach(function (s) {
        var deco = s.querySelectorAll('.step-n, .spot-wrap');
        gsap.set(s, { '--ln': 0 });
        gsap.set(deco, { opacity: .5 });
        gsap.timeline({ scrollTrigger: { trigger: s, start: 'top 78%', once: true } })
          .to(deco, { opacity: 1, duration: .35, ease: 'power2.out' })
          .to(s.querySelector('.step-n'), { backgroundColor: '#FBBC09', duration: .25 }, 0)
          .to(s, { '--ln': 1, duration: .6, ease: 'power2.inOut' }, .1);
      });
    });

    /* 5. Jeziki: dva pasova v nasprotni smeri glede na drsenje */
    var tracks = q('.ribbon-track');
    tracks.forEach(function (tr, i) {
      var dir = i % 2 === 0 ? -1 : 1;
      var dist = tr.scrollWidth / 2;
      gsap.fromTo(tr, { x: dir === -1 ? 0 : -dist }, { x: dir === -1 ? -dist * .6 : -dist * .4, ease: 'none',
        scrollTrigger: { trigger: '.ribbon', start: 'top bottom', end: 'bottom top', scrub: .7 } });
    });

    return function () { mmq.revert(); };
  });

  // reduced motion ali brez matchMedia: vsebina je že vidna (CSS)
})();
