# -*- coding: utf-8 -*-
"""2026-12-26 原理期 · 如何评价神经电极的性能（阻抗） —— 卡片生成（逐张定稿，逐张追加）"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from card_generator import CardGenerator
OUT = os.path.abspath(os.path.join(HERE, *[".."] * 5, "output", "2026-12-26-electrode-impedance"))
gen = CardGenerator(date="2026.12.26")
ONLY = sys.argv[1:]          # 例：python3 build_impedance_cards.py 11-c9 只渲染指定页；不带参数渲染全部
want = lambda name: not ONLY or name in ONLY

# 封面只放标题与配图，不放副标题与来源（用户 2026-12-26 定）
if want("01-cover"):
    gen.cover_card("如何评价", "神经电极的性能？", "", os.path.join(OUT, "01-cover.png"),
                   concept_image=os.path.join(OUT, "figs", "cover.png"), concept_height=560,
                   title_size=104)

# 公众号贴图专用封面：内容全部落在正中 16:9 区域（2026-12-27 加）
if want("01-cover-wechat"):
    gen.wechat_cover_card("如何评价", "神经电极的性能？", os.path.join(OUT, "01-cover-wechat.png"),
                          concept_image=os.path.join(OUT, "figs", "cover.png"),
                          preview_path=os.path.join(OUT, "figs", "cover-wechat-preview.png"))


def section(start):
    """从 draft.md 取一节正文（到下一个 ## 为止，去掉 > 笔记行）。"""
    s = open(os.path.join(OUT, "draft.md"), encoding="utf-8").read()
    body = s[s.index(start):].split("\n", 1)[1].split("\n## ")[0]
    return [l.strip() for l in body.split("\n") if l.strip() and not l.startswith(">")]


# 第 2 页：引言 + 目录合为一页（用户 2026-12-26 定）
def page2():
    rows = []
    for i, l in enumerate(section("## 第 2 页")):
        t = gen._fmt(l[1:].strip() if l[0] in "·①②③" else l)
        if l[0] == "·":
            rows.append("<div style='display:flex;margin-top:22px;font-size:34px;line-height:1.65;color:var(--body)'>"
                        f"<span style='color:var(--accent);font-weight:800;width:36px;flex:none'>·</span><span>{t}</span></div>")
        elif l[0] in "①②③":
            rows.append("<div style='display:flex;margin-top:26px;font-size:42px;line-height:1.4;font-weight:800;color:var(--title)'>"
                        f"<span style='color:var(--accent);width:66px;flex:none'>{l[0]}</span><span>{t}</span></div>")
        elif i == 0:
            rows.append(f"<div style='margin-top:64px;font-size:34px;line-height:1.6;color:var(--body)'>{t}</div>")
        elif l.startswith("**"):
            t = gen._fmt(l.strip("*"))
            rows.append(f"<div style='margin-top:36px;font-size:40px;line-height:1.6;font-weight:800;color:var(--title)'>{t.replace('，', '，<br>', 1)}</div>")
        elif l.endswith("三件事："):
            rows.append("<div class='sep' style='margin-top:52px'></div>"
                        f"<div style='margin-top:44px;font-size:36px;line-height:1.6;color:var(--subtitle)'>{t}</div>")
        else:
            rows.append(f"<div style='margin-top:36px;font-size:34px;line-height:1.65;color:var(--body)'>{t}</div>")
    gen._render(gen._page("".join(rows)), os.path.join(OUT, "02-toc.png"))


if want("02-toc"):
    page2()


# 内容卡：(draft 小节前缀, 圈号, 配图, 输出名)；正文 30px，图铺满内容宽
CARDS = [("## 卡 ①-1", "①", "f1", "03-c1.png"),
         ("## 卡 ①-2", "①", "f2", "04-c2.png"),
         ("## 卡 ①-3", "①", "f3", "05-c3.png"),
         ("## 卡 ②-1", "②", "f4", "06-c4.png"),
         ("## 卡 ②-2", "②", "f5", "07-c5.png"),
         ("## 卡 ②-3", "②", "f6", "08-c6.png"),
         ("## 卡 ③-1", "③", "f7", "09-c7.png"),
         ("## 卡 ③-2", "③", "f8", "10-c8.png"),
         ("## 卡 ③-3", "③", "f9", "11-c9.png"),
         ("## 卡 ③-4", "③", "f10", "12-c10.png")]


def card(start, num, fig, out):
    head = [l for l in open(os.path.join(OUT, "draft.md"), encoding="utf-8") if l.startswith(start)][0]
    title = head.split("：", 1)[1].split("（")[0].strip()
    h = [f"<div class='cardtitle' style='margin-top:46px'><span class='num'>{num}</span>{gen._fmt(title)}</div>",
         f"<img src='file://{os.path.join(OUT, 'figs', fig + '.png')}' style='display:block;width:100%;margin-top:28px'>"]
    prev = ""
    for l in section(start):
        sub = l.startswith("**") and l.endswith("**")
        t = gen._fmt(re.sub(r"(\d) (?=[kM]?(?:Hz|Ω))", "\\1\u00a0", l)).replace("（见上图）。", "<span style='white-space:nowrap'>（见上图）。</span>")
        gap = 28 if sub else 6 if prev == "sub" else 10 if l[0] == "·" else 22
        h.append(f"<div style='margin-top:{gap}px;font-size:30px;line-height:1.52;color:var(--body)'>{t}</div>")
        prev = "sub" if sub else ""
    gen._render(gen._page("".join(h)), os.path.join(OUT, out))


for c in CARDS:
    if want(c[3][:-4]):
        card(*c)


def tail():
    """总结 + 参考文献合为一页。"""
    head = [l for l in open(os.path.join(OUT, "draft.md"), encoding="utf-8") if l.startswith("## 总结页")][0]
    h = [f"<div class='cardtitle' style='margin-top:46px'>{gen._fmt(head.split('：', 1)[1].split('（')[0].strip())}</div>"]
    for l in section("## 总结页"):
        sub = l.startswith("**")
        gap = 26 if sub else 6 if l[0] != "阻" else 26
        size = 33 if sub else 30
        h.append(f"<div style='margin-top:{gap}px;font-size:{size}px;line-height:1.52;color:var(--body)'>{gen._fmt(l)}</div>")
    h.append("<div class='sep' style='margin-top:30px'></div><div style='margin-top:18px;font-size:24px;font-weight:800;color:var(--subtitle)'>参考文献</div>")
    for l in section("## 参考文献"):
        h.append(f"<div style='margin-top:5px;font-size:18.5px;line-height:1.36;color:var(--subtitle);padding-left:24px;text-indent:-24px'>{l}</div>")
    gen._render(gen._page("".join(h)), os.path.join(OUT, "13-summary.png"))


if want("13-summary"):
    tail()
