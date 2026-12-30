(() => {
  'use strict';

  const $ = (s, el = document) => el.querySelector(s);
  const root = document.documentElement;
  const calm = window.matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));

  /* ---------- theme ---------- */
  const modeBtn = $('#mode');
  const store = {
    get: k => { try { return localStorage.getItem(k); } catch { return null; } },
    set: (k, v) => { try { localStorage.setItem(k, v); } catch { /* private mode */ } },
  };
  const orb = $('#orb');
  function setTheme(t) {
    root.dataset.theme = t;
    modeBtn.textContent = t === 'dark' ? 'Light mode' : 'Dark mode';
    modeBtn.setAttribute('aria-pressed', t === 'dark');
    const next = t === 'dark' ? 'Switch to light mode' : 'Switch to dark mode';
    orb.setAttribute('aria-label', next);
    orb.title = next;
  }
  setTheme(store.get('nirasana-theme') || (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'));

  const otherTheme = () => (root.dataset.theme === 'dark' ? 'light' : 'dark');
  function chooseTheme(t) {
    setTheme(t);
    store.set('nirasana-theme', t);
  }
  /* the sun and moon: the section turns over by itself, so CSS does the work */
  orb.addEventListener('click', () => chooseTheme(otherTheme()));
  /* the top button: the new theme spreads softly out from it, where the browser can do that */
  modeBtn.addEventListener('click', () => {
    const t = otherTheme();
    if (!document.startViewTransition || calm.matches) { chooseTheme(t); return; }
    const r = modeBtn.getBoundingClientRect();
    root.style.setProperty('--ripple-x', `${r.left + r.width / 2}px`);
    root.style.setProperty('--ripple-y', `${r.top + r.height / 2}px`);
    document.startViewTransition(() => chooseTheme(t));
  });

  /* ---------- petals and gold dust, drawn on canvas ---------- */
  const PETAL = new Path2D('M0 0C10-14 24-8 20 6C16 18 4 14 0 0z');
  const COLOURS = ['#9E3B4E', '#C9822B', '#EFBFC4', '#EFBFC4', '#FBF7EC'];
  const rand = (a, b) => a + Math.random() * (b - a);
  const FALL = 38; /* pixels a second */

  class Petals {
    constructor(canvas, { density = 1, dust = true, idle = true, snow = false } = {}) {
      this.canvas = canvas;
      this.ctx = canvas.getContext('2d');
      this.opts = { density, dust, idle, snow };
      this.items = [];
      this.motes = [];
      this.pointer = null;
      this.visible = true;
      new ResizeObserver(() => this.resize()).observe(canvas);
      new IntersectionObserver(([e]) => { this.visible = e.isIntersecting; }).observe(canvas);
      this.resize();
    }
    resize() {
      const { width, height } = this.canvas.getBoundingClientRect();
      if (!width || !height) return;
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      this.w = width;
      this.h = height;
      this.canvas.width = width * dpr;
      this.canvas.height = height * dpr;
      this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = this.opts.idle ? Math.round(clamp(width * height / 17000, 24, 90) * this.opts.density) : 0;
      this.items = Array.from({ length: n }, () => this.petal(rand(0, this.h)));
      this.motes = this.opts.dust ? Array.from({ length: Math.round(n * .6) }, () => this.mote()) : [];
    }
    petal(y = -30) {
      return {
        x: rand(0, this.w), y, vx: 0, vy: FALL * (this.opts.snow ? rand(.45, .75) : rand(.94, 1.06)), rot: rand(0, 6.3), spin: rand(-.7, .7),
        size: rand(.45, 1.15), phase: rand(0, 6.3), flip: rand(.7, 1.5), colour: COLOURS[Math.random() * COLOURS.length | 0],
      };
    }
    mote() {
      return { x: rand(0, this.w), y: rand(this.h * .25, this.h), r: rand(.8, 2.4), phase: rand(0, 6.3), speed: rand(8, 22) };
    }
    draw(p, t, dt) {
      const c = this.ctx;
      if (this.pointer) {
        const dx = p.x - this.pointer.x, dy = p.y - this.pointer.y, d = Math.hypot(dx, dy);
        if (d < 130 && d > 1) p.vx += dx / d * (130 - d) * 5 * dt;
      }
      p.vx *= Math.pow(.2, dt);
      p.x += (p.vx + Math.sin(t * .7 + p.phase) * 16) * dt;
      p.y += p.vy * dt;
      p.rot += p.spin * dt;
      if (this.opts.snow) {
        c.fillStyle = '#F2F6F8';
        c.beginPath();
        c.arc(p.x, p.y, p.size * 1.9, 0, 6.3);
        c.fill();
        if (document.documentElement.dataset.theme !== 'dark') {
          c.strokeStyle = 'rgba(78, 112, 146, .6)';
          c.lineWidth = .8;
          c.stroke();
        }
        return;
      }
      c.save();
      c.translate(p.x, p.y);
      c.rotate(p.rot);
      c.scale(p.size * Math.cos(t * p.flip + p.phase), p.size);
      c.fillStyle = p.colour;
      c.strokeStyle = '#B08D57';
      c.lineWidth = .6;
      c.fill(PETAL);
      c.stroke(PETAL);
      c.restore();
    }
    frame(t, dt) {
      if (!this.visible || !this.w) return;
      const c = this.ctx;
      c.clearRect(0, 0, this.w, this.h);
      c.fillStyle = '#C59A55';
      for (const m of this.motes) {
        m.y -= m.speed * dt;
        if (m.y < this.h * .2) m.y = this.h;
        c.globalAlpha = .25 + .6 * Math.abs(Math.sin(t * .8 + m.phase));
        c.beginPath();
        c.arc(m.x + Math.sin(t * .5 + m.phase) * 8, m.y, m.r, 0, 6.3);
        c.fill();
      }
      c.globalAlpha = .9;
      for (let i = 0; i < this.items.length; i++) {
        const p = this.items[i];
        this.draw(p, t, dt);
        if (p.y > this.h + 30) this.items[i] = this.petal();
      }
      c.globalAlpha = 1;
    }
  }

  const fields = calm.matches ? [] : [
    new Petals($('#loader-petals')),
    new Petals($('#hero-petals')),
    new Petals($('#summit-snow'), { density: .55, dust: false, snow: true }),
  ];
  const [, heroPetals] = fields;
  let last = performance.now();
  requestAnimationFrame(function loop(now) {
    const dt = Math.min((now - last) / 1000, .05);
    last = now;
    for (const f of fields) f.frame(now / 1000, dt);
    requestAnimationFrame(loop);
  });

  /* ---------- greeting ---------- */
  const WORDS = [
    ['नमस्ते', 'hi'], ['Namaste', 'en'], ['ਸਤ ਸ੍ਰੀ ਅਕਾਲ', 'pa'], ['નમસ્તે', 'gu'], ['வணக்கம்', 'ta'],
    ['Hallo', 'de'], ['Bonjour', 'fr'], ['Hola', 'es'], ['Здравствуйте', 'ru'],
  ];
  const typed = $('#typed');
  const greeting = $('#greeting');
  const flourish = $('.flourish');
  let queue = [], current = WORDS[0], timer;

  /* fetch each script's font up front, so words are measured in the right face */
  const face = getComputedStyle(root).getPropertyValue('--display');
  for (const [word] of WORDS) document.fonts?.load(`400 100px ${face}`, word).catch(() => {});

  const split = w => window.Intl && Intl.Segmenter
    ? Array.from(new Intl.Segmenter('hi', { granularity: 'grapheme' }).segment(w), s => s.segment)
    : [w];

  function nextWord() {
    if (!queue.length) queue = WORDS.slice().sort(() => Math.random() - .5);
    if (queue[0] === current) queue.push(queue.shift());
    current = queue.shift();
    return current;
  }
  /* measure the whole word first, so long greetings fit between the pillars */
  function fit() {
    const [word, lang] = current;
    const shown = typed.textContent;
    typed.lang = lang;
    greeting.style.setProperty('--fit', 1);
    typed.textContent = word;
    const k = Math.min(1, greeting.clientWidth * .94 / typed.getBoundingClientRect().width * scaleOfGate());
    greeting.style.setProperty('--fit', k.toFixed(3));
    typed.textContent = shown;
  }
  const scaleOfGate = () => $('#gate').getBoundingClientRect().width / ($('#gate').offsetWidth || 1);

  function type(parts, n) {
    typed.textContent = parts.slice(0, n).join('');
    if (n < parts.length) { timer = setTimeout(type, 170, parts, n + 1); return; }
    flourish.classList.add('on');
    timer = setTimeout(erase, 3600, parts, n - 1);
  }
  function erase(parts, n) {
    flourish.classList.remove('on');
    typed.textContent = parts.slice(0, n).join('');
    if (n > 0) { timer = setTimeout(erase, 80, parts, n - 1); return; }
    timer = setTimeout(() => { nextWord(); fit(); type(split(current[0]), 1); }, 350);
  }
  /* the first greeting is already written when the loader opens */
  function readyGreeting() {
    clearTimeout(timer);
    current = WORDS[0];
    queue = [];
    typed.textContent = current[0];
    fit();
    flourish.classList.add('on');
  }
  function startGreeting() {
    clearTimeout(timer);
    if (calm.matches) return;
    const parts = split(current[0]);
    timer = setTimeout(erase, 3200, parts, parts.length - 1);
  }

  /* ---------- loader ---------- */
  const loader = $('#loader');
  const ring = $('#ring');
  const main = $('main');
  const head = $('.site-head');
  let stageTimers = [];
  const later = (f, ms) => stageTimers.push(setTimeout(f, ms));
  const clearStages = () => { stageTimers.forEach(clearTimeout); stageTimers = []; };

  function reveal() {
    clearStages();
    root.classList.remove('locked');
    main.inert = head.inert = false;
    loader.classList.add('gone');
    ring.classList.remove('open');
    startGreeting();
  }
  function open() {
    clearStages();
    loader.classList.add('open');
    ring.classList.add('open');
    /* the hero starts its own entrance once the loader has opened */
    later(reveal, 1850);
  }
  function load() {
    clearStages();
    setLamp(false);
    readyGreeting();
    if (calm.matches) { reveal(); return; }
    history.scrollRestoration = 'manual';
    window.scrollTo(0, 0);
    root.classList.add('locked');
    main.inert = head.inert = true;
    ring.classList.remove('open');
    loader.classList.remove('open', 'gone');
    later(open, 9500);
  }
  $('#skip').addEventListener('click', reveal);
  $('#replay').addEventListener('click', () => { window.scrollTo({ top: 0, behavior: 'instant' }); load(); });

  /* ---------- buttons and layout ---------- */
  const stage = $('#stage');
  const court = $('#courtyard');
  addEventListener('resize', fit);
  $('#step').addEventListener('click', () => court.scrollIntoView({ behavior: calm.matches ? 'auto' : 'smooth' }));

  /* ---------- pointer: parallax, petal wind, window tilt, lattice light ---------- */
  stage.addEventListener('pointermove', e => {
    const r = stage.getBoundingClientRect();
    if (heroPetals) heroPetals.pointer = { x: e.clientX - r.left, y: e.clientY - r.top };
    if (calm.matches) return;
    stage.style.setProperty('--mx', ((e.clientX - r.left) / r.width * 2 - 1).toFixed(3));
    stage.style.setProperty('--my', ((e.clientY - r.top) / r.height * 2 - 1).toFixed(3));
  });
  stage.addEventListener('pointerleave', () => { if (heroPetals) heroPetals.pointer = null; });
  /* one light for the whole page: every section draws its share of the same circle */
  const lattices = document.querySelectorAll('.jaali');
  let cursor = null;
  function shine() {
    for (const lattice of lattices) {
      const r = lattice.getBoundingClientRect();
      lattice.style.setProperty('--lx', cursor ? `${cursor.x - r.left}px` : '-999px');
      lattice.style.setProperty('--ly', cursor ? `${cursor.y - r.top}px` : '-999px');
    }
  }
  addEventListener('pointermove', e => { cursor = { x: e.clientX, y: e.clientY }; shine(); });
  addEventListener('scroll', shine, { passive: true });
  document.documentElement.addEventListener('pointerleave', () => { cursor = null; shine(); });

  /* ---------- the motifs rise into view on scroll, and again on each return ---------- */
  const rise = new IntersectionObserver(entries => entries.forEach(e => {
    const room = e.target.closest('section');
    if (e.intersectionRatio < .3) return;
    room.classList.add('in');
    rise.unobserve(e.target);
  }), { threshold: [.3] });
  [$('.story'), $('.why-grid'), $('.summit-grid'), $('.city-view')].forEach(el => rise.observe(el));

  /* ---------- "Why build this?": the diya lights the room ---------- */
  const why = $('#why');
  const lamp = $('#why-lamp');
  function placeGlow() {
    const r = why.getBoundingClientRect(), w = $('.window-art', why).getBoundingClientRect();
    /* the diya sits at the window's sill, wherever the window lands */
    why.style.setProperty('--lamp-x', `${(w.left + w.width / 2 - r.left).toFixed(0)}px`);
    why.style.setProperty('--lamp-y', `${(w.top + w.height * .805 - r.top).toFixed(0)}px`);
    const d = $('.diya-art', lamp).getBoundingClientRect();
    why.style.setProperty('--x', `${(d.left + d.width / 2 - r.left).toFixed(0)}px`);
    why.style.setProperty('--y', `${(d.top + d.height * .45 - r.top).toFixed(0)}px`);
  }
  function setLamp(on) {
    placeGlow();
    why.classList.toggle('lit', on);
    lamp.setAttribute('aria-pressed', on);
    $('.lamp-label', lamp).textContent = on ? 'Lamp lit' : 'Light the lamp';
  }
  lamp.addEventListener('click', () => setLamp(lamp.getAttribute('aria-pressed') !== 'true'));
  new ResizeObserver(placeGlow).observe(why);

  load();
})();
