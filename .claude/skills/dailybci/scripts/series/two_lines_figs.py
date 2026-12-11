# -*- coding: utf-8 -*-
"""2026-12-11 · 大规模神经数据模型的两条线 —— 自制示意图（目录、两条线分类树）。
分类与出处见 output/2026-12-11-neural-data-models-two-lines/draft.md。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ising1_figs as I1
from grounding2_figs import (T, box, line, circ, path, ACC, ACCD, TINT, INK,
                             BODY, GRAY, LINE, GRN, GRNT)
I1.OUT = os.path.join(I1.PROJECT, "output", "2026-12-11-neural-data-models-two-lines", "figs")
os.makedirs(I1.OUT, exist_ok=True)
render, head = I1.render, I1.head


def arrow(x1, y1, x2, y2, col=GRAY, sw=3):
    ang = math.atan2(y2 - y1, x2 - x1); a, L = 0.45, 16
    p1 = (x2 - L * math.cos(ang - a), y2 - L * math.sin(ang - a))
    p2 = (x2 - L * math.cos(ang + a), y2 - L * math.sin(ang + a))
    return (line(x1, y1, x2 - 6 * math.cos(ang), y2 - 6 * math.sin(ang), col, sw)
            + path(f"M{p1[0]:.1f},{p1[1]:.1f} L{x2},{y2} L{p2[0]:.1f},{p2[1]:.1f} Z", col, 1, fill=col))


def toc():
    items = [("两条线怎么分", "按信息流的方向"),
             ("线 1 · 解码", "神经活动 → 意图或状态"),
             ("线 2 · 正向模型", "刺激 → 神经活动"),
             ("共用手段与边界项", "自监督预训练；不作分类轴的说法"),
             ("线 1 的长期愿景", "三处权威表述")]
    W, H = 960, 130 + 100 * len(items)
    s = [T(480, 62, "本期目录", 40, INK, weight="700"), line(100, 92, 860, 92, LINE, 1.8)]
    y, nums = 160, "①②③④⑤"
    for i, (t, sub) in enumerate(items):
        s += [circ(150, y - 10, 26, TINT, ACC, 2.2), T(150, y, nums[i], 28, ACCD, weight="700"),
              T(200, y, t, 32, INK, anchor="start", weight="700"),
              T(200, y + 38, sub, 24, GRAY, anchor="start")]
        y += 100
    return W, H, "".join(s)


def leaf(x, y, col, tint, name, l1, l2):
    return (box(x, y, 200, 150, "#FFFFFF", col, rx=12, sw=2)
            + T(x + 100, y + 44, name, 30, col, weight="700")
            + T(x + 100, y + 88, l1, 20, INK) + T(x + 100, y + 120, l2, 20, GRAY))


def branch(cx, col, tint, name, flow, axis, leaves):
    s = [box(cx - 210, 170, 420, 110, tint, col, rx=14, sw=2.2),
         T(cx, 214, name, 32, col, weight="700"),
         T(cx, 256, flow, 23, INK),
         line(cx, 280, cx, 330, col, 2.4),
         line(cx - 110, 330, cx + 110, 330, col, 2.4),
         arrow(cx - 110, 330, cx - 110, 372, col, 2.4),
         arrow(cx + 110, 330, cx + 110, 372, col, 2.4),
         T(cx, 360, axis, 20, GRAY)]
    (n1, a1, b1), (n2, a2, b2) = leaves
    s += [leaf(cx - 210, 375, col, tint, n1, a1, b1), leaf(cx + 10, 375, col, tint, n2, a2, b2)]
    return "".join(s)


def tree():
    W, H = 960, 690
    s = [box(300, 30, 360, 70, "#FFFFFF", INK, rx=12, sw=2),
         T(480, 76, "大规模神经数据模型", 30, INK, weight="700"),
         line(480, 100, 480, 135, GRAY, 2.4), line(250, 135, 710, 135, GRAY, 2.4),
         arrow(250, 135, 250, 168, GRAY, 2.4), arrow(710, 135, 710, 168, GRAY, 2.4),
         T(495, 124, "按信息流的方向", 20, GRAY, anchor="start")]
    s.append(branch(250, ACC, TINT, "线 1 · 解码", "神经活动 → 意图或状态", "按用途",
                    [("控制", "驱动外部设备", "脑机接口、打字"),
                     ("判读", "给出状态或诊断", "癫痫、睡眠分期")]))
    s.append(branch(710, GRN, GRNT, "线 2 · 正向模型", "刺激 → 神经活动", "按目的",
                    [("认识", "检验假设", "发现机制"),
                     ("干预", "算出目标刺激", "治疗设计（远期）")]))
    s += [box(40, 575, 880, 80, "#FFFFFF", GRAY, rx=12, sw=2, dash="8,6"),
          T(480, 624, "两条线共用的手段：神经信号的自监督预训练", 26, BODY, weight="700")]
    return W, H, "".join(s)


def control_judge():
    W, H = 960, 560
    s = [box(330, 30, 300, 90, TINT, ACC, rx=14, sw=2.2),
         T(480, 70, "神经信号", 30, ACCD, weight="700"), T(480, 104, "经解码器", 21, GRAY),
         arrow(400, 120, 250, 200, ACC, 3), arrow(560, 120, 710, 200, ACC, 3)]
    def col(cx, name, sub, who, ex):
        r = [box(cx - 210, 205, 420, 320, "#FFFFFF", ACC, rx=14, sw=2.2),
             T(cx, 255, name, 34, ACC, weight="700"), T(cx, 295, sub, 22, INK),
             line(cx - 170, 320, cx + 170, 320, LINE, 1.6), T(cx, 352, who, 22, GRAY)]
        for i, e in enumerate(ex):
            r.append(T(cx, 400 + i * 38, e, 24, BODY))
        return "".join(r)
    s.append(col(250, "控制", "结果驱动外部设备", "交给设备执行", ["移动光标、打字", "操控机械臂", "驾驶轮椅"]))
    s.append(col(710, "判读", "结果给出状态或诊断", "交给医生或用户参考", ["癫痫发作检测", "睡眠分期", "注意力监测"]))
    return W, H, "".join(s)


def forward_model():
    W, H = 960, 560
    s = [box(60, 120, 230, 120, TINT, GRN, rx=14, sw=2.2), T(175, 172, "刺激", 32, GRN, weight="700"),
         T(175, 210, "图像 · 声音 · 文字", 20, GRAY),
         box(365, 120, 230, 120, GRNT, GRN, rx=14, sw=2.2), T(480, 172, "正向模型", 30, GRN, weight="700"),
         T(480, 210, "可微分", 20, GRAY),
         box(670, 120, 230, 120, TINT, GRN, rx=14, sw=2.2), T(785, 172, "预测的", 26, GRN, weight="700"),
         T(785, 208, "神经活动", 26, GRN, weight="700"),
         arrow(290, 180, 362, 180, GRN, 3), arrow(595, 180, 667, 180, GRN, 3),
         T(480, 80, "认识：比较预测与实测，检验假设", 24, INK)]
    s += [path("M785,245 C785,300 175,300 175,248", GRAY, 3, dash="9,7"),
          path("M168,262 L175,246 L182,262 Z", GRAY, 1, fill=GRAY),
          T(480, 340, "干预：设定目标效果，沿梯度反推刺激", 24, INK),
          box(110, 385, 740, 140, "#FFFFFF", LINE, rx=14, sw=1.8),
          T(480, 430, "例：偏盲病人在盲区做心理物理训练能恢复部分视力", 22, BODY),
          T(480, 467, "用模型算出最能促进这种恢复的训练刺激", 22, BODY),
          T(480, 504, "目标：缩短数月的康复期（远期设想）", 22, GRAY)]
    return W, H, "".join(s)


def masking():
    W, H = 960, 470
    import random
    random.seed(3)
    s = [T(480, 52, "自监督预训练：遮住大部分片段，用剩下的去预测", 26, INK, weight="700")]
    n, x0, w, y = 12, 60, 70, 110
    masked = set(random.sample(range(n), 9))
    for i in range(n):
        x = x0 + i * w
        if i in masked:
            s.append(box(x + 4, y, w - 8, 110, "#E9E9E9", GRAY, rx=6, sw=1.4, dash="5,4"))
            s.append(T(x + w / 2, y + 66, "?", 34, GRAY, weight="700"))
        else:
            s.append(box(x + 4, y, w - 8, 110, TINT, ACC, rx=6, sw=1.8))
            pts = " ".join(f"L{x + 8 + k * 6},{y + 55 + 28 * math.sin(k * 1.3 + i)}" for k in range(10))
            s.append(path(f"M{x + 8},{y + 55} " + pts, ACC, 2.2))
    s += [T(480, 262, "灰色＝被遮住的片段（UBM 遮住 75%）　蓝色＝留给模型的片段", 21, GRAY),
          arrow(480, 285, 480, 330, GRAY, 3),
          box(180, 340, 600, 90, GRNT, GRN, rx=14, sw=2.2),
          T(480, 380, "模型补全被遮住的信号", 26, GRN, weight="700"),
          T(480, 414, "不需要人工标注；学到的表征再用于解码", 21, BODY)]
    return W, H, "".join(s)


def three_sources():
    W, H = 960, 580
    rows = [("医疗（植入）", "iBCI-CC", "每位用户过上更充实、更独立的生活", ACC, TINT),
            ("医疗（植入）", "Gu 等 2026 综述", "功能持续有效；风险成本可接受；校准维护负担可承受", ACC, TINT),
            ("消费（非侵入）", "Kaifosh 等 2025（Meta）", "信息量大；自然动作即可；任何人戴上就能用（手腕肌电）", GRN, GRNT)]
    s = []
    y = 20
    for sc, src, txt, col, tint in rows:
        s += [box(40, y, 880, 150, tint, col, rx=14, sw=2),
              T(70, y + 46, sc, 22, col, anchor="start", weight="700"),
              T(70, y + 84, src, 28, INK, anchor="start", weight="700"),
              T(70, y + 124, txt, 23, BODY, anchor="start")]
        y += 170
    s.append(T(480, 560, "三处共同指向：解码出的功能在真实使用中长期可用", 23, GRAY))
    return W, H, "".join(s)


if __name__ == "__main__":
    for name, fn in [("toc", toc), ("two-lines-tree", tree), ("control-judge", control_judge), ("forward-model", forward_model), ("masking", masking), ("three-sources", three_sources)]:
        if len(sys.argv) > 1 and name not in sys.argv[1:]:
            continue
        W, H, inner = fn(); render(name, W, H, inner); print("ok", name)
