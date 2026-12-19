"""生成首页交互式像素风景的两套底图（白天暖色 / 夜晚冷色）。

用法：python tools/make_scene.py
需要 Pillow 与 numpy；输出 static/img/scene-day.png、scene-night.png。

画面参考宽幅日落像素风景：
- 顶部蓝灰天空与奶油色积云，右上角日光 / 月亮与抖动光晕；
- 由远及近的雪山与紫蓝山脉，山脊带雪线、岩石刻面和松林纹理；
- 左侧大片冷暖交错的针叶林，右侧暗色山谷与零散松树；
- 中下部阳光草甸、浅蓝小湖与溪流、蓝灰岩石、野花和前景深色草丛；
- 画幅上半部分（0..150 / 240）放置完整风景，下方延伸深色前景，
  与首页 61.8% 高度处的无边框磨砂玻璃归档面板自然衔接。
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


N1 = value_noise(11, 34, 24)
N2 = value_noise(12, 13, 11)
N3 = value_noise(13, 5, 4)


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
        tc = np.full(mask.shape, tc, dtype=float)
    lo = np.floor(tc).astype(int)
    hi = np.minimum(lo + 1, n - 1)
    frac = tc - lo
    idx = np.where(frac > dither, hi, lo)
    cv[mask] = cols[idx[mask]]


# ---------------------------------------------------------------- 天空与天气


def draw_cloud(cv, blobs, ramp, y_floor_fn, seed, dither=B2, opacity=None):
    mask = np.zeros((H, W), dtype=bool)
    for cx, cy, rx, ry in blobs:
        mask |= ellipse_mask(cx, cy, rx, ry)
    bottom = y_floor_fn(np.arange(W))[None, :] + 1.2 * np.sin(X / 9.0 + seed)
    mask &= Y <= bottom
    if opacity is not None:
        mask &= opacity > B2
    if not np.any(mask):
        return mask
    top = min(cy - ry for _, cy, _, ry in blobs)
    span = max(8.0, float(np.mean(bottom[0]) - top))
    t = 0.05 + 0.80 * np.clip((Y - top) / span, 0, 1)
    t += 0.13 * np.sin(X / 15.0 + Y / 10.0 + seed)
    t += 0.16 * (N2 - 0.5)
    t += 0.10 * np.clip((X - 250) / 300.0, -0.5, 0.5)
    paint(cv, mask, ramp, t, dither)
    # 云顶受光的小块
    crown = mask & (Y < top + span * 0.32) & (B1 < 0.70)
    paint(cv, crown, ramp[:2], 0.12, B1)
    # 云底冷灰阴影
    under = mask & (Y > bottom - 6.0) & (B1 < 0.66)
    paint(cv, under, ramp[2:], 0.84, B1)
    # 云团边缘留一层蓝灰暗面
    rim = mask & (~dilate(mask, 2)) & (Y > top + span * 0.45) & (B1 < 0.55)
    paint(cv, rim, ramp[2:], 0.72, B1)
    return mask


def with_shoulders(peaks, seed, drop=(5.0, 14.0)):
    """给每座主峰补一两处山肩，避免山体退化成规则三角形。"""
    rng = np.random.default_rng(seed)
    out = list(peaks)
    for cx, py, hw, by in peaks:
        for side in (-1, 1):
            if rng.random() < 0.62:
                out.append((
                    cx + side * hw * float(rng.uniform(0.26, 0.50)),
                    py + float(rng.uniform(drop[0], drop[1])),
                    hw * float(rng.uniform(0.40, 0.60)),
                    by,
                ))
    return out


def ridge_profile(peaks, base, rough, seed):
    """由一组 (cx, peak_y, half_width, base_y) 山峰取包络，生成锯齿状山脊线。"""
    xs = np.arange(W, dtype=float)
    R = np.full(W, float(base))
    for cx, py, hw, by in peaks:
        dx = np.abs(xs - cx)
        prof = py + (by - py) * np.clip(dx / max(hw, 1.0), 0.0, 1.0) ** 1.22
        R = np.minimum(R, np.where(dx <= hw, prof, R))
    # 粗颗粒抖动，让山脊像像素画一样有随机折线
    steps = np.array([hash01(i // 2, seed) - 0.5 for i in range(W)])
    steps2 = np.array([hash01(i // 4, seed + 71) - 0.5 for i in range(W)])
    R += steps * rough * 1.35 + steps2 * rough * 1.15
    R += 0.9 * rough * np.sin(xs * 0.27 + seed)
    R += 0.6 * rough * np.sin(xs * 0.63 + seed * 1.7)
    return R


def paint_range(cv, peaks, base, ramp, snow_ramp, warm_ramp, seed,
                depths=64.0, rough=1.7, snow=True, snow_scale=1.0,
                warm_side="both", forest_ramp=None, forest_start=26.0,
                extra_dark=0.0):
    R = ridge_profile(peaks, base, rough, seed)
    Rcol = R[X]
    d = Y - Rcol
    mask = d >= 0
    slope = np.gradient(R)
    slcol = slope[X]
    lit = np.clip(-slcol / 1.25, -0.9, 0.9)  # 左侧山坡受光 -> 正
    depth = np.clip(d / depths, 0.0, 1.0)
    facets = (0.13 * np.sin(X * 0.35 + Y * 0.62 + seed * 1.3)
              + 0.08 * np.sin(X * 0.16 - Y * 0.95 + seed * 0.7)
              + 0.11 * (N2 - 0.5)
              + 0.07 * (N3 - 0.5))
    t = 0.23 + 0.42 * depth - 0.36 * lit + facets + extra_dark * depth
    # 山谷底部更暗
    t += 0.14 * np.clip(d / max(depths, 1.0), 0, 1) * np.clip((Y - 90) / 36.0, 0, 1)
    # 山体背光面的斜向岩纹
    crack = np.sin(X * 0.52 - Y * 0.78 + seed)
    t += 0.07 * np.clip(lit * -1.0, 0, 1) * (crack > 0.1)
    paint(cv, mask, ramp, t, B2)

    # 雪线与雪沟
    if snow and snow_ramp is not None:
        cap = (2.0 + 6.8 * np.clip(-lit, 0, 1.0) + 2.2 * np.sin(X * 0.43 + seed) + 1.3 * (N2 - 0.5)) * snow_scale
        snow_depth = np.maximum(1.0, cap) * (0.62 + 0.52 * B2)
        snow_mask = mask & (d <= snow_depth) & ((lit > -0.05) | (d < 1.6))
        st = np.clip(0.08 + 0.58 * (d / np.maximum(np.maximum(1.0, cap), 1.0)) + 0.12 * (N2 - 0.5), 0, 1)
        paint(cv, snow_mask, snow_ramp, st, B2)
        # 雪沟：顺着坡度向下延伸的零散浅色脉
        rill_wave = np.sin(X * 0.78 + Y * 0.24 + seed * 2.1)
        rills = (mask & (~snow_mask) & (d < 7.0 + 10.0 * np.clip(-lit, 0, 1))
                 & (rill_wave > 0.74) & (B2 < 0.60) & (lit > 0.05))
        paint(cv, rills, snow_ramp, 0.62 + 0.20 * (N3 - 0.5), B1)

    # 山脊受光暖色 / 月光边
    if warm_ramp is not None:
        if warm_side == "right":
            side = X > W * 0.48
        elif warm_side == "left":
            side = X < W * 0.2
        else:
            side = (X > W * 0.56) | (X < W * 0.14)
        rim_depth = 4.2 + 2.8 * np.sin(X * 0.29 + seed) + 1.6 * (N2 - 0.5)
        warm_mask = mask & (d < rim_depth) & side & ((lit > -0.15) | (d < 1.8))
        paint(cv, warm_mask, warm_ramp, 0.14 + 0.66 * np.clip(d / 5.0, 0, 1), B2)

    # 山腰以下的针叶林纹理
    if forest_ramp is not None:
        fdepth = np.clip((d - forest_start) / 24.0, 0, 1)
        fmask = mask & (d > forest_start) & (fdepth > B2 * 0.88 + 0.06)
        ft = 0.10 + 0.58 * np.clip((d - forest_start) / 44.0, 0, 1) + 0.14 * (N2 - 0.5) + 0.08 * (N3 - 0.5)
        paint(cv, fmask, forest_ramp, ft, B2)
    return R


def draw_sun_moon(cv, P, night):
    sx, sy = 489, 40
    dist = np.sqrt((X - sx) ** 2 + (Y - sy) ** 2)
    if night:
        # 月晕
        halo = (dist < 34) & ((1.0 - np.clip((dist - 12) / 22.0, 0, 1)) > B2)
        paint(cv, halo, P["halo"], np.clip((dist - 10) / 24.0, 0, 1), B2)
        paint(cv, dist < 12.6, P["orb"], 0.12 + 0.52 * (dist / 12.6), B1)
        for cx, cy, rr in [(-4.0, -2.8, 3.0), (4.6, 2.0, 2.4), (-1.2, 5.8, 1.9), (2.4, -5.6, 1.8)]:
            cm = ellipse_mask(sx + cx, sy + cy, rr, rr) & (B1 < 0.65) & (dist < 10.5)
            cv[cm] = rgb("#9ec7d8")
        # 月面亮边
        rim = (dist < 12.6) & (dist > 9.6) & ((X - sx) < 1.0) & (B1 < 0.55)
        cv[rim] = rgb("#f8feff")
    else:
        halo = (dist < 36) & ((1.0 - np.clip((dist - 10) / 26.0, 0, 1)) > B2)
        paint(cv, halo, P["halo"], np.clip((dist - 10) / 26.0, 0, 1), B2)
        # 太阳小射线（像素块）
        for k in range(18):
            ang = k * math.tau / 18 + 0.18
            for rr in range(19, 34, 4):
                px = int(round(sx + math.cos(ang) * rr))
                py = int(round(sy + math.sin(ang) * rr * 0.86))
                if 0 <= px < W - 1 and 0 <= py < H - 1 and B1[py, px] < 0.36:
                    cv[py:py + 2, px:px + 2] = P["halo"][-1]
        paint(cv, dist < 13.6, P["orb"], 0.10 + 0.40 * (dist / 13.6), B1)
        cv[dist < 5.8] = P["orb"][-1]


# ---------------------------------------------------------------- 植被与地面


def draw_micro_pine(cv, x, base, height, width, ramp, seed):
    """山坡上的小型针叶树剪影，增加林海纹理。"""
    x = int(round(x))
    base = int(round(base))
    height = max(3, int(round(height)))
    width = max(3, int(round(width)))
    cols = np.array(ramp, dtype=np.uint8)
    n = len(cols)
    top = base - height
    for yy in range(max(0, top), min(H, base + 1)):
        f = (yy - top) / max(1.0, height)
        tier = (f * max(3, height / 3.0)) % 1.0
        half = max(1, int(round((width * 0.5) * (0.30 + 0.70 * f) * (0.55 + 0.45 * tier))))
        xl = max(0, x - half)
        xr = min(W, x + half + 1)
        if xl >= xr:
            continue
        xs = np.arange(xl, xr)
        shade = 0.30 + 0.45 * (0.5 - 0.5 * ((xs - x) / max(1.0, half)))
        shade += 0.10 * math.sin(seed + yy * 0.7)
        v = np.clip(shade, 0, 1) * (n - 1)
        lo = np.floor(v).astype(int)
        hi = np.minimum(lo + 1, n - 1)
        idx = np.where((v - lo) > B1[yy, xl:xr], hi, lo)
        cv[yy, xl:xr] = cols[idx]


def draw_pine(cv, x, base, height, width, ramp, seed, trunk_ramp=None,
              dither=B1, back=False):
    """带层叠枝盘、受光与背光面的像素针叶树。"""
    cols = np.array(ramp, dtype=np.uint8)
    n = len(cols)
    x = min(W - 1, max(0, int(round(x))))
    base = int(round(base))
    height = max(5, int(round(height)))
    width = max(5, int(round(width)))
    top = base - height
    trunk_h = max(2, int(round(height * 0.10)))

    if trunk_ramp is not None:
        tw = 1 if width < 15 else 2
        tcols = np.array(trunk_ramp, dtype=np.uint8)
        for yy in range(base - trunk_h - 2, min(H, base + 2)):
            if yy < 0:
                continue
            c = tcols[min(len(tcols) - 1, max(0, int((yy - (base - trunk_h - 2)) / max(1, trunk_h + 3) * len(tcols))))]
            cv[yy, max(0, x - tw):min(W, x + tw + 1)] = c

    canopy_bottom = base - max(1, int(round(trunk_h * 0.55)))
    canopy_h = max(4, canopy_bottom - top)
    n_tiers = max(4, int(round(height / 7.0)))

    for k in range(n_tiers):
        f0 = k / float(n_tiers)
        f1 = min(1.0, (k + 1.88) / float(n_tiers))
        ya = top + canopy_h * f0
        yb = top + canopy_h * f1
        wmax = (width * 0.5) * (0.20 + 0.80 * ((k + 1) / float(n_tiers)) ** 0.86)
        ystart = max(0, int(math.floor(ya)))
        yend = min(H - 1, int(math.ceil(yb)))
        for yy in range(ystart, yend + 1):
            ry = np.clip((yy - ya) / max(1.0, yb - ya), 0.0, 1.0)
            jag = (hash01(yy, seed + 11) - 0.5) * 0.42
            half = int(round(wmax * (0.30 + 0.76 * ry) + jag))
            if yy % 4 == 2 and half > 1:
                half -= 1
            if yy == yend and hash01(k, seed + 5) > 0.42:
                half += 1
            half = max(1, half)
            xl = max(0, x - half)
            xr = min(W, x + half + 1)
            if xl >= xr:
                continue
            xs = np.arange(xl, xr)
            dx = (xs - x) / max(1.0, half)  # -1 左, +1 右
            # 右上方受光：右侧偏亮，层叠底部与背光侧偏暗
            shade = 0.18 + 0.30 * ry + 0.33 * (0.5 - 0.5 * dx)
            shade += 0.07 * np.sin(xs * 1.17 + yy * 0.74 + seed * 0.9)
            if yy == yend:
                shade += 0.16
            elif yy == ystart:
                shade -= 0.06
            # 少量深色针叶缺口
            gap = (hash01(yy, seed + 37) > 0.84) & (B1[yy, xl:xr] < 0.5) & (np.abs(dx) > 0.45)
            shade = np.where(gap, shade + 0.22, shade)
            v = np.clip(shade, 0, 1) * (n - 1)
            lo = np.floor(v).astype(int)
            hi = np.minimum(lo + 1, n - 1)
            idx = np.where((v - lo) > dither[yy, xl:xr], hi, lo)
            cv[yy, xl:xr] = cols[idx]
        # 枝盘末端受光高光
        tip_y = min(H - 1, int(round(yb - 1)))
        if tip_y >= 0 and yb > top + 2:
            tip_span = max(1, int(round(wmax * 0.55)))
            tx = min(W - 1, x + tip_span)
            if 0 <= tx < W:
                cv[tip_y, max(0, tx - 1):min(W, tx + 2)] = cols[0 if not back else min(1, n - 1)]


def draw_golden_tree(cv, x, base, height, width, warm_ramp, trunk_ramp, seed):
    """左侧混生的一两棵金色阔叶树。"""
    rng = np.random.default_rng(seed)
    cols = np.array(warm_ramp, dtype=np.uint8)
    n = len(cols)
    x = int(round(x))
    base = int(round(base))
    if trunk_ramp:
        th = max(4, int(height * 0.38))
        cv[base - th:base + 1, x - 1:x + 2] = trunk_ramp[-1]
        cv[base - th:base + 1, x] = trunk_ramp[1]
    cx, cy = x, base - height * 0.58
    rx, ry = width * 0.5, height * 0.44
    # 多块大小不一的叶簇拼出不规则树冠，避免圆形“棒棒糖”
    blob_specs = [
        (-0.08, -0.04, 0.50, 0.48), (-0.46, 0.16, 0.38, 0.38),
        (0.44, 0.12, 0.40, 0.36), (-0.20, -0.40, 0.34, 0.30),
        (0.22, -0.36, 0.34, 0.28), (-0.06, 0.36, 0.42, 0.28),
        (0.36, -0.14, 0.26, 0.26), (-0.40, -0.12, 0.26, 0.24),
    ]
    mask = np.zeros((H, W), dtype=bool)
    for ox, oy, sx, sy in blob_specs:
        jx = (hash01(seed, int(ox * 100)) - 0.5) * 0.16
        jy = (hash01(seed + 3, int(oy * 100)) - 0.5) * 0.14
        mask |= ellipse_mask(cx + (ox + jx) * rx, cy + (oy + jy) * ry, sx * rx, sy * ry)
    mask &= (Y < base - height * 0.22)
    # 树冠边缘做像素缺口
    edge = dilate(mask, 2) & (~mask)
    mask &= ~(edge & (B1 < 0.44))
    t = 0.10 + 0.52 * np.clip((Y - (cy - ry)) / max(1.0, ry * 2.0), 0, 1)
    t -= 0.16 * np.clip((X - cx) / max(1.0, rx), -1, 1)
    t += 0.24 * ellipse_mask(cx, cy + ry * 0.55, rx * 0.55, ry * 0.55)
    t += 0.15 * (N2 - 0.5) + 0.09 * np.sin(X * 0.7 + Y * 0.4 + seed)
    t += 0.08 * (N3 - 0.5) + 0.05 * np.sin(X * 1.1 + Y * 0.7 + seed)
    paint(cv, mask, cols, t, B1)
    # 亮色叶簇与暗色叶隙
    hi = mask & (N3 > 0.58) & (B1 < 0.50)
    paint(cv, hi, cols[:2], 0.15, B1)
    lo = mask & (N2 < 0.34) & (B1 < 0.40)
    paint(cv, lo, cols[2:], 0.72, B1)


def draw_rock(cv, cx, cy, rx, ry, ramp, seed):
    m = ellipse_mask(cx, cy, rx, ry)
    # 不规则的顶部轮廓
    wav = 0.9 * np.sin(X / max(2.0, rx) * 2.4 + seed) + 0.6 * np.sin(X / max(1.5, rx) * 5.1 + seed * 2)
    m &= Y > (cy - ry + 0.8) + wav * 0.5
    m &= Y < cy + ry
    t = 0.12 + 0.58 * np.clip((Y - (cy - ry)) / max(1.0, 2 * ry), 0, 1)
    t -= 0.20 * np.clip((X - cx) / max(1.0, rx), -1, 1)
    t += 0.12 * np.sin(X * 0.55 + Y * 0.8 + seed)
    paint(cv, m, ramp, t, B1)
    hi = m & (Y < cy - ry * 0.30) & (B1 < 0.55)
    paint(cv, hi, ramp[:2], 0.15, B1)
    shadow = m & (Y > cy + ry * 0.35) & (B1 < 0.55)
    paint(cv, shadow, ramp[3:], 0.75, B1)


def draw_bush(cv, cx, cy, rx, ry, ramp, seed):
    blobs = [
        (cx, cy, rx * 0.85, ry * 0.80),
        (cx - rx * 0.55, cy + ry * 0.22, rx * 0.55, ry * 0.62),
        (cx + rx * 0.52, cy + ry * 0.18, rx * 0.58, ry * 0.66),
        (cx - rx * 0.18, cy - ry * 0.38, rx * 0.50, ry * 0.50),
        (cx + rx * 0.25, cy - ry * 0.28, rx * 0.48, ry * 0.48),
    ]
    m = np.zeros((H, W), dtype=bool)
    for bx, by, brx, bry in blobs:
        m |= ellipse_mask(bx, by, brx, bry)
    t = 0.14 + 0.52 * np.clip((Y - (cy - ry)) / max(1.0, ry * 2), 0, 1)
    t -= 0.15 * np.clip((X - cx) / max(1.0, rx), -1, 1)
    t += 0.16 * (N2 - 0.5) + 0.08 * np.sin(X * 0.85 + Y * 0.5 + seed)
    paint(cv, m, ramp, t, B1)
    lit = m & (N3 > 0.58) & (B1 < 0.55)
    paint(cv, lit, ramp[:2], 0.20, B1)
    return m


def scatter_flowers(cv, area, rng, count, flower_sets, size=2, stems=False,
                    stem_colors=None):
    ys, xs = np.where(area)
    if len(xs) == 0:
        return
    stem_cols = [rgb(c) for c in (stem_colors or ["#718b62", "#587760", "#45645b"])]
    for _ in range(count):
        i = int(rng.integers(0, len(xs)))
        px = int(xs[i])
        py = int(ys[i])
        if px < 2 or px >= W - 2 or py < 2 or py >= H - 2:
            continue
        fset = flower_sets[int(rng.integers(0, len(flower_sets)))]
        # 花色取偏饱和的中深色，浅色只作花心高光
        c = fset[int(rng.integers(max(1, len(fset) // 2), len(fset)))]
        c_hi = fset[0]
        if stems and area[min(H - 1, py + 2), px]:
            cv[py + 1:min(H, py + 3), px] = stem_cols[int(rng.integers(0, len(stem_cols)))]
        if size > 1:
            cv[py, px] = c
            cv[py, min(W - 1, px + 1)] = c
            if rng.random() < 0.55:
                cv[min(H - 1, py + 1), px] = c
            if rng.random() < 0.50:
                cv[py, min(W - 1, px + 1)] = c_hi
            if rng.random() < 0.30:
                cv[max(0, py - 1), px] = c_hi
        else:
            cv[py, px] = c
            if rng.random() < 0.42:
                cv[py, min(W - 1, px + 1)] = c_hi


def draw_butterfly(cv, x, y, ramp, seed, scale=1):
    """静态小蝴蝶点缀；动态蝴蝶仍由 scene.js 叠加。"""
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
            "sky": pal(["#8ea4c7", "#9fb4cf", "#b6c4da", "#cbd0d7", "#ded9cf", "#ede3d1"]),
            "cloud": pal(["#fffaf0", "#f6efe1", "#e9e2d5", "#d7d5d3", "#c2c6cf"]),
            "halo": pal(["#f4e7cf", "#faf0da", "#fff7e4"]),
            "orb": pal(["#fff5dc", "#fffbee"]),
            "far": pal(["#ded6de", "#cfc5d5", "#bbb2ca", "#a4a0be", "#8f8fb1", "#7c80a5"]),
            "far_snow": pal(["#f2ebea", "#e5dadd", "#d5c7d2", "#c3b5c9"]),
            "mid": pal(["#e9d8cf", "#dbc3c4", "#c7aab7", "#af91ad", "#947ba1", "#7b6a96", "#635d89", "#4e527a", "#3d4369", "#30385a"]),
            "mid_snow": pal(["#fdf6ec", "#f2e5dc", "#e2d0d2", "#cdb9cb"]),
            "mid_warm": pal(["#fbe2b7", "#f1c99d", "#dfaa8b", "#c88e81"]),
            "near": pal(["#7f9dc2", "#6686b0", "#506f9c", "#3e5c88", "#314c75", "#28405f", "#203550"]),
            "near_warm": pal(["#f0c99d", "#dbaa86", "#c28f7e"]),
            "forest_slope": pal(["#476f6c", "#395f62", "#2c5057", "#22424c"]),
            "haze": pal(["#f0e7dd", "#e2d9d6", "#d2cbd2"]),
            "meadow": pal(["#f1e6a0", "#e7db91", "#d9d280", "#c9c877", "#b7bc70", "#a3ad6b", "#8d9c68", "#768c67", "#5f7b67", "#4a6967", "#38585f"]),
            "meadow_edge": pal(["#fbf0b2", "#eee19c"]),
            "grass_light": pal(["#eee39f", "#d8d380", "#c4c573"]),
            "grass_dark": pal(["#6f8b64", "#587762", "#426463"]),
            "water": pal(["#eff7ef", "#c6e7e4", "#9dd4d8", "#7cbbc8", "#5d9eb1", "#47869c"]),
            "water_deep": pal(["#67869f", "#54738f"]),
            "water_glint": pal(["#fffbe9", "#f2f6e9", "#dceee7"]),
            "rock": pal(["#f4ecde", "#dad2cf", "#bcb8c5", "#9b9cb5", "#7d82a1", "#646d8c"]),
            "bush": pal(["#a5b57b", "#7e996f", "#5f7f69", "#476864", "#35565d", "#294753"]),
            "trunk": pal(["#c6936c", "#9e6e55", "#7a5447"]),
            "pine_warm": pal(["#f2df90", "#d6c579", "#b4af6a", "#8d9c67", "#6c8766", "#507163", "#3b5c5d"]),
            "pine_dark": pal(["#b9be80", "#97a574", "#778d6c", "#5b7665", "#43605f", "#324f57", "#27434f"]),
            "pine_teal": pal(["#a6b380", "#849a70", "#658068", "#4b6963", "#37565b", "#2a4750", "#213b48"]),
            "pine_back": pal(["#c9c28f", "#a9ab85", "#878f79", "#6a7c72", "#52686b", "#3f5862"]),
            "flower_pink": pal(["#fce4e3", "#f4bdc8", "#e69bb3", "#cf7ca0", "#b4648c"]),
            "flower_purple": pal(["#eae3f5", "#cdbfe6", "#ac9bd1", "#8e80ba", "#766aa6"]),
            "flower_white": pal(["#fffaf0", "#f6ebd8", "#e4d6be"]),
            "flower_orange": pal(["#ffe8b4", "#f8c68b", "#e8a16a", "#d17f57"]),
            "foreground": pal(["#507667", "#3a615e", "#2c5156", "#20414c", "#173543", "#112a37"]),
            "fg_hi": pal(["#738f71", "#5c7c6c", "#4a6a63"]),
            "bfly_warm": pal(["#ffe6ad", "#f4b263", "#df8245", "#b95f38", "#743428"]),
            "bfly_light": pal(["#fffaf0", "#f6e7c8", "#e8d3ad", "#cbb995", "#8f7f68"]),
            "golden": pal(["#f6e0a0", "#dcc07a", "#ba9c60", "#957d57"]),
        }
    return {
        "sky": pal(["#0b1b3a", "#13264a", "#1d3761", "#294876", "#365b8a", "#446f9c"]),
        "cloud": pal(["#d7e8f3", "#aecadf", "#88a7c1", "#6686a3", "#4a6b8b"]),
        "halo": pal(["#6d9ab6", "#8ebcd0", "#b8dfea"]),
        "orb": pal(["#e0f8ff", "#f6feff"]),
        "far": pal(["#b9d3de", "#9bbacb", "#7fa0b6", "#6687a0", "#52728d", "#43627c"]),
        "far_snow": pal(["#dff2f4", "#bfdfe5", "#9fc4d0", "#82aabd"]),
        "mid": pal(["#c9dfe4", "#a6c5cf", "#83a7b7", "#678da2", "#51758e", "#41627c", "#33526d", "#29455f", "#223b54", "#1c3149"]),
        "mid_snow": pal(["#ecfbff", "#cde9ef", "#a9cedb", "#89b2c4"]),
        "mid_warm": pal(["#d2ebe8", "#aad2d7", "#86b7c4", "#6c9daf"]),
        "near": pal(["#6d95af", "#587f9e", "#446f90", "#355e80", "#2a4e70", "#21405e", "#1a334e"]),
        "near_warm": pal(["#b9dce0", "#93c0cc", "#73a4b7"]),
        "forest_slope": pal(["#335c73", "#294e68", "#20405a", "#17344d"]),
        "haze": pal(["#84abc0", "#6c94ae", "#587f9b"]),
        "meadow": pal(["#a5cec4", "#88b9b4", "#6da4a8", "#56929b", "#447e8c", "#376b7e", "#2d5a70", "#244a62", "#1d3e55", "#173249"]),
        "meadow_edge": pal(["#c2e6d7", "#a6d3cc"]),
        "grass_light": pal(["#b6dfd2", "#98c7c3", "#7fb4b7"]),
        "grass_dark": pal(["#3a6a79", "#2f5c6e", "#264f62"]),
        "water": pal(["#ecfaff", "#b9e6f0", "#88cedf", "#62b0c6", "#4492ad", "#317893"]),
        "water_deep": pal(["#3a617d", "#2f5371"]),
        "water_glint": pal(["#f6feff", "#d4f1f8", "#b4e2ed"]),
        "rock": pal(["#eaf8fa", "#bdd9e1", "#91b1c0", "#6e8fa3", "#55758c", "#436179"]),
        "bush": pal(["#6c989c", "#558389", "#426f78", "#315b68", "#244958", "#1b394b"]),
        "trunk": pal(["#6d879a", "#57738a", "#435f78"]),
        "pine_warm": pal(["#d2ebe1", "#a7c9c7", "#80abb0", "#63929f", "#4c7a8e", "#3a637c", "#2d506c"]),
        "pine_dark": pal(["#9cbebf", "#7da5ad", "#628d9a", "#4b7588", "#3b6278", "#2f5169", "#26425b"]),
        "pine_teal": pal(["#88afb5", "#6a96a3", "#527d8f", "#3e677c", "#31556c", "#27445c", "#1f384f"]),
        "pine_back": pal(["#7ea5b3", "#6390a3", "#4d7a91", "#3d677f", "#30546f", "#27455f"]),
        "flower_pink": pal(["#f6e6ef", "#d7c4e6", "#b8a8db", "#9a8cca", "#7f73b6"]),
        "flower_purple": pal(["#e6e6ff", "#c2c3f3", "#a2a6e2", "#878dd0", "#7077ba"]),
        "flower_white": pal(["#f1feff", "#d9f1f7", "#bddde8"]),
        "flower_orange": pal(["#fff0cc", "#cfe8e5", "#a9d2da", "#88b9c8"]),
        "foreground": pal(["#365e74", "#2a4c67", "#1f3d57", "#163049", "#0f253e", "#0a1c32"]),
        "fg_hi": pal(["#5c8a97", "#49758a", "#3a647b"]),
        "bfly_warm": pal(["#fff6d8", "#f0e3b0", "#c9d8c4", "#9bbfc2", "#6f9caa"]),
        "bfly_light": pal(["#f8feff", "#dcf3f8", "#badfe7", "#96c2cf", "#6f98a9"]),
        "golden": pal(["#c9dfd5", "#a0c3c1", "#7ba1aa", "#5d8394"]),
    }


# ---------------------------------------------------------------- 场景绘制


def build(theme):
    night = theme == "night"
    P = palettes(night)
    cv = np.zeros((H, W, 3), dtype=np.uint8)
    rng = np.random.default_rng(20261220)

    # ---------- 天空 ----------
    tsky = np.clip((Y - 2.0) / 128.0, 0.0, 1.0)
    tsky += 0.05 * np.sin(X / 88.0 + 0.6) + 0.03 * (N1 - 0.5)
    tsky += 0.04 * np.clip((X - W * 0.5) / (W * 0.5), -1, 1)
    paint(cv, np.ones((H, W), dtype=bool), P["sky"], tsky, B2)

    # 星星（夜空，先画再被云遮挡）
    if night:
        for _ in range(110):
            px = int(rng.integers(2, W - 2))
            py = int(rng.integers(2, 82))
            c = rgb(["#eaffff", "#c6e8ff", "#fff6dd", "#b4dcff"][int(rng.integers(0, 4))])
            cv[py, px] = c
            if rng.random() < 0.16:
                cv[py, px - 1] = c
                cv[py, px + 1] = c
            if rng.random() < 0.08:
                cv[py - 1, px] = c
                cv[py + 1, px] = c

    # 日晕 / 月晕先于云层
    if not night:
        sx, sy = 489, 40
        dist = np.sqrt((X - sx) ** 2 + (Y - sy) ** 2)
        halo = (dist < 38) & ((1.0 - np.clip((dist - 10) / 28.0, 0, 1)) > B2)
        paint(cv, halo, P["halo"], np.clip((dist - 10) / 28.0, 0, 1), B2)
    else:
        sx, sy = 489, 40
        dist = np.sqrt((X - sx) ** 2 + (Y - sy) ** 2)
        halo = (dist < 38) & ((1.0 - np.clip((dist - 10) / 28.0, 0, 1)) > B2)
        paint(cv, halo, P["halo"], np.clip((dist - 10) / 28.0, 0, 1), B2)

    # ---------- 云层 ----------
    cloud_banks = [
        # 左上积云：保留圆润的云顶，下缘收平
        ([(6, 27, 22, 10), (28, 21, 24, 14), (54, 18, 24, 16), (80, 22, 24, 13),
          (104, 27, 22, 10), (126, 32, 15, 7), (18, 35, 26, 8), (60, 33, 26, 9),
          (94, 34, 22, 8)],
         lambda x: 42 + 2.2 * np.sin(x / 17.0 + 0.7), 11),
        # 中左云团（被大字标遮挡一部分）
        ([(200, 28, 22, 9), (224, 22, 26, 12), (252, 18, 26, 14), (280, 21, 24, 12),
          (306, 27, 20, 9), (326, 32, 14, 6), (236, 35, 24, 8), (276, 35, 24, 8)],
         lambda x: 39 + 2.0 * np.sin(x / 13.0 + 2.1), 12),
        # 太阳周围的右侧云团
        ([(446, 29, 20, 8), (466, 23, 22, 11), (488, 21, 16, 8), (508, 24, 22, 10),
          (530, 28, 20, 10), (460, 36, 22, 7), (500, 36, 24, 7)],
         lambda x: 44 + 2.4 * np.sin(x / 15.0 + 1.4), 13),
        # 最右侧云尾
        ([(546, 24, 18, 10), (566, 29, 18, 8), (552, 37, 18, 6)],
         lambda x: 46 + 2.0 * np.sin(x / 11.0 + 0.9), 14),
    ]
    for blobs, floor_fn, seed in cloud_banks:
        draw_cloud(cv, blobs, P["cloud"], floor_fn, seed, B2)

    # 地平线附近的薄云
    wisps = [
        ([(34, 64, 22, 4), (56, 62, 17, 4), (78, 65, 14, 3)],
         lambda x: 70 + 1.2 * np.sin(x / 9.0), 21),
        ([(166, 56, 16, 4), (186, 54, 13, 4)],
         lambda x: 60 + 1.0 * np.sin(x / 8.0 + 2), 23),
        ([(348, 68, 22, 4), (372, 65, 17, 4), (394, 68, 16, 3)],
         lambda x: 73 + 1.2 * np.sin(x / 8.0 + 1), 22),
    ]
    for blobs, floor_fn, seed in wisps:
        draw_cloud(cv, blobs, P["cloud"], floor_fn, seed, B1, opacity=0.82)

    # 太阳 / 月亮本体压在云层之上
    draw_sun_moon(cv, P, night)

    # ---------- 远山（浅色雪山） ----------
    far_peaks = [
        (30, 48, 46, 128), (84, 42, 48, 128), (138, 52, 50, 128),
        (196, 44, 52, 128), (252, 54, 50, 128), (308, 46, 52, 128),
        (366, 52, 52, 128), (422, 45, 54, 128), (482, 53, 52, 128),
        (538, 47, 48, 128),
    ]
    far_peaks = with_shoulders(far_peaks, 1001, drop=(7.0, 14.0))
    paint_range(cv, far_peaks, 128, P["far"], P["far_snow"], P["halo"], 101,
                depths=74.0, rough=2.2, snow=True, snow_scale=0.58, warm_side="both")

    # 山间薄雾（在远山与中景之间）
    for cx, cy, rx, ry in [(118, 88, 40, 5), (238, 94, 46, 5), (396, 90, 50, 5), (512, 90, 40, 4)]:
        m = ellipse_mask(cx, cy, rx, ry) & (B2 < 0.52)
        paint(cv, m, P["haze"], 0.4 + 0.25 * (N2 - 0.5), B2)

    # ---------- 中景暖紫山脉 ----------
    mid_peaks = [
        (10, 59, 54, 138), (58, 51, 56, 138), (110, 65, 56, 138),
        (164, 75, 60, 138), (220, 60, 62, 138), (274, 71, 62, 138),
        (324, 81, 64, 138), (380, 63, 62, 138), (434, 53, 62, 138),
        (490, 66, 62, 138), (544, 58, 58, 138),
    ]
    mid_peaks = with_shoulders(mid_peaks, 2001, drop=(9.0, 18.0))
    paint_range(cv, mid_peaks, 138, P["mid"], P["mid_snow"], P["mid_warm"], 211,
                depths=76.0, rough=2.4, snow=True, snow_scale=0.88,
                warm_side="both", forest_ramp=None)

    # ---------- 近景暗蓝山脊与森林坡 ----------
    near_left = [(0, 72, 76, 142), (54, 66, 72, 142), (114, 78, 68, 142),
                 (174, 90, 66, 142), (230, 100, 58, 142)]
    near_right = [(566, 39, 86, 144), (518, 47, 80, 144), (466, 63, 78, 144),
                  (410, 79, 74, 144), (354, 95, 68, 144)]
    near_left = with_shoulders(near_left, 3001, drop=(4.0, 11.0))
    near_right = with_shoulders(near_right, 3002, drop=(4.0, 12.0))
    R_left = paint_range(cv, near_left, 142, P["near"], None, P["mid_warm"], 311,
                         depths=68.0, rough=2.2, snow=False, warm_side="left",
                         forest_ramp=P["forest_slope"], forest_start=15.0, extra_dark=0.06)
    R_right = paint_range(cv, near_right, 144, P["near"], None, P["near_warm"], 312,
                          depths=72.0, rough=2.3, snow=False, warm_side="right",
                          forest_ramp=P["forest_slope"], forest_start=17.0, extra_dark=0.05)

    # 近山坡上的小松林（增加“林海”密度）
    nearR = np.minimum(R_left, R_right)
    micro_tries = 0
    placed = 0
    while placed < 130 and micro_tries < 900:
        micro_tries += 1
        px = int(rng.integers(2, W - 2))
        slope_lo = float(nearR[px])
        py = slope_lo + float(rng.uniform(9.0, 33.0))
        # 只在仍高于草甸地平线的山坡上画
        ground_est = 104 + 4.0 * math.sin(px / 85.0 + 0.4) + 2.5 * math.sin(px / 29.0 + 1.2)
        if py < slope_lo + 5 or py >= ground_est - 2 or py < 34:
            continue
        # 右侧山坡更密，左侧稍疏
        if px < 230 and rng.random() < 0.32:
            continue
        hgt = float(rng.uniform(5.0, 11.0))
        wid = hgt * float(rng.uniform(0.42, 0.55))
        draw_micro_pine(cv, px, py, hgt, wid, P["forest_slope"], 700 + placed)
        placed += 1

    # ---------- 草甸地形 ----------
    xs = np.arange(W, dtype=float)
    ground1d = (106.0 + 4.2 * np.sin(xs / 85.0 + 0.4) + 2.2 * np.sin(xs / 29.0 + 1.2)
                - 5.0 * np.clip(1.0 - xs / 120.0, 0, 1)
                + 2.2 * np.clip((xs - 420.0) / 140.0, 0, 1))
    ground = ground1d[None, :]
    mm = Y >= ground
    # 草甸受光：左侧和中央明亮，右下及近景偏深
    mfrac = np.clip((Y - ground) / 46.0, 0.0, 1.0)
    mlight = (0.09 + 0.56 * mfrac
              + 0.10 * np.sin(X / 47.0 + Y / 29.0)
              + 0.13 * (N2 - 0.5) + 0.10 * (N3 - 0.5))
    mlight -= 0.14 * np.clip((X - 340.0) / 220.0, 0, 1) * (1.0 - 0.4 * mfrac)
    mlight -= 0.12 * np.clip((X - 420.0) / 150.0, 0, 1) * np.clip((Y - 112.0) / 30.0, 0, 1)
    mlight -= 0.12 * np.clip((Y - 132.0) / 28.0, 0, 1)  # 近景更深
    # 树林与湖边的绿色阴影，打破单调的亮黄
    for cx, cy, rx, ry in [(30, 114, 84, 10), (176, 114, 64, 8), (528, 118, 62, 9),
                           (322, 136, 58, 8), (448, 138, 58, 8)]:
        mlight += 0.20 * ellipse_mask(cx, cy, rx, ry) * (0.65 + 0.35 * N2)
    paint(cv, mm, P["meadow"], mlight, B2)

    # 草甸远处的亮边与斜向光带
    edge_light = mm & (Y < ground + 3.2) & (B1 < 0.62)
    paint(cv, edge_light, P["meadow_edge"], 0.3 + 0.3 * (N2 - 0.5), B1)
    for cx, cy, rx, ry in [(70, 112, 64, 9), (188, 122, 58, 8), (262, 116, 52, 8),
                           (390, 116, 64, 7), (520, 118, 48, 8)]:
        lm = mm & ellipse_mask(cx, cy, rx, ry) & (B2 < 0.62)
        paint(cv, lm, P["meadow"], np.clip(mlight - 0.16, 0, 1), B2)

    # 草地暗部 / 光影斑块
    for cx, cy, rx, ry in [(20, 128, 56, 10), (330, 134, 64, 8), (470, 130, 66, 9),
                           (140, 140, 70, 8), (250, 142, 50, 7)]:
        sm = mm & ellipse_mask(cx, cy, rx, ry) & (B2 < 0.55)
        paint(cv, sm, P["meadow"], np.clip(mlight + 0.13, 0, 1), B2)

    # ---------- 小湖 ----------
    cy_l = 130.5
    wav = 1.6 * np.sin((X - 300.0) / 15.0) + 0.9 * np.sin(X / 6.5 + 1.2)
    lake = (((X - 392.0) / 72.0) ** 2 + ((Y - cy_l + wav * 0.55) / 7.0) ** 2 <= 1.0)
    lake |= (((X - 338.0) / 30.0) ** 2 + ((Y - 134.0 + wav * 0.4) / 3.4) ** 2 <= 1.0)
    lake &= mm & (Y > ground + 1.2)
    # 湖岸：暗色湿土与草地压边
    shore = dilate(lake, 1) & (~lake) & mm
    paint(cv, shore, P["meadow"], 0.86 + 0.10 * (N2 - 0.5), B1)
    bank_shadow = np.zeros_like(lake)
    bank_shadow[2:, :] = lake[:-2, :]
    bank_shadow &= (~lake) & mm
    paint(cv, bank_shadow & (B1 < 0.68), P["meadow"], 0.90, B1)
    # 水面
    ly0, ly1 = np.where(lake)[0].min(), np.where(lake)[0].max()
    wt = (0.10 + 0.52 * np.clip((Y - ly0) / max(1.0, ly1 - ly0), 0, 1)
          + 0.14 * np.sin(X / 12.0 + Y * 0.85)
          + 0.12 * (N2 - 0.5))
    paint(cv, lake, P["water"], wt, B2)
    # 倒影与阴影横带
    refl = lake & (Y < ly0 + 2.8) & (B1 < 0.48)
    paint(cv, refl, P["water_deep"], 0.62, B1)
    refl2 = lake & (np.abs(X - 402.0) < 36.0) & (Y > ly0 + 2.2) & (Y < ly0 + 5.4) & (B2 < 0.42)
    paint(cv, refl2, P["water_deep"], 0.75, B1)
    # 水面亮纹与波光
    glint_dashes = [
        (374, 127, 5), (398, 126, 6), (424, 127, 5), (448, 128, 4),
        (356, 131, 5), (390, 132, 7), (420, 131, 5), (452, 132, 4),
        (334, 134, 4), (470, 130, 4), (408, 136, 4), (364, 136, 4),
    ]
    for gx, gy, gw in glint_dashes:
        if 0 <= gy < H:
            x0 = max(0, gx)
            x1 = min(W, gx + gw)
            gm = lake[gy, x0:x1]
            if np.any(gm):
                cols = np.array(P["water_glint"], dtype=np.uint8)
                patch = cv[gy, x0:x1]
                idx = np.where(B1[gy, x0:x1] < 0.60, 0, 1)
                for j in range(x1 - x0):
                    if gm[j]:
                        patch[j] = cols[idx[j]]
                cv[gy, x0:x1] = patch
    # 岸边苇草
    for gx, gy in [(320, 133), (322, 134), (462, 127), (464, 128), (466, 127), (354, 137), (456, 136), (480, 132)]:
        if 0 <= gx < W and 1 <= gy < H:
            cv[gy - 1:gy + 1, gx] = rgb("#4f7362" if not night else "#3e677d")
            cv[gy - 2, gx] = rgb("#7b9068" if not night else "#6793a0")

    # ---------- 岩石（小巧、成簇地嵌在草里） ----------
    rock_specs = [
        (64, 126, 8, 3.6, 301), (84, 128, 4, 2.2, 302),
        (152, 127, 9, 4.0, 303), (166, 130, 5, 2.4, 304),
        (242, 127, 6, 2.6, 305), (288, 131, 7, 3.0, 306),
        (486, 128, 7, 3.0, 308), (508, 138, 9, 3.6, 309),
        (532, 132, 6, 2.8, 310), (124, 139, 7, 3.0, 311),
        (422, 141, 8, 3.2, 312), (272, 140, 6, 2.6, 313),
    ]
    rock_mask_all = np.zeros((H, W), dtype=bool)
    for rx_, ry_, rr_x, rr_y, sd in rock_specs:
        draw_rock(cv, rx_, ry_, rr_x, rr_y, P["rock"], sd)
        rock_mask_all |= ellipse_mask(rx_, ry_, rr_x, rr_y)

    # ---------- 溪边 / 草甸灌木 ----------
    bush_mask_all = np.zeros((H, W), dtype=bool)
    for cx, cy, rx_, ry_, sd in [
        (496, 132, 18, 7, 401), (526, 128, 22, 9, 402), (550, 136, 20, 8, 403),
        (226, 136, 12, 5, 404), (152, 142, 15, 5, 405), (44, 139, 15, 6, 406),
    ]:
        bush_mask_all |= draw_bush(cv, cx, cy, rx_, ry_, P["bush"], sd)

    # ---------- 远景小树线 ----------
    for i, px in enumerate([218, 236, 252, 268, 284, 300, 456, 474, 490, 508]):
        hgt = 10 + (i * 7) % 6
        wid = hgt * 0.52
        base = ground1d[min(W - 1, px)] + 2.0
        draw_pine(cv, px, base, hgt, wid, P["pine_back"], 810 + i, trunk_ramp=None, back=True)

    # ---------- 左侧针叶林（远景 + 主林） ----------
    trunk_ramp = P["trunk"]

    # 后排冷色针叶林
    back_specs = [
        (-2, 105, 42, 16, "pine_back"), (14, 104, 52, 19, "pine_teal"),
        (32, 102, 44, 17, "pine_back"), (50, 103, 55, 20, "pine_teal"),
        (68, 104, 46, 17, "pine_back"), (88, 102, 56, 21, "pine_teal"),
        (108, 104, 48, 18, "pine_back"), (128, 103, 50, 19, "pine_teal"),
        (150, 105, 42, 16, "pine_back"), (172, 104, 46, 18, "pine_teal"),
        (196, 106, 38, 15, "pine_back"), (216, 106, 30, 12, "pine_back"),
        (238, 108, 24, 10, "pine_back"),
        (500, 108, 30, 12, "pine_back"), (520, 107, 36, 14, "pine_teal"),
        (540, 108, 42, 16, "pine_back"), (558, 107, 36, 14, "pine_teal"),
    ]
    for i, (px, base_y, hgt, wid, key) in enumerate(back_specs):
        draw_pine(cv, px, base_y, hgt, wid, P[key], 900 + i, trunk_ramp=None, back=True)

    # 前排高松：左侧密林，右侧压边
    front_specs = [
        (2, 109, 78, 26, "pine_teal"), (18, 111, 68, 23, "pine_warm"),
        (38, 111, 83, 28, "pine_teal"), (60, 112, 68, 23, "pine_dark"),
        (82, 113, 74, 26, "pine_warm"), (104, 113, 62, 21, "pine_dark"),
        (126, 114, 72, 25, "pine_teal"), (148, 115, 56, 20, "pine_warm"),
        (170, 115, 63, 22, "pine_dark"), (192, 114, 48, 17, "pine_teal"),
        (214, 116, 38, 14, "pine_warm"), (238, 117, 28, 10, "pine_back"),
        (264, 118, 20, 8, "pine_back"), (306, 119, 16, 7, "pine_back"),
        (456, 120, 18, 7, "pine_back"), (478, 119, 22, 9, "pine_dark"),
        (508, 118, 28, 11, "pine_teal"), (532, 118, 36, 14, "pine_dark"),
        (552, 119, 44, 16, "pine_teal"), (566, 119, 50, 18, "pine_warm"),
    ]
    for i, (px, base_y, hgt, wid, key) in enumerate(front_specs):
        draw_pine(cv, px, base_y, hgt, wid, P[key], 970 + i, trunk_ramp=trunk_ramp, back=False)

    # 混生其间的金色阔叶树（压在松林前层，像参考里的暖色树冠）
    draw_golden_tree(cv, 152, 113, 23, 21, P["golden"], trunk_ramp, 951)
    draw_golden_tree(cv, 96, 112, 17, 15, P["golden"], trunk_ramp, 952)

    # ---------- 草丛纹理 ----------
    grass_light = np.array(P["grass_light"], dtype=np.uint8)
    grass_dark = np.array(P["grass_dark"], dtype=np.uint8)
    for _ in range(1700):
        px = int(rng.integers(2, W - 2))
        py = int(rng.integers(104, 150))
        if not mm[py, px] or lake[py, px] or shore[py, px]:
            continue
        if rock_mask_all[py, px] or bush_mask_all[py, px]:
            continue
        light = rng.random() < 0.55
        cols = grass_light if light else grass_dark
        c = cols[min(len(cols) - 1, int(rng.integers(0, len(cols))))]
        cv[py, px] = c
        r = rng.random()
        if r < 0.35:
            cv[py, min(W - 1, px + 1)] = c
        elif r < 0.55:
            cv[py, min(W - 1, px + 1)] = c
            cv[py, min(W - 1, px + 2)] = c
        elif r < 0.72 and py > 106 and mm[py - 1, px]:
            # 竖直草叶
            cv[py - 1, px] = c
            if py > 107 and rng.random() < 0.45 and mm[py - 2, px]:
                cv[py - 2, px] = c

    # ---------- 野花 ----------
    flower_area = mm & (~lake) & (~shore) & (~rock_mask_all) & (Y < 144)
    flower_sets = [
        P["flower_pink"], P["flower_purple"], P["flower_white"],
        P["flower_orange"], P["flower_pink"],
    ]
    # 大片花丛：右下粉紫，左下蓝紫与橙黄（花可以长在灌木丛上）
    scatter_flowers(cv, flower_area & ellipse_mask(512, 134, 54, 11), rng, 200, [P["flower_pink"], P["flower_pink"], P["flower_purple"], P["flower_white"]], size=2, stems=True)
    scatter_flowers(cv, flower_area & ellipse_mask(72, 135, 46, 10), rng, 120, [P["flower_purple"], P["flower_orange"], P["flower_pink"], P["flower_white"]], size=2, stems=True)
    scatter_flowers(cv, flower_area & ellipse_mask(286, 133, 55, 9), rng, 70, [P["flower_white"], P["flower_orange"], P["flower_purple"]], size=2, stems=True)
    scatter_flowers(cv, flower_area & ellipse_mask(414, 138, 46, 9), rng, 85, [P["flower_pink"], P["flower_white"], P["flower_orange"]], size=2, stems=True)
    scatter_flowers(cv, flower_area, rng, 160, flower_sets, size=1, stems=False)
    # 花丛中的小叶片
    for cx, cy, cnt in [(512, 136, 38), (72, 136, 30), (548, 132, 30)]:
        for _ in range(cnt):
            px = int(cx + rng.normal(0, 16))
            py = int(cy + rng.normal(0, 6))
            if 2 <= px < W - 2 and 2 <= py < H - 2 and mm[py, px] and not lake[py, px]:
                cv[py, px] = rgb("#7c9a6c" if not night else "#4d7c86")
                cv[py, px + 1] = rgb("#5d7c64" if not night else "#3c6478")

    # ---------- 前景深色草坡 ----------
    ftop = 142.5 + 2.1 * np.sin(X / 29.0 + 0.7) + 1.3 * np.sin(X / 11.0 + 1.9) + 1.0 * (N3 - 0.5)
    fm = Y >= ftop
    ffrac = np.clip((Y - ftop) / 52.0, 0, 1)
    ft = 0.10 + 0.70 * ffrac + 0.10 * (N2 - 0.5) + 0.05 * (N3 - 0.5)
    paint(cv, fm, P["foreground"], ft, B2)
    # 草坡顶部受光草缘
    rim = fm & (Y < ftop + 3.0) & (B1 < 0.50)
    paint(cv, rim, P["fg_hi"], 0.25 + 0.3 * (N2 - 0.5), B1)

    # 前景竖起的小草与花
    for _ in range(200):
        px = int(rng.integers(1, W - 1))
        top_y = int(ftop[0, px])
        if top_y < 4:
            continue
        hgt = int(rng.integers(1, 5))
        col_light = rng.random() < 0.42
        c = rgb(("#8ba172" if not night else "#7ba6ae") if col_light else ("#294a52" if not night else "#17344d"))
        for t_ in range(hgt):
            yy = top_y - t_
            if 0 <= yy < H:
                cv[yy, px] = c
    scatter_flowers(cv, fm & (Y < 148), rng, 105, [P["flower_pink"], P["flower_purple"], P["flower_white"], P["flower_orange"]], size=2, stems=False)

    # ---------- 静态小蝴蝶 ----------
    bfly_specs = [
        (344, 108, 2), (366, 101, 2), (388, 112, 2), (412, 103, 2),
        (434, 110, 2), (332, 118, 1), (404, 94, 1),
    ]
    for px, py, sc in bfly_specs:
        ramp = P["bfly_warm"] if (px + py) % 3 else P["bfly_light"]
        draw_butterfly(cv, px, py, ramp, px, scale=sc)

    # ---------- 细碎印刷颗粒（让画面更像复古像素插画） ----------
    grain = (rng.random((H, W)) < 0.018) & (Y < 150) & (~lake) & (~fm)
    gy, gx = np.where(grain)
    for yy, xx in zip(gy, gx):
        delta = int(rng.choice([-10, 10]))
        cv[yy, xx] = np.clip(cv[yy, xx].astype(int) + delta, 0, 255)

    return Image.fromarray(cv, "RGB")


OUT.mkdir(parents=True, exist_ok=True)
for theme in ("day", "night"):
    im = build(theme)
    # 2x 最近邻放大：与 1132×480 画布 1:1 对齐，保留像素颗粒
    big = im.resize((W * 2, H * 2), Image.Resampling.NEAREST)
    target = OUT / f"scene-{theme}.png"
    big.save(target, optimize=True)
    print(theme, "saved", target.stat().st_size)
