# -*- coding: utf-8 -*-
"""2026-12-10 · Meta 神经技术的两条线 —— 自制示意图（目录、两条线框架、编码/解码）
年份与事件出处见 output/2026-12-10-universal-brain-model/draft.md 出卡层。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ising1_figs as I1
from grounding2_figs import (T, box, line, circ, path, BG, ACC, ACCD, TINT, INK,
                             BODY, GRAY, LINE, RED, REDT, GRN, GRNT, PANEL)
I1.OUT = os.path.join(I1.PROJECT, "output", "2026-12-10-universal-brain-model", "figs")
os.makedirs(I1.OUT, exist_ok=True)
render, head = I1.render, I1.head


def arrow(x1, y1, x2, y2, col=GRAY, sw=3):
    ang = math.atan2(y2 - y1, x2 - x1); a, L = 0.45, 16
    p1 = (x2 - L * math.cos(ang - a), y2 - L * math.sin(ang - a))
    p2 = (x2 - L * math.cos(ang + a), y2 - L * math.sin(ang + a))
    return (line(x1, y1, x2 - 6 * math.cos(ang), y2 - 6 * math.sin(ang), col, sw)
            + path(f"M{p1[0]:.1f},{p1[1]:.1f} L{x2},{y2} L{p2[0]:.1f},{p2[1]:.1f} Z", col, 1, fill=col))


def toc():
    items = [("Meta 发布了什么", "通用脑信号模型 UBM"),
             ("两条线怎么分", "按部门与目的"),
             ("消费输入线：2017–2025", "从用脑打字到肌电手环"),
             ("基础研究线：编码与解码", "从专用模型到通用模型"),
             ("两条线各自停在哪一步", "")]
    W, H = 960, 130 + 100 * len(items)
    s = [T(480, 62, "本期目录", 40, INK, weight="700"), line(100, 92, 860, 92, LINE, 1.8)]
    y, nums = 160, "①②③④⑤"
    for i, (t, sub) in enumerate(items):
        s += [circ(150, y - 10, 26, TINT, ACC, 2.2), T(150, y, nums[i], 28, ACCD, weight="700"),
              T(200, y, t, 32, INK, anchor="start", weight="700")]
        if sub:
            s.append(T(200, y + 38, sub, 24, GRAY, anchor="start"))
        y += 100
    return W, H, "".join(s)


def yx(yr):
    return 110 + (yr - 2017) * 80


def lane(y, col, tint, name, who, goal, events):
    s = [box(40, y - 70, 880, 250, tint, col, rx=14, sw=2),
         T(64, y - 30, name, 30, col, anchor="start", weight="700"),
         T(64, y + 6, f"{who}　目的：{goal}", 22, BODY, anchor="start"),
         line(yx(2017), y + 70, yx(2026), y + 70, col, 3)]
    for yr, l1, l2, dy in events:
        x = yx(yr)
        s += [circ(x, y + 70, 9, "#FFFFFF", col, 3),
              T(x, y + 70 + dy, str(yr), 21, col, weight="700"),
              T(x, y + 70 + dy + 28, l1, 20, INK)]
        if l2:
            s.append(T(x, y + 70 + dy + 54, l2, 20, INK))
    return "".join(s)


def two_lines():
    W, H = 960, 640
    s = [head(W, "Meta 神经技术工作的两条线", y=44)]
    s.append(lane(150, ACC, TINT, "消费输入线", "Reality Labs", "给 AR/VR 眼镜找输入方式",
                  [(2017, "用脑打字", "立项", -0 + 34), (2019, "资助 UCSF ECoG", "收购 CTRL-labs", 34),
                   (2021, "停掉脑打字", "转向手腕肌电", 34), (2025, "肌电手环", "随眼镜上市", 34)]))
    s.append(lane(450, GRN, GRNT, "基础研究线", "FAIR Brain & AI", "研究人脑以改进 AI",
                  [(2022, "AI 与人脑", "反应比较", 34), (2023, "语音", "解码", 34),
                   (2024, "图像", "解码", 34), (2025, "TRIBE", "编码", 34), (2026, "Brain2Qwerty", "UBM", -100)]))
    return W, H, "".join(s)


def enc_dec():
    W, H = 960, 470
    s = [head(W, "同一批数据，两个回归方向", y=44)]
    s.append(box(60, 130, 300, 190, TINT, ACC, rx=14, sw=2.2))
    s.append(T(210, 190, "刺激", 32, ACCD, weight="700"))
    s.append(T(210, 232, "句子 · 声音 · 图像", 22, BODY))
    s.append(T(210, 282, "→ 取 AI 模型的内部表征", 21, GRAY))
    s.append(box(600, 130, 300, 190, GRNT, GRN, rx=14, sw=2.2))
    s.append(T(750, 190, "脑信号", 32, GRN, weight="700"))
    s.append(T(750, 232, "MEG · fMRI", 22, BODY))
    s.append(T(750, 282, "同时记录", 21, GRAY))
    s.append(arrow(370, 185, 590, 185, ACC, 3.4))
    s.append(T(480, 168, "编码", 28, ACCD, weight="700"))
    s.append(arrow(590, 265, 370, 265, GRN, 3.4))
    s.append(T(480, 300, "解码", 28, GRN, weight="700"))
    s.append(T(480, 380, "编码：从刺激的表征预测脑信号（刺激 → 脑）", 23, INK))
    s.append(T(480, 420, "解码：从脑信号预测刺激的表征（脑 → 刺激）", 23, INK))
    return W, H, "".join(s)


if __name__ == "__main__":
    for name, fn in [("toc", toc), ("meta-two-lines", two_lines), ("enc-dec", enc_dec)]:
        if len(sys.argv) > 1 and name not in sys.argv[1:]:
            continue
        W, H, inner = fn(); render(name, W, H, inner); print("ok", name)
