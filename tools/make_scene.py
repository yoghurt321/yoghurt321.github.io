"""生成首页像素风景背景（白昼 / 暮色）到 static/img/。

用法：python tools/make_scene.py
需要 Pillow 与 numpy；输出文件名固定为 scene-day.png / scene-dusk.png。
"""

from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw

W, H = 566, 240
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "static" / "img"

bayer = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], dtype=float) / 16.0
B1 = np.tile(bayer, (H // 4 + 1, W // 4 + 1))[:H, :W]
bayer2 = np.repeat(np.repeat(bayer, 2, 0), 2, 1)
B2 = np.tile(bayer2, (H // 8 + 1, W // 8 + 1))[:H, :W]
X, Y = np.meshgrid(np.arange(W), np.arange(H))

def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def pal(hs):
    return [rgb(h) for h in hs]

def polygon_mask(points):
    im = Image.new('L', (W, H), 0)
    ImageDraw.Draw(im).polygon([(int(round(x)), int(round(y))) for x, y in points], fill=255)
    return np.array(im) > 0

def ellipse_mask(cx, cy, rx, ry):
    return ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 <= 1.0

def paint(cv, mask, colors, t, dither=None):
    if not np.any(mask):
        return
    dither = B1 if dither is None else dither
    cols = np.array(colors, dtype=np.uint8)
    n = len(cols)
    if n == 1:
        cv[mask] = cols[0]
        return
    tc = np.clip(t, 0.0, 1.0) * (n - 1)
    lo = np.floor(tc).astype(int)
    hi = np.minimum(lo + 1, n - 1)
    frac = tc - lo
    idx = np.where(frac > dither, hi, lo)
    cv[mask] = cols[idx[mask]]

def paint_solid(cv, mask, color):
    cv[mask] = np.array(color, dtype=np.uint8)

def add_patch_noise(t, mask, amp, seed, freq=1):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, amp, (H, W))
    return t + n * mask

def mountain(cv, P, x, base, peak, halfw, colors, dither=None, snow=None, warm=None, seed=1):
    dither = B1 if dither is None else dither
    rng = np.random.default_rng(seed)
    # jagged silhouette: add small irregular vertices along both slopes
    left_pts = [(x - halfw, base)]
    right_pts = [(x + halfw, base)]
    for f in (0.78, 0.55, 0.32, 0.14):
        yy = peak + (base - peak) * f
        left_pts.append((x - halfw * f + rng.integers(-3, 4), yy + rng.integers(-2, 3)))
        right_pts.append((x + halfw * f + rng.integers(-3, 4), yy + rng.integers(-2, 3)))
    pts = left_pts[::-1] + [(x, peak)] + right_pts[::-1]
    mask = polygon_mask(pts)
    hgt = max(1, base - peak)
    yy = np.clip((Y - peak) / hgt, 0.0, 1.0)
    wy = np.maximum(0.07, yy)
    dx = np.clip((X - x) / (halfw * wy), -1.0, 1.0)
    # light left faces, dark right faces, progressively darker downslope
    t = 0.5 + 0.47 * dx + 0.13 * yy
    t += 0.05 * np.sin(X / 13.0 + Y / 21.0)
    paint(cv, mask, colors, t, dither)

    if warm is not None:
        # sunlit shoulders on upper-left faces
        hm = mask & (yy < 0.42) & (dx < 0.15)
        ht = (yy / 0.42) * 0.9 + 0.25 * np.maximum(dx, -0.4)
        paint(cv, hm, warm, ht, dither)

    if snow is not None:
        depth = 0.24 + rng.random() * 0.06
        edge = np.abs(X - x) / (halfw * np.maximum(0.08, yy)) + 0.4 * yy
        sm = mask & (yy < depth) & (edge < 0.78)
        st = 0.15 + (yy / depth) * 0.75 + 0.12 * (0.5 + 0.5 * dx)
        paint(cv, sm, snow, st, dither)
    return mask

def cloud_mask(blobs):
    m = np.zeros((H, W), dtype=bool)
    for cx, cy, rx, ry in blobs:
        m |= ellipse_mask(cx, cy, rx, ry)
    return m

def draw_cloud(cv, blobs, colors, dither, y0, y1, seed=1):
    m = cloud_mask(blobs)
    # soften underside with a few cut-off dithered pixels
    rng = np.random.default_rng(seed)
    t = 1.18 - 1.0 * np.clip((Y - y0) / (y1 - y0), 0, 1)
    t += 0.09 * np.sin(X / 17.0 + Y / 9.0)
    t += rng.normal(0, 0.035, (H, W))
    paint(cv, m, colors, t, dither)

def draw_pine(cv, x, base, height, width, colors, dither=None, seed=0):
    dither = B1 if dither is None else dither
    rng = np.random.default_rng(seed)
    x = int(round(x)); base = int(round(base)); height = int(round(height)); width = max(7, int(round(width)))
    trunk_h = max(3, int(height * 0.10))
    # trunk
    tw = max(1, int(round(width * 0.07)))
    cv[base - trunk_h:base + 2, x - tw:x + tw + 1] = rgb('#3b3235')
    # canopy
    top = base - height
    canopy_h = height - trunk_h
    tiers = max(4, int(round(height / 10.5)))
    cols = np.array(colors, dtype=np.uint8)
    n = len(cols)
    for k in range(tiers):
        f0 = k / tiers
        f1 = (k + 1.55) / tiers
        y0 = top + canopy_h * f0
        y1 = top + canopy_h * min(1.0, f1)
        halfw = (width * 0.5) * (0.20 + 0.80 * ((k + 1) / tiers))
        yi0 = int(math.ceil(y0))
        yi1 = int(math.ceil(y1))
        for yy in range(yi0, min(H, yi1 + 1)):
            if yy < 0:
                continue
            ry = (yy - y0) / max(1.0, y1 - y0)
            hw = max(1, int(round(halfw * (0.35 + 0.65 * ry))))
            # notches on alternating rows keep the silhouette jagged
            if yy % 3 == 1:
                hw = max(1, hw - 1)
            xl = max(0, x - hw); xr = min(W, x + hw + 1)
            if xl >= xr:
                continue
            xs = np.arange(xl, xr)
            dx = (xs - x) / max(1.0, hw)
            row_t = 0.44 + 0.44 * dx + 0.22 * ry
            # tips get a touch more light; branch undersides darker
            row_t += 0.10 * np.cos((xs - x) * 1.2 + seed)
            v = np.clip(row_t, 0, 1) * (n - 1)
            lo = np.floor(v).astype(int)
            hi = np.minimum(lo + 1, n - 1)
            idx = np.where((v - lo) > dither[yy, xl:xr], hi, lo)
            cv[yy, xl:xr] = cols[idx]
        # light snow/sun tips on the topmost few pixels
        if k == 0:
            cv[max(0, yi0):max(0, yi0 + 2), x] = cols[0]

def draw_flower_cluster(cv, cx, cy, colors, rng, size=1, density=8):
    cols = [rgb(c) for c in colors]
    for _ in range(density):
        dx = int(rng.integers(-size * 2, size * 2 + 1))
        dy = int(rng.integers(-size, size + 1))
        xx, yy = cx + dx, cy + dy
        if 2 <= xx < W - 2 and 1 <= yy < H - 1:
            c = cols[int(rng.integers(0, len(cols)))]
            cv[yy, xx] = c
            if rng.random() < 0.45:
                cv[yy + 1, xx] = cols[int(rng.integers(0, len(cols)))]

def build(theme):
    day = theme == 'day'
    rng = np.random.default_rng(42 if day else 77)
    cv = np.zeros((H, W, 3), dtype=np.uint8)

    # ---------- palettes ----------
    if day:
        sky = pal(['#dbe7f0', '#bfd7eb', '#99bcdf', '#7a9fd5', '#5d84c7', '#4a70b5', '#4263a4'])
        sun_halo = pal(['#efd2c2', '#f6dcc7', '#fbe9cf'])
        sun_core = pal(['#fff2d1', '#fff8e6'])
        cloud = pal(['#9fa9cf', '#bfc0da', '#dfd3de', '#f5e8d8', '#fff8e7'])
        far_m = pal(['#f1dfe8', '#dcc6e1', '#c0afd8', '#a299cf', '#8587c2'])
        mid_m = pal(['#e6d4e4', '#c4b4dd', '#9b97d3', '#737cc2', '#5262ac', '#3e4d90'])
        near_m = pal(['#6f73ae', '#505d9b', '#394983', '#2a366e', '#232c5f'])
        snow = pal(['#fff5e8', '#f1e3e7', '#d8cade'])
        warm = pal(['#f8d7c5', '#edc0c0', '#dbabbe'])
        meadow = pal(['#f2e9a7', '#e6dd8b', '#d2d17a', '#b4c772', '#8cab6a', '#668d63'])
        stream = pal(['#e2eff1', '#b8d6e9', '#8fb4d9', '#6c92c3'])
        pine_front = pal(['#d7ce78', '#84ad68', '#4d805f', '#2b5f57', '#173f47'])
        pine_back = pal(['#b8c08a', '#7f9d72', '#4d7763', '#2f5b55', '#1c434b'])
        fore = pal(['#3a7567', '#255956', '#18464b', '#123943', '#0d2f3b'])
        pink = ['#f6c3d3', '#eda5c3', '#d991c0', '#b980bd']
        lilac = ['#cbb7e8', '#aa92d4']
        white = ['#fff7ea', '#f6e7d7']
        green_hi = pal(['#d8d886', '#a9c978', '#6f9e69'])
    else:
        sky = pal(['#f7c3a6', '#eda1a3', '#d886a8', '#b767a7', '#8d4f99', '#633a86', '#3d2c6d'])
        sun_halo = pal(['#f4b59f', '#f8c3a7', '#fbd3b2'])
        sun_core = pal(['#ffe4bf', '#fff0d6'])
        cloud = pal(['#8e5a99', '#ae70a0', '#c98ba8', '#e4a9ad', '#ffd7c1'])
        far_m = pal(['#f8c7bc', '#e3a8b6', '#c48bb0', '#9c6ca6', '#775596'])
        mid_m = pal(['#e6a2b4', '#bb7fb2', '#8e5fa6', '#674691', '#4a387c', '#352c65'])
        near_m = pal(['#6b4d91', '#4e3d7b', '#392e66', '#292458', '#201c4a'])
        snow = pal(['#ffe9d6', '#f4c9bd', '#d5a6b6'])
        warm = pal(['#f7b993', '#e59b8e', '#cf8295'])
        meadow = pal(['#f7d393', '#edc17f', '#dca76d', '#bf8e65', '#9b7660', '#765e59'])
        stream = pal(['#ffe1d1', '#e6b6c2', '#b78bb7', '#8b69a4'])
        pine_front = pal(['#f7c788', '#c18d6f', '#735c69', '#3c4260', '#1a2740'])
        pine_back = pal(['#bf8b7d', '#8d6d78', '#5b4c6d', '#383558', '#20203f'])
        fore = pal(['#5a437c', '#3e3267', '#2d2558', '#231d4b', '#19163d'])
        pink = ['#ffc2cf', '#f2a0bd', '#d483b2', '#b16aad']
        lilac = ['#d8aee8', '#b68cd6']
        white = ['#fff0e1', '#f2d6c5']
        green_hi = pal(['#f6cf8b', '#d3aa73', '#a58265'])

    # ---------- sky ----------
    tsky = 1.0 - np.clip(Y / 155.0, 0, 1)
    tsky += 0.045 * np.sin(X / 85.0 + 0.4) + 0.012 * np.sin(X / 17.0)
    paint(cv, np.ones((H, W), dtype=bool), sky, tsky, B2)

    # ---------- sun & halo ----------
    sx, sy = 501, 29
    dist = np.sqrt((X - sx) ** 2 + (Y - sy) ** 2)
    halo_mask = dist < 25
    halo_fade = np.clip(1.0 - (dist - 10) / 15.0, 0, 1)
    halo_edge = halo_mask & (halo_fade > B2)
    ht = 1.0 - np.clip((dist - 10) / 15.0, 0, 1)
    paint(cv, halo_edge, sun_halo, ht, B2)
    paint(cv, dist < 10.5, sun_core, 0.25 + 0.4 * (dist / 10.5), B1)

    # ---------- clouds ----------
    left_blobs = [
        (30, 52, 46, 17), (64, 42, 34, 18), (100, 48, 34, 16), (18, 63, 36, 13),
        (131, 36, 24, 11), (44, 33, 24, 12)
    ]
    right_blobs = [
        (446, 67, 34, 12), (482, 61, 23, 13), (516, 70, 32, 12), (552, 64, 24, 10)
    ]
    draw_cloud(cv, left_blobs, cloud, B2, 20, 82, 11)
    draw_cloud(cv, right_blobs, cloud, B2, 38, 78, 12)

    # ---------- far mountains ----------
    far_specs = [
        (68, 150, 74, 72, 21), (165, 150, 86, 68, 22), (255, 150, 78, 62, 23),
        (372, 150, 74, 70, 24), (478, 150, 83, 74, 25), (552, 150, 78, 46, 26),
    ]
    for xi, base, peak, hw, sd in far_specs:
        mountain(cv, None, xi, base, peak, hw, far_m, B2, snow=snow, warm=warm, seed=sd)

    # ---------- main mountain range ----------
    mountain(cv, None, 105, 164, 95, 82, mid_m, B2, snow=snow, warm=warm, seed=31)
    mountain(cv, None, 485, 168, 93, 104, mid_m, B2, snow=snow, warm=warm, seed=32)
    mountain(cv, None, 305, 170, 80, 112, mid_m, B2, snow=snow, warm=warm, seed=33)
    mountain(cv, None, 385, 170, 99, 78, mid_m, B2, snow=None, warm=warm, seed=34)
    # near dark ridges, edges framed by trees
    mountain(cv, None, 498, 180, 108, 112, near_m, B2, snow=None, warm=None, seed=41)
    mountain(cv, None, 4, 172, 121, 86, near_m, B2, snow=None, warm=None, seed=42)

    # ---------- distant tree line ----------
    far_trees = [(214, 152, 24, 12), (236, 152, 30, 14), (258, 153, 21, 10), (286, 152, 26, 12),
                 (322, 152, 18, 9), (352, 153, 24, 11), (388, 152, 17, 9), (432, 153, 21, 10),
                 (462, 152, 26, 12)]
    for i, (x, b, h, w) in enumerate(far_trees):
        draw_pine(cv, x, b, h, w, pine_back, B1, seed=100 + i)

    # ---------- meadow ----------
    mtop = 148 + 4.0 * np.sin(X / 61.0) + 2.0 * np.sin(X / 21.0 + 1.2)
    mm = Y >= mtop
    yfrac = np.clip((Y - mtop) / 92.0, 0, 1)
    mt = 0.02 + 0.88 * yfrac + 0.10 * np.sin(X / 47.0 + Y / 30.0) + 0.04 * np.sin(X / 13.0)
    mt += rng.normal(0, 0.022, (H, W))
    paint(cv, mm, meadow, mt, B2)

    # brighter sunlit clearing bands
    for y0, amp in [(157, 0.33), (168, 0.27), (177, 0.22)]:
        bm = mm & (Y > y0) & (Y < y0 + 5) & (B1 < 0.55)
        bt = np.clip(mt - amp, 0, 1)
        paint(cv, bm, meadow, bt, B1)

    # stream
    stream_pts = [(365, 169), (392, 164), (430, 163), (472, 166), (510, 170), (538, 175),
                  (512, 178), (470, 177), (430, 176), (398, 174), (374, 173)]
    sm = polygon_mask(stream_pts) & mm
    st = 0.15 + 0.55 * np.clip((Y - 163) / 15.0, 0, 1) + 0.06 * np.sin(X / 14.0)
    paint(cv, sm, stream, st, B1)
    # sparkle dashes
    for xx, yy in [(392, 166), (421, 164), (452, 166), (480, 168), (501, 171), (414, 171), (469, 173)]:
        if sm[yy, xx]:
            cv[yy, xx:xx + 3] = rgb('#fff7e6') if day else rgb('#ffe6d0')

    # rocks
    for cx, cy, rx, ry in [(182, 165, 12, 5), (203, 169, 8, 3.5), (332, 155, 9, 4), (256, 160, 6, 2.5)]:
        rm = ellipse_mask(cx, cy, rx, ry)
        rt = 0.1 + 0.7 * np.clip((Y - (cy - ry)) / (2 * ry), 0, 1) + 0.2 * np.clip((X - cx) / rx, -1, 1)
        paint(cv, rm, pal(['#f7eedb', '#d3c7d8', '#a89fb8', '#7d7e9f']) if day else pal(['#f3cfb2', '#c69aa9', '#98778e', '#6c5b7d']), rt, B1)

    # ---------- foreground pines ----------
    back_trees = [
        (8, 177, 78, 28), (42, 176, 88, 32), (78, 176, 92, 34), (122, 177, 80, 28),
        (164, 178, 64, 24), (198, 180, 46, 18),
        (532, 179, 100, 34), (558, 184, 126, 40), (510, 178, 62, 24), (494, 178, 44, 17),
    ]
    for i, (x, b, h, w) in enumerate(back_trees):
        draw_pine(cv, x, b, h, w, pine_front, B1, seed=200 + i)

    front_trees = [
        (24, 183, 112, 38), (58, 184, 98, 34), (94, 185, 128, 44),
        (140, 184, 102, 36), (176, 183, 84, 28), (212, 182, 54, 20),
        (246, 181, 34, 13), (286, 181, 32, 12), (326, 181, 38, 14),
        (356, 180, 27, 10), (390, 180, 25, 9), (420, 181, 31, 12),
        (548, 185, 112, 38),
    ]
    for i, (x, b, h, w) in enumerate(front_trees):
        draw_pine(cv, x, b, h, w, pine_front, B1, seed=300 + i)

    # ---------- flowering bush on the right ----------
    bush_mask = np.zeros((H, W), dtype=bool)
    for cx, cy, rx, ry in [(505, 181, 30, 15), (536, 173, 28, 16), (562, 185, 24, 18), (488, 190, 20, 11)]:
        bush_mask |= ellipse_mask(cx, cy, rx, ry)
    bush_green = pal(['#8da577', '#557f67', '#355f5d', '#244850']) if day else pal(['#977274', '#684f69', '#443b5c', '#2a294a'])
    bt = 0.15 + 0.7 * np.clip((Y - 158) / 38.0, 0, 1) + 0.12 * np.sin(X / 8.0 + Y / 7.0)
    paint(cv, bush_mask, bush_green, bt, B1)
    for cx, cy, rx, ry, n, cols in [
        (500, 177, 20, 12, 42, pink), (530, 169, 18, 12, 46, pink),
        (552, 180, 16, 14, 40, pink), (492, 186, 13, 7, 20, lilac),
        (520, 182, 18, 8, 18, white), (542, 190, 14, 7, 12, white),
    ]:
        mm2 = ellipse_mask(cx, cy, rx, ry) & bush_mask
        ys, xs = np.where(mm2)
        picks = rng.choice(len(xs), size=min(n, len(xs)), replace=False)
        for j in picks:
            xx, yy = xs[j], ys[j]
            c = rgb(cols[int(rng.integers(0, len(cols)))])
            cv[yy, xx] = c
            if rng.random() < 0.35:
                cv[min(H - 1, yy + 1), xx] = c

    # ---------- foreground hill ----------
    ftop = 211 + 5.0 * np.sin(X / 39.0) + 2.5 * np.sin(X / 17.0 + 0.8)
    fm = Y >= ftop
    ft = 0.1 + 0.75 * np.clip((Y - 208) / 34.0, 0, 1) + 0.10 * np.sin(X / 10.0 + Y / 13.0)
    paint(cv, fm, fore, ft, B2)
    # grass flecks along the ridge
    ridge = fm & (Y < ftop + 5) & (B1 < 0.4)
    paint(cv, ridge, green_hi, 0.2, B1)

    # ---------- flowers & grass in the meadow ----------
    # meadow grass tufts
    for _ in range(170):
        cx = int(rng.integers(0, W))
        cy = int(rng.integers(155, 228))
        if mm[cy, cx] and not sm[cy, cx]:
            col = rgb(['#6f976a', '#8caf6e', '#b9c678'][int(rng.integers(0, 3))]) if day else rgb(['#7f6a5e', '#a17e60', '#c49a65'][int(rng.integers(0, 3))])
            cv[cy, cx] = col
            if rng.random() < 0.35:
                cv[cy, min(W - 1, cx + 1)] = col
    # flower clusters
    specs = [
        (34, 204, 9, 30, pink), (72, 209, 8, 26, lilac), (116, 215, 7, 22, pink),
        (160, 207, 8, 20, white), (216, 206, 7, 18, pink), (274, 202, 6, 15, white),
        (338, 208, 7, 16, lilac), (392, 218, 8, 22, pink), (444, 204, 9, 26, pink),
        (478, 213, 8, 24, white), (520, 224, 7, 18, pink), (56, 228, 7, 20, pink),
        (136, 230, 7, 18, white), (236, 224, 6, 14, pink), (404, 230, 7, 16, pink),
        (558, 213, 5, 14, lilac),
    ]
    for cx, cy, size, dens, cols in specs:
        draw_flower_cluster(cv, cx, cy, cols, rng, size=size // 4 + 1, density=dens)
    # fine bright sparkle flowers
    for _ in range(120):
        cx = int(rng.integers(0, W)); cy = int(rng.integers(150, 236))
        if mm[cy, cx] and not sm[cy, cx]:
            cols = white if rng.random() < 0.55 else pink
            cv[cy, cx] = rgb(cols[int(rng.integers(0, len(cols)))])

    # ---------- global print grain ----------
    grain_mask = (rng.random((H, W)) < 0.028) & (Y < 150)
    gy, gx = np.where(grain_mask)
    for yy, xx in zip(gy, gx):
        cv[yy, xx] = np.clip(cv[yy, xx].astype(int) + int(rng.choice([-18, 18])), 0, 255)

    return Image.fromarray(cv, 'RGB')

OUT.mkdir(parents=True, exist_ok=True)
for theme in ('day', 'dusk'):
    im = build(theme)
    # 2x nearest for crisp 1:1 desktop display at 1132x480
    big = im.resize((W * 2, H * 2), Image.Resampling.NEAREST)
    target = OUT / f"scene-{theme}.png"
    big.save(target, optimize=True)
    print(theme, 'saved', target.stat().st_size)
