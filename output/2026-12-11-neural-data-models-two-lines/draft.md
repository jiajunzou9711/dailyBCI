# 2026-12-11 · 大规模神经数据模型的两条线（图卡稿）

- 张力类型：③ 化繁为简。钩子：「脑基础模型」相关消息很多、看起来杂乱；落点：按信息流的方向只分两条线，线 1 的长期愿景用权威机构原话写。
- 取材：`output/2026-12-10-universal-brain-model/draft.md` 中「领域地图 · 两条线」「线 1 · 长期愿景」两节（均已确认）。
- 范围（用户定）：截止到线 1 长期愿景；六个泛化维度未讨论完，本期不放。Less is more，没讨论清楚的不写。
- 预计 9 卡（≤18 上限）。

## 已定稿 · 卡片方案（2026-12-11 用户确认）

| # | 标题（断言） | 内容要点 | 图 |
|---|---|---|---|
| 1 | 封面：脑数据大模型只走两条路 | 一句话：按信息流的方向分，一条解码，一条模拟 | Zhou 2025 图 2 原图（框架图分「解码」与「模拟和发现」两支）；去掉面板字母 |
| 2 | 目录 + 来源 | 5 节路线；来源区：Zhou 2025 综述、J Neurosci 2026 Dual Perspectives、iBCI-CC、Gu 2026 | 自制目录 SVG |
| 3 | 按信息流的方向，只分两条线 | Zhou 2025：脑基础模型在大规模神经数据上预训练，用来解码或模拟脑活动（decode or simulate brain activity）。线 1 神经活动 → 意图（解码）；线 2 刺激 → 神经活动（正向模型，forward model） | 自制两条线示意图 |
| 4 | 线 1 解码：结果拿来控制，或拿来判读 | 控制：驱动外部设备（脑机接口、打字输入）。判读：给出状态或诊断（癫痫检测、睡眠分期） | 树状图，线 1 高亮 |
| 5 | 线 2 正向模型：用来认识大脑，远期用来干预 | 认识：检验假设、发现机制。干预：Mineault（J Neurosci 2026 p.5–6）提出可微分的正向模型能用梯度下降算出有治疗效果的刺激，例子是加速偏盲（hemianopia）康复。反对意见：Brunton 认为模型缺受体、离子通道等层次，难以预测药物效果（The Transmitter 2026-11-11） | 树状图，线 2 高亮 |
| 6 | 预训练是两条线共用的手段 | 用神经活动预测被遮住的神经活动属于预训练（UBM 属此类）。数字孪生、医疗/消费不作分类轴；注明 Zhou 2025 把数字孪生归在「模拟和发现」一支，与本期写法不同 | 纯文字 |
| 7 | 线 1 的长期愿景，看三处权威表述 | 三行表：iBCI-CC、Gu 2026、Kaifosh 2025（消费行用解码说法） | 表格 |
| 8 | 愿景的核心词是「持续」 | Gu 2026 p.1：有用的功能能否在规定条件下持续。准确率是功能有用的前提（推导） | 纯文字 |
| 9 | 尾卡 | 局限性：消费场景缺第三方权威表述；「判读」分支愿景尚未专门检索。参考文献约 7 条，超长拆两张 | — |

## 核实记录

- Zhou 2025 定义「decode or simulate brain activity」与图 2 两支：`fulltext/zhou-2025-brain-foundation-models-survey.txt` p.1、p.5 ✓（2026-12-11 复核）
- Mineault 梯度下降与偏盲例子：`fulltext/monaco-2026-neuroai-next-steps-dual-perspectives.txt` ✓
- Brunton 受体/离子通道原话：`fulltext/mesa-2026-transmitter-ai-brain-models-debate.txt` ✓
- iBCI-CC 愿景、Gu 2026 p.1、Kaifosh 摘要与引言：见 12-10 期 draft「线 1 · 长期愿景」 ✓

## 出卡（2026-12-11）

- 逐卡正文已过 jiajun-writer，全文在 `.claude/skills/dailybci/scripts/series/build_twolines_cards.py` 的 CARDS 与尾卡段（正文唯一来源）。
- 结构调整：树状图只放卡 3（含两条线与四个分支），卡 4、5 改纯文字卡；尾卡拆两张（09/10），共 10 张。
- 封面标题：神经数据大模型 / 分成两条线；配图 Zhou 2025 Fig. 2（600 dpi，`figs/zhou-fig2.png`，2919 px 宽，框外一圈无墨）。
- 自制图：`figs/toc.png`、`figs/two-lines-tree.png`（脚本 `scripts/series/two_lines_figs.py`）。
- 角标顺序：¹Zhou ²Monaco/Brunton/Mineault ³Mesa ⁴Banville ⁵iBCI-CC ⁶Gu ⁷Kaifosh，正文首现单调不跳。

## 图文 polish（2026-12-11，用户要求图文并茂、减字）

- 卡 4–8 每张配一图，正文压到 1–2 段：卡 4 控制/判读对照（control-judge）、卡 5 正向模型的认识与干预（forward-model，含偏盲例子）、卡 6 遮挡式自监督预训练（masking）、卡 7 三处表述对照（three-sources）、卡 8 Pun 2024 Fig. 1c（T11 固定解码器 142 天，方向误差与 KL 散度同步升高，r=0.91）。
- 新增参考文献 ⁸ Pun TK et al. 2024 Communications Biology 7:1363（CC BY 4.0），图注原文已读（fulltext/pun-2024-braingate-mindful-instability.txt）。
- Gu 2026 Fig. 4（BCI 应用全景）已抽出备用 `figs/gu-fig4-raw.png`，本期未用。

## 发布元数据（2026-12-11）

- 小红书实采（搜「脑电大模型」）：大家都在搜 = 脑电大模型是什么意思啊 · 脑电大模型真的有用吗 · 脑电大模型应用 · 脑电大模型准确率 · eeg大模型 · 类脑大模型。头部帖多为单篇论文或 UBM 新闻转述（最高「通用脑模型-11万小时预训练」235、「脑电大模型真的有用吗」186），未见按信息流方向给全领域分类的帖。数值为可见信号估计。
- 推荐发布标题：脑电大模型有什么用？解码与模拟两条线
- 标签：#脑电大模型 #脑机接口 #EEG #神经科学 #人工智能 #DailyBCI

## 参考文献（按首次出现，待编号）

1. Zhou X, et al. (2025). Brain Foundation Models: A Survey on Advancements in Neural Signal Processing and Brain Discovery. arXiv 2503.00580.
2. Monaco JD, Brunton BW, Mineault P. (2026). Dual Perspectives. J Neurosci 46(45):e1191262026.（题名待从原文补全）
3. Mesa N. (2026). Future of AI brain models sparks debate. The Transmitter, 2026-11-11.
4. iBCI-CC. Vision statement. ibci-cc.org.
5. Gu Y, et al. (2026). Generalizable neural decoding for clinically scalable brain-computer interfaces. npj Biomed Innov 3:62.
6. Kaifosh P, Reardon TR, et al. (2025). A generic non-invasive neuromotor interface for human-computer interaction. Nature.
