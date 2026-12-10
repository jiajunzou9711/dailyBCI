# -*- coding: utf-8 -*-
"""2026-12-10 · Meta 十年脑机走了哪两条路 —— 卡片生成。正文从 draft.md「分卡文案」逐卡解析。"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from card_generator import CardGenerator

PROJ = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
OUT = os.path.join(PROJ, "output", "2026-12-10-universal-brain-model")
FIG = os.path.join(OUT, "figs")
DRAFT = os.path.join(OUT, "draft.md")
def f(n): return os.path.join(FIG, n + ".png")
def o(n): return os.path.join(OUT, n)
gen = CardGenerator(date="2026.12.10")
SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹"

def conv(t): return re.sub(rf"(?<=\S)([{SUP}]+)", "⁠\\1", t)

def cards():
    s = open(DRAFT, encoding="utf-8").read()
    s = s[s.index("### 分卡文案"):s.index("**⑭⑮")]
    out = {}
    for m in re.finditer(r"^\*\*([③-⑬]) ([①-⑤]) (.+?)\*\*.*?$(.*?)(?=^\*\*|\Z)", s, re.S | re.M):
        paras, bl = [], []
        for ln in m.group(4).strip().split("\n"):
            ln = ln.strip()
            if ln.startswith("- "): bl.append(ln[2:]); continue
            if bl: paras.append("\n".join("· " + x for x in bl)); bl = []
            if ln: paras.append(ln)
        if bl: paras.append("\n".join("· " + x for x in bl))
        out[m.group(1)] = (m.group(2), m.group(3), [conv(p) for p in paras])
    return out

FIGS = {"④": ("meta-two-lines", "示意", 420), "⑧": ("kaifosh-band-gest", "Kaifosh 2025 Fig. 1b–c", 300),
        "⑩": ("enc-dec", "示意", 300), "⑫": ("ubm-fig5b-clean", "UBM Fig. 5b", 380)}
ORDER = "③④⑤⑥⑦⑧⑨⑩⑪⑫⑬"

REFS = [
    "¹ Banville H, et al. (2026). Universal Brain Model: a unified architecture to scale with human brain activity. Meta FAIR.",
    "² Lévy J, et al. (2026). Noninvasive decoding of typed sentences from human brain activity. Nature Neuroscience 29:2438–2444.",
    "³ MIT Technology Review (2025-02-07). Meta has an AI for brain typing, but it's stuck in the lab.",
    "⁴ TechCrunch (2017-04-19). Facebook is building brain-computer interfaces for typing and skin-hearing.",
    "⁵ MIT Technology Review (2021-07-14). Facebook is ditching plans to make an interface that reads the brain.",
    "⁶ Moses DA, et al. (2019). Real-time decoding of question-and-answer speech dialogue using human cortical activity. Nature Communications 10:3096.",
    "⁷ TechCrunch (2019-09-23). Facebook buys startup building neural monitoring armband.",
    "⁸ Moses DA, et al. (2021). Neuroprosthesis for decoding speech in a paralyzed person with anarthria. New England Journal of Medicine 385:217–227.",
    "⁹ Meta Newsroom (2025-09). Meta Ray-Ban Display: AI glasses with an EMG wristband.",
    "¹⁰ Kaifosh P, Reardon TR, et al. (2025). A generic non-invasive neuromotor interface for human-computer interaction. Nature 645:702–711.",
    "¹¹ King J-R. 个人主页 kingjr.github.io.",
    "¹² Meta AI (2022-04-28). Studying the brain to build AI that processes language as people do.",
    "¹³ d'Ascoli S, et al. (2025). TRIBE: TRImodal Brain Encoder for whole-brain fMRI response prediction. arXiv 2507.22229.",
    "¹⁴ Meta AI (2026-03-26). Introducing TRIBE v2.",
    "¹⁵ Défossez A, et al. (2023). Decoding speech perception from non-invasive brain recordings. Nature Machine Intelligence 5:1097–1107.",
    "¹⁶ Benchetrit Y, et al. (2024). Brain decoding: toward real-time reconstruction of visual perception. ICLR 2024.",
]
ONLY = set(int(x) for x in sys.argv[1:])
def want(n): return not ONLY or n in ONLY

if want(1):
    gen.cover_card("Meta 十年脑机", "走了哪两条路",
                   "消费输入线做出了肌电手环，基础研究线做出了通用脑信号模型。", o("01-cover.png"),
                   source="2026 年 12 月 · Meta FAIR《Universal Brain Model: a unified architecture to scale with human brain activity》",
                   concept_image=f("cover-composite"), concept_height=380, title_size=112, title_top=95,
                   image_caption="左：Kaifosh 等 2025（Nature）Fig. 1b；右：Banville 等 2026（Meta FAIR）Fig. 1")
if want(2):
    gen.figure_card(f("toc"), "来源", [
        "起点是 2026 年 12 月 9 日 Meta FAIR Brain & AI 团队发布的《Universal Brain Model: a unified architecture to scale with human brain activity》，团队负责人 Jean-Rémi King（CNRS 研究员，借调 Meta）。",
        "本期按时间梳理 Meta 2017 年以来的神经技术工作，依据论文、官方发布与媒体报道，出处见末两卡。"],
        o("02-toc.png"), figure_height=560, annot_size=27)
C = cards()
for i, key in enumerate(ORDER):
    n = i + 3
    if not want(n): continue
    num, title, paras = C[key]
    out = o(f"{n:02d}-card.png")
    if key in FIGS:
        fn, cap, fh = FIGS[key]
        gen.figure_card(f(fn), cap, paras, out, figure_height=fh, title=title, title_num=num)
    else:
        gen.text_card(title, paras, out, title_num=num)
if want(14):
    gen.tail_card(REFS[:7], o("14-tail.png"))
if want(15):
    gen.tail_card(REFS[7:] + ["", "示意图为作者自绘。"], o("15-tail.png"))
print("done")
