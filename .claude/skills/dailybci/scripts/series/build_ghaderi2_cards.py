# -*- coding: utf-8 -*-
"""2026-12-13 · Ghaderi 2026 情境门控（下期，图 7–8）—— 卡片生成。
正文与 output/2026-12-05-ghaderi-contextual-gating/draft.md「下期成稿」一致。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from card_generator import CardGenerator

PROJ = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
BASE = os.path.join(PROJ, "output", "2026-12-05-ghaderi-contextual-gating")
FIG = os.path.join(BASE, "figs")
OUT = os.path.join(BASE, "issue2")
os.makedirs(OUT, exist_ok=True)
def f(n): return os.path.join(FIG, n + ".png")
def o(n): return os.path.join(OUT, n)
gen = CardGenerator(date="2026.12.13")
J = "⁠"

REF = ("¹ Ghaderi P, Crochet S, Petersen CCH. (2026). Contextual gating of whisker-evoked responses "
       "by frontal cortex supports flexible decision making. Nature Communications 17:5982.")

CARDS = {
    4: ("②", "上期回顾：胡须被碰之前，wM2 和 ALM 已处在 Go 或 Nogo 两种状态", "fig1b", "Ghaderi 等 2026, Fig. 1b", 470, [
        f"任务如上图{J}¹：0 s 响 100 ms 纯音（每只鼠随机指定一个为 Go 音）；随后 1 s 延迟期禁止舔水；1 s 时右侧 C2 胡须被偏转一次；只有 Go 音 + 胡须时舔水才给水。",
        f"上期结论{J}¹：听到 Go 音后，wM2 和前外侧运动皮层（anterolateral motor cortex, ALM）的群体活动进入一个稳定状态，保持到胡须被碰；延迟期抑制 wM2 或 ALM，舔水分别减少 45% 和 32%。",
        "上期没讲胡须刺激期的抑制结果，下一张单独说明。"]),
    5: ("③", "胡须时段抑制 ALM 或 wM2，舔水减少约一半，但分不清受损的是决策还是动作", "fig2b", "Ghaderi 等 2026, Fig. 2b", 470, [
        f"如上图，右列是胡须刺激期（0.95–1.2 s）给光的结果：ALM **−52%**、wM2 **−48%**、wS1 −38%、wS2 −35%{J}¹。",
        f"这段光覆盖了张嘴（约 115 ms）和伸舌（约 231 ms）{J}¹。舔水减少有两种可能：小鼠没有决定舔，或决定了舔、舌头没碰到水嘴。区分两者需要录像，光遗传实验期间没有录像{J}¹。",
        "胡须被碰后情境在哪里起作用，要看记录到的神经活动。"]),
    6: ("④", "同一次触碰，感觉皮层沿胡须编码方向的反应基本不随情境变化", "fig7c-grid", "Ghaderi 等 2026, Fig. 7c", 530, [
        f"用无音、没舔的胡须试次定义胡须编码方向（whisker coding direction, CD Whisker）：触碰后 30 ms 内群体活动相对刺激前的变化方向{J}¹。",
        f"把 Hit（Go + 胡须，舔了）和 Nogo CR（Nogo + 胡须，没舔）投影上去，5 个脑区的蓝线与红线几乎重合，情境差异不显著{J}¹。论文没有做等效性检验，不显著只说明没测到差异。",
        "下一张用解码看情境在哪里起作用。"]),
    7: ("④", "情境差异最早持续出现在 wM2，触碰后 20 ms；ALM 晚 5 ms", "fig7d", "Ghaderi 等 2026, Fig. 7d", 470, [
        f"每 5 ms 用支持向量机（support vector machine, SVM）判断这次是 Go 还是 Nogo，活动先减去刺激前 50 ms 的基线{J}¹。上方热图中黄色为显著。",
        f"wM2 从 **20 ms** 起、ALM 从 **25 ms** 起持续显著；A1、wS2 只在 15 ms 有一个时间窗显著{J}¹。胡须约 30 ms 才开始动{J}¹，这一差异出现在动作之前。",
        "两点限制：wM2 与 ALM 只差一个时间窗，起始时间差异没有检验；Hit 之后会舔、CR 不会，情境与将要舔在这组比较里无法分开。下一张在同一情境内比较舔与不舔。"]),
    8: ("⑤", "触碰后 30 ms 内，只有 wM2 把将要舔与不舔的试次分成两群", "fig8a-grid", "Ghaderi 等 2026, Fig. 8a", 560, [
        f"横轴是上期区分 Go 与 Nogo 的情境编码方向（CD Context），纵轴是 CD Whisker；轨迹从触碰（橙点）到 30 ms，每点隔 5 ms{J}¹。深色是随后舔了，浅色是没舔；蓝、红、黑为 Go、Nogo、无音。",
        f"wM2 中三条深色轨迹都到达右侧青色圈内，浅色留在左侧，主要沿情境方向分开{J}¹。A1、wS1、wS2 中舔与不舔重叠；ALM 只有蓝色 Hit 分开。"]),
    9: ("⑤", "虚报也算在内：30 ms 时 wM2 在三种情境下都区分舔与不舔", "fig8b-wm2alm", "Ghaderi 等 2026, Fig. 8b（wM2、ALM）", 530, [
        f"舔水编码方向（lick coding direction, CD Lick）由无提示的自发舔水定义{J}¹，下排是 30 ms 时的值。",
        f"wM2 中，三种情境下舔的试次都显著高于不舔（Kruskal-Wallis P = 0.001）；ALM 只有 Go 的舔偏高，虚报与不舔无差别；A1、wS1、wS2 无差别{J}¹。",
        "Go 情境这组证据较弱：wM2 蓝线在触碰前已高于浅蓝线。虚报与不舔在触碰前接近、30 ms 时才分开，证据更直接。"]),
    10: ("⑥", "作者的模型：wM2 保存情境、结合胡须输入，再把舔的信号传给 ALM", "fig8c", "Ghaderi 等 2026, Fig. 8c", 330, [
        f"图 8c 是作者的示意{J}¹：Go 音的信息送到 wM2，wM2 在延迟期保持持续活动；胡须信号经 wS1、wS2 前馈到 wM2，与情境结合；30 ms 时 wM2 分成舔与不舔两种状态，再传给 ALM 等舔水运动相关区。",
        f"支持后一步的是时间先后：30 ms 时 ALM 还不区分虚报；触碰后 200–400 ms，ALM 的舔与不舔差别在各区中最大{J}¹。",
        f"带问号的绿色虚线是 wM2 回投 wS1、wS2 的通路，作者推测它造成了 wS1、wS2 在约 15 ms 的短暂减弱，尚未检验{J}¹。"]),
}

ONLY = set(int(x) for x in sys.argv[1:])
def want(n): return not ONLY or n in ONLY

if want(1):
    gen.cover_card("情境与触碰", "在额叶运动区结合",
                   "同一次胡须触碰，感觉皮层的反应基本不随情境变化；20 ms 起，额叶的 wM2 最早出现持续的情境差异，30 ms 时已能区分将要舔与不舔，虚报也包括在内。",
                   o("01-cover.png"),
                   source="2026 年 Nature Communications《Contextual gating of whisker-evoked responses by frontal cortex supports flexible decision making》· Petersen 实验室",
                   concept_image=f("cover-8a"), concept_height=370, title_size=104, title_top=80,
                   subtitle_size=30,
                   image_caption="Ghaderi 等 2026 Fig. 8a：wM2 中触碰后 30 ms 的群体活动轨迹，深色为随后舔了的试次")
if want(2):
    gen.figure_card(f("toc2"), "来源", [
        "2026 年 Nature Communications 17:5982，《Contextual gating of whisker-evoked responses by frontal cortex supports flexible decision making》。作者 Parviz Ghaderi、Sylvain Crochet、Carl C. H. Petersen，瑞士洛桑联邦理工学院（EPFL）感觉处理实验室。",
        "方法：头部固定小鼠，Neuropixels 多脑区同时记录 + 分时段光遗传抑制。本期为下期，讲胡须被碰之后。"],
        o("02-toc.png"), figure_height=720, annot_size=27)
if want(3):
    gen.text_card("胡须被碰后 30 ms 内，wM2 最早把情境和触碰结合起来，区分将要舔与不舔", [
        f"上期讲到：小鼠先听一个音，1 秒后胡须被碰，只有听到 Go 音才该舔水；听到 Go 音后，额叶运动区把这个情境保持到胡须被碰{J}¹。",
        "本期问胡须被碰之后：同一次触碰，在哪个脑区、多快和情境结合，变成舔与不舔的区别。",
        f"论文的回答{J}¹：感觉皮层沿胡须编码方向的反应基本不随情境变化；持续的情境差异最早出现在胡须次级运动皮层（whisker secondary motor cortex, **wM2**），触碰后 **20 ms**；到 **30 ms**，wM2 已能区分将要舔与不舔，Nogo 或无音下误舔的试次（虚报，false alarm）也包括在内。这时胡须才刚开始动，舌头约 230 ms 后才伸出。",
        "先回顾任务和上期结论。"],
        o("03-card.png"), title_num="①")
for n, (num, title, fig, cap, fh, paras) in CARDS.items():
    if not want(n): continue
    gen.figure_card(f(fig), cap, paras, o(f"{n:02d}-card.png"), figure_height=fh, title=title, title_num=num)
if want(11):
    gen.text_card("四点局限：证据以相关为主，模型中的多数箭头尚未直接检验", [
        "第一，没有只在触碰后 30 ms 内抑制 wM2，「wM2 的这一步是舔所必需的」尚未直接检验；胡须时段的抑制覆盖到 200 ms 之后，又分不清决策与动作。",
        "第二，wM2（20 ms）与 ALM（25 ms）只差一个 5 ms 时间窗，起始时间差异没有检验；wM2 → ALM 的传递是按时间先后推断的。",
        "第三，「感觉区基本不变」只基于 CD Whisker 一个方向、触碰后前 30 ms，且没有等效性检验。",
        "第四，上期两点仍适用：Go 情境与奖赏预期分不开；主要比较集中在做对的试次（Hit 与 CR）。"],
        o("11-card.png"), title_num="⑥")
if want(12):
    gen.tail_card([REF], o("12-tail.png"), lead_paragraphs=[
        "两期合起来：Go 音之后，wM2 和 ALM 把情境保持 1 秒；胡须被碰后，感觉皮层的反应基本不变，wM2 在 20–30 ms 内把情境与触碰结合，区分将要舔与不舔，ALM 在之后的时段区分最明显。",
        "wM2 的这一步是否为舔所必需，需要只在这 30 ms 内抑制它的实验来回答。"])
print("done")
