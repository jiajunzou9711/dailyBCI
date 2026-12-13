# -*- coding: utf-8 -*-
"""2026-12-12 · Ghaderi 2026 上期 —— 目录图。正文见 output/2026-12-05-ghaderi-contextual-gating/draft.md「上期成稿」。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ising1_figs as I1
from grounding2_figs import T, line, circ, ACC, ACCD, TINT, INK, GRAY, LINE
I1.OUT = os.path.join(I1.PROJECT, "output", "2026-12-05-ghaderi-contextual-gating", "figs")
os.makedirs(I1.OUT, exist_ok=True)


def toc():
    items = [("问题与答案", "同一次触碰，舔不舔由 1 秒前的音决定"),
             ("任务", "小鼠要把音的含义保持 1 秒"),
             ("必需性", "延迟期需要哪些脑区"),
             ("保存在哪", "延迟期的 Go/Nogo 差别集中在额叶"),
             ("保存的形式", "一个保持到胡须被碰的稳定状态"),
             ("局限", "两个前提")]
    W, H = 960, 130 + 100 * len(items)
    s = [T(480, 62, "本期目录", 40, INK, weight="700"), line(100, 92, 860, 92, LINE, 1.8)]
    y, nums = 160, "①②③④⑤⑥"
    for i, (t, sub) in enumerate(items):
        s += [circ(150, y - 10, 26, TINT, ACC, 2.2), T(150, y, nums[i], 28, ACCD, weight="700"),
              T(200, y, t, 32, INK, anchor="start", weight="700"),
              T(200, y + 38, sub, 24, GRAY, anchor="start")]
        y += 100
    return W, H, "".join(s)


if __name__ == "__main__":
    W, H, inner = toc(); I1.render("toc", W, H, inner); print("ok toc")
