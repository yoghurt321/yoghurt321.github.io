"""生成首页交互式像素风景的两套底图（白天暖色 / 夜晚冷色）。

用法：python tools/make_scene.py
需要 Pillow 与 numpy；输出 static/img/scene-day.png、scene-night.png。
"""

from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw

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


def polygon_mask(points):
    im = Image.new("L", (W, H), 0)
    ImageDraw.Draw(im).polygon([(int(round(x)), int(round(y))) for x, y in points], fill=255)
    return np.array(im) > 0


def ellipse_mask(cx, cy, rx, ry):
    return ((X - cx) / max(rx, 0.01)) ** 2 + ((Y - cy) / max(ry, 0.01)) ** 2 <= 1.0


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


def hash01(*parts):
    v = 0
    for i, p in enumerate(parts):
        v = (v * 374761393 + int(p) * 668265263 + i * 1442695041) & 0xFFFFFFFF
    v = (v ^ (v >> 13)) * 1274126177 & 0xFFFFFFFF
    return ((v ^ (v >> 16)) & 0xFFFF) / 65535.0


def draw_cloud(cv, blobs, colors, dither, y0, y1, seed=1):
    mask = np.zeros((H, W), dtype=bool)
    for cx, cy, rx, ry in blobs:
        mask |= ellipse_mask(cx, cy, rx, ry)
    # 底部收平，像积云
    mask &= Y < (y1 + 3.0 * np.sin(X / 21.0 + seed))
    t = 1.16 - 1.0 * np.clip((Y - y0) / (y1 - y0), 0, 1)
    t += 0.08 * np.sin(X / 19.0 + Y / 11.0 + seed)
    # 右侧略暗，左下受光
    t += 0.05 * np.clip((X - (W * 0.25)) / 160.0, -0.5, 0.5)
    paint(cv, mask, colors, t, dither)
    # 顶部提亮的小块，形成层叠云冠
    crown = mask & (Y < y0 + (y1 - y0) * 0.36) & (B1 < 0.72)
    paint(cv, crown, colors[-2:], 0.2, B1)


def draw_peak(cv, cx, peak_y, base_y, hw, light_cols, dark_cols, snow_cols, warm_cols, seed,
              dither=B2, snow=True, ridge_bias=0.0):
    rng = np.random.default_rng(seed)
    h = float(base_y - peak_y)
    ridge_shift = (ridge_bias + rng.uniform(-0.18, 0.18)) * hw

    def jit(scale=2.5):
        return float(rng.integers(-int(scale), int(scale) + 1))

    # 从山顶弯向山脚的脊线
    ridge = [(cx, peak_y)]
    for f in (0.20, 0.42, 0.64, 0.84, 1.0):
        ridge.append((
            cx + ridge_shift * (f ** 0.85) + jit(1.6) * (f > 0.05),
            peak_y + h * f + (jit(1.2) if f < 1 else 0),
        ))
    ridge[-1] = (cx + ridge_shift + jit(2), base_y)

    left_edge = [(cx - hw, base_y)]
    for f in (0.82, 0.62, 0.42, 0.22, 0.08):
        left_edge.append((cx - hw * (f ** 1.07) + jit(2.4), peak_y + h * f + jit(1.4)))
    left_poly = [(cx, peak_y)] + left_edge[::-1] + [ridge[-1]] + ridge[-2::-1]
    left_mask = polygon_mask(left_poly)

    right_edge = [(cx + hw, base_y)]
    for f in (0.82, 0.62, 0.42, 0.22, 0.08):
        right_edge.append((cx + hw * (f ** 1.07) + jit(2.4), peak_y + h * f + jit(1.4)))
    right_poly = [(cx, peak_y)] + right_edge[::-1] + [ridge[-1]] + ridge[-2::-1]
    right_mask = polygon_mask(right_poly)

    dy = np.clip((Y - peak_y) / max(h, 1.0), 0, 1)
    dx = np.clip((X - cx) / max(hw, 1.0), -1, 1)
    facet = 0.055 * np.sin((X - cx) * 0.07 + (Y - peak_y) * 0.13 + seed)

    t_left = 0.06 + 0.34 * dy + 0.20 * (dx + 1.0) * 0.5 + facet
    paint(cv, left_mask, light_cols, t_left, dither)

    t_right = 0.14 + 0.48 * (dx + 1.0) * 0.5 + 0.26 * dy - facet
    paint(cv, right_mask, dark_cols, t_right, dither)

    if warm_cols is not None:
        rim = left_mask & (dy < 0.46) & (dx < -0.30) & (Y > peak_y + 8)
        paint(cv, rim, warm_cols, 0.2 + 0.75 * (dy / 0.46), dither)

    if snow and snow_cols is not None:
        depth = 0.13 + 0.17 * (0.5 + 0.5 * math.sin(seed * 1.7))
        bound = depth * (1.0 - 0.34 * np.clip(dx, 0, 1))
        jag = 0.045 * np.sin(X * 0.34 + seed * 2.0) + 0.025 * np.sin(X * 0.91 + seed)
        snow_mask = (left_mask | right_mask) & (dy < bound + jag)
        st = 0.12 + (dy / max(depth, 0.01)) * 0.68 + 0.12 * (dx + 1) * 0.5
        paint(cv, snow_mask, snow_cols, st, B1)
        # 雪线以下零散雪点
        speck = (left_mask | right_mask) & (~snow_mask) & (dy < bound + 0.18) & (B1 < 0.17)
        paint(cv, speck, snow_cols, 0.7, B1)
    return left_mask | right_mask


