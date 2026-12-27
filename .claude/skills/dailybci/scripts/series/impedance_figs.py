# -*- coding: utf-8 -*-
"""2026-12-26 原理期 · 如何评价神经电极的性能（阻抗） —— 自制示意图"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from irn_figs import (I1, T, box, line, path, circ, arrow, amp, TINT, ACC, ACCD, INK, BODY, GRAY, LINE, RED, REDT)

I1.OUT = os.path.join(I1.PROJECT, "output", "2026-12-26-electrode-impedance", "figs")
os.makedirs(I1.OUT, exist_ok=True)
render = I1.render


def cover():
    """电极在记录链路最前端、又最难更换，所以在植入前检查。"""
    W, H = 960, 560
    bw, bh, y = 186, 190, 130
    xs = [20, 265, 510, 755]
    names = ["神经元", "电极", "放大器", "软件"]
    s = []
    for i, (x, n) in enumerate(zip(xs, names)):
        hot = i == 1
        s.append(box(x, y, bw, bh, REDT if hot else "#FFFFFF", RED if hot else GRAY, rx=12, sw=4 if hot else 2.2))
        s.append(T(x + bw / 2, y + 166, n, 32, RED if hot else BODY, weight="700"))
        if i < 3:
            s.append(arrow(x + bw + 8, y + bh / 2, xs[i + 1] - 8, y + bh / 2, GRAY, 3.2))
    m = y + 76
    # 神经元：胞外动作电位
    s.append(path(f"M45,{m} L92,{m} L104,{m + 46} L118,{m - 26} L134,{m + 6} L148,{m} L182,{m}", INK, 4))
    # 电极：绝缘杆 + 裸露尖端
    cx = xs[1] + bw / 2
    s.append(path(f"M{cx - 11},{y + 22} L{cx + 11},{y + 22} L{cx + 11},{y + 92} L{cx - 11},{y + 92} Z", RED, 2, fill=RED))
    s.append(path(f"M{cx - 11},{y + 96} L{cx + 11},{y + 96} L{cx},{y + 128} Z", RED, 2.4, fill="#FFFFFF"))
    # 放大器
    s.append(amp(xs[2] + bw / 2 - 42, m, 92, GRAY))
    # 软件：屏幕与波形
    sx = xs[3] + 38
    s.append(box(sx, y + 34, 110, 80, "#FFFFFF", GRAY, rx=6, sw=3))
    s.append(path(f"M{sx + 12},{m} L{sx + 42},{m} L{sx + 50},{m + 24} L{sx + 60},{m - 18} L{sx + 70},{m} L{sx + 98},{m}", GRAY, 3))
    # 上方：植入前检查
    s.append(T(cx, 48, "植入前测阻抗", 34, RED, weight="700"))
    s.append(arrow(cx, 66, cx, y - 8, RED, 3.6))
    # 下方：能否更换
    yb = y + bh + 26
    s.append(path(f"M{xs[1]},{yb} L{xs[1]},{yb + 18} L{xs[1] + bw},{yb + 18} L{xs[1] + bw},{yb}", RED, 3))
    s.append(T(cx, yb + 66, "植入后难更换", 32, RED, weight="700"))
    x2, x3 = xs[2], xs[3] + bw
    s.append(path(f"M{x2},{yb} L{x2},{yb + 18} L{x3},{yb + 18} L{x3},{yb}", GRAY, 3))
    s.append(T((x2 + x3) / 2, yb + 66, "可检修或替换", 32, BODY, weight="700"))
    return W, 430, "".join(s)


def sign(x, y, plus, col):
    """圆圈里的正负号用线段画，保证居中。"""
    r = circ(x, y, 16, "#FFFFFF", col, 2.4) + line(x - 8, y, x + 8, y, col, 3)
    return r + (line(x, y - 8, x, y + 8, col, 3) if plus else "")


def f1():
    """两种过程的区别：电容性过程中电子不穿过界面，法拉第过程中电子在界面上转移。"""
    W, H = 960, 352
    L, R, X, T0, M, B = 0, 960, 480, 52, 200, 352      # X 为界面，M 为两行分界
    s = [box(L, T0, X - L, B - T0, "#EDEDED", "none", rx=0, sw=0),
         box(X, T0, R - X, B - T0, TINT, "none", rx=0, sw=0),
         T((L + X) / 2, 34, "触点：电子导电", 30, INK, weight="700"),
         T((X + R) / 2, 34, "组织：离子导电", 30, ACCD, weight="700"),
         line(L, M, R, M, "#FAFAFA", 6), line(X, T0, X, B, INK, 4)]
    s.append(T(L + 24, 100, "电容性过程", 30, INK, anchor="start", weight="700") + T(L + 186, 100, "Capacitive process", 24, GRAY, anchor="start"))
    for i in range(3):
        y = 84 + i * 42
        s += [sign(X - 28, y, False, INK), sign(X + 28, y, True, ACC)]
    s += [T(L + 24, 150, "电子聚集或离开表面", 27, BODY, anchor="start"),
          T(X + 72, 100, "电子不穿过界面", 27, ACCD, anchor="start", weight="700"),
          T(X + 72, 150, "离子随之聚集或离开", 27, BODY, anchor="start")]
    y = 296
    s += [T(L + 24, 248, "法拉第过程", 30, INK, anchor="start", weight="700") + T(L + 186, 248, "Faradaic process", 24, GRAY, anchor="start"),
          T(L + 24, 306, "发生氧化还原反应", 27, BODY, anchor="start"),
          T(X + 72, 248, "电子在界面上转移", 27, RED, anchor="start", weight="700"),
          circ(X - 104, y, 25, "#FFFFFF", RED, 2.8), T(X - 104, y + 9, "e⁻", 26, RED, weight="700"),
          arrow(X, y, X + 66, y, RED, 3.6), arrow(X, y, X - 70, y, RED, 3.6),
          box(X + 78, y - 29, 230, 58, "#FFFFFF", ACC, rx=10, sw=2.4),
          T(X + 193, y + 10, "组织液中的物质", 27, ACCD, weight="700")]
    return W, H, "".join(s)


def f2():
    """触点大小相同，表面更粗糙或换了材料，阻抗都会降低。"""
    W, H = 960, 330
    pw, gap = 300, 30
    names = ["光滑表面", "表面更粗糙", "换表面材料"]
    subs = ["作为对照", "实际面积增大", "电荷更容易传递"]
    s = []
    for i in range(3):
        x = i * (pw + gap)
        top, base = 118, 196                       # 触点表面 / 触点底边
        a, b = x + 60, x + 240                     # 触点左右边，三格同宽
        s.append(T(x + pw / 2, 32, names[i], 30, INK, weight="700"))
        s.append(box(x, 52, pw, base - 52, TINT, "none", rx=0, sw=0))
        s.append(box(x, top, 60, base - top, "#D5D5D5", "none", rx=0, sw=0))
        s.append(box(b, top, 60, base - top, "#D5D5D5", "none", rx=0, sw=0))
        if i == 1:
            n = 9; w = (b - a) / n
            d = f"M{a},{top}"
            for k in range(n):
                d += f" L{a + (k + .5) * w:.1f},{top - 26} L{a + (k + 1) * w:.1f},{top}"
            s.append(path(d + f" L{b},{base} L{a},{base} Z", "none", 0, fill="#8A8A8A"))
            s.append(path(d, RED, 4.5))
        else:
            s.append(box(a, top, b - a, base - top, "#8A8A8A", "none", rx=0, sw=0))
            if i == 2:
                s.append(box(a, top - 2, b - a, 20, RED, "none", rx=0, sw=0))
            else:
                s.append(line(a, top, b, top, INK, 4.5))
        if i == 0:
            s += [T(x + pw / 2, 90, "组织", 24, ACCD), T(x + pw / 2, 168, "触点", 24, "#FFFFFF", weight="700"),
                  T(x + 30, 166, "绝缘", 22, BODY)]
        s.append(T(x + pw / 2, 240, subs[i], 27, BODY if i == 0 else RED, weight="700"))
        s.append(T(x + pw / 2, 288, "阻抗较高" if i == 0 else "阻抗降低", 30, INK if i == 0 else RED, weight="700"))
    return W, 306, "".join(s)


def f3():
    """同一个 60 µV 的动作电位，叠加不同大小的热噪声；三格同一纵轴比例。噪声为自算 RMS。"""
    import math
    import numpy as np
    W, H = 960, 360
    pw, gap, px = 300, 30, 0.95                          # px：每 µV 的像素数
    rng = np.random.default_rng(7)
    s = []
    for i, R in enumerate([0.1, 1.0, 5.0]):
        rms = math.sqrt(4 * 1.380649e-23 * 310 * R * 1e6 * 5700) * 1e6
        x, y0 = i * (pw + gap), 136
        n = 240
        noise = np.convolve(rng.standard_normal(n + 2), np.ones(3) / 3, "valid")
        noise = (noise - noise.mean()) / noise.std() * rms
        t = np.arange(n)
        ap = -60 * np.exp(-((t - 120) / 6.0) ** 2) + 20 * np.exp(-((t - 142) / 11.0) ** 2)
        xs = x + 14 + t * (pw - 28) / (n - 1)
        pts = lambda v: "M" + " L".join(f"{a:.1f},{y0 - b * px:.1f}" for a, b in zip(xs, v))
        s += [T(x + pw / 2, 30, f"电阻 {R:g} MΩ", 30, INK, weight="700"),
              box(x, 48, pw, 200, "#FFFFFF", LINE, rx=6, sw=1.6),
              path(pts(ap + noise), GRAY, 2), path(pts(ap), RED, 3.4),
              T(x + pw / 2, 288, f"热噪声约 {rms:.0f} μV", 27, BODY, weight="700"),
              T(x + pw / 2, 330, f"60 μV 约为噪声的 {60 / rms:.0f} 倍", 26, RED if i == 2 else BODY, weight="700")]
        print(R, round(rms, 2), round(60 / rms, 1))
    s.append(T(480, 370, "红线：60 μV 的动作电位；灰线：叠加热噪声后。波形为示意，噪声为自算有效值（37 度，300–6000 Hz）", 19, GRAY))
    return W, 382, "".join(s)


def f4():
    """右：1 秒内的放电次数；左：把其中一条竖线放大到 3 毫秒，与 1 kHz 信号对照。"""
    import numpy as np
    W, H = 960, 262
    s = [T(215, 28, "放大一条竖线：单个动作电位", 27, INK, weight="700"), T(745, 28, "1 秒内的放电次数", 27, INK, weight="700"),
         box(0, 42, 430, 184, "#FFFFFF", RED, rx=6, sw=2), box(530, 42, 430, 184, "#FFFFFF", LINE, rx=6, sw=1.6)]
    ms = 134                                               # 每毫秒像素数，横轴共 3 ms
    t = np.linspace(0, 3, 601)
    ap = lambda w: -np.exp(-((t - 1.0) / (0.13 * w)) ** 2) + 0.34 * np.exp(-((t - 1.0 - 0.42 * w) / (0.24 * w)) ** 2)
    pts = lambda v, y0, k: "M" + " L".join(f"{14 + a * ms:.1f},{y0 - b * k:.1f}" for a, b in zip(t, v))
    s += [path(pts(ap(1.5), 82, 54), GRAY, 3.2), path(pts(ap(0.8), 82, 54), RED, 3.2),
          path(pts(np.sin(2 * np.pi * t), 188, 24), ACC, 3),
          T(118, 124, "窄", 22, RED, anchor="end", weight="700"), T(188, 124, "宽", 22, BODY, anchor="start", weight="700"),
          T(215, 254, "横轴共 3 毫秒；蓝：1 kHz 信号，周期 1 毫秒", 20, GRAY)]
    x0, w = 556, 320
    for hz, y in [(10, 82), (100, 166)]:
        s.append(T(950, y + 32, f"{hz} Hz", 22, INK, anchor="end", weight="700"))
        for k in range(hz):
            x = x0 + (k + .5) * w / hz
            s.append(line(x, y, x, y + 48, RED, 2.6 if hz == 10 else 1.5))
    bx = x0 + .5 * w / 10                                  # 被放大的那条竖线
    s += [box(bx - 8, 75, 16, 62, "none", RED, rx=3, sw=2),
          line(430, 42, bx - 8, 75, RED, 1.8), line(430, 226, bx - 8, 137, RED, 1.8),
          T(745, 254, "横轴共 1 秒，每条竖线是一次动作电位", 20, GRAY)]
    return W, H, "".join(s)


def f5():
    """测量回路：实线为串联路径，虚线为导线之间不经过触点的并联路径。"""
    W, H = 960, 340
    dash = lambda x1, y1, x2, y2: f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{RED}' stroke-width='3.6' stroke-dasharray='9 7'/>"
    s = [f"<rect x='580' y='196' width='360' height='132' fill='{TINT}'/>",                       # 溶液
         path("M580,160 L580,328 L940,328 L940,160", GRAY, 3),
         box(10, 26, 190, 150, "#FFFFFF", GRAY, rx=10, sw=2.4),
         T(105, 112, "测试仪器", 30, INK, weight="700"),
         path("M200,56 L850,56 L850,272 L690,272 L690,146 L200,146", ACC, 3.6),                  # 串联回路
         line(690, 176, 690, 284, GRAY, 15),                                                     # 金属丝
         line(850, 110, 850, 264, BODY, 9), circ(850, 272, 6, RED, RED, 1),                      # 绝缘杆 + 触点
         dash(400, 58, 400, 92), dash(400, 110, 400, 144),
         line(378, 93, 422, 93, RED, 3.6), line(378, 109, 422, 109, RED, 3.6),
         T(436, 110, "不经过触点", 25, RED, anchor="start", weight="700"),
         T(672, 256, "金属丝", 23, BODY, anchor="end", weight="700"),
         T(770, 256, "溶液", 23, ACCD, weight="700"), T(866, 281, "触点", 24, RED, anchor="start", weight="700"),
         line(14, 238, 74, 238, ACC, 3.6), T(90, 248, "串联：依次经过，读数偏高", 27, INK, anchor="start", weight="700"),
         dash(14, 292, 74, 292), T(90, 302, "并联：多出电流，读数偏低", 27, INK, anchor="start", weight="700")]
    return W, H, "".join(s)


def f6():
    """同一种导线，一短一长：导线越长，寄生电容越大，多出的电流越大，读数越低。"""
    W, H = 960, 306
    s = []
    for x, name, L, sw, pw, res in [(0, "导线短", 150, 2.6, 13, "多出的电流小，读数略低"), (490, "导线长", 330, 7, 26, "多出的电流大，读数更低")]:
        y1, y2, xs = 92, 192, x + 74
        xe = xs + L
        xc = (xs + xe) / 2
        s += [T(x + 235, 28, name, 29, INK, weight="700"), box(x, 44, 470, 206, "#FFFFFF", LINE, rx=6, sw=1.6),
              box(x + 14, 72, 60, 140, "#FFFFFF", GRAY, rx=6, sw=2.2),
              T(x + 44, 135, "仪", 24, INK, weight="700"), T(x + 44, 165, "器", 24, INK, weight="700"),
              line(xs, y1, xe, y1, ACC, 3.6), line(xs, y2, xe, y2, ACC, 3.6),
              line(xe, y1, xe, 124, ACC, 3.6), line(xe, 160, xe, y2, ACC, 3.6),
              box(xe - 26, 124, 52, 36, REDT, RED, rx=5, sw=2.2), T(xe, 150, "触点", 21, RED, weight="700")]
        for a, b in [(y1 + 2, 134), (150, y2 - 2)]:
            s.append(f"<line x1='{xc}' y1='{a}' x2='{xc}' y2='{b}' stroke='{RED}' stroke-width='{sw}' stroke-dasharray='9 6'/>")
        s += [line(xc - pw, 135, xc + pw, 135, RED, sw), line(xc - pw, 149, xc + pw, 149, RED, sw),
              T(xc, 236, "寄生电容" + ("小" if x == 0 else "大"), 23, RED, weight="700"),
              T(x + 235, 290, res, 27, BODY, weight="700")]
    return W, H, "".join(s)


def f7():
    """左：接通，触点与寄生电容都有电流；右：线路断开，只剩寄生电容的电流，仍有读数。"""
    W, H = 960, 306
    s = []
    for x, name, broken, res in [(0, "接通", False, "读数正常"), (490, "断开", True, "仍有读数，但明显偏高")]:
        y1, y2, xs, xe, xc = 92, 192, x + 74, x + 404, x + 190
        s += [T(x + 235, 28, name, 29, INK, weight="700"), box(x, 44, 470, 206, "#FFFFFF", LINE, rx=6, sw=1.6),
              box(x + 14, 72, 60, 140, "#FFFFFF", GRAY, rx=6, sw=2.2),
              T(x + 44, 135, "仪", 24, INK, weight="700"), T(x + 44, 165, "器", 24, INK, weight="700"),
              line(xs, y2, xe, y2, GRAY if broken else ACC, 3.6)]
        tc = GRAY if broken else ACC
        if broken:                                         # 断口靠近触点；断口之前仍与仪器相连
            s += [line(xs, y1, xc, y1, ACC, 3.6), line(xc, y1, x + 318, y1, ACC, 3.6), line(xs, y2, xc, y2, ACC, 3.6),
                  line(x + 350, y1, xe, y1, GRAY, 3.6),
                  line(x + 325, y1 - 11, x + 343, y1 + 11, RED, 4), line(x + 343, y1 - 11, x + 325, y1 + 11, RED, 4),
                  T(x + 334, 74, "断口", 21, RED, weight="700"), T(x + 196, 74, "仍与仪器相连", 21, ACCD, weight="700")]
        else:
            s.append(line(xs, y1, xe, y1, ACC, 3.6))
        s += [line(xe, y1, xe, 124, tc, 3.6), line(xe, 160, xe, y2, tc, 3.6),
              box(xe - 26, 124, 52, 36, "#FFFFFF" if broken else REDT, GRAY if broken else RED, rx=5, sw=2.2),
              T(xe, 150, "触点", 21, GRAY if broken else RED, weight="700"),
              T(xe - 36, 150, "无电流" if broken else "有电流", 21, tc, anchor="end", weight="700")]
        for a, b in [(y1 + 2, 134), (150, y2 - 2)]:
            s.append(f"<line x1='{xc}' y1='{a}' x2='{xc}' y2='{b}' stroke='{RED}' stroke-width='3.6' stroke-dasharray='9 6'/>")
        s += [line(xc - 18, 135, xc + 18, 135, RED, 3.6), line(xc - 18, 149, xc + 18, 149, RED, 3.6),
              T(xc, 234, "寄生电容：有电流", 22, RED, weight="700"),
              T(x + 235, 290, res, 27, RED if broken else BODY, weight="700")]
    return W, H, "".join(s)


def zbox(x, y, name, z, col, fill, w=84, h=60):
    """带阻抗值的界面方框，(x, y) 为中心。"""
    return (box(x - w / 2, y - h / 2, w, h, fill, col, rx=5, sw=2.2)
            + T(x, y - 5, name, 21, col, weight="700") + T(x, y + 20, z, 20, col, weight="700"))


def f8():
    """测量时：短路与绝缘层破损都多出一条并联通路，总电流由 4 nA 变为 8 nA。"""
    W, H = 960, 306
    s = []
    for x, name, short in [(0, "两个通道短路", True), (490, "绝缘层破损", False)]:
        y1, y2, xs, xa, xb = 100, 224, x + 74, x + 200, x + 350
        m = (y1 + y2) / 2
        red_x, blue_x = (xb, xa) if short else (xa, xb)
        s += [T(x + 235, 28, name, 29, INK, weight="700"), box(x, 44, 470, 210, "#FFFFFF", LINE, rx=6, sw=1.6),
              box(x + 14, 72, 60, 172, "#FFFFFF", GRAY, rx=6, sw=2.2),
              T(x + 44, 122, "仪", 24, INK, weight="700"), T(x + 44, 152, "器", 24, INK, weight="700"),
              T(x + 44, 196, "4 mV", 21, ACCD, weight="700"),
              line(xs, y1, blue_x, y1, ACC, 3.6), line(xs, y2, xb, y2, GRAY, 3.6), T((xa + xb) / 2, 247, "溶液", 21, GRAY, weight="700"), line(blue_x, y1, blue_x, y2, ACC, 3.6)]
        if short:                                          # 两根导体在上方相碰，电流多流过触点 2
            s += [line(xa, y1, xb, y1, RED, 3.6),
                  T(x + 116, 84, "导体 1", 21, ACCD, weight="700"), T(xa, 84, "相碰处", 21, INK, weight="700"),
                  T(x + 290, 84, "导体 2", 21, RED, weight="700")]
        s += [line(red_x, y1, red_x, y2, RED, 3.6),
              circ(xa, y1, 7, RED, RED, 1) if short else "",
              zbox(blue_x, m, "触点 1" if short else "触点", "1 MΩ", ACC, TINT),
              zbox(red_x, m, "触点 2" if short else "破损处", "1 MΩ", RED, REDT),
              T(blue_x + 50, m + 8, "4 nA", 22, ACCD, anchor="start", weight="700"),
              T(red_x + 50, m + 8, "4 nA", 22, RED, anchor="start", weight="700"),
              T(x + 235, 296, "总电流 8 nA，读数 0.5 MΩ", 27, RED, weight="700")]
    return W, H, "".join(s)


def f9():
    """记录时：触点界面与破损处界面串联分摊 60 µV，仪器读到破损处界面那一份。"""
    W, H = 960, 352
    s = []
    for x, name, zb, vc, vb in [(0, "绝缘层完整", None, "约 0 µV", "约 60 µV"),
                                (326, "破损", "1 MΩ", "30 µV", "30 µV"),
                                (652, "破损更大", "0.5 MΩ", "40 µV", "20 µV")]:
        y1, y2, xn, xc, xb, xi = 124, 246, x + 42, x + 126, x + 190, x + 274
        m = 190
        s += [T(x + 154, 28, name, 28, INK, weight="700"), box(x, 44, 308, 238, "#FFFFFF", LINE, rx=6, sw=1.6),
              path(f"M{xn},{y2} L{xn},{y1} L{xi},{y1} L{xi},{y2} Z", GRAY, 3.4)]
        if zb:
            s += [path(f"M{xb},{y1} L{xn},{y1} L{xn},{y2} L{xb},{y2} Z", ACC, 3.4),
                  zbox(xb, m, "破损处", zb, RED, REDT, w=82),
                  T(xb - 45, m + 8, vb, 21, RED, anchor="end", weight="700")]
        else:
            s.append(T(x + 164, m + 8, "几乎无电流", 21, GRAY, weight="700"))
        s += [zbox(xc, y1, "触点", "1 MΩ", ACC, TINT, w=74, h=56), T(xc, 84, vc, 21, ACCD, weight="700"),
              zbox(xn, m, "神经元", "60 µV", INK, "#FFFFFF", w=74),
              box(xi - 25, m - 30, 50, 60, "#FFFFFF", GRAY, rx=5, sw=2.2), T(xi, m + 8, "仪器", 21, INK, weight="700"),
              T(x + 154, 272, "远处组织，约 0 µV", 20, GRAY, weight="700"),
              T(x + 154, 318, "仪器读到" + ("" if vb[0] == "约" else " ") + vb, 26, RED if zb else BODY, weight="700")]
    s.append(T(W / 2, 350, "电压与阻抗数值均为示意", 20, GRAY))
    return W, 358, "".join(s)


def f10():
    """Neto 2018 图 2I 原图，右侧为读图说明。"""
    import base64
    W, H = 960, 312
    b = base64.b64encode(open(os.path.join(I1.OUT, "neto2018_fig2i.png"), "rb").read()).decode()
    s = [f"<image x='0' y='0' width='410' height='{H}' preserveAspectRatio='xMinYMin meet' href='data:image/png;base64,{b}'/>"]
    for i, (h, r) in enumerate([("每个点", "一个神经元，共 103 个"), ("横轴", "约 1.1 MΩ 触点记录到的幅度"),
                                ("纵轴", "约 0.08 MΩ 触点记录到的幅度"), ("虚线", "两种触点记录到的幅度相同"),
                                ("颜色", "脑区与麻醉方式")]):
        s += [T(436, 34 + i * 42, h, 24, ACC, anchor="start", weight="700"), T(524, 34 + i * 42, r, 24, BODY, anchor="start")]
    s += [T(436, 256, "点分布在虚线两侧，差异不显著", 26, RED, anchor="start", weight="700"),
          T(436, 296, "图源：Neto 等，2018，图 2I", 21, GRAY, anchor="start")]
    return W, H, "".join(s)


if __name__ == "__main__":
    for name, fn in [("cover", cover), ("f1", f1), ("f2", f2), ("f3", f3), ("f4", f4), ("f5", f5), ("f6", f6), ("f7", f7), ("f8", f8), ("f9", f9), ("f10", f10)]:
        if len(sys.argv) > 1 and name not in sys.argv[1:]:
            continue
        render(name, *fn())
        print("ok", name)
