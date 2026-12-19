"""生成首页交互式像素风景的两套底图（白天暖色 / 夜晚冷色）。

用法：python tools/make_scene.py
需要 Pillow 与 numpy；输出 static/img/scene-day.png、scene-night.png。

构图与配色参考宽幅日落像素风景：
- 顶部蓝灰抖动天空，奶油色云团与右上太阳 / 月亮；
- 三座主体山：左侧暖紫雪山、中央蓝紫主峰（左坡亮蓝刻面、右坡深紫、脊线暖橙）、
  右侧深蓝大雪山（右坡大片金色受光面），后方衬浅奶油色远山；
- 左侧不规则针叶林与金色阔叶树，右侧暗林压边，谷底深青蓝林带；
- 大面积金黄草甸、横向暗绿草影、紫色岩石露头、浅蓝小湖；
- 右下大片粉紫花丛、左侧与底部野花，前景深青色草坡和橙色蝴蝶。
"""

from pathlib import Path
import math

import numpy as np
from PIL import Image

W, H = 566, 240
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "static" / "img"

bayer4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], dtype=float) / 16.0
B1 = np.tile(bayer4, (H // 4 + 1, W // 4 + 1))[:H, :W]
B2 = np.tile(np.repeat(np.repeat(bayer4, 2, 0), 2, 1), (H // 8 + 1, W // 8 + 1))[:H, :W]
X, Y = np.meshgrid(np.arange(W), np.arange(H))


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def pal(items):
    return [rgb(s) for s in items]


def hash01(*parts):
    v = 0
    for i, p in enumerate(parts):
        v = (v * 374761393 + int(p) * 668265263 + i * 1442695041) & 0xFFFFFFFF
    v = (v ^ (v >> 13)) * 1274126177 & 0xFFFFFFFF
    return ((v ^ (v >> 16)) & 0xFFFF) / 65535.0


def value_noise(seed, sx, sy):
    rng = np.random.default_rng(seed)
    gw = W // sx + 3
    gh = H // sy + 3
    grid = rng.random((gh, gw))
    fx = np.arange(W) / float(sx)
    fy = np.arange(H) / float(sy)
    x0 = fx.astype(int)
    y0 = fy.astype(int)
    tx = fx - x0
    ty = fy - y0
    tx = tx * tx * (3 - 2 * tx)
    ty = ty * ty * (3 - 2 * ty)
    a = grid[y0][:, x0]
    b = grid[y0][:, x0 + 1]
    c = grid[y0 + 1][:, x0]
    d = grid[y0 + 1][:, x0 + 1]
    tx = tx[None, :]
    ty = ty[:, None]
    return a * (1 - tx) * (1 - ty) + b * tx * (1 - ty) + c * (1 - tx) * ty + d * tx * ty


N1 = value_noise(11, 40, 26)
N2 = value_noise(12, 17, 13)
N3 = value_noise(13, 7, 6)
N4 = value_noise(99, 2, 2)


def ellipse_mask(cx, cy, rx, ry):
    return ((X - cx) / max(rx, 0.01)) ** 2 + ((Y - cy) / max(ry, 0.01)) ** 2 <= 1.0


def dilate(mask, r=1):
    out = mask.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx == 0 and dy == 0:
                continue
            if abs(dx) + abs(dy) > r + 1:
                continue
            sh = np.zeros_like(mask)
            ys = slice(max(0, dy), H + min(0, dy))
            xs = slice(max(0, dx), W + min(0, dx))
            yd = slice(max(0, -dy), H + min(0, -dy))
            xd = slice(max(0, -dx), W + min(0, -dx))
            sh[ys, xs] = mask[yd, xd]
            out |= sh
    return out


def paint(cv, mask, colors, t, dither=None):
    if not np.any(mask):
        return
    dither = B2 if dither is None else dither
    cols = np.array(colors, dtype=np.uint8)
    n = len(cols)
    if n == 1:
        cv[mask] = cols[0]
        return
    tc = np.clip(t, 0.0, 1.0) * (n - 1)
    if np.ndim(tc) == 0:
        tc = np.full((H, W), float(tc), dtype=float)
    lo = np.floor(tc).astype(int)
    hi = np.minimum(lo + 1, n - 1)
    frac = tc - lo
    idx = np.where(frac > dither, hi, lo)
    cv[mask] = cols[idx[mask]]


def smooth_ridge(points, seed=0, wobble=0.18):
    """按控制点连线后做极轻微的平滑：保留山峰的尖角与宽缓山坡，避免锯齿和圆顶。"""
    pts = np.array(points, dtype=float)
    xs = np.arange(W, dtype=float)
    base = np.interp(xs, pts[:, 0], pts[:, 1], left=pts[0, 1], right=pts[-1, 1])
    out = base.copy()
    out[1:-1] = 0.24 * base[:-2] + 0.52 * base[1:-1] + 0.24 * base[2:]
    if wobble:
        for i in range(W):
            out[i] += wobble * (hash01(i // 2, seed) - 0.5) * 1.0 + wobble * 0.25 * math.sin(i * 0.5 + seed)
    return out


def ridge_mask(R, x0=0, x1=W - 1):
    return (X >= x0) & (X <= x1) & (Y >= R[X])


# ---------------------------------------------------------------- 天空 / 云 / 日月


def draw_cloud(cv, P, blobs, seed, floor=None, opacity=1.0, dither=B2):
    """奶油色云团：边缘用密度阈值 + 有序抖动溶进天空，像参考图一样是半调过渡。"""
    dens = np.zeros((H, W), dtype=float)
    for cx, cy, rx, ry in blobs:
        wob = 0.12 * np.sin(X * 0.37 + Y * 0.21 + seed + cx * 0.11) + 0.08 * np.sin(X * 0.9 - Y * 0.5 + seed * 0.7)
        q = ((X - cx) / (rx * (1.0 + wob))) ** 2 + ((Y - cy) / (ry * (1.0 + wob * 0.8))) ** 2
        dens = np.maximum(dens, np.clip(1.45 - q, 0.0, 1.0))
    if floor is not None:
        dens *= np.clip((floor + 2.5 - Y) / 4.5, 0.0, 1.0)
    vis = (dens * 1.25 * opacity) > (0.12 + 0.95 * dither)
    if not np.any(vis):
        return vis
    t = (0.06 + 0.52 * np.clip((Y - 2.0) / 54.0, 0, 1)
         + 0.10 * np.sin(X / 19.0 + Y / 11.0 + seed)
         + 0.12 * (N2 - 0.5))
    t -= 0.10 * np.clip(dens - 0.35, 0, 1)
    paint(cv, vis, P["cloud"], t, dither)
    top = min(cy - ry for _, cy, _, ry in blobs)
    crown = vis & (Y < top + 9.0) & (B1 < 0.6)
    paint(cv, crown, P["cloud"][:2], 0.10, B1)
    if floor is not None:
        under = vis & (Y > floor - 3.5) & (B1 < 0.55)
        paint(cv, under, P["cloud"][2:], 0.72, B1)
    return vis


def draw_sun_moon(cv, P, night):
    sx, sy = 500, 37
    dist = np.sqrt((X - sx) ** 2 + (Y - sy) ** 2)
    if night:
        halo = (dist < 24) & ((1.0 - np.clip((dist - 8) / 16.0, 0, 1)) > B2)
        paint(cv, halo, P["halo"], np.clip((dist - 6) / 18.0, 0, 1), B2)
        paint(cv, dist < 8.2, P["orb"], 0.10 + 0.42 * (dist / 8.2), B1)
        for cx, cy, rr in [(-2.6, -1.8, 2.0), (3.0, 1.4, 1.6), (-0.8, 3.6, 1.3), (1.5, -3.6, 1.2)]:
            cm = ellipse_mask(sx + cx, sy + cy, rr, rr) & (B1 < 0.62) & (dist < 6.8)
            cv[cm] = rgb("#9dc6d8")
        rim = (dist < 8.2) & (dist > 6.3) & ((X - sx) < 0.6) & (B1 < 0.55)
        cv[rim] = rgb("#f8feff")
    else:
        halo = (dist < 24) & ((1.0 - np.clip((dist - 7) / 17.0, 0, 1)) > B2)
        paint(cv, halo, P["halo"], np.clip((dist - 5) / 19.0, 0, 1), B2)
        for k in range(16):
            ang = k * math.tau / 16 + 0.22
            for rr in range(12, 22, 3):
                px = int(round(sx + math.cos(ang) * rr))
                py = int(round(sy + math.sin(ang) * rr * 0.86))
                if 0 <= px < W - 1 and 0 <= py < H - 1 and B1[py, px] < 0.30:
                    cv[py, px] = P["halo"][-1]
        paint(cv, dist < 8.6, P["orb"], 0.10 + 0.38 * (dist / 8.6), B1)
        cv[dist < 4.2] = P["orb"][-1]


# ---------------------------------------------------------------- 山体


def paint_far_snow(cv, P):
    pts = [
        (66, 74), (92, 69), (118, 64), (144, 60), (166, 56), (186, 53),
        (204, 54), (222, 58), (240, 63), (258, 68), (278, 72), (298, 74),
        (318, 70), (340, 65), (360, 61), (380, 58), (400, 55), (418, 56),
        (436, 61), (452, 64), (470, 66), (490, 64), (510, 60), (530, 57),
        (548, 58), (566, 62),
    ]
    R = smooth_ridge(pts, 801, 0.18)
    mask = ridge_mask(R, 60, 566)
    d = Y - R[X]
    df = np.clip(d / 44.0, 0, 1)
    strata = 0.07 * np.sin(Y * 0.42 + X * 0.16 + 0.7) + 0.05 * np.sin((X + Y) * 0.13 + 1.0)
    t = 0.20 + 0.40 * df + strata + 0.13 * (N2 - 0.5) + 0.08 * (N3 - 0.5)
    paint(cv, mask, P["far_snow"], t, B2)
    warm_op = np.clip(1.5 * (N2 - 0.34), 0, 1)
    wm = mask & (df < 0.68) & (warm_op > B2 * 1.02)
    paint(cv, wm, P["far_warm"], 0.24 + 0.38 * df + 0.12 * (N3 - 0.5), B2)
    sm = mask & (np.sin(X * 0.24 + Y * 0.18 + 1.0) > 0.62) & (df < 0.66) & (B2 < 0.44)
    paint(cv, sm, P["snow"], 0.30 + 0.28 * (N2 - 0.5), B2)
    return R


def paint_left_mountain(cv, P):
    pts = [
        (-4, 88), (-1, 86), (14, 80), (28, 73), (42, 64), (53, 56),
        (63, 49), (69, 43), (75, 45), (84, 50), (98, 56),
        (112, 62), (128, 68), (144, 75), (162, 81), (184, 86),
        (205, 91), (224, 95),
    ]
    R = smooth_ridge(pts, 501, 0.16)
    mask = ridge_mask(R, -4, 226)
    d = Y - R[X]
    h = np.maximum(10.0, 100.0 - R[X])
    df = np.clip(d / h, 0, 1)
    strata = (0.05 * np.sin(Y * 0.24 + X * 0.10 + 0.5)
              + 0.05 * np.sin((X + Y) * 0.12 + 1.2)
              + 0.07 * (N3 - 0.5))
    t = 0.26 + 0.40 * df + strata + 0.13 * (N2 - 0.5) + 0.08 * (N3 - 0.5)
    paint(cv, mask, P["left_mtn"], t, B2)

    # 左坡下部的紫蓝阴影
    lsh = mask & (X < 63) & (df > 0.16) & ((0.25 + 0.75 * (1 - df)) > B2 * 0.85)
    paint(cv, lsh, P["left_shadow"], 0.26 + 0.50 * df + 0.08 * strata, B2)

    # 右侧暖色受光面（奶油 / 桃色），只覆盖右坡上半部
    op = np.clip(1.9 * (1 - ((X - 103) / 52.0) ** 2 - ((Y - 55) / 22.0) ** 2), 0, 1)
    wm = mask & (X > 68) & (df < 0.86) & (op > B2 * 1.02)
    wt = 0.16 + 0.46 * np.clip((Y - 45) / 30.0, 0, 1) + strata * 0.6 + 0.11 * (N2 - 0.5)
    paint(cv, wm, P["left_warm"], wt, B2)

    # 山顶与右坡的奶油色雪带
    rill = np.sin(X * 0.30 + Y * 0.24 + 0.8)
    snow_depth = 1.4 + 4.8 * np.clip(rill, 0, 1) + 2.0 * np.clip(np.sin((X - 83) * 0.14), 0, 1)
    sm = mask & (X > 48) & (d < snow_depth) & (B2 < 0.58)
    paint(cv, sm, P["snow"], 0.26 + 0.38 * np.clip(d / 10.0, 0, 1), B2)
    rills = mask & (X > 65) & (df < 0.64) & (np.sin(X * 0.40 - Y * 0.16 + 1.0) > 0.78) & (B1 < 0.30)
    paint(cv, rills, P["left_warm"], 0.22, B1)

    # 山脚与森林交界处的橄榄褐色
    base = mask & (df > 0.78) & ((df - 0.78) * 2.5 > B2)
    paint(cv, base, P["left_shadow"], 0.74 + 0.18 * (N2 - 0.5), B2)
    return R


def paint_central_mountain(cv, P):
    pts = [
        (184, 99), (200, 92), (216, 84), (232, 75), (247, 67), (260, 60),
        (272, 54), (281, 50), (288, 46), (294, 50), (302, 55),
        (312, 61), (322, 67), (332, 72), (340, 75),
        (348, 72), (355, 66), (362, 61), (368, 60), (375, 64),
        (384, 71), (395, 79), (408, 86), (422, 92), (442, 98),
    ]
    R = smooth_ridge(pts, 601, 0.14)
    mask = ridge_mask(R, 182, 444)
    d = Y - R[X]
    h = np.maximum(12.0, 104.0 - R[X])
    df = np.clip(d / h, 0, 1)
    strata = (0.05 * np.sin(Y * 0.22 + X * 0.10 + 1.1)
              + 0.05 * np.sin((X - Y) * 0.11 + 0.4)
              + 0.08 * (N3 - 0.5))
    t = 0.26 + 0.40 * df + strata + 0.12 * (N2 - 0.5) + 0.08 * (N3 - 0.5)
    paint(cv, mask, P["mid_mtn"], t, B2)

    # 右坡深紫（主峰右侧与副峰）
    pu_op = np.clip(1.55 * ((X - 288) / 58.0) + 0.30 - 0.20 * df, 0, 1)
    pm = mask & (X > 286) & (pu_op > B2 * 0.96)
    paint(cv, pm, P["mid_purple"], 0.28 + 0.44 * df + strata * 0.6 + 0.11 * (N2 - 0.5), B2)

    # 副峰保留薰衣草紫与暖边
    sec = mask & (X > 338) & (X < 406) & (df < 0.64)
    paint(cv, sec, P["mid_mtn"], 0.30 + 0.32 * df + strata + 0.12 * (N2 - 0.5), B2)

    # 左坡下部的亮蓝刻面
    bop = np.clip(1.9 * (1 - ((X - 240) / 32.0) ** 2 - ((Y - 78) / 14.0) ** 2), 0, 1)
    bm = mask & (X < 290) & (df > 0.26) & (bop > B2 * 1.02)
    bt = 0.18 + 0.48 * np.clip(df / 0.85, 0, 1) + strata + 0.12 * (N2 - 0.5)
    paint(cv, bm, P["mid_blue"], bt, B2)

    # 峰顶和右侧脊线的暖奶油 / 桃色受光带
    warm_wave = 0.40 + 0.60 * np.sin((X - 238) * 0.10 + 0.35)
    wdepth = 1.5 + 4.8 * warm_wave * (0.45 + 0.55 * np.clip((X - 282) / 50.0, 0, 1))
    wm = mask & (X > 272) & (X < 400) & (d < wdepth) & (B2 < 0.82)
    paint(cv, wm, P["mid_warm"], 0.20 + 0.48 * np.clip(d / 8.0, 0, 1), B2)

    # 奶油色雪块与雪沟
    snow_d = 1.2 + 3.0 * np.clip(np.sin((X - 250) * 0.10 + 1.2), 0, 1) + 1.8 * (N2 - 0.5)
    sm = mask & (d < snow_d + 2.0) & (X < 342) & (B2 < 0.52)
    paint(cv, sm, P["snow"], 0.24 + 0.40 * np.clip(d / 9.0, 0, 1), B2)
    rill = mask & (df < 0.68) & (np.sin(X * 0.34 + Y * 0.26 + 0.5) > 0.80) & (B1 < 0.32)
    paint(cv, rill, P["snow"], 0.45 + 0.22 * (N2 - 0.5), B1)

    # 山脚蓝灰过渡
    low = mask & (df > 0.72) & ((df - 0.65) * 2.2 > B2)
    paint(cv, low, P["mid_blue"], 0.62 + 0.22 * (N2 - 0.5), B2)
    return R


def paint_right_mountain(cv, P):
    pts = [
        (338, 101), (360, 95), (382, 88), (402, 80), (418, 72), (430, 64),
        (440, 56), (447, 51), (452, 46), (457, 49), (463, 54),
        (471, 59), (481, 64), (493, 67), (505, 70), (518, 72),
        (529, 69), (538, 65), (546, 62), (554, 64), (561, 68), (566, 71),
    ]
    R = smooth_ridge(pts, 701, 0.16)
    mask = ridge_mask(R, 336, 566)
    d = Y - R[X]
    h = np.maximum(10.0, 102.0 - R[X])
    df = np.clip(d / h, 0, 1)
    strata = (0.05 * np.sin(Y * 0.20 + X * 0.10 + 2.1)
              + 0.05 * np.sin((X - Y) * 0.11 + 0.6)
              + 0.08 * (N3 - 0.5))
    t = 0.29 + 0.40 * df + strata + 0.12 * (N2 - 0.5) + 0.08 * (N3 - 0.5)
    paint(cv, mask, P["right_mtn"], t, B2)

    # 左坡上部的薰衣草色宽斜带（用低频噪声打散，避免规则条纹）
    stripe = np.sin(X * 0.13 - Y * 0.07 + 1.3) + 0.85 * (N3 - 0.5)
    lav = mask & (X < 458) & ((((stripe > 0.10) & (df < 0.62)) | (df < 0.09))) & (B2 < 0.66)
    paint(cv, lav, P["right_lav"], 0.26 + 0.36 * df + strata * 0.5 + 0.11 * (N2 - 0.5), B2)

    # 深靛蓝暗带（左下 / 下部）
    dark_stripe = np.sin((X + Y) * 0.11 + 0.5) + 0.9 * (N2 - 0.5)
    dark = mask & (X < 466) & (df > 0.46) & (dark_stripe > 0.02) & (B2 < 0.62)
    paint(cv, dark, P["right_mtn"], 0.78 + 0.16 * (N2 - 0.5), B2)

    # 右坡大片金色受光面
    gop = np.clip(2.0 * (1 - ((X - 491) / 50.0) ** 2 - ((Y - 62) / 23.0) ** 2), 0, 1)
    gm = mask & (X > 450) & (df < 0.92) & (gop > B2 * 0.98)
    gt = 0.16 + 0.42 * np.clip(df / 0.65, 0, 1) + 0.08 * np.sin(X * 0.24 + Y * 0.30) + 0.10 * (N2 - 0.5)
    paint(cv, gm, P["right_gold"], gt, B2)

    # 金色面上的暖粉 / 奶油雪沟
    rill = np.sin(X * 0.26 + Y * 0.30 + 0.7)
    sm = mask & (X > 450) & (X < 540) & (df < 0.60) & (rill > 0.68) & (B1 < 0.42) & (B2 < 0.78)
    paint(cv, sm, P["right_pink"], 0.28 + 0.36 * (N2 - 0.5) + 0.22 * df, B1)

    # 峰顶奶油雪冠
    cm = mask & (d < 1.5 + 2.8 * np.clip(np.sin(X * 0.42 + 0.5), 0, 1)) & (X > 430) & (X < 540) & (B2 < 0.54)
    paint(cv, cm, P["snow"], 0.24 + 0.32 * np.clip(d / 7.0, 0, 1), B2)

    # 最右侧较暗的副峰
    fop = np.clip((X - 522) / 38.0, 0, 1)
    fm = mask & (X > 518) & (fop > B2 * 0.8)
    paint(cv, fm, P["right_lav"], 0.58 + 0.24 * df + 0.10 * (N2 - 0.5), B2)
    return R


def paint_foothills(cv, P):
    pts = [
        (0, 83), (60, 86), (120, 89), (180, 92), (235, 95), (290, 96.5),
        (340, 96), (390, 95), (435, 93), (475, 90), (510, 87), (540, 83), (566, 79),
    ]
    R = smooth_ridge(pts, 901, 0.45)
    bumps = np.zeros(W)
    rng = np.random.default_rng(902)
    x = 0
    while x < W:
        bw = int(rng.integers(3, 7))
        bh = float(rng.uniform(1.5, 4.8))
        for i in range(bw):
            if x + i < W:
                u = abs(i - (bw - 1) / 2.0) / max(1.0, bw / 2.0)
                bumps[x + i] = max(bumps[x + i], bh * (1 - u * 0.9))
        x += int(rng.integers(4, 9))
    R2 = R - bumps
    mask = ridge_mask(R2, 0, 566)
    df = np.clip((Y - R2[X]) / 26.0, 0, 1)
    t = 0.14 + 0.55 * df + 0.11 * (N2 - 0.5) + 0.09 * np.sin(X * 0.3 + Y * 0.2)
    paint(cv, mask, P["foot_hill"], t, B2)
    return R2


# ---------------------------------------------------------------- 树木


def draw_trunk(cv, x, base, top_y, width, ramp, lean=0.0):
    cols = np.array(ramp, dtype=np.uint8)
    n = len(cols)
    span = max(1.0, base - top_y)
    for yy in range(max(0, int(top_y)), min(H, int(base) + 2)):
        f = (base - yy) / span
        px = int(round(x + lean * (1.0 - f)))
        if px < 1 or px >= W - 2:
            continue
        dark = cols[min(n - 1, 3)]
        mid = cols[min(n - 1, 2)]
        light = cols[min(n - 1, 1)]
        if yy >= base - 1:
            cv[yy, max(0, px - 1):min(W, px + 2)] = dark
        if width >= 26:
            cv[yy, px - 1] = dark
            cv[yy, px] = mid
            cv[yy, px + 1] = light
        else:
            cv[yy, px] = mid
            cv[yy, px + 1] = light


def draw_pine(cv, x, base, height, width, ramp, seed, trunk_ramp, lean=0.0, fluff=1.0):
    """不规则的层叠针叶树：左右枝盘错落、有粗有细，受光面偏金黄，背光面偏深青。"""
    rng = np.random.default_rng(seed)
    base = int(round(base))
    height = max(6, int(round(height)))
    width = max(5, int(round(width)))
    top = base - height
    canopy_bottom = base - max(1, int(round(height * 0.05)))
    canopy_h = max(4, canopy_bottom - top)

    if trunk_ramp is not None:
        draw_trunk(cv, x, base, base - height * 0.18, width, trunk_ramp, lean)

    mask = np.zeros((H, W), dtype=bool)
    n = max(4, int(round(height / 6.0)))
    for k in range(n):
        f = (k + 0.5) / n
        cy = top + canopy_h * (f ** 0.90)
        spx = x + lean * (1.0 - f)
        max_half = width * 0.5 * (0.18 + 0.82 * (f ** 0.78))
        for side in (-1, 1):
            ext = max_half * fluff * float(rng.uniform(0.58, 1.26))
            cx = spx + side * ext * 0.62
            rx = max(1.8, ext * 0.66)
            ry = max(1.5, canopy_h / n * float(rng.uniform(0.68, 1.22)))
            cyy = cy + float(rng.uniform(-0.8, 2.4))
            mask |= ellipse_mask(cx, cyy, rx, ry)
        mask |= ellipse_mask(spx, cy, max(1.5, width * 0.18), max(1.4, canopy_h / n * 0.72))

    # 顶部树尖
    mask |= ellipse_mask(x + lean, top + max(1.5, height * 0.05), max(1.4, width * 0.14), max(2.2, height * 0.10))
    # 伸出的个别长枝
    for _ in range(3):
        f = float(rng.uniform(0.44, 0.92))
        side = -1 if rng.random() < 0.5 else 1
        cy = top + canopy_h * f
        spx = x + lean * (1.0 - f)
        ext = width * 0.5 * fluff * float(rng.uniform(0.86, 1.24))
        mask |= ellipse_mask(spx + side * ext * 0.86, cy + 1.8, max(2.0, width * 0.14), max(1.5, height * 0.036))
    mask &= (Y >= top - 1) & (Y <= canopy_bottom + 1) & (X >= x - width * 0.92 - 4) & (X <= x + width * 0.92 + 4)
    if not np.any(mask):
        return
    # 让轮廓边缘出现参差的枝叶缺口，避免圆润的椭圆堆叠感
    inner = (mask & np.roll(mask, 1, 0) & np.roll(mask, -1, 0)
             & np.roll(mask, 1, 1) & np.roll(mask, -1, 1))
    edge = mask & (~inner)
    mask &= ~(edge & (N4 < 0.44))
    if not np.any(mask):
        return
    ys, xs = np.where(mask)
    f_y = np.clip((Y[ys, xs] - top) / float(canopy_h), 0, 1)
    spx = x + lean * (1.0 - f_y)
    half = np.maximum(2.0, width * 0.5 * (0.18 + 0.82 * (f_y ** 0.78)) * fluff)
    dx = np.clip((X[ys, xs] - spx) / half, -1.25, 1.25)
    lit = np.clip(0.5 + 0.5 * dx, 0, 1)
    shade = (0.20 + 0.52 * (1.0 - lit) + 0.14 * f_y
             + 0.11 * np.sin(X[ys, xs] * 1.25 + Y[ys, xs] * 0.65 + seed * 0.7)
             + 0.15 * (N2[ys, xs] - 0.5) + 0.09 * (N3[ys, xs] - 0.5))
    shade += 0.10 * (np.array([hash01(seed + 7, int(yy) // 3) for yy in Y[ys, xs]]) - 0.5)
    cols = np.array(ramp, dtype=np.uint8)
    ncol = len(cols) - 1
    v = np.clip(shade, 0, 1) * ncol
    lo = np.floor(v).astype(int)
    hi = np.minimum(lo + 1, ncol)
    idx = np.where((v - lo) > B1[ys, xs], hi, lo)
    cv[ys, xs] = cols[idx]
    tip = (dx > 0.46) & (B1[ys, xs] < 0.28)
    cv[ys[tip], xs[tip]] = cols[np.maximum(0, lo[tip] - 1)]
    dark = (dx < -0.28) & (B2[ys, xs] < 0.32)
    cv[ys[dark], xs[dark]] = cols[np.minimum(ncol, hi[dark] + 1)]


def draw_bushy_tree(cv, x, base, height, width, ramp, seed, trunk_ramp=None, lean=0.0):
    """不规则的圆冠金色阔叶树 / 深绿灌木。"""
    rng = np.random.default_rng(seed)
    base = int(round(base))
    height = max(5, int(round(height)))
    width = max(5, int(round(width)))
    top = base - height
    crown_cy = base - height * 0.60
    crown_rx = width * 0.5
    crown_ry = height * 0.40

    if trunk_ramp is not None:
        draw_trunk(cv, x, base, base - height * 0.44, width, trunk_ramp, lean)

    mask = np.zeros((H, W), dtype=bool)
    for i in range(9):
        ang = i * math.tau / 9.0 + rng.uniform(-0.25, 0.25)
        rad = rng.uniform(0.28, 0.72)
        ox = math.cos(ang) * rad * crown_rx * 0.75
        oy = math.sin(ang) * rad * crown_ry * 0.70
        rx = crown_rx * rng.uniform(0.34, 0.58)
        ry = crown_ry * rng.uniform(0.36, 0.60)
        mask |= ellipse_mask(x + lean * 0.5 + ox, crown_cy + oy, rx, ry)
    mask |= ellipse_mask(x + lean * 0.5, crown_cy - crown_ry * 0.15, crown_rx * 0.55, crown_ry * 0.55)
    mask &= (Y >= top + 1) & (Y <= base - max(1, int(height * 0.16)))
    if not np.any(mask):
        return
    ys, xs = np.where(mask)
    fy = np.clip((Y[ys, xs] - (crown_cy - crown_ry)) / max(1.0, crown_ry * 2.0), 0, 1)
    dx = np.clip((X[ys, xs] - x) / max(1.0, crown_rx), -1.2, 1.2)
    lit = np.clip(0.5 + 0.5 * dx, 0, 1)
    shade = (0.14 + 0.48 * (1.0 - lit) + 0.16 * fy
             + 0.14 * np.sin(X[ys, xs] * 0.85 + Y[ys, xs] * 0.55 + seed * 0.6)
             + 0.18 * (N2[ys, xs] - 0.5) + 0.09 * (N3[ys, xs] - 0.5))
    shade += 0.10 * (np.array([hash01(seed + 3, int(xx) // 2 + int(yy) // 2) for xx, yy in zip(X[ys, xs], Y[ys, xs])]) - 0.5)
    cols = np.array(ramp, dtype=np.uint8)
    ncol = len(cols) - 1
    v = np.clip(shade, 0, 1) * ncol
    lo = np.floor(v).astype(int)
    hi = np.minimum(lo + 1, ncol)
    idx = np.where((v - lo) > B1[ys, xs], hi, lo)
    cv[ys, xs] = cols[idx]
    tip = (dx > 0.35) & (B1[ys, xs] < 0.40)
    cv[ys[tip], xs[tip]] = cols[np.maximum(0, lo[tip] - 1)]
    dark = (fy > 0.62) & (B2[ys, xs] < 0.34)
    cv[ys[dark], xs[dark]] = cols[np.minimum(ncol, hi[dark] + 1)]


def draw_bush_mound(cv, cx, cy, rx, ry, ramp, seed):
    rng = np.random.default_rng(seed)
    mask = np.zeros((H, W), dtype=bool)
    for i in range(6):
        ox = rng.uniform(-rx * 0.62, rx * 0.62)
        oy = rng.uniform(-ry * 0.25, ry * 0.25)
        mask |= ellipse_mask(cx + ox, cy + oy, rx * rng.uniform(0.35, 0.60), ry * rng.uniform(0.55, 0.95))
    mask &= Y <= cy + ry + 2
    if not np.any(mask):
        return mask
    ys, xs = np.where(mask)
    fy = np.clip((Y[ys, xs] - (cy - ry)) / max(1.0, ry * 2.0), 0, 1)
    dx = np.clip((X[ys, xs] - cx) / max(1.0, rx), -1, 1)
    shade = 0.18 + 0.36 * (0.5 - 0.5 * dx) + 0.26 * fy + 0.18 * (N2[ys, xs] - 0.5) + 0.10 * (N3[ys, xs] - 0.5)
    cols = np.array(ramp, dtype=np.uint8)
    ncol = len(cols) - 1
    v = np.clip(shade, 0, 1) * ncol
    lo = np.floor(v).astype(int)
    hi = np.minimum(lo + 1, ncol)
    idx = np.where((v - lo) > B1[ys, xs], hi, lo)
    cv[ys, xs] = cols[idx]
    return mask


# ---------------------------------------------------------------- 草甸 / 湖 / 花


def grass_ground(xs):
    return (99.5 + 1.6 * np.sin(xs / 70.0 + 0.5) + 1.1 * np.sin(xs / 23.0 + 1.4)
            - 4.0 * np.exp(-((xs - 15.0) / 70.0) ** 2)
            + 1.5 * np.exp(-((xs - 525.0) / 80.0) ** 2))


def draw_rock(cv, cx, cy, rx, ry, P, seed):
    rng = np.random.default_rng(seed)
    mask = np.zeros((H, W), dtype=bool)
    for i in range(3):
        ox = rng.uniform(-rx * 0.35, rx * 0.35)
        oy = rng.uniform(-ry * 0.15, ry * 0.20)
        mask |= ellipse_mask(cx + ox, cy + oy, rx * rng.uniform(0.55, 0.82), ry * rng.uniform(0.60, 0.90))
    mask &= Y <= cy + ry * 0.95
    if not np.any(mask):
        return mask
    ys, xs = np.where(mask)
    fy = np.clip((Y[ys, xs] - (cy - ry)) / max(1.0, ry * 2.0), 0, 1)
    dx = np.clip((X[ys, xs] - cx) / max(1.0, rx), -1, 1)
    shade = 0.16 + 0.38 * (0.5 - 0.5 * dx) + 0.34 * fy + 0.16 * (N2[ys, xs] - 0.5)
    cols = np.array(P["rock"], dtype=np.uint8)
    ncol = len(cols) - 1
    v = np.clip(shade, 0, 1) * ncol
    lo = np.floor(v).astype(int)
    hi = np.minimum(lo + 1, ncol)
    idx = np.where((v - lo) > B2[ys, xs], hi, lo)
    cv[ys, xs] = cols[idx]
    hi_m = (fy < 0.34) & (B1[ys, xs] < 0.55)
    cv[ys[hi_m], xs[hi_m]] = np.array(P["rock_hi"], dtype=np.uint8)[1]
    lo_m = (fy > 0.66) & (B2[ys, xs] < 0.45)
    cv[ys[lo_m], xs[lo_m]] = cols[-1]
    return mask


def scatter_blossoms(cv, area, rng, count, sets, size=2, stems=False, stem_cols=None):
    ys_all, xs_all = np.where(area)
    if len(xs_all) == 0 or count <= 0:
        return
    stem_cols = stem_cols or [rgb("#6a7f5e"), rgb("#55705a"), rgb("#456056")]
    for _ in range(count):
        i = int(rng.integers(0, len(xs_all)))
        px = int(xs_all[i])
        py = int(ys_all[i])
        if px < 2 or px >= W - 2 or py < 2 or py >= H - 2:
            continue
        fset = sets[int(rng.integers(0, len(sets)))]
        c = fset[int(rng.integers(max(1, len(fset) // 2), len(fset)))]
        hi = fset[0]
        if stems and area[min(H - 1, py + 2), px]:
            cv[py + 1:min(H, py + 3), px] = stem_cols[int(rng.integers(0, len(stem_cols)))]
        if size >= 3:
            cv[py, px] = c
            cv[py, px + 1] = c
            cv[py, px - 1] = c
            if rng.random() < 0.7:
                cv[py + 1, px] = c
                cv[py + 1, px - 1] = c
                cv[py + 1, px + 1] = c
            if rng.random() < 0.55:
                cv[py, px] = hi
            if rng.random() < 0.45:
                cv[max(0, py - 1), px] = hi
        elif size == 2:
            cv[py, px] = c
            cv[py, px + 1] = c
            if rng.random() < 0.55:
                cv[py + 1, px] = c
            if rng.random() < 0.50:
                cv[py, px + 1] = hi
            if rng.random() < 0.30:
                cv[py, px] = hi
        else:
            cv[py, px] = c
            if rng.random() < 0.45:
                cv[py, min(W - 1, px + 1)] = hi


def draw_butterfly(cv, x, y, ramp, scale=2):
    x = int(round(x))
    y = int(round(y))
    cols = np.array(ramp, dtype=np.uint8)
    n = len(cols)
    if scale >= 2:
        pattern = [
            (-3, -1, 1), (-3, 0, 2), (-2, -2, 0), (-2, -1, 1), (-2, 0, 2), (-2, 1, 2),
            (3, -1, 1), (3, 0, 2), (2, -2, 0), (2, -1, 1), (2, 0, 2), (2, 1, 2),
            (-1, -1, 3), (1, -1, 3), (-1, 0, 2), (1, 0, 2),
            (0, -1, n - 1), (0, 0, n - 1), (0, 1, n - 1),
        ]
    else:
        pattern = [
            (-1, -1, 0), (-1, 0, 2), (1, -1, 0), (1, 0, 2),
            (0, -1, n - 1), (0, 0, n - 1),
        ]
    for dx, dy, ci in pattern:
        px, py = x + dx, y + dy
        if 0 <= px < W and 0 <= py < H:
            cv[py, px] = cols[ci]


# ---------------------------------------------------------------- 调色板


def palettes(night):
    if not night:
        return {
            "sky": pal(["#87a0c7", "#93abd0", "#a4b8d5", "#b9c6da", "#cfd4dc", "#e3ded4"]),
            "cloud": pal(["#f6f0e1", "#ebe4d5", "#ddd7cd", "#cdcccf", "#bcc2cf"]),
            "halo": pal(["#f0e3cb", "#f8eed9", "#fdf6e6"]),
            "orb": pal(["#fff6dd", "#fffdf1"]),

            "far_snow": pal(["#e8ded6", "#d9cac8", "#c8b6c0", "#b4a2b7", "#a08fb0", "#8c81a8"]),
            "far_warm": pal(["#f3e2ca", "#e8ceb0", "#d8b99a", "#c4a188"]),
            "snow": pal(["#f7efe4", "#ebdfd3", "#dccbc4", "#cbb8ba"]),

            "left_mtn": pal(["#cdbfd4", "#b9a7c8", "#a591bc", "#917cb0", "#7e6ba2", "#6c5d94", "#5d5186"]),
            "left_warm": pal(["#f2e3cf", "#e9d2b8", "#dcbea0", "#c9a487", "#b88e7b"]),
            "left_shadow": pal(["#7e6da3", "#6a5b91", "#584c7f", "#493f70"]),

            "mid_mtn": pal(["#bdb9d8", "#a5a2cc", "#8d8cbe", "#7879ae", "#6668a0", "#555991", "#474d82", "#3c4474"]),
            "mid_blue": pal(["#a9bad9", "#8fa8d0", "#7594c5", "#5f80b5", "#4d6fa4", "#405e92", "#365380"]),
            "mid_purple": pal(["#a08bb8", "#8773a4", "#705d90", "#5b4c7d", "#493e6e", "#3a3260"]),
            "mid_warm": pal(["#f2e1cd", "#e8caaa", "#dbad8e", "#cc977d", "#be8572"]),

            "right_mtn": pal(["#7b94bd", "#6181b0", "#4d6e9f", "#3e5e90", "#33517f", "#2a446d", "#223a5e", "#1d3252"]),
            "right_lav": pal(["#b3a7d0", "#988bbf", "#7f72ab", "#695e96", "#575086"]),
            "right_gold": pal(["#f0cf86", "#e2b96d", "#d2a05b", "#be8752", "#a8724e"]),
            "right_pink": pal(["#e2b9a0", "#d4a087", "#c38a7a", "#b17870"]),
            "foot_hill": pal(["#4f6b8e", "#405c7f", "#355170", "#2f4964", "#2a4358"]),

            "pine_teal": pal(["#d9c374", "#b9a762", "#968f58", "#747b53", "#566b53", "#3e5852", "#2d4a4b", "#213d45", "#19333d"]),
            "pine_gold": pal(["#ead78c", "#dbc078", "#c4a961", "#a58f57", "#857b53", "#666c52", "#4b5c52", "#385052", "#2c444c"]),
            "pine_blue": pal(["#c4c588", "#a8ae74", "#8a9665", "#6d7f5d", "#556e58", "#416057", "#334f53", "#28434c"]),
            "pine_back": pal(["#b5b27d", "#999a6e", "#7d8263", "#636e5b", "#4d5b54", "#3d4d50", "#324248"]),
            "gold_bush": pal(["#ead88f", "#d8c074", "#c0a763", "#a68f59", "#8a7952", "#70664e", "#5a564b", "#494948"]),
            "bush_green": pal(["#9aa875", "#7e9166", "#647d5e", "#4e6858", "#3b5654", "#2e484d", "#243f46"]),
            "trunk": pal(["#b9895f", "#956a51", "#745348", "#5a453f", "#443a3b"]),

            "meadow": pal(["#ece19a", "#e2d68b", "#d6cd7e", "#cac374", "#b9b56d", "#a1a768", "#889666", "#6f8365", "#587365", "#456162", "#36545c"]),
            "meadow_edge": pal(["#f5ecb0", "#eadf9c"]),
            "grass_light": pal(["#eee39d", "#ded488", "#cbc279"]),
            "grass_dark": pal(["#7f8f63", "#6a7f61", "#597160"]),

            "rock": pal(["#dfd3cc", "#c2b4be", "#a398af", "#857d9f", "#6c688d", "#595c7d"]),
            "rock_hi": pal(["#f4ead7", "#e5d7c2", "#cebca9"]),
            "water": pal(["#f0f3ec", "#d4e1e6", "#b3c9d9", "#93b1ce", "#7b9ab9", "#6685a6"]),
            "water_deep": pal(["#5a7798", "#4c6988"]),
            "water_glint": pal(["#fdfbf1", "#eef2ee", "#dce9e9"]),

            "flower_pink": pal(["#fdeef0", "#f7cdd8", "#eaa9bc", "#d987a3", "#be6f8c"]),
            "flower_lav": pal(["#f1eaf8", "#dacbee", "#bfaae0", "#a28ccd", "#8975b9"]),
            "flower_white": pal(["#fffbf1", "#f4ecd9", "#e2d7c1"]),
            "flower_yellow": pal(["#fff4c0", "#f4dd8e", "#dfc06e"]),
            "flower_blue": pal(["#e7eff9", "#c2d4ec", "#9cb6db", "#7b9bc6"]),

            "foreground": pal(["#708977", "#58736a", "#44625f", "#355559", "#294850", "#1f3d47", "#17323e", "#102834"]),
            "foreground_hi": pal(["#93a684", "#7b9078", "#667f6f"]),

            "bfly_warm": pal(["#ffe8b0", "#f5b265", "#e48947", "#c46b3d", "#87432f"]),
            "bfly_light": pal(["#fff7e2", "#f4e4c2", "#e2cfa6", "#c4b490", "#8a7d68"]),
        }
    return {
        "sky": pal(["#0a1936", "#13294c", "#1f3a63", "#2c4b79", "#3b5f8d", "#4b709c"]),
        "cloud": pal(["#d2e1ec", "#a7c1d7", "#819fb9", "#617f9b", "#456483"]),
        "halo": pal(["#5f8ca8", "#83b0c7", "#aed6e3"]),
        "orb": pal(["#dff7ff", "#f5fdff"]),

        "far_snow": pal(["#d4e8ee", "#b9d4df", "#9bbace", "#7ea0b9", "#6488a4", "#547791"]),
        "far_warm": pal(["#bfe0e6", "#9dc9d5", "#7fb0c2", "#6797ad"]),
        "snow": pal(["#eefaff", "#cce5ec", "#a9c9d6", "#8bb0c2"]),

        "left_mtn": pal(["#a9bdd5", "#8fa8c6", "#7893b7", "#637fa6", "#526f95", "#446186", "#395578"]),
        "left_warm": pal(["#c5e4e9", "#a8d0da", "#8dbccb", "#75a6ba"]),
        "left_shadow": pal(["#4b6a8e", "#3f5c7c", "#344f6e", "#2c4560"]),

        "mid_mtn": pal(["#b5ceda", "#9ab8ca", "#7fa1ba", "#688ba8", "#567998", "#476a89", "#3b5c7b", "#324e6c"]),
        "mid_blue": pal(["#8fb5cd", "#77a0bf", "#608bb0", "#4e799f", "#416b91", "#365d82"]),
        "mid_purple": pal(["#8c9cc0", "#7587af", "#60749d", "#4f648c", "#41567c"]),
        "mid_warm": pal(["#cfe9e7", "#afd4d7", "#8fbcc4", "#73a3b2"]),

        "right_mtn": pal(["#6d92b5", "#5a7fa5", "#486d95", "#3b5f86", "#305177", "#284669", "#213c5c", "#1b334f"]),
        "right_lav": pal(["#9db6d3", "#819dbd", "#6986a8", "#567394", "#476280"]),
        "right_gold": pal(["#d1e7e3", "#b2d3d5", "#94bdc6", "#7ba5b4"]),
        "right_pink": pal(["#bcdce0", "#a0c7d1", "#86b1c0"]),
        "foot_hill": pal(["#395a78", "#2f4e6c", "#274460", "#223d56", "#1d364c"]),

        "pine_teal": pal(["#c0d9cf", "#9fc0bd", "#7ea4ae", "#5f889a", "#466f88", "#365c77", "#294b66", "#203e58", "#19344b"]),
        "pine_gold": pal(["#cfe5d0", "#adcbc2", "#8bb2b2", "#6e98a3", "#557f92", "#426a81", "#355870", "#2b4961", "#233f54"]),
        "pine_blue": pal(["#a9c7c5", "#8fb2b5", "#759ca5", "#5d8694", "#496f82", "#3b5c72", "#304d64", "#284158"]),
        "pine_back": pal(["#8fb1b5", "#7599a3", "#5f8491", "#4d7181", "#3e6072", "#335267"]),
        "gold_bush": pal(["#cfe4d0", "#abc9bd", "#8bafaa", "#70959b", "#587c89", "#466779", "#385569", "#2e485c"]),
        "bush_green": pal(["#6f9498", "#5a8088", "#486c78", "#385968", "#2d4b5b", "#254050"]),
        "trunk": pal(["#7f9aac", "#648094", "#4e6b80", "#3c586e", "#2f4a5e"]),

        "meadow": pal(["#b0d3c6", "#97bfb9", "#7fadac", "#6999a0", "#578593", "#477183", "#3a6076", "#305168", "#28445d", "#223a53", "#1c324a"]),
        "meadow_edge": pal(["#cae5d5", "#b0d5ca"]),
        "grass_light": pal(["#c2dfd2", "#a8cbc5", "#8fb6b7"]),
        "grass_dark": pal(["#477480", "#3b6575", "#31586b"]),

        "rock": pal(["#dcebf0", "#bcd4de", "#99b6c7", "#7b98ae", "#627f97", "#4f6b84"]),
        "rock_hi": pal(["#eef9fc", "#d4e7ee", "#bad5df"]),
        "water": pal(["#f0fbff", "#c8e7ef", "#9fd2e0", "#7bbad0", "#5fa1bc", "#4b88a4"]),
        "water_deep": pal(["#3a617f", "#30536e"]),
        "water_glint": pal(["#f8feff", "#d9f2f8", "#bde4ee"]),

        "flower_pink": pal(["#f4e8f0", "#dcc4dd", "#c3a4c9", "#a787b2", "#8d6f9a"]),
        "flower_lav": pal(["#e8e8ff", "#c7c6f0", "#a7a7dd", "#8b8bc6", "#7475ae"]),
        "flower_white": pal(["#f2feff", "#d9f0f6", "#bddde7"]),
        "flower_yellow": pal(["#eaf6e9", "#cfe5d9", "#b3d2cc"]),
        "flower_blue": pal(["#dcefff", "#b8d6f0", "#94bcdc", "#77a3c6"]),

        "foreground": pal(["#5a7f88", "#486a76", "#385965", "#2c4b58", "#223e4c", "#1a3340", "#142a36", "#0f222d"]),
        "foreground_hi": pal(["#78a0a2", "#628a92", "#4f7782"]),

        "bfly_warm": pal(["#fff3d6", "#e9dca8", "#c9c9a5", "#a4b7ac", "#7d948f"]),
        "bfly_light": pal(["#f8feff", "#ddf2f7", "#bedde5", "#9cc2ce", "#7597a8"]),
    }


# ---------------------------------------------------------------- 场景绘制


def build(theme):
    night = theme == "night"
    P = palettes(night)
    cv = np.zeros((H, W, 3), dtype=np.uint8)
    rng = np.random.default_rng(20261221)

    # ---------- 天空 ----------
    tsky = np.clip((Y - 1.0) / 72.0, 0.0, 1.0)
    tsky += 0.04 * np.sin(X / 85.0 + 0.5) + 0.03 * (N1 - 0.5)
    paint(cv, np.ones((H, W), dtype=bool), P["sky"], tsky, B2)

    # 夜空星点（先画，被云遮住）
    if night:
        star_rng = np.random.default_rng(77)
        for _ in range(110):
            px = int(star_rng.integers(2, W - 2))
            py = int(star_rng.integers(2, 56))
            c = rgb(["#eaffff", "#c6e8ff", "#fff6dd", "#b4dcff"][int(star_rng.integers(0, 4))])
            cv[py, px] = c
            if star_rng.random() < 0.16:
                cv[py, px - 1] = c
                cv[py, px + 1] = c

    # 日晕 / 月晕先垫在云层后面
    sx, sy = 500, 37
    dist = np.sqrt((X - sx) ** 2 + (Y - sy) ** 2)
    halo = (dist < 26) & ((1.0 - np.clip((dist - 7) / 19.0, 0, 1)) > B2)
    paint(cv, halo, P["halo"], np.clip((dist - 6) / 20.0, 0, 1), B2)

    # ---------- 云层 ----------
    cloud_banks = [
        # 左上奶油云团
        ([(4, 27, 20, 11), (22, 21, 22, 14), (46, 18, 22, 15), (70, 22, 22, 12),
          (92, 28, 20, 10), (112, 34, 16, 7), (16, 36, 24, 8), (52, 35, 26, 8)],
         41.0, 11),
        # 中左云团（部分被字标遮挡）
        ([(142, 32, 18, 8), (164, 25, 22, 12), (190, 22, 22, 13), (216, 26, 20, 11),
          (238, 32, 16, 8), (176, 35, 22, 8), (206, 36, 20, 7)],
         40.0, 12),
        # 中右云团
        ([(318, 31, 20, 8), (340, 25, 22, 11), (364, 23, 22, 12), (388, 27, 20, 10),
          (410, 33, 18, 8), (350, 36, 24, 8)],
         40.0, 13),
        # 太阳周围的云团
        ([(452, 35, 18, 8), (470, 29, 20, 10), (488, 26, 16, 8), (508, 30, 20, 10),
          (528, 35, 20, 10), (466, 40, 20, 7), (508, 41, 22, 7)],
         44.0, 14),
        # 右上与最右云尾
        ([(530, 21, 18, 9), (552, 17, 16, 9), (566, 23, 14, 9), (542, 29, 18, 8)],
         33.0, 15),
    ]
    for blobs, floor, seed in cloud_banks:
        draw_cloud(cv, P, blobs, seed, floor=floor, dither=B2)

    # 靠近山脊的薄雾 / 云丝
    wisps = [
        ([(32, 60, 26, 3.5), (54, 58, 18, 3.5)], 62.0, 21),
        ([(126, 62, 30, 4), (154, 60, 20, 3.5)], 64.0, 22),
        ([(330, 62, 28, 4), (356, 60, 18, 3.5)], 64.0, 23),
        ([(470, 58, 22, 3.5), (490, 56, 16, 3)], 60.0, 24),
    ]
    for blobs, floor, seed in wisps:
        draw_cloud(cv, P, blobs, seed, floor=floor, opacity=0.78, dither=B1)

    draw_sun_moon(cv, P, night)

    # ---------- 山体（由远及近） ----------
    paint_far_snow(cv, P)
    paint_left_mountain(cv, P)
    paint_central_mountain(cv, P)
    paint_right_mountain(cv, P)
    paint_foothills(cv, P)

    # ---------- 草甸底色 ----------
    xs = np.arange(W, dtype=float)
    ground1d = grass_ground(xs)
    ground = ground1d[None, :]
    mm = Y >= ground
    mfrac = np.clip((Y - ground) / 52.0, 0.0, 1.0)
    t = (0.24 + 0.16 * mfrac
         + 0.10 * (N1 - 0.5) + 0.06 * np.sin(X / 34.0 + Y / 19.0)
         + 0.08 * (N2 - 0.5) + 0.05 * np.sin((Y * 0.60 + X * 0.05) + 0.4))
    # 左坡与林缘的深绿阴影
    t += 0.20 * ellipse_mask(58, 106, 96, 8.5) * (0.75 + 0.35 * N2)
    t += 0.14 * ellipse_mask(148, 105, 44, 6.0) * (0.7 + 0.4 * N2)
    # 横向草影
    for cx, cy, rx, ry, st in [
        (300, 111.5, 130, 2.8, 0.16), (430, 116.0, 88, 3.0, 0.18),
        (205, 121.0, 72, 2.4, 0.12), (360, 125.0, 84, 2.4, 0.13),
        (120, 114.0, 60, 2.6, 0.12),
    ]:
        t += st * ellipse_mask(cx, cy, rx, ry) * (0.72 + 0.45 * N2)
    # 近景压深
    t += 0.24 * np.clip((Y - 127.0) / 8.0, 0, 1)
    paint(cv, mm, P["meadow"], t, B2)

    # 亮黄色受光草带
    for cx, cy, rx, ry, st in [
        (330, 106.5, 120, 5.5, 0.14), (150, 108.5, 90, 6.0, 0.12),
        (462, 108.0, 70, 5.5, 0.11), (262, 119.0, 100, 5.0, 0.12),
    ]:
        op = np.clip(1.12 - ((X - cx) / rx) ** 2 - ((Y - cy) / ry) ** 2, 0, 1)
        bm = mm & (op > B2)
        paint(cv, bm, P["meadow"], np.clip(t - st, 0, 1), B2)

    # 草甸远缘亮边
    edge_light = mm & (Y < ground + 1.8) & (B1 < 0.55)
    paint(cv, edge_light, P["meadow_edge"], 0.25 + 0.25 * (N2 - 0.5), B1)

    # 草叶细纹
    grass_light = np.array(P["grass_light"], dtype=np.uint8)
    grass_dark = np.array(P["grass_dark"], dtype=np.uint8)
    for _ in range(950):
        px = int(rng.integers(2, W - 2))
        py = int(rng.integers(100, 136))
        if not mm[py, px]:
            continue
        if rng.random() < 0.56:
            cols = grass_light
        else:
            cols = grass_dark
        c = cols[int(rng.integers(0, len(cols)))]
        cv[py, px] = c
        r = rng.random()
        if r < 0.42:
            cv[py, min(W - 1, px + 1)] = c
        elif r < 0.62 and py > 101 and mm[py - 1, px]:
            cv[py - 1, px] = c

    # ---------- 小湖 ----------
    q_lake = ((X - 397.0) / 46.0) ** 2 + ((Y - 116.5 + 0.9 * np.sin(X / 9.0)) / 4.0) ** 2
    q_bay = ((X - 352.0) / 23.0) ** 2 + ((Y - 119.0 + 0.6 * np.sin(X / 6.0 + 1.0)) / 2.6) ** 2
    lake = (q_lake <= 1.0 + 0.14 * (N2 - 0.5) + 0.08 * np.sin(X / 4.0))
    lake |= q_bay <= 1.0 + 0.12 * (N2 - 0.5)
    # 湖中小草洲，打破规则椭圆
    lake &= ~ellipse_mask(376, 114.7, 9.0, 1.2)
    lake &= ~ellipse_mask(410, 118.8, 8.0, 1.0)
    lake &= ~ellipse_mask(365, 117.5, 4.0, 0.8)
    lake &= mm & (Y > ground + 1.2)
    shore = dilate(lake, 1) & (~lake) & mm
    paint(cv, shore, P["meadow"], 0.74 + 0.10 * (N2 - 0.5), B1)
    bank_shadow = np.zeros_like(lake)
    bank_shadow[2:, :] = lake[:-2, :]
    bank_shadow &= (~lake) & mm
    paint(cv, bank_shadow & (B1 < 0.48), P["meadow"], 0.82, B1)
    ly0 = np.where(lake)[0].min()
    ly1 = np.where(lake)[0].max()
    wt = (0.10 + 0.44 * np.clip((Y - ly0) / max(1.0, ly1 - ly0), 0, 1)
          + 0.16 * np.sin(X / 8.0 + Y * 0.7) + 0.12 * (N2 - 0.5))
    paint(cv, lake, P["water"], wt, B2)
    refl = lake & (Y < ly0 + 2.0) & (B1 < 0.42)
    paint(cv, refl, P["water_deep"], 0.62, B1)
    # 稀疏的随机波光点，避免规则横条
    glint_rng = np.random.default_rng(4242)
    lake_ys, lake_xs = np.where(lake)
    glint_cols = np.array(P["water_glint"], dtype=np.uint8)
    for _ in range(24):
        i = int(glint_rng.integers(0, len(lake_xs)))
        gx = int(lake_xs[i])
        gy = int(lake_ys[i])
        c = glint_cols[int(glint_rng.integers(0, 2))]
        cv[gy, gx] = c
        if glint_rng.random() < 0.55 and gx + 1 < W and lake[gy, gx + 1]:
            cv[gy, gx + 1] = c
        if glint_rng.random() < 0.25 and gx + 2 < W and lake[gy, gx + 2]:
            cv[gy, gx + 2] = glint_cols[0]
        if glint_rng.random() < 0.20 and gy + 1 < H and lake[gy + 1, gx]:
            cv[gy + 1, gx] = glint_cols[1]
    # 岸边苇草
    reed_cols = [rgb("#4b6b57"), rgb("#3d5c50"), rgb("#7d8f62")] if not night else [rgb("#3b6278"), rgb("#31556d"), rgb("#6b939d")]
    for gx, gy in [(330, 117), (332, 118), (342, 119), (454, 115), (456, 116), (460, 114), (390, 121), (408, 121)]:
        if 0 <= gx < W and 2 <= gy < H:
            cv[gy - 1:gy + 1, gx] = reed_cols[0]
            cv[gy - 2, gx] = reed_cols[2]

    # ---------- 森林与树 ----------
    trunk = P["trunk"]
    # 后排深色林带（冷调、体量更厚，不露树干）
    back_trees = [
        (-6, 100, 60, 38, "pine_back", -0.08), (16, 99, 48, 31, "pine_back", 0.04),
        (38, 100, 42, 28, "pine_blue", -0.05), (58, 99, 32, 22, "pine_back", 0.07),
        (82, 99, 28, 20, "pine_back", -0.03), (104, 100, 32, 22, "pine_blue", 0.05),
        (128, 99, 36, 24, "pine_back", -0.07), (150, 100, 36, 24, "pine_back", 0.04),
        (174, 100, 28, 19, "pine_blue", -0.04), (196, 101, 26, 18, "pine_back", 0.06),
        (220, 101, 20, 14, "pine_back", 0.0), (244, 101, 15, 11, "pine_back", 0.02),
        (270, 102, 11, 8, "pine_back", 0.0), (294, 102, 9, 6, "pine_back", 0.0),
        (318, 102, 8, 6, "pine_back", 0.0),
        (512, 101, 30, 21, "pine_back", 0.03), (534, 100, 40, 27, "pine_teal", -0.04),
        (556, 101, 34, 23, "pine_back", 0.05),
    ]
    for i, (px, by, hgt, wid, key, lean) in enumerate(back_trees):
        draw_pine(cv, px, by, hgt, wid, P[key], 1100 + i, None, lean=lean, fluff=1.05)

    # 前排高松：左侧密林在 x70-110 留出山口让左山露出，右侧暗林压边
    front_trees = [
        (-4, 104, 80, 42, "pine_teal", -0.06),
        (18, 103, 62, 33, "pine_gold", 0.06),
        (40, 104, 74, 39, "pine_teal", -0.05),
        (62, 102, 36, 22, "pine_gold", 0.10),
        (84, 104, 30, 18, "pine_teal", -0.03),
        (106, 103, 34, 20, "pine_gold", 0.06),
        (126, 104, 50, 29, "pine_blue", -0.07),
        (148, 103, 42, 24, "pine_gold", 0.06),
        (170, 104, 52, 30, "pine_teal", -0.04),
        (190, 103, 32, 20, "pine_gold", 0.08),
        (212, 104, 38, 23, "pine_teal", -0.04),
        (234, 103, 24, 15, "pine_gold", 0.03),
        (258, 104, 18, 12, "pine_blue", 0.0),
        (284, 103, 14, 9, "pine_gold", 0.0),
        (466, 103, 20, 13, "pine_back", 0.0),
        (488, 103, 28, 18, "pine_teal", 0.04),
        (512, 104, 22, 15, "pine_gold", -0.03),
        (532, 104, 46, 28, "pine_teal", 0.04),
        (552, 104, 36, 22, "pine_teal", -0.03),
        (566, 104, 52, 30, "pine_gold", 0.02),
    ]
    for i, (px, by, hgt, wid, key, lean) in enumerate(front_trees):
        draw_pine(cv, px, by, hgt, wid, P[key], 1200 + i, trunk, lean=lean, fluff=1.08)

    # 混生的金色阔叶树（数量少、形状不规则，融在松林与谷底）
    golden_trees = [
        (116, 104, 22, 24, 0.03), (202, 103, 15, 17, -0.03),
        (432, 102, 10, 12, 0.0), (474, 103, 14, 16, 0.02),
        (500, 104, 15, 17, -0.03), (552, 105, 18, 20, 0.02),
    ]
    for i, (px, by, hgt, wid, lean) in enumerate(golden_trees):
        draw_bushy_tree(cv, px, by, hgt, wid, P["gold_bush"], 1300 + i, trunk, lean=lean)

    # 右侧林下与花丛的深绿灌木
    bush_right = np.zeros((H, W), dtype=bool)
    for cx, cy, rx, ry, sd in [
        (520, 120, 36, 7.5, 1401), (550, 123, 24, 8.0, 1402),
        (488, 123, 18, 6.0, 1403), (544, 113, 24, 6.0, 1404),
    ]:
        bush_right |= draw_bush_mound(cv, cx, cy, rx, ry, P["bush_green"], sd)
    bush_left = np.zeros((H, W), dtype=bool)
    for cx, cy, rx, ry, sd in [
        (108, 131, 24, 4.2, 1411), (142, 132, 22, 4.2, 1412),
        (72, 132, 14, 3.6, 1413),
    ]:
        bush_left |= draw_bush_mound(cv, cx, cy, rx, ry, P["bush_green"], sd)
    bush_mid = np.zeros((H, W), dtype=bool)
    for cx, cy, rx, ry, sd in [
        (326, 134, 22, 3.6, 1421), (392, 134, 22, 4.0, 1422), (448, 133, 16, 3.2, 1423),
    ]:
        bush_mid |= draw_bush_mound(cv, cx, cy, rx, ry, P["bush_green"], sd)

    # ---------- 岩石（紫色露头与蓝灰小石） ----------
    rock_mask = np.zeros((H, W), dtype=bool)
    for cx, cy, rx, ry, sd in [
        (152, 107.0, 17, 6.8, 1501), (171, 108.2, 11, 4.8, 1502),
        (137, 109.2, 8, 3.4, 1503), (62, 111.0, 8, 3.4, 1505),
        (298, 111.5, 9, 3.6, 1507), (495, 115.5, 9, 3.6, 1509),
        (110, 126.5, 12, 4.4, 1511), (176, 131.0, 9, 3.4, 1512),
        (544, 127.0, 8, 3.0, 1513),
    ]:
        rock_mask |= draw_rock(cv, cx, cy, rx, ry, P, sd)

    # ---------- 花丛与野花 ----------
    rng_f = np.random.default_rng(20261222)
    meadow_free = mm & (~lake) & (~shore) & (~rock_mask) & (Y < 133)
    # 右侧大片粉紫花丛（长在深绿灌木上）
    right_bloom_area = meadow_free & (bush_right | ellipse_mask(520, 116, 54, 14))
    scatter_blossoms(cv, right_bloom_area, rng_f, 330,
                     [P["flower_pink"], P["flower_pink"], P["flower_lav"], P["flower_white"]],
                     size=2, stems=True)
    scatter_blossoms(cv, right_bloom_area & ellipse_mask(548, 112, 24, 10), rng_f, 95,
                     [P["flower_pink"], P["flower_lav"]], size=3, stems=False)
    scatter_blossoms(cv, right_bloom_area & ellipse_mask(500, 118, 22, 9), rng_f, 70,
                     [P["flower_pink"], P["flower_lav"], P["flower_white"]], size=2, stems=True)
    # 左下花丛
    left_bloom_area = meadow_free & (bush_left | ellipse_mask(112, 130, 46, 8))
    scatter_blossoms(cv, left_bloom_area, rng_f, 140,
                     [P["flower_pink"], P["flower_lav"], P["flower_blue"], P["flower_white"]],
                     size=2, stems=True)
    scatter_blossoms(cv, left_bloom_area & ellipse_mask(110, 129, 32, 6), rng_f, 40,
                     [P["flower_pink"], P["flower_lav"]], size=3, stems=False)
    # 底部中央粉紫花点
    mid_bloom_area = meadow_free & (bush_mid | ellipse_mask(370, 131, 60, 6))
    scatter_blossoms(cv, mid_bloom_area, rng_f, 85,
                     [P["flower_lav"], P["flower_pink"], P["flower_white"]],
                     size=2, stems=False)
    # 草甸零星小野花
    scatter_blossoms(cv, meadow_free, rng_f, 110,
                     [P["flower_white"], P["flower_yellow"], P["flower_pink"], P["flower_lav"]],
                     size=1, stems=False)

    # ---------- 前景深青草坡 ----------
    ftop = 134.0 + 1.6 * np.sin(X / 27.0 + 0.4) + 1.0 * np.sin(X / 12.0 + 1.8) + 0.8 * (N3 - 0.5)
    fm = Y >= ftop
    for cx, cy, rx, ry in [(54, 135.5, 25, 3.2), (334, 136, 22, 3.2), (482, 136, 18, 3.0), (560, 137, 24, 4.0)]:
        fm |= ellipse_mask(cx, cy, rx, ry)
    ft = (0.10 + 0.56 * np.clip((Y - 132.0) / 20.0, 0, 1)
          + 0.12 * (N2 - 0.5) + 0.06 * (N3 - 0.5))
    paint(cv, fm, P["foreground"], ft, B2)
    rim = fm & (Y < ftop + 2.4) & (B1 < 0.48)
    paint(cv, rim, P["foreground_hi"], 0.22 + 0.30 * (N2 - 0.5), B1)

    # 前景草叶
    for _ in range(210):
        px = int(rng_f.integers(1, W - 1))
        top_y = int(ftop[0, px])
        if top_y < 4:
            continue
        hgt = int(rng_f.integers(1, 5))
        col_light = rng_f.random() < 0.40
        c = P["foreground_hi"][1 if col_light else 0] if col_light else P["foreground"][2]
        for t_ in range(hgt):
            yy = top_y - t_
            if 0 <= yy < H:
                cv[yy, px] = c

    # 前景花点
    fg_bloom = fm & (Y < 149)
    scatter_blossoms(cv, fg_bloom, rng_f, 85,
                     [P["flower_pink"], P["flower_lav"], P["flower_white"], P["flower_blue"]],
                     size=2, stems=False)
    scatter_blossoms(cv, fg_bloom & ellipse_mask(80, 138, 48, 7), rng_f, 45,
                     [P["flower_pink"], P["flower_lav"]], size=2, stems=False)
    scatter_blossoms(cv, fg_bloom & ellipse_mask(360, 139, 44, 6), rng_f, 35,
                     [P["flower_lav"], P["flower_white"]], size=1, stems=False)

    # ---------- 静态蝴蝶（避开字标，落在草甸上方） ----------
    bfly_specs = [
        (352, 111, 2), (372, 107, 2), (390, 113, 2), (410, 109, 2),
        (430, 115, 2), (334, 117, 1), (452, 112, 1),
    ]
    for px, py, sc in bfly_specs:
        ramp = P["bfly_warm"] if (px + py) % 4 else P["bfly_light"]
        draw_butterfly(cv, px, py, ramp, scale=sc)

    # ---------- 轻微印刷颗粒（不破坏色块） ----------
    grain_rng = np.random.default_rng(55)
    grain = (grain_rng.random((H, W)) < 0.014) & (Y < 134) & (~lake) & (~fm)
    gy, gx = np.where(grain)
    for yy, xx in zip(gy, gx):
        delta = int(grain_rng.choice([-8, 8]))
        cv[yy, xx] = np.clip(cv[yy, xx].astype(int) + delta, 0, 255)

    return Image.fromarray(cv, "RGB")


OUT.mkdir(parents=True, exist_ok=True)
for theme in ("day", "night"):
    im = build(theme)
    big = im.resize((W * 2, H * 2), Image.Resampling.NEAREST)
    target = OUT / f"scene-{theme}.png"
    big.save(target, optimize=True)
    print(theme, "saved", target.stat().st_size)
