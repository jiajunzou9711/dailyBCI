---
title: "Contextual gating of whisker-evoked responses by frontal cortex supports flexible decision making"
authors: Ghaderi P, Crochet S, Petersen CCH
year: 2026
venue: Nature Communications 17:5982
url: https://doi.org/10.1038/s41467-026-73622-y
fulltext: fulltext/ghaderi-2026-contextual-gating-whisker.txt
subfield: population-dynamics
tags: [context-dependent-decision, working-memory, wM2, ALM, whisker, Neuropixels, VGAT-ChR2, mouse, coding-direction, SVM]
---

## 解决了什么问题
同一个胡须刺激，小鼠舔不舔取决于约 1 秒前听到的音（Go/Nogo 情境）。问题是：情境在感觉→运动链条的哪一环、在刺激后多少毫秒改变了对同一刺激的反应。

## 核心方法
头部固定小鼠（14 只、35 个记录 session），每试次 100 ms 纯音（4/8 kHz，随机指定 Go/Nogo）→ 延迟 → 右侧 C2 胡须 5 ms 偏转 → 1 s 报告窗。VGAT-ChR2 经颅抑制单个脑区（听音 / 延迟 / 胡须三个时段之一，30% 试次给光）。Neuropixels 3A 急性记录 A1、wS1、wS2、wM2、ALM，只用延迟末 200 ms 不动的 quiet trials。分析：ROC 单细胞选择性、聚类、50 个同时记录神经元的线性 SVM 单试次解码、编码方向（CD Whisker / CD Context / CD Lick）投影，5 ms bin。

## 关键数据
- 行为：Go 音 + 胡须舔水 78%；Nogo + 胡须 13%；Go + 无胡须 10%；无音 + 胡须 15%；都无 1%
- 抑制（Fig. 2b）：只有 wM2 在听音、延迟、胡须三个时段都必需；胡须时段 ALM −52%、wM2 −48%、wS1 −38%、wS2 −35%；听音期 wM2 −33% vs ALM −8%（p = 0.009）
- 延迟期单试次解码 Go vs Nogo：wM2 64%、ALM 61%、感觉区约 52%；wM2/ALM 群体在约 200 ms 内进入稳定状态并维持到胡须刺激，Miss 试次未进入（Fig. 5–6）
- 刺激后（Fig. 7）：感觉区沿 CD Whisker 的反应基本不随情境变；持续的情境差异最早出现在 wM2（约 20 ms），ALM 晚约 5 ms
- 舔的决定（Fig. 8）：30 ms 时 wM2 已区分将要舔与不舔，含虚报试次（Kruskal-Wallis P = 0.001）；ALM 在 30 ms 尚未区分，0.2–0.4 s 时 lick 效应最大（Supp. Fig. 18）
- 动作时序：摆须约 30 ms 起，张颌 115 ± 17 ms，伸舌 231 ± 29 ms（n = 35 sessions）

## 为什么是 milestone
在同一任务里同时给出脑区级必需性（光遗传）与毫秒级时序（多区 Neuropixels），把"情境与感觉输入在哪结合"定位到额叶 wM2，并给出 wM2 先于 ALM 的顺序。对 BCI 的含义：运动前区群体在动作开始前约 200 ms 已携带"做/不做"的信息，可作为早期意图解码的候选来源。与 Cazettes 2023（M2 储备多种决策变量）同属小鼠 M2 群体编码一线。局限：胡须时段抑制分不清损伤的是决策还是运动执行；光遗传 session 无录像与同步记录；只在 30 ms 内抑制 wM2 的实验未做，wM2→ALM 的信息传递是作者的模型；只抑制左半球；解码分析主要用做对的试次（Hit vs CR）。
