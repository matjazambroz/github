/* Amidas — gibanje (GSAP + ScrollTrigger) in obrazec. Brez JS je vsa vsebina vidna. */
(function () {
  'use strict';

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

  /* ---------- gibanje ---------- */
  if (!window.gsap || !window.ScrollTrigger) return;
  var gsap = window.gsap, ScrollTrigger = window.ScrollTrigger;
  gsap.registerPlugin(ScrollTrigger);

  var mm = gsap.matchMedia();

  mm.add('(prefers-reduced-motion: no-preference)', function () {
    var q = gsap.utils.selector(document);

    /* 1. Hero: naslov po vrsticah, oblački, pot */
    var tl = gsap.timeline({ defaults: { ease: 'power3.out' } });
    tl.from(q('.eyebrow'), { opacity: 0, y: 14, duration: .6 })
      .from(q('.line-in'), { yPercent: 110, duration: 1, stagger: .12 }, '-=.3')
      .from(q('.hero .lead, .cta-row, .note'), { opacity: 0, y: 20, duration: .7, stagger: .1 }, '-=.5')
      .from(q('.bubble'), { scale: 0, opacity: 0, rotation: -12, duration: .8, ease: 'back.out(1.8)', stagger: .09, transformOrigin: '50% 50%' }, 0.35);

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
    // ob drsenju se oblački razmaknejo (paralaksa)
    gsap.to(q('.hero-art'), { yPercent: -10, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: .6 } });
    q('.bubble').forEach(function (b, i) {
      gsap.to(b, { x: (i % 2 ? 1 : -1) * (14 + i * 4), ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: .8 } });
    });

    /* 2. Številke štejejo */
    q('.count').forEach(function (el) {
      var to = +el.dataset.to, o = { v: 0 };
      el.textContent = '0';
      gsap.to(o, { v: to, duration: 1.6, ease: 'power2.out', onUpdate: function () { el.textContent = Math.round(o.v); },
        scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
    });
    gsap.from(q('.fact'), { opacity: 0, y: 24, duration: .7, stagger: .1, ease: 'power2.out', scrollTrigger: { trigger: '.facts', start: 'top 90%', once: true } });

    /* 3. Razkritje blokov */
    gsap.utils.toArray('.sec-head, .who-col, .iso, .case, .partner, .about-grid > *, .contact-info, .quote, .fields li').forEach(function (el) {
      gsap.from(el, { opacity: 0, y: 36, duration: .9, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
    });
    gsap.utils.toArray('.svc').forEach(function (el) {
      gsap.from(el, { opacity: 0, y: 22, duration: .7, ease: 'power2.out', scrollTrigger: { trigger: el, start: 'top 92%', once: true } });
    });

    /* 4. Kakovost: pripeta sekcija, črta se riše, koraki se prižgejo (samo namizje) */
    var mmq = gsap.matchMedia();
    mmq.add('(min-width: 861px)', function () {
      var steps = q('.step');
      var line = document.querySelector('.steps-line');
      gsap.set(steps, { opacity: .22 });
      gsap.set(q('.step-n'), { backgroundColor: "#F4ECDD" });
      if (line) gsap.set(line, { scaleX: 0, transformOrigin: '0 50%' });
      var t = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: '.quality-pin', start: 'top 14%', end: '+=90%', scrub: .6, pin: true, anticipatePin: 1 } });
      steps.forEach(function (s, i) {
        t.to(s, { opacity: 1, duration: .3 }, i * 1)
          .to(s.querySelector('.step-n'), { backgroundColor: '#FBBC09', duration: .2 }, i * 1);
      });
      if (line) t.to(line, { scaleX: 1, duration: steps.length - .4 }, 0);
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
