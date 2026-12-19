(() => {
  'use strict';

  const card = document.getElementById('sceneCard');
  const canvas = document.getElementById('sceneCanvas');
  if (!card || !canvas) return;

  const ctx = canvas.getContext('2d', { alpha: false });
  if (!ctx) return;

  const W = canvas.width;
  const H = canvas.height;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const buttons = Array.from(document.querySelectorAll('[data-scene-mode]'));
  const STORE_KEY = 'scene-mode';
  const WAVE_MS = 900;
  const MAX_PARTICLES = 26;
  const HIGHLIGHT = {
    day: { soft: 'rgba(255, 241, 196, 0.17)', bright: 'rgba(255, 250, 230, 0.44)' },
    night: { soft: 'rgba(154, 227, 255, 0.15)', bright: 'rgba(210, 246, 255, 0.42)' },
  };
  const PARTICLE_COLORS = {
    day: ['#fff5d6', '#ffe1a6', '#ffc79b', '#fffbe9', '#ffd0a8'],
    night: ['#e6fbff', '#b5ecff', '#92cfff', '#cfc8ff', '#f5feff'],
  };
  const BAYER4 = [
    [0, 8, 2, 10],
    [12, 4, 14, 6],
    [3, 11, 1, 9],
    [15, 7, 13, 5],
  ];

  let mode = readStoredMode();
  let dayBase = null;
  let nightBase = null;
  let ready = false;
  let wave = null;
  let scratch = null;
  let scratchCtx = null;
  let raf = 0;
  let lastTime = 0;
  let rectCache = null;
  let rectDirty = true;
  let visible = true;

  const pointer = {
    has: false,
    cx: 0,
    cy: 0,
    ix: -1,
    iy: -1,
    inside: false,
    target: 0,
    strength: 0,
    seed: 1,
    lastIx: NaN,
    lastIy: NaN,
    travel: 0,
  };
  const particles = [];

  function readStoredMode() {
    let stored = null;
    try { stored = localStorage.getItem(STORE_KEY); } catch (e) { /* ignore */ }
    if (stored === 'day' || stored === 'night') return stored;
    return document.documentElement.dataset.theme === 'light' ? 'day' : 'night';
  }

  function applyModeUI(next) {
    card.dataset.mode = next;
    buttons.forEach((btn) => {
      btn.setAttribute('aria-pressed', btn.dataset.sceneMode === next ? 'true' : 'false');
    });
  }

  function hash01(a, b, c) {
    let h = (Math.imul(a | 0, 374761393) + Math.imul(b | 0, 668265263) + Math.imul(c | 0, 1442695041)) | 0;
    h = Math.imul(h ^ (h >>> 13), 1274126177);
    return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
  }

  function loadImage(src) {
    return new Promise((resolve, reject) => {
      const img = new Image();
      img.decoding = 'async';
      img.onload = () => resolve(img);
      img.onerror = () => reject(new Error(`scene image failed: ${src}`));
      img.src = src;
    });
  }

  function makeBase(img) {
    const c = document.createElement('canvas');
    c.width = W;
    c.height = H;
    const cctx = c.getContext('2d', { alpha: false });
    cctx.imageSmoothingEnabled = false;
    cctx.drawImage(img, 0, 0, W, H);
    return c;
  }

  function ensureScratch() {
    if (!scratch) {
      scratch = document.createElement('canvas');
      scratch.width = W;
      scratch.height = H;
      scratchCtx = scratch.getContext('2d', { alpha: false });
    }
    return scratch;
  }

  function drawBase() {
    if (!ready) return;
    ctx.globalAlpha = 1;
    ctx.globalCompositeOperation = 'source-over';
    ctx.drawImage(mode === 'day' ? dayBase : nightBase, 0, 0);
  }

  function renderWave(w, now) {
    const raw = Math.min(1, Math.max(0, (now - w.start) / w.duration));
    const p = raw * raw * (3 - 2 * raw);
    const margin = 56;
    const baseX = -margin + p * (W + margin * 2);
    const phase = Math.floor(p * 22);
    const rowH = 4;
    const rows = Math.floor(H / rowH) + 1;
    const edges = new Float32Array(rows);

    for (let i = 0; i < rows; i += 1) {
      const waveNoise = (hash01(i + 1, phase, 17) - 0.5) * 24;
      const ripple = Math.sin(i * 0.52 + phase * 1.5) * 3.5;
      edges[i] = Math.round((baseX + waveNoise + ripple) / 2) * 2;
    }

    ctx.globalAlpha = 1;
    ctx.globalCompositeOperation = 'source-over';
    ctx.drawImage(w.from, 0, 0);

    // 像素锯齿边缘的波前裁剪
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(0, 0);
    for (let i = 0; i < rows; i += 1) ctx.lineTo(edges[i], i * rowH);
    ctx.lineTo(0, H);
    ctx.closePath();
    ctx.clip();
    ctx.drawImage(w.to, 0, 0);
    ctx.restore();

    // 波前两侧的 Bayer 抖动像素带
    for (let i = 0; i < rows; i += 1) {
      const y = i * rowH;
      if (y + 4 > H) continue;
      const edge = edges[i];
      const rowB = i & 3;

      for (let k = 0; k < 6; k += 1) {
        const bx = Math.round((edge + 4 + k * 4) / 4) * 4;
        if (bx < 0 || bx > W - 4) continue;
        const density = ((6 - k) / 7) * 0.62;
        const bay = (BAYER4[(rowB + ((bx >> 2) & 3)) & 3][((bx >> 2) + i) & 3] + 0.5) / 16;
        if (bay < density) ctx.drawImage(w.to, bx, y, 4, 4, bx, y, 4, 4);
      }

      for (let k = 0; k < 5; k += 1) {
        const bx = Math.round((edge - 4 - k * 4) / 4) * 4;
        if (bx < 0 || bx > W - 4) continue;
        const density = ((5 - k) / 6) * 0.42;
        const bay = (BAYER4[(rowB + ((bx >> 2) & 3) + 2) & 3][((bx >> 2) + 1) & 3] + 0.5) / 16;
        if (bay > 1 - density) ctx.drawImage(w.from, bx, y, 4, 4, bx, y, 4, 4);
      }
    }

    return raw;
  }

  function getSceneRect() {
    if (!rectDirty && rectCache) return rectCache;
    const r = canvas.getBoundingClientRect();
    const scale = Math.max(r.width / W, r.height / H) || 1;
    rectCache = {
      left: r.left,
      top: r.top,
      width: r.width,
      height: r.height,
      scale,
      offsetX: (r.width - W * scale) * 0.5,
      offsetY: (r.height - H * scale) * 0.52,
    };
    rectDirty = false;
    return rectCache;
  }

  // 画布以 object-fit: cover 铺满卡片，映射鼠标坐标时需要扣掉裁切偏移
  function toScenePoint(r, clientX, clientY) {
    return [
      (clientX - r.left - r.offsetX) / r.scale,
      (clientY - r.top - r.offsetY) / r.scale,
    ];
  }

  function wake() {
    if (!ready || !visible || raf) return;
    lastTime = 0;
    raf = requestAnimationFrame(tick);
  }

  function spawnParticle(ix, iy, mvx, mvy) {
    const rand = Math.random;
    const ang = rand() * Math.PI * 2;
    const rad = 8 + rand() * 28;
    const speed = 0.024 + rand() * 0.06;
    const moveAng = Math.atan2(mvy, mvx);
    const dir = Math.cos(ang - moveAng) > 0 ? 1 : 0.35;
    const bank = PARTICLE_COLORS[mode];
    const sizes = [4, 4, 6, 6, 8];
    particles.push({
      x: ix + Math.cos(ang) * rad,
      y: iy + Math.sin(ang) * rad,
      vx: Math.cos(ang) * speed + Math.cos(moveAng) * 0.018 * dir,
      vy: Math.sin(ang) * speed - (0.03 + rand() * 0.055),
      g: (rand() - 0.5) * 0.00006,
      age: 0,
      life: 800 + rand() * 1000,
      size: sizes[Math.floor(rand() * sizes.length)],
      color: bank[Math.floor(rand() * bank.length)],
    });
  }

  function updateParticles(dt) {
    for (let i = particles.length - 1; i >= 0; i -= 1) {
      const p = particles[i];
      p.age += dt;
      p.x += p.vx * dt;
      p.y += p.vy * dt;
      p.vy += p.g * dt;
      if (p.age >= p.life || p.x < -10 || p.x > W + 10 || p.y < -10 || p.y > H + 10) {
        particles.splice(i, 1);
      }
    }
  }

  function drawParticles() {
    ctx.globalCompositeOperation = 'source-over';
    for (let i = 0; i < particles.length; i += 1) {
      const p = particles[i];
      ctx.globalAlpha = Math.min(1, (1 - p.age / p.life) * 1.7);
      ctx.fillStyle = p.color;
      ctx.fillRect(Math.round(p.x / 2) * 2, Math.round(p.y / 2) * 2, p.size, p.size);
    }
    ctx.globalAlpha = 1;
  }

  function drawPointer() {
    const strength = pointer.strength;
    const ix = pointer.ix;
    const iy = pointer.iy;
    const seed = pointer.seed;
    const cfg = HIGHLIGHT[mode];
    const R = 64;
    const R2 = R * R;
    const x0 = Math.max(0, Math.floor((ix - R) / 2) * 2);
    const x1 = Math.min(W - 2, Math.ceil((ix + R) / 2) * 2);
    const y0 = Math.max(0, Math.floor((iy - R) / 2) * 2);
    const y1 = Math.min(H - 2, Math.ceil((iy + R) / 2) * 2);

    ctx.globalAlpha = 1;
    ctx.globalCompositeOperation = 'source-over';

    // 轻微像素扰动：从当前底图采样相邻像素错位回填
    if (!wave) {
      const src = mode === 'night' ? nightBase : dayBase;
      if (src) {
        const Rj = 38;
        const Rj2 = Rj * Rj;
        const jx0 = Math.max(2, Math.floor((ix - Rj) / 2) * 2);
        const jx1 = Math.min(W - 2, Math.ceil((ix + Rj) / 2) * 2);
        const jy0 = Math.max(2, Math.floor((iy - Rj) / 2) * 2);
        const jy1 = Math.min(H - 2, Math.ceil((iy + Rj) / 2) * 2);
        for (let y = jy0; y <= jy1; y += 2) {
          for (let x = jx0; x <= jx1; x += 2) {
            const dx = x + 1 - ix;
            const dy = y + 1 - iy;
            const d2 = dx * dx + dy * dy;
            if (d2 >= Rj2) continue;
            const len = Math.sqrt(d2) || 1;
            const f = 1 - len / Rj;
            const w = f * f * strength;
            const prob = w * 0.34;
            if (prob < 0.028) continue;
            if (hash01(x + 31, y + 17, seed * 7 + 3) >= prob) continue;
            const amp = 2 + Math.round((1 - len / Rj) * 3 + Math.sin((x + y) * 0.07 + seed * 0.4) * 1.2);
            const pushX = Math.sign(dx) * Math.max(1, Math.round((Math.abs(dx) / len) * amp / 2)) * 2;
            const pushY = Math.sign(dy) * Math.max(1, Math.round((Math.abs(dy) / len) * amp / 2)) * 2;
            const sxp = x + (dx ? pushX : 0);
            const syp = y + (dy ? pushY : 0);
            if (sxp >= 0 && sxp <= W - 2 && syp >= 0 && syp <= H - 2) {
              ctx.drawImage(src, sxp, syp, 2, 2, x, y, 2, 2);
            }
          }
        }
      }
    }

    // 抖动高亮：外圈稀疏，中心更密
    ctx.fillStyle = cfg.soft;
    for (let y = y0; y <= y1; y += 2) {
      for (let x = x0; x <= x1; x += 2) {
        const dx = x + 1 - ix;
        const dy = y + 1 - iy;
        const d2 = dx * dx + dy * dy;
        if (d2 >= R2) continue;
        const f = 1 - Math.sqrt(d2) / R;
        const w = f * f * strength;
        if (hash01(x, y, seed * 11 + 2) < 0.04 + w * 0.30) ctx.fillRect(x, y, 2, 2);
      }
    }

    ctx.fillStyle = cfg.bright;
    for (let y = y0; y <= y1; y += 2) {
      for (let x = x0; x <= x1; x += 2) {
        const dx = x + 1 - ix;
        const dy = y + 1 - iy;
        const d2 = dx * dx + dy * dy;
        if (d2 >= R2) continue;
        const f = 1 - Math.sqrt(d2) / R;
        const w = f * f * strength;
        if (w < 0.05) continue;
        if (hash01(x + 7, y + 13, seed * 13 + 5) < w * 0.14) ctx.fillRect(x, y, 2, 2);
      }
    }
  }

  function tick(now) {
    raf = 0;
    if (!ready || !visible) return;

    if (!lastTime) lastTime = now;
    let dt = now - lastTime;
    lastTime = now;
    if (dt > 40) dt = 40;
    if (dt < 0) dt = 0;

    const r = getSceneRect();
    if (pointer.has && r.width > 0 && r.height > 0) {
      const [ix, iy] = toScenePoint(r, pointer.cx, pointer.cy);
      pointer.ix = ix;
      pointer.iy = iy;
      pointer.inside = ix >= 0 && ix < W && iy >= 0 && iy < H;
    } else {
      pointer.inside = false;
    }

    pointer.target = pointer.inside ? 1 : 0;
    const tau = pointer.target > pointer.strength ? 90 : 190;
    pointer.strength += (pointer.target - pointer.strength) * (1 - Math.exp(-dt / tau));
    if (pointer.target === 0 && pointer.strength < 0.004) pointer.strength = 0;
    if (pointer.target === 1 && pointer.strength > 0.998) pointer.strength = 1;

    if (pointer.inside && pointer.strength > 0.08) {
      if (Number.isFinite(pointer.lastIx)) {
        const dx = pointer.ix - pointer.lastIx;
        const dy = pointer.iy - pointer.lastIy;
        const dist = Math.hypot(dx, dy);
        if (dist < 160) pointer.travel += dist;
        let spawned = 0;
        while (pointer.travel > 22 && spawned < 2 && particles.length < MAX_PARTICLES) {
          pointer.travel -= 22;
          spawned += 1;
          if (!reduceMotion) spawnParticle(pointer.ix, pointer.iy, dx, dy);
        }
        if (pointer.travel > 50) pointer.travel = 50;
      }
      pointer.lastIx = pointer.ix;
      pointer.lastIy = pointer.iy;
    } else {
      pointer.lastIx = NaN;
      pointer.lastIy = NaN;
      pointer.travel = 0;
    }

    if (wave) {
      const raw = (now - wave.start) / wave.duration;
      if (raw >= 1) {
        wave = null;
        drawBase();
      } else {
        renderWave(wave, now);
      }
    } else {
      drawBase();
    }

    if (particles.length) updateParticles(dt);
    if (pointer.strength > 0.004) drawPointer();
    if (particles.length) drawParticles();

    const pointerBusy = Math.abs(pointer.target - pointer.strength) > 0.003;
    if (wave || particles.length || pointerBusy) {
      raf = requestAnimationFrame(tick);
    } else {
      lastTime = 0;
    }
  }

  function setMode(next, opts = {}) {
    if (next !== 'day' && next !== 'night') return;
    if (opts.persist !== false) {
      try { localStorage.setItem(STORE_KEY, next); } catch (e) { /* ignore */ }
    }
    if (wave && wave.toMode === next) {
      applyModeUI(next);
      return;
    }
    if (!wave && next === mode) {
      applyModeUI(next);
      return;
    }

    const prev = mode;
    mode = next;
    applyModeUI(next);
    if (!ready) return;

    if (reduceMotion) {
      wave = null;
      drawBase();
      if (pointer.strength > 0.004 || particles.length) wake();
      return;
    }

    const now = performance.now();
    const nextBase = next === 'day' ? dayBase : nightBase;
    let fromBase;
    if (wave) {
      // 连续快速切换时，从当前波前的画面继续扫向新目标
      renderWave(wave, now);
      const sc = ensureScratch();
      scratchCtx.globalAlpha = 1;
      scratchCtx.globalCompositeOperation = 'source-over';
      scratchCtx.drawImage(canvas, 0, 0);
      fromBase = sc;
    } else {
      fromBase = prev === 'day' ? dayBase : nightBase;
    }
    wave = { from: fromBase, to: nextBase, toMode: next, start: now, duration: WAVE_MS };
    wake();
  }

  function releasePointer() {
    pointer.has = false;
    pointer.lastIx = NaN;
    pointer.lastIy = NaN;
    pointer.travel = 0;
    if (raf || wave || particles.length || pointer.strength > 0.002) wake();
  }

  // ---------- events ----------
  buttons.forEach((btn) => {
    btn.addEventListener('click', () => setMode(btn.dataset.sceneMode));
  });

  document.addEventListener('themechange', (e) => {
    const theme = e.detail && e.detail.theme;
    setMode(theme === 'light' ? 'day' : 'night');
  });

  window.addEventListener('pointermove', (e) => {
    if (e.pointerType === 'touch') return;
    pointer.has = true;
    pointer.cx = e.clientX;
    pointer.cy = e.clientY;
    pointer.seed = (pointer.seed + 1) % 100000;
    if (raf || wave || particles.length || pointer.strength > 0.002) {
      wake();
      return;
    }
    const r = getSceneRect();
    if (!r.width || !r.height) return;
    const [ix, iy] = toScenePoint(r, e.clientX, e.clientY);
    if (ix >= 0 && ix <= W && iy >= 0 && iy <= H) wake();
  }, { passive: true });

  document.documentElement.addEventListener('pointerleave', releasePointer, { passive: true });
  window.addEventListener('mouseout', (e) => { if (!e.relatedTarget) releasePointer(); }, { passive: true });
  window.addEventListener('blur', releasePointer);

  window.addEventListener('scroll', () => { rectDirty = true; }, { passive: true });
  window.addEventListener('resize', () => {
    rectDirty = true;
    if (ready) wake();
  }, { passive: true });
  window.addEventListener('hashchange', () => { rectDirty = true; });

  document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
      if (raf) {
        cancelAnimationFrame(raf);
        raf = 0;
      }
    } else {
      lastTime = 0;
      wake();
    }
  });

  if ('IntersectionObserver' in window) {
    new IntersectionObserver((entries) => {
      const vis = entries.some((entry) => entry.isIntersecting);
      if (vis === visible) {
        if (vis) wake();
        return;
      }
      visible = vis;
      rectDirty = true;
      if (visible) {
        wake();
      } else if (raf) {
        cancelAnimationFrame(raf);
        raf = 0;
      }
    }, { threshold: 0.01 }).observe(canvas);
  }

  // ---------- boot ----------
  applyModeUI(mode);

  Promise.all([
    loadImage(canvas.dataset.day),
    loadImage(canvas.dataset.night),
  ]).then(([dayImg, nightImg]) => {
    dayBase = makeBase(dayImg);
    nightBase = makeBase(nightImg);
    ready = true;
    drawBase();
    canvas.classList.add('is-ready');
    rectDirty = true;
    if (pointer.has || wave || particles.length) wake();
  }).catch((err) => {
    console.error('scene load failed', err);
  });
})();