def draw_pine(cv, x, base, height, width, colors, seed=0, dither=B1, trunk=True):
    rng = np.random.default_rng(seed)
    x = min(W - 1, max(0, int(round(x)))); base = int(round(base)); height = int(round(height))
    width = max(9, int(round(width)))
    trunk_h = max(4, int(height * 0.10))
    if trunk:
        tw = max(1, int(round(width * 0.055)))
        cv[base - trunk_h:base + 3, x - tw:x + tw + 1] = rgb("#31282d") if seed % 3 else rgb("#3d2f33")
    cols = np.array(colors, dtype=np.uint8)
    n = len(cols)
    top = base - height
    canopy_h = height - trunk_h
    tiers = max(4, int(round(height / 14.5)))
    for k in range(tiers):
        f0 = k / tiers
        f1 = min(1.0, (k + 1.72) / tiers)
        y0 = top + canopy_h * f0
        y1 = top + canopy_h * f1
        halfw = (width * 0.5) * (0.20 + 0.80 * ((k + 1) / tiers))
        for yy in range(int(math.ceil(y0)), min(H, int(math.ceil(y1)) + 1)):
            ry = (yy - y0) / max(1.0, y1 - y0)
            hw = max(1, int(round(halfw * (0.32 + 0.68 * ry))))
            # 枝叶边缘的像素锯齿
            if yy % 4 == 1:
                hw = max(1, hw - 1)
            elif yy % 6 == 0:
                hw += 1
            xl = max(0, x - hw)
            xr = min(W, x + hw + 1)
            if xl >= xr or yy < 0:
                continue
            xs = np.arange(xl, xr)
            dx = (xs - x) / max(1.0, hw)
            # 左侧受光，层叠处略暗
            row_t = 0.38 + 0.44 * dx + 0.25 * ry
            row_t += 0.09 * np.cos((xs - x) * 0.9 + seed * 0.7) + rng.normal(0, 0.025, len(xs))
            v = np.clip(row_t, 0, 1) * (n - 1)
            lo = np.floor(v).astype(int)
            hi = np.minimum(lo + 1, n - 1)
            idx = np.where((v - lo) > dither[yy, xl:xr], hi, lo)
            cv[yy, xl:xr] = cols[idx]
        if k == 0:
            cv[max(0, int(math.ceil(y0))):max(0, int(math.ceil(y0)) + 2), x] = cols[0]


