# -*- coding: utf-8 -*-
"""2026-12-12 · Ghaderi 2026 情境门控（上期）—— 卡片生成。
正文与 output/2026-12-05-ghaderi-contextual-gating/draft.md「上期成稿」一致。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from card_generator import CardGenerator

PROJ = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
BASE = os.path.join(PROJ, "output", "2026-12-05-ghaderi-contextual-gating")
FIG = os.path.join(BASE, "figs")
OUT = os.path.join(BASE, "issue1")
def f(n): return os.path.join(FIG, n + ".png")
def o(n): return os.path.join(OUT, n)
gen = CardGenerator(date="2026.12.12")
J = "⁠"

REF = ("¹ Ghaderi P, Crochet S, Petersen CCH. (2026). Contextual gating of whisker-evoked responses "
       "by frontal cortex supports flexible decision making. Nature Communications 17:5982.")

CARDS = {
    4: ("②", "小鼠要记住 1 秒前的音，才能决定胡须被碰后舔不舔", "fig1b", "Ghaderi 等 2026, Fig. 1b", 560, [
        f"任务把情境和刺激在时间上分开{J}¹：0 s 响一个 100 ms 纯音（4 或 8 kHz，每只鼠随机指定一个为 Go 音）；随后 1 s 是延迟期（delay period），禁止舔水；1 s 时右侧 C2 胡须被偏转一次，部分试次没有。只有 Go 音 + 胡须刺激时舔水才给水。",
        "音只响 100 ms，所以小鼠必须在延迟期里保持音的含义。它是否真的在用这个音，要看五种试次的舔水概率。"]),
    5: ("②", "只有 Go 音和胡须刺激同时出现，小鼠才大概率舔水", "fig1c", "Ghaderi 等 2026, Fig. 1c", 560, [
        f"5 种试次随机穿插、各占 20%。如上图，蓝柱 Go + 胡须舔水概率 **78%**，红柱 Nogo + 胡须 **13%**；青柱 Go + 无胡须 10%，灰柱无音 + 胡须 15%，橙柱 Nogo + 无胡须 1%{J}¹（14 只小鼠，35 个 session）。",
        "胡须刺激完全相同，舔水概率从 78% 降到 13%：小鼠按音的含义决定是否回应。下一步问完成任务需要哪些脑区。"]),
    6: ("③", "在三个时段分别抑制 6 个脑区，检验哪个脑区必需", "fig2a", "Ghaderi 等 2026, Fig. 2a", 470, [
        f"作者用 VGAT-ChR2 小鼠：蓝光激活皮层抑制性神经元，压低局部活动。每个 session 只抑制一个脑区，光落在三个时段之一{J}¹：听觉线索期、延迟期（0.4–0.85 s）、胡须刺激期。",
        "6 个脑区：初级听觉皮层（primary auditory cortex, A1）、初级与次级胡须体感皮层（whisker primary / secondary somatosensory cortex, wS1 / wS2）、wM2、ALM，以及作对照的前爪初级体感皮层（forepaw primary somatosensory cortex, fpS1）。下一张看延迟期的结果。"]),
    7: ("③", "延迟期抑制 wM2 或 ALM，舔水分别减少 45% 和 32%", "fig2b", "Ghaderi 等 2026, Fig. 2b", 520, [
        f"如上图，每格是 Go + 胡须试次舔水概率的变化。中间一列是延迟期：wM2 **−45%**、ALM **−32%**、wS1 −16%，A1、wS2、fpS1 不显著{J}¹。",
        "延迟期的光从 0.85 s 起 100 ms 渐弱，胡须刺激前已关闭（按论文参数推算），舔水减少难以归因于舌和下颌运动受损；关光后的残留效应论文没有测。",
        "两区在延迟期必需，它们在这 1 秒里做什么，要看神经元活动。"]),
    8: ("④", "5 个脑区同时记录，只分析延迟期末不动的试次", "fig3a-probes", "Ghaderi 等 2026, Fig. 3a", 520, [
        f"Neuropixels 硅探针（侵入式，插入皮层）每次急性插入 2–5 根，记录单个神经元的动作电位：14 只小鼠、35 个 session，共 **10,294** 个神经元{J}¹。上图每个圆圈是一次进针位置，颜色对应脑区。",
        f"动作会改变神经活动，所以只保留延迟期最后 200 ms 胡须和下颌都不动的试次{J}¹。比较对象是两类做对的试次：Go + 胡须且舔了（Hit），Nogo + 胡须且没舔（correct rejection, CR）。"]),
    9: ("④", "Go 音之后，wM2 和 ALM 的延迟期放电升高最多", "fig5a", "Ghaderi 等 2026, Fig. 5a", 420, [
        f"左图是各脑区全部神经元的平均放电差（Hit 减 CR）。听音后黑线（wM2）和红线（ALM）在整个延迟期高于 0 并逐渐上升，A1、wS1、wS2 的差别小得多{J}¹。",
        f"平均差约 1 Hz，因为有神经元升高、有的降低。右侧饼图逐个神经元统计：wM2 有 20% 显著升高，平均约 8 Hz；15% 显著降低，约 3 Hz{J}¹。",
        "平均值反映群体趋势。单个试次能否读出听到的是哪个音，见下一张。"]),
    10: ("④", "单个试次可读出听到的音：wM2 64%、ALM 61%，感觉区 52%", "fig5b", "Ghaderi 等 2026, Fig. 5b", 440, [
        f"每个脑区取 50 个同时记录的神经元，用线性支持向量机（support vector machine, SVM）逐试次判断是 Go 还是 Nogo，50% 即随机{J}¹。",
        f"左图：听音后约 100 ms 内紫线（A1）最高，随后回落。中图是延迟期最后 200 ms：wM2 **64%**、ALM **61%**，A1、wS1、wS2 都是 52%{J}¹。",
        f"去掉与胡须运动相关的维度、并纳入有动作的试次，wM2 仍有 74%、ALM 有 71%{J}¹。"]),
    11: ("⑤", "wM2 和 ALM 的群体活动在约 200 ms 内进入稳定位置", "fig6a-2rows", "Ghaderi 等 2026, Fig. 6a", 570, [
        f"群体活动降到前两个主成分（principal component, PC）上，画出从听音（黑点）到胡须刺激（橙点）的轨迹{J}¹。下排 wM2 和 ALM：蓝线（Hit）和青线（Go + 无胡须，没舔）约 200 ms 内到达右上方并停在那里；红线（Nogo CR）停在起点附近，上排感觉区的轨迹也回到起点附近。",
        "轨迹是试次平均。这个位置是否保持整个延迟期，见下一张。"]),
    12: ("⑤", "这个状态维持到胡须刺激；没舔的 Go 试次（Miss）没有进入", "fig6c", "Ghaderi 等 2026, Fig. 6c", 560, [
        f"每格是每 10 ms 群体状态之间的相关（减去基线）。Hit 一行，wM2 和 ALM 在音与胡须两条线之间有一块红色方块：延迟期各时刻状态彼此相似。Nogo CR 一行没有。Miss 听到的也是 Go 音，最后没舔，它也没有这个方块{J}¹。",
        f"作者称之为类吸引子（attractor-like）状态，但没有做扰动检验；作者也同意，它可能来自其他脑区的持续输入{J}¹。"]),
}

ONLY = set(int(x) for x in sys.argv[1:])
def want(n): return not ONLY or n in ONLY

if want(1):
    gen.cover_card("情境记忆", "保存在额叶运动区",
                   "小鼠听到 Go 音后，wM2 和 ALM 的群体活动进入一个稳定状态，保持到 1 秒后胡须被碰；延迟期抑制这两个区，舔水明显减少。",
                   o("01-cover.png"),
                   source="2026 年 Nature Communications《Contextual gating of whisker-evoked responses by frontal cortex supports flexible decision making》· Petersen 实验室",
                   concept_image=f("cover-6a"), concept_height=420, title_size=104, title_top=80,
                   subtitle_size=30,
                   image_caption=f"Ghaderi 等 2026 Fig. 6a：wM2 与 ALM 的群体活动轨迹，从听音（黑点）到胡须刺激（橙点）")
if want(2):
    gen.figure_card(f("toc"), "来源", [
        "2026 年 Nature Communications 17:5982，《Contextual gating of whisker-evoked responses by frontal cortex supports flexible decision making》。作者 Parviz Ghaderi、Sylvain Crochet、Carl C. H. Petersen，瑞士洛桑联邦理工学院（EPFL）感觉处理实验室。",
        "方法：头部固定小鼠，Neuropixels 多脑区同时记录 + 分时段光遗传抑制。"],
        o("02-toc.png"), figure_height=720, annot_size=27)
if want(3):
    gen.text_card("听到 Go 音后，小鼠额叶的 wM2 和 ALM 会把「该舔」的情境保持 1 秒", [
        "同一个感觉刺激，在不同情境下应当引出不同的动作，这是灵活决策（flexible decision making）的基本形式。情境往往先出现、刺激随后才到，大脑要在两者之间把情境保存下来。",
        "这项研究让口渴的小鼠先听一个音，1 秒后胡须被碰：只有听到的是 Go 音，才该舔水。作者用 Neuropixels 硅探针（侵入式，插入皮层内）同时记录 5 个皮层区的单个神经元，并用光遗传学逐区抑制。",
        f"答案集中在两个额叶运动区：胡须次级运动皮层（whisker secondary motor cortex, **wM2**）和前外侧运动皮层（anterolateral motor cortex, **ALM**）。延迟期抑制它们，舔水明显减少；听到 Go 音后，它们的群体活动在约 200 ms 内进入一个稳定状态，并保持到胡须被碰{J}¹。",
        "本期讲情境怎样被保存，下期讲胡须被碰后情境怎样参与决定。先看任务。"],
        o("03-card.png"), title_num="①")
for n, (num, title, fig, cap, fh, paras) in CARDS.items():
    if not want(n): continue
    gen.figure_card(f(fig), cap, paras, o(f"{n:02d}-card.png"), figure_height=fh, title=title, title_num=num)
if want(13):
    gen.text_card("两点局限：情境与奖赏预期无法区分，且只比较了做对的试次", [
        f"第一，情境与奖赏预期无法区分。Go 音之后有一半试次会来胡须，舔了就有水；Nogo 音之后从不给水。作者也把 Go 音称为预示奖赏的情境（reward-predicting Go-tone context）{J}¹。wM2 和 ALM 保存的可能是「有望得到奖赏」，不一定是抽象的情境规则。区分两者，需要两种情境奖赏概率相同的设计。",
        "第二，延迟期分析比较的是 Hit 与 Nogo CR。Go 情境下走神、没舔的试次成为 Miss，被排除在 Hit 之外；Nogo 情境下走神的小鼠同样不舔，仍算作 CR。两组的差别因此混入了投入程度。",
        f"较公平的对照是 Go + 无胡须且没舔 vs Nogo CR，两组都没舔：前者在 wM2 和 ALM 仍有稳定状态，后者没有{J}¹。所以情境效应存在，但用 Hit 估计的强度偏高。"],
        o("13-card.png"), title_num="⑥")
if want(14):
    gen.tail_card([REF], o("14-tail.png"), lead_paragraphs=[
        "本期结论：Go 音之后，wM2 和 ALM 的群体活动进入一个稳定状态并保持到胡须被碰，延迟期抑制这两个区会减少舔水。这个状态保存的是情境规则还是奖赏预期，本文的设计还不能区分。",
        "下期：胡须被碰后的 30 ms 内\n· 感觉皮层对同一次触碰的反应，会不会随情境改变？\n· 情境与触碰最早在哪个脑区结合？\n· 哪个脑区最早区分将要舔与不舔，误舔也算在内？"])
print("done")
