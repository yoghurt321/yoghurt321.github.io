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
  const WAVE_MS = 900;
  const MAX_BUTTERFLIES = 6;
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
    lastIx: NaN,
    lastIy: NaN,
    travel: 0,
  };
  const butterflies = [];

  const wordHost = document.getElementById('sceneWord');
  const wordCanvas = document.getElementById('sceneWordCanvas');
  const wordCtx = wordCanvas ? wordCanvas.getContext('2d') : null;
  let wordWidth = 0;
  let wordRaf = 0;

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

  /* ---------------- 场景底图与波前过渡 ---------------- */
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

  /* ---------------- 鼠标交互 ---------------- */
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
      // object-position: center top —— 竖向不偏移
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

  function wake() {
    if (!ready || !visible || raf) return;
    lastTime = 0;
    raf = requestAnimationFrame(tick);
  }

  function spawnButterfly(ix, iy, mvx, mvy) {
    const rand = Math.random;
    const ang = rand() * Math.PI * 2;
    const rad = 24 + rand() * 42;
    const ox = Math.cos(ang) * rad;
    const oy = Math.sin(ang) * rad * 0.72 - 8;
    const moveAng = Math.atan2(mvy, mvx);
    butterflies.push({
      x: ix + ox * 0.7,
      y: iy + oy * 0.7,
      ox,
      oy,
      phase: rand() * Math.PI * 2,
      flutter: 0.006 + rand() * 0.006,
      amp: 5 + rand() * 7,
      vx: Math.cos(moveAng) * 0.024 + (rand() - 0.5) * 0.032,
      vy: -0.008 - rand() * 0.024,
      age: 0,
      life: 2600 + rand() * 1400,
      hue: rand() < 0.22 ? 1 : 0,
    });
  }

  function updateButterflies(dt, now) {
    const follow = pointer.inside && pointer.strength > 0.12;
    for (let i = butterflies.length - 1; i >= 0; i -= 1) {
      const b = butterflies[i];
      b.age += dt * (follow ? 1 : 2.2);
      if (follow) {
        const t = now * b.flutter + b.phase;
        const tx = pointer.ix + b.ox + Math.cos(t * 1.3) * b.amp + Math.sin(t * 2.7) * b.amp * 0.35;
        const ty = pointer.iy + b.oy + Math.sin(t * 1.7) * b.amp + Math.cos(t * 2.3) * b.amp * 0.35;
        const k = 1 - Math.exp(-dt / 240);
        const px = b.x;
        const py = b.y;
        b.x += (tx - b.x) * k;
        b.y += (ty - b.y) * k;
        b.vx = ((b.x - px) / Math.max(dt, 1)) * 0.7 + b.vx * 0.3;
        b.vy = ((b.y - py) / Math.max(dt, 1)) * 0.7 + b.vy * 0.3;
      } else {
        b.x += b.vx * dt;
        b.y += b.vy * dt - dt * 0.004;
        b.vx *= Math.exp(-dt / 1400);
      }
      if (b.age >= b.life || b.x < -30 || b.x > W + 30 || b.y < -30 || b.y > H + 30) {
        butterflies.splice(i, 1);
      }
    }
  }

  function drawButterflies(now) {
    if (!butterflies.length) return;
    const cell = 2;
    ctx.globalCompositeOperation = 'source-over';
    for (let i = 0; i < butterflies.length; i += 1) {
      const b = butterflies[i];
      const alpha = Math.min(1, b.age / 180) * Math.min(1, Math.max(0, (b.life - b.age) / 420));
      if (alpha <= 0.01) continue;
      const frame = BUTTERFLY_FRAMES[Math.floor(now * 0.014 + b.phase * 2.1) % 4];
      const pal = BUTTERFLY_PALETTES[mode][b.hue];
      const cols = frame[0].length;
      const rows = frame.length;
      const left = Math.round((b.x - cols * cell / 2) / cell) * cell;
      const top = Math.round((b.y - rows * cell / 2) / cell) * cell;
      ctx.globalAlpha = alpha;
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
      pointer.inside = !pointer.overUi && ix >= 0 && ix < W && iy >= 0 && iy < H;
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
        while (pointer.travel > 52 && spawned < 1 && butterflies.length < MAX_BUTTERFLIES) {
          pointer.travel -= 52;
          spawned += 1;
          if (!reduceMotion) spawnButterfly(pointer.ix, pointer.iy, dx, dy);
        }
        if (pointer.travel > 120) pointer.travel = 120;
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

    if (butterflies.length) updateButterflies(dt, now);
    if (pointer.strength > 0.004) drawPointer();
    if (butterflies.length) drawButterflies(now);

    const pointerBusy = Math.abs(pointer.target - pointer.strength) > 0.003;
    if (wave || butterflies.length || pointerBusy) {
      raf = requestAnimationFrame(tick);
    } else {
      lastTime = 0;
    }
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
      if (pointer.strength > 0.004 || butterflies.length) wake();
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
    wave = { from: fromBase, to: nextBase, toMode: next, start: now, duration: WAVE_MS };
    wake();
  }

  function releasePointer() {
    pointer.has = false;
    pointer.overUi = false;
    pointer.lastIx = NaN;
    pointer.lastIy = NaN;
    pointer.travel = 0;
    if (raf || wave || butterflies.length || pointer.strength > 0.002) wake();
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
    if (raf || wave || butterflies.length || pointer.strength > 0.002) {
      wake();
      return;
    }
    if (pointer.overUi) return;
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
    scheduleWordmark();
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

  if (wordHost && 'ResizeObserver' in window) {
    new ResizeObserver(scheduleWordmark).observe(wordHost);
  }

  /* ---------------- 启动 ---------------- */
  applyModeUI(mode);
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
    if (pointer.has || wave || butterflies.length) wake();
  }).catch((err) => {
    console.error('scene load failed', err);
  });
})();