def draw_patch(cv, cx, cy, rx, ry, colors, mask, rng, count, size=1, stems=False):
    cols = [rgb(c) for c in colors]
    for _ in range(count):
        ang = rng.uniform(0, math.tau)
        rad = math.sqrt(rng.random())
        px = int(round(cx + math.cos(ang) * rx * rad))
        py = int(round(cy + math.sin(ang) * ry * rad))
        if 2 <= px < W - 2 and 1 <= py < H - 1 and mask[py, px]:
            c = cols[int(rng.integers(0, len(cols)))]
            if stems and py + 2 < H and mask[py + 2, px]:
                cv[py + 1:py + 3, px] = rgb("#6f8c64") if rng.random() < 0.6 else rgb("#4b6c5b")
            if size > 1:
                cv[py, px] = c
                cv[py, min(W - 1, px + 1)] = c
                if rng.random() < 0.5:
                    cv[min(H - 1, py + 1), px] = c
            else:
                cv[py, px] = c


def build(theme):
    night = theme == "night"
    rng = np.random.default_rng(7 if not night else 19)
    cv = np.zeros((H, W, 3), dtype=np.uint8)

    if not night:
        sky = pal(["#f6dfbe", "#edc9b0", "#d9afa9", "#b894b3", "#868ec0", "#5e7bb5", "#4463a4"])
        sun_halo = pal(["#f2cbae", "#f8dcb8", "#fdebc9"])
        sun_core = pal(["#fff0c7", "#fff8de"])
        cloud = pal(["#b9a6bd", "#d4b9bd", "#efd3be", "#ffe8cb", "#fff7e5"])
        far_l = pal(["#f5d8c7", "#e6c0b8", "#cba4b6", "#a98caf", "#887fa9"])
        far_d = pal(["#c8a7b9", "#a58cab", "#8377a2", "#666698", "#525886"])
        mid_l = pal(["#ffd9bd", "#f0b6a7", "#cf95a9", "#aa7fb0", "#816da8", "#5f5f9b"])
        mid_d = pal(["#ae85b0", "#886da6", "#68609a", "#4c4e85", "#373e6e", "#28315b"])
        near_l = pal(["#7680b0", "#5a6a9f", "#42538a", "#303e74", "#23305f"])
        near_d = pal(["#5b6598", "#424f86", "#2f3d70", "#222e5c", "#1a244c"])
        snow = pal(["#fff5e2", "#fce3d1", "#e7c7ce", "#c7b1cd"])
        warm = pal(["#ffe6bd", "#f9cdae", "#edaeb0"])
        meadow = pal(["#f9e9a5", "#f0da8c", "#dfc67f", "#c2b47a", "#9ba374", "#768c6c"])
        stream = pal(["#f7f8e7", "#cfe8e1", "#9fc8d8", "#78a5c5"])
        pine_front = pal(["#f2d98e", "#c8b96f", "#8e9867", "#587659", "#325452", "#1d3d43"])
        pine_back = pal(["#cbbd82", "#989b72", "#687e66", "#446260", "#2a4a4e"])
        fore = pal(["#467565", "#315a57", "#20454a", "#15343d", "#0d2733"])
        flowers = [
            ["#ffe3c8", "#f9bdbb", "#eb99b0", "#d782a4"],
            ["#ead0e6", "#ceb1dc", "#b18fc9"],
            ["#fff8ea", "#f8e6ce"],
            ["#ffeaa4", "#f8cd86"],
        ]
        bush_green = pal(["#8fa36e", "#5f7f60", "#3d6258", "#26484b"])
        rock = pal(["#fcf1de", "#dfcdc5", "#b6a6b7", "#8b86a4"])
        ridge_hi = pal(["#f2dd9a", "#cfc27d", "#93a071"])
    else:
        sky = pal(["#8bc5d0", "#6299b8", "#43769e", "#2e5b88", "#214575", "#16305c", "#0d2045"])
        sun_halo = pal(["#6e9cb8", "#8ebcd0", "#b6deea"])
        sun_core = pal(["#dff8ff", "#f4fdff"])
        cloud = pal(["#31455f", "#415b7a", "#597894", "#7f9eb3", "#b1ccd8"])
        far_l = pal(["#b6dbe3", "#8ebac9", "#6b99af", "#4e7b96", "#39637f"])
        far_d = pal(["#628da6", "#4c748f", "#395d79", "#2b4964", "#203852"])
        mid_l = pal(["#cdeae1", "#99c2cb", "#72a2b7", "#5586a3", "#3e6b8b", "#2f5474"])
        mid_d = pal(["#507d98", "#3f6787", "#325474", "#274362", "#1e344f", "#162943"])
        near_l = pal(["#527a96", "#3f6482", "#2e4d6d", "#213a58", "#172c48"])
        near_d = pal(["#3d5d79", "#2d4b68", "#203a56", "#162c46", "#10213a"])
        snow = pal(["#f4feff", "#d3eef5", "#a5c9da", "#7ea4be"])
        warm = pal(["#d9f8ff", "#b1e4f0", "#84c3d7"])
        meadow = pal(["#b7dfd4", "#95c8c4", "#73abb2", "#568e9e", "#3f7288", "#2f5672"])
        stream = pal(["#f2feff", "#b6e7f1", "#79bfda", "#4b91b6"])
        pine_front = pal(["#a9dde3", "#6f9faf", "#49758d", "#2f526e", "#1a3553", "#0f223d"])
        pine_back = pal(["#739eac", "#527d91", "#3a6079", "#294863", "#1a324b"])
        fore = pal(["#2f5273", "#244260", "#1a334f", "#112740", "#0b1c32"])
        flowers = [
            ["#eaffff", "#bcefff", "#8fd7f5", "#73bce5"],
            ["#e6e0ff", "#c5b8ff", "#a495e3"],
            ["#f4ffff", "#d4f2ff"],
            ["#c9f9f3", "#90ddd7"],
        ]
        bush_green = pal(["#4d7987", "#3a6175", "#2b4b65", "#1d3752"])
        rock = pal(["#e9f8fa", "#b9d5de", "#8aabbc", "#64859b"])
        ridge_hi = pal(["#a9e2e4", "#7bb8c6", "#4b8098"])

    # ---------- 天空 ----------
    tsky = 1.0 - np.clip(Y / 158.0, 0, 1)
    tsky += 0.05 * np.sin(X / 88.0 + 0.6) + 0.015 * np.sin(X / 19.0 + Y / 27.0)
    paint(cv, np.ones((H, W), dtype=bool), sky, tsky, B2)

    # ---------- 星星（夜） / 太阳与月亮 ----------
    sx, sy = 498, 30
    dist = np.sqrt((X - sx) ** 2 + (Y - sy) ** 2)
    if night:
        for _ in range(90):
            px = int(rng.integers(3, W - 3))
            py = int(rng.integers(4, 125))
            if ellipse_mask(px, py, 150, 70).any() and py > 78:
                continue
            c = rgb(["#eaffff", "#c6e8ff", "#fff6dd", "#b4dcff"][int(rng.integers(0, 4))])
            cv[py, px] = c
            if rng.random() < 0.18:
                cv[py, px - 1] = c; cv[py, px + 1] = c
            if rng.random() < 0.10:
                cv[py - 1, px] = c; cv[py + 1, px] = c
        # 月亮
        halo_mask = dist < 27
        halo_fade = np.clip(1.0 - (dist - 12) / 15.0, 0, 1)
        paint(cv, halo_mask & (halo_fade > B2), sun_halo, 1.0 - np.clip((dist - 12) / 15.0, 0, 1), B2)
        paint(cv, dist < 12.5, sun_core, 0.2 + 0.35 * (dist / 12.5), B1)
        craters = [(sx - 4, sy - 3, 3.3), (sx + 5, sy + 2, 2.4), (sx - 1, sy + 6, 2.0), (sx + 2, sy - 6, 1.7)]
        for cxx, cyy, rr in craters:
            cm = ellipse_mask(cxx, cyy, rr, rr)
            cm &= (B1 < 0.62)
            cv[cm] = rgb("#b5dbe9")
    else:
        halo_mask = dist < 28
        halo_fade = np.clip(1.0 - (dist - 11) / 17.0, 0, 1)
        paint(cv, halo_mask & (halo_fade > B2), sun_halo, 1.0 - np.clip((dist - 11) / 17.0, 0, 1), B2)
        paint(cv, dist < 11.5, sun_core, 0.2 + 0.45 * (dist / 11.5), B1)
        cv[dist < 4.6] = rgb("#fffbe9")
        # 日光射线（像素块状、稀疏）
        for k in range(12):
            ang = k * math.tau / 12 + 0.2
            for rr in range(18, 28, 4):
                px = int(round(sx + math.cos(ang) * rr))
                py = int(round(sy + math.sin(ang) * rr * 0.8))
                if 0 <= px < W and 0 <= py < H and B1[py, px] < 0.42:
                    cv[py:py + 2, px:px + 2] = rgb("#fff0c8")

    # ---------- 云层 ----------
    left_blobs = [(22, 57, 50, 20), (61, 44, 38, 22), (103, 51, 36, 17), (142, 43, 27, 15), (168, 59, 24, 11), (41, 34, 25, 13), (86, 32, 22, 11)]
    right_blobs = [(451, 70, 31, 12), (484, 61, 25, 15), (518, 70, 30, 12), (549, 63, 22, 12), (427, 76, 19, 8)]
    draw_cloud(cv, left_blobs, cloud, B2, 18, 80, 11)
    draw_cloud(cv, right_blobs, cloud, B2, 46, 84, 12)

    # ---------- 远山 ----------
    far_specs = [
        (42, 157, 91, 58, 0.0, 101), (125, 157, 78, 66, 0.1, 102), (208, 157, 91, 62, -0.1, 103),
        (292, 157, 82, 70, 0.06, 104), (378, 157, 74, 64, -0.08, 105), (458, 157, 88, 68, 0.12, 106),
        (540, 157, 91, 54, -0.06, 107),
    ]
    for cx, by, py, hw, bias, sd in far_specs:
        draw_peak(cv, cx, py, by, hw, far_l, far_d, snow, warm, sd, dither=B2, snow=True, ridge_bias=bias)

    # ---------- 中景主山脉 ----------
    mid_specs = [
        (92, 178, 103, 94, -0.10, 201),
        (505, 179, 94, 106, 0.14, 202),
        (193, 179, 86, 86, 0.06, 203),
        (402, 180, 82, 88, -0.12, 204),
        (294, 181, 72, 112, 0.03, 205),
    ]
    for cx, by, py, hw, bias, sd in mid_specs:
        draw_peak(cv, cx, py, by, hw, mid_l, mid_d, snow, warm, sd, dither=B2, snow=True, ridge_bias=bias)

    # ---------- 近景暗色山脊 ----------
    draw_peak(cv, 8, 130, 190, 94, near_l, near_d, None, None, 301, dither=B2, snow=False, ridge_bias=0.1)
    draw_peak(cv, 548, 122, 191, 112, near_l, near_d, None, None, 302, dither=B2, snow=False, ridge_bias=-0.12)
    draw_peak(cv, 232, 146, 188, 78, near_l, near_d, None, None, 303, dither=B2, snow=False, ridge_bias=0.04)

    # ---------- 远处树林线 ----------
    far_trees = [
        (214, 164, 26, 13), (238, 164, 33, 15), (262, 165, 22, 11), (288, 164, 28, 13),
        (321, 164, 19, 10), (348, 165, 25, 12), (379, 164, 18, 9), (410, 164, 24, 11),
        (438, 165, 20, 10), (464, 164, 27, 13), (484, 164, 22, 11),
    ]
    for i, (x, b, hgt, wid) in enumerate(far_trees):
        draw_pine(cv, x, b, hgt, wid, pine_back, seed=410 + i, dither=B1, trunk=False)

    # ---------- 草地 ----------
    mtop = 160 + 4.0 * np.sin(X / 67.0 + 0.3) + 2.0 * np.sin(X / 23.0 + 1.0)
    mm = Y >= mtop
    yfrac = np.clip((Y - mtop) / 80.0, 0, 1)
    mt = 0.02 + 0.84 * yfrac + 0.12 * np.sin(X / 45.0 + Y / 27.0) + 0.04 * np.sin(X / 14.0 + Y / 9.0)
    mt += rng.normal(0, 0.02, (H, W))
    paint(cv, mm, meadow, mt, B2)
    # 阳光草甸色带
    for y0, amp in [(167, 0.28), (177, 0.21), (186, 0.16)]:
        bm = mm & (Y > y0) & (Y < y0 + 6) & (B1 < 0.62)
        paint(cv, bm, meadow, np.clip(mt - amp, 0, 1), B1)
    # 远处草坡横带
    for x0, y0, rr in [(70, 171, 50), (430, 173, 65), (230, 178, 60)]:
        hm = mm & ellipse_mask(x0, y0 + 14, rr, 12) & (Y < y0 + 13)
        paint(cv, hm, meadow, 0.44, B2)

    # ---------- 溪流 ----------
    stream_pts = [(352, 178), (386, 172), (430, 172), (474, 175), (514, 180), (552, 187),
                  (522, 190), (477, 186), (432, 183), (392, 182), (360, 182)]
    sm = polygon_mask(stream_pts) & mm
    st = 0.10 + 0.6 * np.clip((Y - 172) / 16.0, 0, 1) + 0.07 * np.sin(X / 13.0 + Y / 5.0)
    paint(cv, sm, stream, st, B1)
    for xx, yy in [(386, 177), (415, 175), (450, 176), (487, 181), (512, 183), (404, 180), (463, 178), (526, 186)]:
        if 0 <= yy < H and 0 <= xx < W - 3 and sm[yy, xx]:
            cv[yy, xx:xx + 3] = rgb("#fffbe9" if not night else "#f2feff")

    # ---------- 岩石 ----------
    for cx, cy, rx, ry in [(176, 172, 12, 5), (200, 177, 8, 3.5), (320, 166, 8, 3.5), (246, 166, 6, 2.5), (58, 179, 7, 3)]:
        rm = ellipse_mask(cx, cy, rx, ry)
        rt = 0.1 + 0.66 * np.clip((Y - (cy - ry)) / (2 * ry), 0, 1) + 0.2 * np.clip((X - cx) / rx, -1, 1)
        paint(cv, rm, rock, rt, B1)

    # ---------- 松林 ----------
    back_trees = [
        (8, 188, 86, 34), (41, 187, 100, 40), (78, 188, 111, 44), (116, 188, 92, 38),
        (150, 189, 102, 42), (183, 190, 75, 32), (212, 190, 52, 24),
        (520, 190, 68, 30), (548, 191, 96, 38), (566, 192, 118, 44), (498, 189, 53, 24),
    ]
    for i, (x, b, hgt, wid) in enumerate(back_trees):
        draw_pine(cv, x, b, hgt, wid, pine_back, seed=500 + i, dither=B1)

    front_trees = [
        (22, 198, 108, 44), (57, 199, 90, 38), (94, 200, 128, 54), (134, 199, 98, 42),
        (169, 199, 112, 48), (202, 199, 82, 36), (226, 198, 54, 24),
        (264, 194, 38, 18), (304, 194, 33, 16), (338, 195, 44, 20), (372, 195, 34, 16),
        (404, 195, 40, 18), (438, 195, 50, 22),
        (556, 200, 114, 48), (530, 198, 80, 36),
    ]
    for i, (x, b, hgt, wid) in enumerate(front_trees):
        draw_pine(cv, x, b, hgt, wid, pine_front, seed=600 + i, dither=B1)

    # ---------- 右侧花丛 / 灌木 ----------
    bush_mask = np.zeros((H, W), dtype=bool)
    for cx, cy, rx, ry in [(506, 184, 36, 18), (541, 176, 34, 20), (568, 187, 26, 20), (484, 193, 22, 12), (556, 197, 32, 14)]:
        bush_mask |= ellipse_mask(cx, cy, rx, ry)
    bt = 0.16 + 0.70 * np.clip((Y - 160) / 42.0, 0, 1) + 0.12 * np.sin(X / 8.0 + Y / 7.0)
    paint(cv, bush_mask, bush_green, bt, B1)
    flower_sets = flowers
    draw_patch(cv, 504, 178, 24, 13, flower_sets[0], bush_mask, rng, 95, size=2)
    draw_patch(cv, 536, 170, 22, 14, flower_sets[0], bush_mask, rng, 110, size=2)
    draw_patch(cv, 560, 183, 18, 15, flower_sets[0], bush_mask, rng, 85, size=2)
    draw_patch(cv, 500, 188, 18, 9, flower_sets[1], bush_mask, rng, 50, size=2)
    draw_patch(cv, 545, 194, 22, 9, flower_sets[2], bush_mask, rng, 34, size=2)
    draw_patch(cv, 520, 184, 20, 8, flower_sets[3], bush_mask, rng, 28, size=2)

    # ---------- 最近处的暗色草坡 ----------
    ftop = 207 + 4.5 * np.sin(X / 37.0) + 2.5 * np.sin(X / 16.0 + 0.8)
    fm = Y >= ftop
    ft = 0.08 + 0.72 * np.clip((Y - 204) / 36.0, 0, 1) + 0.10 * np.sin(X / 11.0 + Y / 13.0)
    paint(cv, fm, fore, ft, B2)
    ridge = fm & (Y < ftop + 5) & (B1 < 0.45)
    paint(cv, ridge, ridge_hi, 0.25, B1)

    # ---------- 草地花丛与草丛 ----------
    # 成片野花：左侧、中央、右侧，自然分布
    patches = [
        (42, 186, 42, 12, 44, 0), (108, 194, 40, 9, 36, 1), (164, 185, 30, 8, 22, 2),
        (238, 190, 34, 7, 22, 0), (292, 184, 30, 7, 18, 2), (338, 190, 38, 9, 26, 1),
        (400, 194, 40, 9, 34, 0), (462, 198, 46, 9, 44, 0), (530, 204, 34, 8, 28, 2),
        (88, 200, 34, 7, 28, 0), (208, 197, 26, 6, 16, 1), (470, 183, 24, 8, 25, 0),
    ]
    for cx, cy, rx, ry, count, fi in patches:
        draw_patch(cv, cx, cy, rx, ry, flower_sets[fi], mm & (~sm), rng, count, size=2, stems=True)
    # 散布的小花与草叶
    for _ in range(240):
        px = int(rng.integers(3, W - 3)); py = int(rng.integers(162, 206))
        if mm[py, px] and not sm[py, px] and not bush_mask[py, px]:
            if rng.random() < 0.55:
                fset = flower_sets[int(rng.integers(0, len(flower_sets)))]
                c = rgb(fset[int(rng.integers(0, len(fset)))])
                cv[py, px] = c
                if rng.random() < 0.3:
                    cv[py, px + 1] = c
            else:
                col = rgb(["#7b9669", "#9faa71", "#587c62"][int(rng.integers(0, 3))]) if not night else rgb(["#4e7d83", "#3c6677", "#6c9b9d"][int(rng.integers(0, 3))])
                cv[py, px] = col
                if rng.random() < 0.4:
                    cv[py, px + 1] = col
    # 前景深色草坡上的零星花点
    draw_patch(cv, 40, 218, 38, 10, flower_sets[0], fm, rng, 30, size=1)
    draw_patch(cv, 170, 221, 45, 10, flower_sets[2], fm, rng, 26, size=1)
    draw_patch(cv, 300, 225, 48, 9, flower_sets[1], fm, rng, 24, size=1)
    draw_patch(cv, 440, 220, 42, 11, flower_sets[0], fm, rng, 32, size=1)

    # ---------- 印刷颗粒 ----------
    grain_mask = (rng.random((H, W)) < 0.032) & (Y < 158)
    gy, gx = np.where(grain_mask)
    for yy, xx in zip(gy, gx):
        cv[yy, xx] = np.clip(cv[yy, xx].astype(int) + int(rng.choice([-16, 16])), 0, 255)
    low_grain = rng.random((H, W)) < 0.025
    gy, gx = np.where(low_grain)
    for yy, xx in zip(gy, gx):
        if Y[yy, xx] >= 158:
            cv[yy, xx] = np.clip(cv[yy, xx].astype(int) + int(rng.choice([-12, 12])), 0, 255)

    return Image.fromarray(cv, "RGB")


OUT.mkdir(parents=True, exist_ok=True)
for theme in ("day", "night"):
    im = build(theme)
    # 2x 最近邻放大：与 1132×480 画布 1:1 对齐，保留像素颗粒
    big = im.resize((W * 2, H * 2), Image.Resampling.NEAREST)
    target = OUT / f"scene-{theme}.png"
    big.save(target, optimize=True)
    print(theme, "saved", target.stat().st_size)
