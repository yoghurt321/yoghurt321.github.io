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
  const WAVE_MS = 1400;
  const FLOCK_SIZE = 6;
  const HIGHLIGHT = {
    day: { soft: 'rgba(255, 241, 196, 0.17)', bright: 'rgba(255, 250, 230, 0.44)' },
    night: { soft: 'rgba(154, 227, 255, 0.15)', bright: 'rgba(210, 246, 255, 0.42)' },
  };
  const WORD_COLORS = {
    day: { fill: [255, 247, 229], shade: [236, 211, 186], shadow: [74, 46, 78] },
    night: { fill: [233, 251, 255], shade: [174, 215, 230], shadow: [4, 18, 45] },
  };
  const BUTTERFLY_FRAMES = [
    ['.WW.WW.', 'WWW.WWW', 'WWS.SWW', '.WL.LW.', '..W.W..'],
    ['.WW.WW.', 'WWW.WWW', '.WS.SW.', '..W.W..'],
    ['.WW.WW.', '.WW.WW.', '..W.W..'],
    ['.WW.WW.', 'WWW.WWW', '.WS.SW.', '..W.W..'],
  ];
  const BUTTERFLY_PALETTES = {
    day: [
      { W: '#ffad59', L: '#ffd88e', S: '#fff4d4', B: '#5b3a3d' },
      { W: '#ffe19c', L: '#fff0c4', S: '#ffffff', B: '#6a4a3d' },
    ],
    night: [
      { W: '#b9ecff', L: '#e7fbff', S: '#ffffff', B: '#1b3657' },
      { W: '#cab8ff', L: '#eee6ff', S: '#ffffff', B: '#24365f' },
    ],
  };
  const BAYER4 = [
    [0, 8, 2, 10],
    [12, 4, 14, 6],
    [3, 11, 1, 9],
    [15, 7, 13, 5],
  ];

  let mode = document.documentElement.dataset.theme === 'light' ? 'day' : 'night';
  let dayBase = null;
  let nightBase = null;
  let ready = false;
  let wave = null;
  let scratch = null;
  let scratchCtx = null;
  let raf = 0;
  let lastTime = 0;
  let lastEffect = false;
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
    overUi: false,
    target: 0,
    strength: 0,
    seed: 1,
  };
  const butterflies = [];

  const wordHost = document.getElementById('sceneWord');
  const wordCanvas = document.getElementById('sceneWordCanvas');
  const wordCtx = wordCanvas ? wordCanvas.getContext('2d') : null;
  let wordWidth = 0;
  let wordRaf = 0;

  function clamp(value, min, max) {
    return value < min ? min : (value > max ? max : value);
  }

  function applyModeUI(next) {
    card.dataset.mode = next;
  }

  function hash01(a, b, c) {
    let h = (Math.imul(a | 0, 374761393) + Math.imul(b | 0, 668265263) + Math.imul(c | 0, 1442695041)) | 0;
    h = Math.imul(h ^ (h >>> 13), 1274126177);
    return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
  }

  /* ---------------- 像素边缘抖动字标 ---------------- */
  function scheduleWordmark() {
    if (wordRaf) return;
    wordRaf = requestAnimationFrame(() => {
      wordRaf = 0;
      renderWordmark(false);
    });
  }

  function renderWordmark(force) {
    if (!wordHost || !wordCanvas || !wordCtx) return;
    const cssW = wordHost.clientWidth;
    if (cssW < 40) return;
    if (!force && Math.abs(cssW - wordWidth) < 0.5) return;
    wordWidth = cssW;

    const lw = Math.max(80, Math.round(cssW / (cssW >= 600 ? 3 : 2)));
    const text = 'Yoghurt321';
    const family = '"Segoe UI Variable Display", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif';
    const probe = document.createElement('canvas').getContext('2d');
    let fontSize = Math.round(lw * 0.23);
    probe.font = `800 ${fontSize}px ${family}`;
    const maxWidth = lw * 0.96;
    const measured = probe.measureText(text).width;
    if (measured > maxWidth) {
      fontSize = Math.max(10, Math.floor(fontSize * maxWidth / measured));
    }
    const font = `800 ${fontSize}px ${family}`;
    const lh = Math.max(18, Math.ceil(fontSize * 1.42));

    const coreCanvas = document.createElement('canvas');
    coreCanvas.width = lw;
    coreCanvas.height = lh;
    const coreCtx = coreCanvas.getContext('2d', { willReadFrequently: true });
    const outerCanvas = document.createElement('canvas');
    outerCanvas.width = lw;
    outerCanvas.height = lh;
    const outerCtx = outerCanvas.getContext('2d', { willReadFrequently: true });
    const cx = lw / 2;
    const cy = lh / 2;

    coreCtx.font = font;
    coreCtx.textAlign = 'center';
    coreCtx.textBaseline = 'middle';
    coreCtx.fillStyle = '#fff';
    coreCtx.fillText(text, cx, cy);

    outerCtx.font = font;
    outerCtx.textAlign = 'center';
    outerCtx.textBaseline = 'middle';
    outerCtx.fillStyle = '#fff';
    outerCtx.strokeStyle = '#fff';
    outerCtx.lineJoin = 'round';
    outerCtx.lineWidth = Math.max(1.2, fontSize * 0.045);
    outerCtx.strokeText(text, cx, cy);
    outerCtx.fillText(text, cx, cy);

    const core = coreCtx.getImageData(0, 0, lw, lh).data;
    const outer = outerCtx.getImageData(0, 0, lw, lh).data;
    const out = wordCtx.createImageData(lw, lh);
    const data = out.data;
    const colors = WORD_COLORS[mode];
    const fill = colors.fill;
    const shade = colors.shade;
    const shadow = colors.shadow;

    for (let y = 0; y < lh; y += 1) {
      for (let x = 0; x < lw; x += 1) {
        const i = (y * lw + x) * 4;
        const ca = core[i + 3] / 255;
        const oa = outer[i + 3] / 255;
        const bay = (BAYER4[y & 3][x & 3] + 0.5) / 16;
        const coreOn = ca > bay;
        const fringeOn = !coreOn && ca < 0.35 && oa > 0.18 && bay < 0.5;
        if (coreOn) {
          const bottomStart = lh * 0.56 + Math.sin(x * 0.42 + 1.2) * 0.7;
          const dithered = y > bottomStart && ((BAYER4[(y + 1) & 3][(x + 2) & 3] + 0.5) / 16) < 0.26;
          const c = dithered ? shade : fill;
          data[i] = c[0];
          data[i + 1] = c[1];
          data[i + 2] = c[2];
          data[i + 3] = 255;
        } else if (fringeOn) {
          data[i] = fill[0];
          data[i + 1] = fill[1];
          data[i + 2] = fill[2];
          data[i + 3] = 228;
        } else if (x > 0 && y > 0) {
          const sa = core[((y - 1) * lw + (x - 1)) * 4 + 3] / 255;
          const sb = (BAYER4[(y + 2) & 3][(x + 1) & 3] + 0.5) / 16;
          if (sa > 0.25 && sb < 0.56) {
            data[i] = shadow[0];
            data[i + 1] = shadow[1];
            data[i + 2] = shadow[2];
            data[i + 3] = 168;
          }
        }
      }
    }

    wordCanvas.width = lw;
    wordCanvas.height = lh;
    wordCtx.clearRect(0, 0, lw, lh);
    wordCtx.putImageData(out, 0, 0);
  }

  /* ---------------- 场景底图与径向水波过渡 ---------------- */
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
    for (let i = 0; i < butterflies.length; i += 1) butterflies[i].prev = null;
  }

  function renderWave(w, now) {
    const raw = Math.min(1, Math.max(0, (now - w.start) / w.duration));
    const p = 0.3 * raw + 0.7 * (1 - Math.pow(1 - raw, 1.7));
    const radius = p * w.maxR;
    const settle = Math.min(1, raw * 5);
    const phase = Math.floor(p * 20);
    const ox = w.ox;
    const oy = w.oy;
    const steps = 160;
    const pts = new Float32Array(steps * 2);

    for (let i = 0; i < steps; i += 1) {
      const ang = (i / steps) * Math.PI * 2;
      const noise = (hash01(i + 11, phase, 29) - 0.5) * 26;
      const ripple = Math.sin(ang * 5 + phase * 1.4) * 5;
      const rad = Math.max(0, radius + (noise + ripple) * settle);
      pts[i * 2] = Math.round((ox + Math.cos(ang) * rad) / 4) * 4;
      pts[i * 2 + 1] = Math.round((oy + Math.sin(ang) * rad) / 4) * 4;
    }

    ctx.globalAlpha = 1;
    ctx.globalCompositeOperation = 'source-over';
    ctx.drawImage(w.from, 0, 0);

    if (radius > 0) {
      ctx.save();
      ctx.beginPath();
      ctx.moveTo(pts[0], pts[1]);
      for (let i = 1; i < steps; i += 1) ctx.lineTo(pts[i * 2], pts[i * 2 + 1]);
      ctx.closePath();
      ctx.clip();
      ctx.drawImage(w.to, 0, 0);
      ctx.restore();

      // 沿水波前缘铺设 Bayer 抖动像素带
      const angles = 180;
      const ahead = [4, 8, 12, 16, 20, 24, 28, 32];
      const behind = [4, 8, 12, 16];
      for (let ai = 0; ai < angles; ai += 1) {
        const ang = (ai / angles) * Math.PI * 2;
        const waveR = Math.max(0, radius + Math.sin(ang * 5 + phase * 1.4) * 5 * settle);
        if (waveR <= 0) continue;
        const cos = Math.cos(ang);
        const sin = Math.sin(ang);
        for (let k = 0; k < ahead.length; k += 1) {
          const rr = waveR + ahead[k];
          const bx = Math.round((ox + cos * rr) / 4) * 4;
          const by = Math.round((oy + sin * rr) / 4) * 4;
          if (bx < 0 || bx > W - 4 || by < 0 || by > H - 4) continue;
          const density = (1 - k / (ahead.length + 1)) * 0.7 * settle;
          const bay = (BAYER4[(by >> 2) & 3][(bx >> 2) & 3] + 0.5) / 16;
          if (bay < density) ctx.drawImage(w.to, bx, by, 4, 4, bx, by, 4, 4);
        }
        for (let k = 0; k < behind.length; k += 1) {
          const rr = waveR - behind[k];
          if (rr <= 0) continue;
          const bx = Math.round((ox + cos * rr) / 4) * 4;
          const by = Math.round((oy + sin * rr) / 4) * 4;
          if (bx < 0 || bx > W - 4 || by < 0 || by > H - 4) continue;
          const density = (1 - k / (behind.length + 1)) * 0.45 * settle;
          const bay = (BAYER4[(by >> 2) & 3][(bx >> 2) & 3] + 0.5) / 16;
          if (bay > 1 - density) ctx.drawImage(w.from, bx, by, 4, 4, bx, by, 4, 4);
        }
      }
    }

    return raw;
  }

  /* ---------------- 鼠标与像素蝴蝶 ---------------- */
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
      offsetY: 0,
    };
    rectDirty = false;
    return rectCache;
  }

  function toScenePoint(r, clientX, clientY) {
    return [
      (clientX - r.left - r.offsetX) / r.scale,
      (clientY - r.top - r.offsetY) / r.scale,
    ];
  }

  function getToggleOrigin() {
    const btn = document.getElementById('themeBtn');
    if (btn) {
      const br = btn.getBoundingClientRect();
      const r = getSceneRect();
      if (br.width > 0 && br.height > 0 && r.width > 0 && r.height > 0) {
        const [x, y] = toScenePoint(r, br.left + br.width / 2, br.top + br.height / 2);
        return { x, y };
      }
    }
    return { x: W * 0.9, y: 12 };
  }

  function ambientPosition(b, now) {
    const t = now * b.speed + b.phase;
    const x = b.homeX + Math.cos(t) * b.radX + Math.sin(t * 1.7 + b.phase) * b.radX * 0.32;
    const y = b.homeY + Math.sin(t * 1.31 + b.phase) * b.radY + Math.cos(t * 2.1 + b.phase) * b.radY * 0.35;
    return [clamp(x, 16, W - 16), clamp(y, 16, H - 16)];
  }

  function initButterflies() {
    const now = performance.now();
    for (let i = 0; i < FLOCK_SIZE; i += 1) {
      const rand = Math.random;
      const ang = rand() * Math.PI * 2;
      const rad = 26 + rand() * 48;
      const b = {
        homeX: W * (0.28 + rand() * 0.44),
        homeY: H * (0.20 + rand() * 0.28),
        radX: 26 + rand() * 58,
        radY: 8 + rand() * 22,
        speed: 0.00018 + rand() * 0.00032,
        phase: rand() * Math.PI * 2,
        ox: Math.cos(ang) * rad,
        oy: Math.sin(ang) * rad * 0.72 - 6,
        followPhase: rand() * Math.PI * 2,
        followRate: 0.0032 + rand() * 0.0028,
        amp: 5 + rand() * 6,
        hue: rand() < 0.22 ? 1 : 0,
        prev: null,
        x: 0,
        y: 0,
      };
      const start = ambientPosition(b, now);
      b.x = start[0];
      b.y = start[1];
      butterflies.push(b);
    }
  }

  function updateButterflies(dt, now) {
    const follow = pointer.strength * pointer.strength * (3 - 2 * pointer.strength);
    const k = 1 - Math.exp(-dt / 290);
    for (let i = 0; i < butterflies.length; i += 1) {
      const b = butterflies[i];
      const amb = ambientPosition(b, now);
      let tx = amb[0];
      let ty = amb[1];
      if (follow > 0.001) {
        const t = now * b.followRate + b.followPhase;
        const fx = clamp(pointer.ix + b.ox + Math.cos(t * 1.4) * b.amp + Math.sin(t * 2.9) * b.amp * 0.45, 14, W - 14);
        const fy = clamp(pointer.iy + b.oy + Math.sin(t * 1.8) * b.amp + Math.cos(t * 2.5) * b.amp * 0.45, 14, H - 14);
        tx = amb[0] + (fx - amb[0]) * follow;
        ty = amb[1] + (fy - amb[1]) * follow;
      }
      b.x += (tx - b.x) * k;
      b.y += (ty - b.y) * k;
    }
  }

  function drawButterflies(now) {
    const cell = 2;
    ctx.globalCompositeOperation = 'source-over';
    ctx.globalAlpha = 1;
    for (let i = 0; i < butterflies.length; i += 1) {
      const b = butterflies[i];
      const frame = BUTTERFLY_FRAMES[Math.floor(now * 0.014 + b.phase * 2.1) % 4];
      const pal = BUTTERFLY_PALETTES[mode][b.hue];
      const cols = frame[0].length;
      const rows = frame.length;
      const left = Math.round((b.x - cols * cell / 2) / cell) * cell;
      const top = Math.round((b.y - rows * cell / 2) / cell) * cell;
      for (let r = 0; r < rows; r += 1) {
        const row = frame[r];
        for (let c = 0; c < cols; c += 1) {
          const ch = row[c];
          if (ch === '.') continue;
          ctx.fillStyle = pal[ch] || pal.W;
          ctx.fillRect(left + c * cell, top + r * cell, cell, cell);
        }
      }
      ctx.fillStyle = pal.B;
      ctx.fillRect(left + 3 * cell, top + cell, cell, rows * cell - 2 * cell);
      const rx = Math.max(0, left - 4);
      const ry = Math.max(0, top - 4);
      b.prev = {
        x: rx,
        y: ry,
        w: Math.min(W - rx, cols * cell + 8),
        h: Math.min(H - ry, rows * cell + 8),
      };
    }
  }

  function eraseButterflies() {
    const base = mode === 'day' ? dayBase : nightBase;
    if (!base) return;
    for (let i = 0; i < butterflies.length; i += 1) {
      const p = butterflies[i].prev;
      if (!p || p.w <= 0 || p.h <= 0) continue;
      ctx.drawImage(base, p.x, p.y, p.w, p.h, p.x, p.y, p.w, p.h);
      butterflies[i].prev = null;
    }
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

    if (pointer.has && !pointer.overUi) {
      const r = getSceneRect();
      if (r.width > 0 && r.height > 0) {
        const [ix, iy] = toScenePoint(r, pointer.cx, pointer.cy);
        pointer.ix = ix;
        pointer.iy = iy;
        pointer.inside = ix >= 0 && ix < W && iy >= 0 && iy < H;
      } else {
        pointer.inside = false;
      }
    } else {
      pointer.inside = false;
    }

    pointer.target = pointer.inside ? 1 : 0;
    const tau = pointer.target > pointer.strength ? 230 : 320;
    pointer.strength += (pointer.target - pointer.strength) * (1 - Math.exp(-dt / tau));
    if (pointer.target === 0 && pointer.strength < 0.004) pointer.strength = 0;
    if (pointer.target === 1 && pointer.strength > 0.998) pointer.strength = 1;

    const fullBase = !!wave || pointer.strength > 0.004 || lastEffect;
    if (wave) {
      const raw = (now - wave.start) / wave.duration;
      if (raw >= 1) {
        wave = null;
        drawBase();
      } else {
        renderWave(wave, now);
      }
    } else if (fullBase) {
      drawBase();
    } else {
      eraseButterflies();
    }

    updateButterflies(dt, now);
    if (pointer.strength > 0.004) drawPointer();
    drawButterflies(now);
    lastEffect = pointer.strength > 0.004;

    raf = requestAnimationFrame(tick);
  }

  function wake() {
    if (!ready || !visible || raf) return;
    lastTime = 0;
    raf = requestAnimationFrame(tick);
  }

  function setMode(next) {
    if (next !== 'day' && next !== 'night') return;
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
    renderWordmark(true);
    if (!ready) return;

    if (reduceMotion) {
      wave = null;
      drawBase();
      return;
    }

    const now = performance.now();
    const nextBase = next === 'day' ? dayBase : nightBase;
    let fromBase;
    if (wave) {
      renderWave(wave, now);
      const sc = ensureScratch();
      scratchCtx.globalAlpha = 1;
      scratchCtx.globalCompositeOperation = 'source-over';
      scratchCtx.drawImage(canvas, 0, 0);
      fromBase = sc;
    } else {
      fromBase = prev === 'day' ? dayBase : nightBase;
    }
    const origin = getToggleOrigin();
    const maxR = Math.max(
      Math.hypot(origin.x, origin.y),
      Math.hypot(W - origin.x, origin.y),
      Math.hypot(origin.x, H - origin.y),
      Math.hypot(W - origin.x, H - origin.y)
    ) + 90;
    wave = {
      from: fromBase,
      to: nextBase,
      toMode: next,
      start: now,
      duration: WAVE_MS,
      ox: origin.x,
      oy: origin.y,
      maxR,
    };
  }

  function releasePointer() {
    pointer.has = false;
    pointer.overUi = false;
  }

  /* ---------------- 事件 ---------------- */
  document.addEventListener('themechange', (e) => {
    const theme = e.detail && e.detail.theme;
    setMode(theme === 'light' ? 'day' : 'night');
  });

  window.addEventListener('pointermove', (e) => {
    if (e.pointerType === 'touch') return;
    pointer.has = true;
    pointer.cx = e.clientX;
    pointer.cy = e.clientY;
    pointer.overUi = !!(e.target && e.target.closest && e.target.closest('.home-columns, .nav'));
    pointer.seed = (pointer.seed + 1) % 100000;
  }, { passive: true });

  document.documentElement.addEventListener('pointerleave', releasePointer, { passive: true });
  window.addEventListener('mouseout', (e) => { if (!e.relatedTarget) releasePointer(); }, { passive: true });
  window.addEventListener('blur', releasePointer);

  window.addEventListener('scroll', () => { rectDirty = true; }, { passive: true });
  window.addEventListener('resize', () => {
    rectDirty = true;
    scheduleWordmark();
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

  if (wordHost && 'ResizeObserver' in window) {
    new ResizeObserver(scheduleWordmark).observe(wordHost);
  }

  /* ---------------- 启动 ---------------- */
  applyModeUI(mode);
  initButterflies();
  scheduleWordmark();
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(() => renderWordmark(true));
  }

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
    wake();
  }).catch((err) => {
    console.error('scene load failed', err);
  });
})();
