/* Havok Restoration brand site: motion, cursor, sound, locator, forms. */
(() => {
  const doc = document.documentElement;
  doc.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ---------- Sound: synthesized, no files to load ---------- */
  const SOUND_KEY = 'havok-sound';
  let soundOn = localStorage.getItem(SOUND_KEY) !== 'off';
  let ctx = null;
  const ac = () => {
    if (!ctx) {
      const C = window.AudioContext || window.webkitAudioContext;
      if (!C) return null;
      ctx = new C();
    }
    if (ctx.state === 'suspended') ctx.resume();
    return ctx;
  };
  const tone = (freq, dur, type = 'sine', gain = .08, slideTo) => {
    const a = ac(); if (!a) return;
    const t = a.currentTime;
    const o = a.createOscillator(); const g = a.createGain();
    o.type = type; o.frequency.setValueAtTime(freq, t);
    if (slideTo) o.frequency.exponentialRampToValueAtTime(slideTo, t + dur);
    g.gain.setValueAtTime(gain, t); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
    o.connect(g).connect(a.destination); o.start(t); o.stop(t + dur + .02);
  };
  const noise = (dur, gain = .05, from = 2400, to = 600) => {
    const a = ac(); if (!a) return;
    const t = a.currentTime;
    const buf = a.createBuffer(1, Math.floor(a.sampleRate * dur), a.sampleRate);
    const d = buf.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length);
    const src = a.createBufferSource(); src.buffer = buf;
    const f = a.createBiquadFilter(); f.type = 'bandpass'; f.Q.value = .8;
    f.frequency.setValueAtTime(from, t); f.frequency.exponentialRampToValueAtTime(to, t + dur);
    const g = a.createGain(); g.gain.setValueAtTime(gain, t); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
    src.connect(f).connect(g).connect(a.destination); src.start(t);
  };
  const sfx = {
    latch() { if (!soundOn) return; tone(95, .09, 'square', .045, 55); noise(.045, .06, 3200, 900); },
    swipe() { if (!soundOn) return; noise(.32, .035, 600, 4200); },
    routed() { if (!soundOn) return; tone(392, .5, 'sine', .07); setTimeout(() => tone(587, .7, 'sine', .06), 120); },
  };
  const soundBtn = document.querySelector('.sound-toggle');
  const paintSound = () => {
    if (!soundBtn) return;
    soundBtn.setAttribute('aria-pressed', String(soundOn));
    soundBtn.querySelector('.txt').textContent = soundOn ? 'Sound on' : 'Sound off';
  };
  paintSound();
  soundBtn?.addEventListener('click', () => {
    soundOn = !soundOn; localStorage.setItem(SOUND_KEY, soundOn ? 'on' : 'off'); paintSound();
    if (soundOn) sfx.latch();
  });
  document.addEventListener('click', (e) => {
    const el = e.target.closest('a, button');
    if (!el || el === soundBtn) return;
    const href = el.getAttribute('href') || '';
    if (el.tagName === 'A' && href.startsWith('/') && !href.startsWith('//') && !el.target) sfx.swipe();
    else sfx.latch();
  });

  /* ---------- Mobile nav ---------- */
  const menuBtn = document.querySelector('.menu-btn');
  const nav = document.querySelector('.nav');
  menuBtn?.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', String(open));
  });

  /* ---------- Entrance: panels lock into place ---------- */
  const reveals = [...document.querySelectorAll('[data-reveal]')];
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach((el) => el.classList.add('in'));
  } else {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        const el = en.target;
        const sibs = [...el.parentElement.children].filter((c) => c.hasAttribute('data-reveal'));
        const i = Math.max(0, sibs.indexOf(el));
        el.style.transitionDelay = `${Math.min(i, 6) * 70}ms`;
        el.classList.add('in');
        io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: .08 });
    reveals.forEach((el) => io.observe(el));
  }

  /* Hero headline: lines rise in */
  if (window.gsap && !reduce) {
    const lines = document.querySelectorAll('.hero h1 .line > span');
    if (lines.length) gsap.from(lines, { yPercent: 110, duration: .9, ease: 'expo.out', stagger: .08, delay: .1 });
  }

  /* ---------- Scan sweep: scroll-driven before/after reveal ---------- */
  const scans = [...document.querySelectorAll('.scan')];
  const setScan = () => {
    const vh = innerHeight;
    scans.forEach((s) => {
      const r = s.getBoundingClientRect();
      const prog = (vh - r.top) / (vh + r.height * .3);
      const p = Math.max(0, Math.min(1, (prog - .15) / .7));
      s.style.setProperty('--p', `${(p * 100).toFixed(2)}%`);
    });
  };
  if (scans.length) {
    if (reduce) scans.forEach((s) => s.style.setProperty('--p', '50%'));
    else {
      let ticking = false;
      const onScroll = () => { if (ticking) return; ticking = true; requestAnimationFrame(() => { setScan(); ticking = false; }); };
      addEventListener('scroll', onScroll, { passive: true });
      addEventListener('resize', onScroll);
      setScan();
      // Idle sweep on first paint so the hero shows the effect before any scroll.
      const hero = document.querySelector('.hero .scan');
      if (hero && scrollY < 20) {
        let t0 = null;
        const run = (t) => {
          if (scrollY > 20) return;
          if (t0 === null) t0 = t;
          const k = Math.min(1, (t - t0) / 2200);
          const e = 1 - Math.pow(1 - k, 3);
          hero.style.setProperty('--p', `${(e * 62).toFixed(2)}%`);
          if (k < 1) requestAnimationFrame(run);
        };
        setTimeout(() => requestAnimationFrame(run), 500);
      }
    }
  }

  /* ---------- 3D tilt ---------- */
  if (fine && !reduce) {
    document.querySelectorAll('.tilt').forEach((el) => {
      el.addEventListener('pointermove', (e) => {
        const r = el.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - .5;
        const y = (e.clientY - r.top) / r.height - .5;
        el.style.setProperty('--ry', `${(x * 8).toFixed(2)}deg`);
        el.style.setProperty('--rx', `${(-y * 8).toFixed(2)}deg`);
      });
      el.addEventListener('pointerleave', () => { el.style.setProperty('--rx', '0deg'); el.style.setProperty('--ry', '0deg'); });
    });
  }

  /* ---------- Radar cursor ---------- */
  if (fine && !reduce) {
    const c = document.createElement('div');
    c.className = 'cursor';
    c.innerHTML = '<div class="ring"></div><div class="cross"></div><div class="label"></div>';
    const dot = document.createElement('div'); dot.className = 'cursor-dot';
    document.body.append(c, dot);
    const label = c.querySelector('.label');
    let mx = -100, my = -100, x = -100, y = -100, vx = 0, vy = 0;
    addEventListener('pointermove', (e) => {
      mx = e.clientX; my = e.clientY;
      dot.style.transform = `translate3d(${mx}px, ${my}px, 0)`;
      c.classList.add('on'); dot.classList.add('on');
    }, { passive: true });
    document.addEventListener('pointerleave', () => { c.classList.remove('on'); dot.classList.remove('on'); });
    const loop = () => {
      // Spring: elastic lag behind the native pointer.
      vx = (vx + (mx - x) * .16) * .72;
      vy = (vy + (my - y) * .16) * .72;
      x += vx; y += vy;
      c.style.transform = `translate3d(${x}px, ${y}px, 0)`;
      requestAnimationFrame(loop);
    };
    requestAnimationFrame(loop);
    document.addEventListener('pointerover', (e) => {
      const t = e.target.closest('[data-cursor], a, button, input, select, textarea, label.consent');
      if (!t) { c.classList.remove('active'); return; }
      const text = t.getAttribute('data-cursor') || (t.matches('input, select, textarea, label.consent') ? '' : 'Open');
      label.textContent = text;
      label.style.display = text ? '' : 'none';
      c.classList.add('active');
    });
  }

  /* ---------- Location finder (ZIP routing) ---------- */
  let LOCS = [];
  try { LOCS = JSON.parse(document.getElementById('havok-locations')?.textContent || '[]'); } catch (e) { LOCS = []; }
  const routeZip = (zip) => {
    const z = parseInt(zip.slice(0, 3), 10);
    if (Number.isNaN(z)) return null;
    return LOCS.find((l) => l.zips.some(([a, b]) => z >= a && z <= b)) || null;
  };
  const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  document.querySelectorAll('[data-locator]').forEach((form) => {
    const out = form.parentElement.querySelector('.locator-result');
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const zip = (form.zip.value || '').replace(/\D/g, '').slice(0, 5);
      if (zip.length !== 5) { out.textContent = 'Enter a five-digit ZIP code.'; return; }
      const hit = routeZip(zip);
      if (hit) {
        const parts = [];
        if (hit.phone) parts.push('Call <a href="tel:+1' + hit.phone.replace(/\D/g, '') + '" data-cursor="Dispatch now">' + esc(hit.phone) + '</a>');
        if (hit.url) parts.push('<a href="' + esc(hit.url) + '" data-cursor="Go">visit the location site</a>');
        if (!parts.length) parts.push('<a href="/contact/" data-cursor="Contact">contact us</a> and we\u2019ll connect you');
        let tail = parts.join(' or ');
        tail = tail.replace(/^(<a [^>]*>)?([a-z])/, (m, tag, ch) => (tag || '') + ch.toUpperCase());
        out.innerHTML = 'ZIP ' + zip + ' is served by <strong>' + esc(hit.name) + '</strong>. ' + tail + '.';
        sfx.routed();
      } else {
        out.innerHTML = 'We don\u2019t have a Havok location serving ZIP ' + zip + ' yet. <a href="/contact/" data-cursor="Contact">Tell us where you are</a> and we\u2019ll point you to help.';
        sfx.latch();
      }
    });
  });

  /* ---------- Forms ---------- */
  document.querySelectorAll('form[data-form]').forEach((form) => {
    const status = form.querySelector('.form-status');
    const phone = form.querySelector('input[type="tel"]');
    const smsBoxes = [...form.querySelectorAll('input[data-sms]')];
    // A phone number is required only when the visitor asks for texts.
    const syncPhone = () => { if (phone && form.dataset.form === 'contact') phone.required = smsBoxes.some((b) => b.checked); };
    smsBoxes.forEach((b) => b.addEventListener('change', syncPhone));
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      syncPhone();
      if (!form.reportValidity()) return;
      const data = Object.fromEntries(new FormData(form).entries());
      data.page = location.pathname;
      data.submitted_at = new Date().toISOString();
      data.sms_consent_text = smsBoxes.filter((b) => b.checked).map((b) => b.closest('.consent').innerText.trim());
      const endpoint = form.getAttribute('action');
      const btn = form.querySelector('button[type="submit"]');
      btn.disabled = true;
      try {
        if (endpoint && endpoint !== '#') {
          const res = await fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) });
          if (!res.ok) throw new Error(String(res.status));
        } else {
          const body = Object.entries(data).map(([k, v]) => `${k}: ${Array.isArray(v) ? v.join(' | ') : v}`).join('\n');
          location.href = `mailto:${form.dataset.mailto}?subject=${encodeURIComponent(form.dataset.subject || 'Website message')}&body=${encodeURIComponent(body)}`;
        }
        status.className = 'form-status show';
        status.textContent = form.dataset.success || 'Thanks. We received your message.';
        sfx.routed();
        form.querySelectorAll('input:not([type=hidden]), textarea, select').forEach((i) => { if (i.type === 'checkbox') i.checked = false; else i.value = ''; });
      } catch (err) {
        status.className = 'form-status show err';
        status.textContent = 'That didn\u2019t send. Please call your local Havok line or email us directly.';
      } finally {
        btn.disabled = false;
      }
    });
  });

  /* Year */
  document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });
})();
