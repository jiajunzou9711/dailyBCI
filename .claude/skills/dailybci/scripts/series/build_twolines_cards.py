# -*- coding: utf-8 -*-
"""2026-12-11 · 大规模神经数据模型的两条线 —— 卡片生成。
正文与 output/2026-12-11-neural-data-models-two-lines/draft.md「分卡文案」一致。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from card_generator import CardGenerator

PROJ = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
OUT = os.path.join(PROJ, "output", "2026-12-11-neural-data-models-two-lines")
FIG = os.path.join(OUT, "figs")
def f(n): return os.path.join(FIG, n + ".png")
def o(n): return os.path.join(OUT, n)
gen = CardGenerator(date="2026.12.11")
J = "⁠"  # 角标前不断行

REFS = [
    "¹ Zhou X, et al. (2025). Brain foundation models: a survey on advancements in neural signal processing and brain discovery. arXiv 2503.00580.",
    "² Monaco JD, Brunton BW, Mineault P. (2026). NeuroAI's next steps: balancing computation and embodiment. Journal of Neuroscience 46(45):e1191262026.",
    "³ Mesa N. (2026). Future of AI brain models sparks debate. The Transmitter, doi:10.53053/RWYO4974.",
    "⁴ Banville H, et al. (2026). Universal Brain Model: a unified architecture to scale with human brain activity. Meta FAIR.",
    "⁵ Implantable BCI Collaborative Community (iBCI-CC). Vision. ibci-cc.org.",
    "⁶ Gu Y, et al. (2026). Generalizable neural decoding for clinically scalable brain-computer interfaces. npj Biomedical Innovations 3:62.",
    "⁷ Kaifosh P, Reardon TR, et al. (2025). A generic non-invasive neuromotor interface for human-computer interaction. Nature 645:702–711.",
    "⁸ Pun TK, et al. (2024). Measuring instability in chronic human intracortical neural recordings towards stable, long-term brain-computer interfaces. Communications Biology 7:1363.",
]

CARDS = {
    3: ("①", "神经数据大模型按信息流的方向分成两条线", "two-lines-tree", "示意", 700, [
        f"脑基础模型（brain foundation model）指在大规模神经数据上预训练、用来解码或模拟脑活动的模型{J}¹。",
        "按信息流的方向分成两条线：**线 1 解码**，神经活动 → 意图或状态；**线 2 正向模型**（forward model），刺激 → 神经活动。"]),
    4: ("②", "线 1 的解码结果用来控制设备，或用来判读状态", "control-judge", "示意", 640, [
        "线 1 按解码结果的用途分两支：**控制**把结果交给设备执行，**判读**把结果交给医生或用户参考。",
        "两支的输入都是神经信号，区别在于输出交给谁。"]),
    5: ("③", "线 2 的正向模型用来认识大脑，远期用来设计治疗", "forward-model", "示意", 560, [
        f"正向模型可微分时，能沿梯度反推出产生目标效果的刺激；Mineault 以偏盲（hemianopia）康复为例{J}²。",
        f"反对意见来自 Brunton{J}³：药物作用在受体、离子通道等层次，模型缺少这些层次。干预仍是远期目标。"]),
    6: ("④", "自监督预训练是两条线共用的手段", "masking", "示意", 470, [
        f"Meta 的通用脑模型 UBM 训练时遮住 75% 的信号片段{J}⁴，预训练后再用于解码。",
        f"数字孪生（digital twin）是一种做法，医疗与消费是应用场景，都不作分类轴；Zhou 等把数字孪生归在模拟一支{J}¹。"]),
    7: ("⑤", "线 1 的长期愿景：三处权威表述", "three-sources", "示意", 600, [
        f"医疗侧来自植入式脑机接口协作社区 iBCI-CC{J}⁵（麻省总医院系统召集，FDA 参与）与 Gu 等的综述{J}⁶；消费侧来自 Meta 的 Kaifosh 等{J}⁷。"]),
    8: ("⑤", "线 1 长期愿景的核心词是「持续」", "pun-fig1c-t11", "Pun 等 2024 Fig. 1c", 680, [
        f"Gu 等把核心问题写成：有用的功能能否在规定条件下持续，且负担可以接受{J}⁶。",
        f"上图：一位四肢瘫痪参与者（皮层内电极）用固定解码器控制光标，142 天里方向误差（蓝线）逐步升高，末次轨迹（右上）明显杂乱{J}⁸。单次测得的高准确率不等于功能能持续。"]),
}

ONLY = set(int(x) for x in sys.argv[1:])
def want(n): return not ONLY or n in ONLY

if want(1):
    gen.cover_card("神经数据大模型", "分成两条线",
                   "一条从神经活动解码意图，一条从刺激预测神经活动。", o("01-cover.png"),
                   source="综合 Zhou 等 2025 年综述、J Neurosci 2026 年双方观点文章、Gu 等 2026 年综述",
                   concept_image=f("zhou-fig2"), concept_height=440, title_size=112, title_top=95,
                   image_caption=f"Zhou 等 2025 年综述 Fig. 2：脑基础模型的框架，应用分为脑解码与脑模拟两支{J}¹")
if want(2):
    gen.figure_card(f("toc"), "来源", [
        "Zhou 等 2025 年 arXiv 综述（脑基础模型的定义与框架）；Monaco、Brunton、Mineault 2026 年 J Neurosci 双方观点文章（正向模型的用途与争议）；iBCI-CC 与 Gu 等 2026 年 npj Biomedical Innovations 综述（线 1 的长期愿景）。",
        "分类轴与边界项为本文整理，出处见末两卡。"],
        o("02-toc.png"), figure_height=560, annot_size=27)
for n, (num, title, fig, cap, fh, paras) in CARDS.items():
    if not want(n): continue
    out = o(f"{n:02d}-card.png")
    if fig:
        gen.figure_card(f(fig), cap, paras, out, figure_height=fh, title=title, title_num=num)
    else:
        gen.text_card(title, paras, out, title_num=num)
if want(9):
    gen.tail_card(REFS[:4], o("09-tail.png"), lead_paragraphs=[
        "局限性：消费场景目前只找到企业论文的表述，缺少第三方权威机构的长期愿景；「判读」分支的长期目标本期没有专门检索；分类轴与边界项为本文整理，Zhou 等的综述对数字孪生的归类与本文不同。"])
if want(10):
    gen.tail_card(REFS[4:] + ["", "卡 8 图取自 Pun 等 2024（Communications Biology，CC BY 4.0）；其余示意图为作者自绘。"], o("10-tail.png"))
print("done")
