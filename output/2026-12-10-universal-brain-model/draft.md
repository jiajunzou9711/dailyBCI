# Universal Brain Model（Meta FAIR, 2026-12-09）解读 · 实时草稿

- 论文：Banville H, d'Ascoli S, Dahan S, Gadonneix J, Aristimunha B, …, King JR. (2026). Universal Brain Model: a unified architecture to scale with human brain activity. Meta FAIR 技术报告（GitHub: facebookresearch/universal-brain/paper/universal_brain_model.pdf，59 页）
- 官方博客：aidemos.atmeta.com/universal-brain/blog/
- 本地：papers/meta-2026-universal-brain-model.pdf / -fulltext.txt（带页码）
- 关联：Part 2 Brain Perception Decoder（2026-12-10，fMRI 重建影片，在本模型上微调），本期不讲
- 张力类型：待定（背景讲完再定）
- 大纲：暂定，背景讲完再定

## 读论文笔记

### 块 1 · 问题从哪来（待用户确认）
- 五种记录设备测的物理量不同：EEG 头皮电场、MEG 头周磁场、iEEG 颅内电场、fMRI 血氧（BOLD）、fNIRS 光学测血氧（p.2；博客 01 节）
- 时间分辨率毫秒（MEG/EEG）到秒（fMRI），空间分辨率亚毫米（iEEG）到厘米（fNIRS）（p.2）
- 作者指出的两个问题：模型各自为政（一种设备、一个任务一套模型，只用一部分公开数据）；评测各自为政（基准大多只覆盖一种设备）（p.2）
- 作者另提：预训练到底有没有用尚无定论，基础模型相对任务专用模型的增益依协议而变、通常很小（p.2，引 Banville 2026 等）


### 块 2 · 问题的两个维度：评测「不统一」与「不好」（已核三篇原文，2026-12-10）
用户的问题：此前看不到预训练/规模的优势，原因是评测不统一，还是评测不好？要把问题本身钉准。

**维度一 · 不统一 → 各家结论无法比较，「预训练有没有用」悬而未决**
- Jeon 2026（arXiv 2610.32067, Modulabs）p.1：LaBraM、EEGPT、CBraMod 等各自用自己的划分、读出头、训练日程和超参数报告增益，「published numbers cannot be compared across papers」。
- 不同基准结论相反：EEG-Arena（Chen 2026, 港理工, 30 个 EEG 基础模型 × 57 任务）p.1 摘要：基础模型在多数任务上胜过强监督基线、预训练相对同架构从零训练有增益；Lee 2025（ICML, Imperial）p.1 摘要：相对传统深度网络只提升 0.9–1.2%，参数却多出几个数量级（百万 vs 千）。

**维度二 · 不好 → 评测缺对照或读出方式有偏，分数偏离模型真实能力；偏差两个方向都有**
- 高估：Jeon 2026 p.1 指出多数报告缺三项对照（同架构随机初始化编码器、同数据上的频带功率基线、在验证集而非测试集上选探测层）。补上后：按测试分选层平均抬高 0.034；随机初始化在睡眠与情绪任务上对一半模型持平或更好；情绪与运动想象任务上无模型胜过五频带对数功率基线；完全微调后 30 对里仅 5 对增益超过种子波动的两倍。
- 低估：UBM p.6，线性探针只保留完全微调得分的不到一半，且名次与完全微调几乎无关（EEG/MEG Kendall τ 0.10/0.07）。
- 泄漏：UBM p.33，常用 fMRI 任务单凭时间顺序可猜标签（85–94%），临床任务单凭采集站点接近最好模型。

**关键收窄 · 看不到规模效应，不能归到评测上**
- EEG-Arena 在统一协议下仍发现：现有 EEG 基础模型的参数量与下游表现无一致正相关（p.1 结论 3；§3.3 图 5），作者自己说明这是跨架构、跨数据比较，只能描述经验关系，不能给出参数量的因果效应，需固定其他因素的受控实验（§2.5）。
- 同一篇的受控实验：固定架构、只加预训练数据，下游持续提升（结论 4）。
- UBM 走的正是受控路线：同一配方、五档大小（1.6M–308M），五种设备的验证损失都随算力按幂律下降，R² 0.95–0.996（p.6）。
- 结论：规模效应此前「看不到」，主要因为跨模型比较混杂了架构、数据、训练方式；统一评测解决可比性，受控实验才回答规模问题。两件事分开。

**用户观点（待讨论，论文未提供证据）**：统一标准由有话语权的组提出更容易被采纳。

**评价（我）**：上述外部证据全部是 EEG；MEG/iEEG/fMRI/fNIRS 上的同类问题目前只有 UBM 自己的诊断。


### Meta 神经接口脉络（背景，讲 UBM 之前先理顺）

**主线（讨论后定，2026-12-10）**：下一代计算平台（AR 眼镜）→ 没有实体屏幕，需要新的输入方式 → 最激进的方案是用脑打字（2017）→ 同时收购肌电方案作备选（2019）→ 脑打字短期不可行，肌电转为主线（2021）→ 肌电手环随眼镜上市（2025）。
**结构（已确认）**：分类轴＝目的。两个部门的两个团队，并行推进。
| | ① 消费输入线 | ② 基础研究线 |
|---|---|---|
| 部门/团队 | Reality Labs；原 CTRL-labs 团队（Nature 2025 由 Kaifosh、Reardon 领衔） | FAIR Brain & AI，巴黎，Jean-Rémi King |
| 起点 | 2017 Building 8「用脑打字」 | King 自述 2018 加入；2022 官方宣布长期项目 |
| 最初目的 | AR/VR 的新输入方式 | 研究人脑处理语言，以改进 AI（脑→AI） |
| 现在 | 2021 转手臂肌电，2025 随眼镜上市 | 使命改为「为科学与医学」（AI→脑）；编码 TRIBE v2（官方称「数字孪生」）+ 解码 Brain2Qwerty、UBM |
- 依据：MIT Tech Review 2025-02-07，King 原话「我们的工作完全不是朝着产品去的……我认为没有走向产品的路，因为太难了」；团队任务是从人脑找「智能的原理」。
- 边界：2025 年表态之后，使命改为科学与医学，UBM 含临床任务，作者含 Reality Labs 与 Emotiv 各一人；内部有无对接，公开信息无法确认。
- 用户观点：神经编码理论（流形、吸引子、平均场）研究清楚，能更好地帮助解码。原理上成立（最优解码以 p(r|s) 为前提，Dayan & Abbott）；Meta 这条线是数据驱动的，没有用这类理论。注意区分：Meta 说的「编码」指编码模型（刺激→脑信号的回归）。

#### ①-1 · 起点：2017 年 Facebook 要「用脑打字」（已确认）
- **做什么**：Building 8（负责人 Regina Dugan）在 F8 2017 宣布非侵入式「无声语音」打字，目标每分钟 100 词，约为手机打字的 5 倍；路线是头戴光学成像；解码「已决定说出口的话」，不读随意想法。来源：TechCrunch 2017-04-19。
- **为什么**：长远目标是用脑控制 AR/VR，替代屏幕与手柄（TechCrunch 2017）；2021 年停项目时给出的替代目标也是「AR/VR 的直观输入」（MIT Tech Review 2021-07-14）。
- **我的判断**：主动机是抢占下一代计算平台的输入方式；公关与招人是附带收益（TechCrunch 2017 提到发布前 Facebook 被批「只会抄 Snapchat」）；用于广告是外界担忧（The Intercept 2017），无证据显示已发生。
- **用户的观点**：最说得通的解释是卖眼镜时腾不出手打字，于是需要意念输入。修正：2017 年还没有眼镜产品，当时说的是笼统的 AR/VR；无屏幕后的输入方案不只意念一种（语音、摄像头手部追踪、手柄），意念是最激进的一种。

#### ①-2 · 2019 年：两条路同时推进（已确认，按取舍改写）
- **大逻辑**：用脑打字能否走通不确定，于是同时准备一条离产品更近的路。
- **①-2a 肌电路：CTRL-labs → Meta Neural Band。** 2019 年收购的 CTRL-labs 团队做出 Meta Neural Band，2025-09-30 随 Ray-Ban Display 眼镜在美国上市，套装起价 799 美元（单买手环 199 美元，仅适配 Ray-Ban Display）。功能：捏合选择、拇指滑动翻页、捏住转腕调音量，后增「神经手写」（手指在桌面写字发消息，目前仅美国英文）。官方称用近 20 万名参与者的数据训练，开箱即用；肌电能在动作肉眼可见之前测到。手环获 UploadVR 2025 最佳新硬件，眼镜整体评价褒贬不一。来源：Meta newsroom 2025-09；Meta 帮助页；UploadVR。
  - 用户的看法（看过测评视频）：它的作用是在没有键盘、没有实体屏幕的情况下，随时随地控制眼镜上的内容，准确率是关键；用户认为个人用一周后快速适配即可，不一定需要大规模人群数据。待议，Nature 2025 报告个性化能让手写再提升 16%。
- **①-2b 脑信号路：Chang 组。** UCSF Edward Chang 组在人类语音皮层的编码机制上做了奠基性工作，随后转化为瘫痪患者的植入式语音假体：首次从不能说话的瘫痪患者脑活动中直接解码出完整的词（BRAVO 研究），之后扩展到文字、合成语音和虚拟头像。2026-12-09，Chang 与前 Medtronic 工程负责人 Peng Cong 联合创立的 Kaon 公开亮相，融资 2.65 亿美元（a16z、UC Investments 领投），做全植入无线脑接口，首个应用是恢复语言，计划 2027 年开始临床研究，强调新用户无需长时间训练。来源：Fierce Biotech 2026-12-10。
#### ①-3 · 2021 年 7 月：停掉头戴式脑打字，转向手腕肌电（已确认）
- **做了什么**：Facebook 停掉头戴光学「无声语音」项目，集中做手腕肌电；官方理由是肌电「离上市更近」（a nearer-term path to market）。
- **原因在信号本身**（项目负责人 Mark Chevillet，MIT Tech Review 2021-07-14）：① 光学方法测脑区血氧变化，空间分辨率不足；② 血氧变化在神经元放电后几秒才达峰，对实时控制太慢。原话：作为消费接口，头戴光学无声语音设备「还非常遥远，可能比我们预想的更远」。
- **植入式那一路也不通向产品**：UCSF 同周 NEJM 结果为 50 词词表、约 15 词/分钟；Chevillet：可用于临床辅助，「但那不是我们的业务」。
- **我的判断**：失败的根源是非侵入信号的物理限制，不是算法。与 UBM 的连接点：2021 年否掉的光学测血氧与 UBM 中的 fNIRS 原理相同，而 fNIRS 在 UBM 里数据最少（1.5k 小时）。

#### ②-1 · 起点：团队与最初目标（已确认）
- **负责人 Jean-Rémi King**：法国 CNRS 研究员（原属 ENS 认知科学系），借调 Meta 领导 Brain & AI 团队（个人主页）；2016–2018 年在 NYU 做语言神经科学博士后，2018 年加入 FAIR（CV 转述，原文件已失效）。
- **团队性质**：Brain & AI 属于 FAIR（Meta 内部的基础研究实验室），人员是 Meta 编制，与产品部门分开；运作方式接近学术实验室（自定课题、发论文、开源），数据采集与 NeuroSpin、BCBL 等外部机构合作。它不是法律意义上的独立机构：2025-08 起 FAIR 归 Meta 超级智能实验室（MSL）管理，并被定位为向大模型训练输送研究的「创新引擎」。
- **最初目标**：研究人脑以改进 AI。2022-04-28 Meta 宣布长期计划，与 NeuroSpin（CEA）、INRIA 合作，比较语言模型与人脑对同一句话的反应，用发现指导 AI 像人一样高效处理语音和文字；承诺开源数据、模型、代码。现表述改为「为科学和医学建模人脑」。


#### ②-1b · 从目标到方法：编码与解码怎么串起来（已确认）
1. **目标**：研究人脑，用发现改进 AI（Meta 博客 2022-04-28）。
2. **方法**：给人和 AI 模型同样的句子、声音或图像，比较两者的反应。具体做法是用 AI 模型对刺激的表征去预测脑信号，即**编码模型**（刺激 → 脑）。早期结论之一：越擅长预测下一个词的语言模型，和人脑的反应越像（同一篇博客）。
3. **反过来用**：同一条流程倒过来，从脑信号预测刺激的 AI 表征，再判断听到的是哪段声音、看到的是哪张图、打的是哪个字，即**解码**（脑 → 刺激）。2022 年起编码与解码由同一团队并行开展，用同一批 MEG/fMRI 数据，作者有重合（King 主页论文列表）。
4. **两者关系**：数据相同、AI 表征相同，回归方向相反；互相促进的证据有限。UBM 把刺激预测加进预训练目标，解码平均只提高 1.6 分，仅 MEG（+2.4）与 fMRI（+1.9）显著。
5. **之后各自扩展**：编码 → 模拟大脑反应的工具（TRIBE → TRIBE v2）；解码 → 从单任务到通用模型（语音 → 图像 → 打字 → UBM）。
- 修正记录：此前「2022 年前主要做编码、2023 年起转向解码」的说法过度；能确认的只是对外成果的重心在 2023 年后偏向解码。

#### ②-2 · 编码分支：TRIBE → TRIBE v2（已确认）
- **编码模型**：输入看到/听到的内容（图像、语音、视频、文字），输出预测的大脑 fMRI 反应。
- **TRIBE（2025-07）**：用 4 人低分辨率 fMRI 训练，获 Algonauts 2025 脑编码竞赛第一名（arXiv 2507.22229）。
- **TRIBE v2（2026-03-26）**：训练数据扩到 700 多名健康志愿者，可对新被试、新语言、新任务零样本预测；Meta 博客称其为「人脑神经活动的数字孪生」，研究者可先在模型上检验假设，不必每次找真人做实验。CC BY-NC 开源。
- **我的判断**：编码分支的产出是模拟大脑反应的科研与临床研究工具；相对「研究人脑以改进 AI」的初衷已有偏移，博客把改进 AI 放在第二位。

#### ②-3 · 解码分支：从「一个任务一个模型」到 UBM（已确认）
- **专用模型阶段**（均为非侵入记录）：2023 年用 MEG/EEG 识别听到的语音（Défossez et al., Nat Mach Intell 5:1097–1107）；2024 年用 MEG 实时重建看到的图像（Benchetrit et al., ICLR 2024）；2026 年用 MEG 解码健康被试打出的句子，即 Brain2Qwerty（Lévy et al., Nat Neurosci 29:2438–2444）。
- **通用模型阶段**：2026-12-09 发布 UBM，先大规模预训练，再微调到各任务。在 Brain2Qwerty 自己的数据集上，字符准确率中位数 UBM 0.71、Brain2Qwerty 0.63，23 名测试被试全部更高（sign test p = 2×10⁻⁷；UBM 论文 p.9）。
- **引回本期新闻**：King 在 X 上分两天发布——12-09 Part 1 为 UBM；12-10 Part 2 为基于 UBM 的 Brain Perception Decoder（本期暂不展开）。
- **我的判断**：解码分支是从专用模型走向通用模型，UBM 是目前的终点；它在 Brain2Qwerty 自己的任务上胜出，是「通用」的直接证据，但仅为单一任务的比较。
## 已定稿

## 讨论中

## 备用素材
- 数据总量：113k 小时、526 项研究、>35,000 人（博客 02 节）；论文摘要写 >100,000 小时、>35,000 人（p.1）
- 分设备：EEG 42.3k h / MEG 1.6k h / iEEG 61.1k h / fMRI 6.5k h / fNIRS 1.5k h（p.1 图 1）
- NeuralBench：74 个任务、132 个任务×设备组合、99 个公开数据集、15.2k 被试（p.2）
- 对比 60 个模型；每种设备总分第一；73% 任务-设备对进前三（p.1 摘要）——作者自报
- 预训练：遮掉约 3/4 的 token 预测被遮部分，同时预测刺激（博客 03 节；论文图 2a 待读）
- 模型规模 xtiny 1.6M → large 308M 参数（博客 03 节）
- MEG 打字解码字符正确率 71% vs Brain2Qwerty 63%（中位句，博客 06 节）——待对原文
- 睡眠分期 31 晚平衡准确率 79%（博客 07 节）——待对原文

## 参考文献
- Jeon M, et al. (2026). Controlled Evaluation of EEG Foundation Models: Random Initialisation, Band-Power and Validation-Selected Probes. arXiv 2610.32067.
- Chen Z, et al. (2026). Benchmarking EEG Foundation Models at Scale: Lessons from 20,000 Evaluations. arXiv 2609.32743.
- Lee N, et al. (2025). Are Large Brainwave Foundation Models Capable Yet? Insights from Fine-tuning. ICML, PMLR 267:32878–32888.

---

## 出卡层 · 第一版（2026-12-10）

- **张力类型**：③ 化繁为简。Meta 的神经技术项目看起来分散，按部门与目的可分成两条线。
- **分类轴**：做事的部门与目的（Reality Labs·产品输入 / FAIR·基础研究）。边界项：Brain2Qwerty（形态像用脑打字，归 FAIR，理由是部门与 King 本人表述）。
- **UBM 方法细节**：本期只用一两句，下期另起。

### 图纲

| 图号 | 进卡 | 这张图要让读者看懂什么 | 类型 | 文件名 |
|---|---|---|---|---|
| F0 | 封面 | 一个模型处理五类脑信号 | 论文原图 | UBM Fig 1 裁图 |
| F1 | ④ | 两条线的部门、目的、时间节点 | framework（自制 SVG） | meta-two-lines.png |
| F2 | ⑧ | 手环的形态与用法 | 论文原图 | Kaifosh 2025 Fig 1 裁图 |
| F3 | ⑩ | 编码与解码是同一回归的两个方向 | framework（自制 SVG） | enc-dec.png |
| F4 | ⑫ | UBM 与 Brain2Qwerty 逐被试比较 | 论文原图 | UBM Fig 5b 裁图 |

### 分卡文案（已过 jiajun-writer）

**① 封面**（标题待定，见核查后提案）

**② 目录**
① Meta 发布了什么 ／ ② 两条线怎么分 ／ ③ 消费输入线：2017–2025 ／ ④ 基础研究线：编码与解码 ／ ⑤ 两条线各自停在哪一步

**③ ① Meta 本周发布了一个通用脑信号模型**
2026 年 12 月 9 日，Meta FAIR 的 Brain & AI 团队发布 Universal Brain Model（UBM）：一个模型同时处理头皮脑电（EEG）、脑磁图（MEG）、颅内脑电（iEEG）、功能磁共振（fMRI）和功能近红外（fNIRS）五类脑信号，预训练数据为 11.3 万小时、3.5 万多人的记录¹。次日团队又发布了基于它的视觉感知解码器。
UBM 的方法下期展开。这一期先梳理 Meta 过去十年在神经技术上做了什么、为什么做、做到了哪一步。
结论先给：这些工作分属两条目的不同的线，UBM 在基础研究线上。

**④ ② Meta 的神经技术工作分属两条线**（配 F1）
划分依据是做事的部门和目的：
- **消费输入线**：Reality Labs 负责，目的是给 AR/VR 眼镜找输入方式。2017 年从用脑打字起步，现在的产品是肌电手环。
- **基础研究线**：FAIR 的 Brain & AI 团队负责，目的是研究人脑本身，产出论文、开源模型和数据。
两条线都在解码神经信号，容易混。最典型的是 Brain2Qwerty²：用脑磁图解码人打出的句子，形态接近 2017 年的用脑打字，但它属于 FAIR。团队负责人 Jean-Rémi King 2025 年接受采访时说，这项工作不面向产品³。
下面先讲消费输入线。

**⑤ ③ 2017 年，Facebook 想让人用脑打字**
2017 年 4 月，Facebook 硬件部门 Building 8 公开一个项目：用头戴式光学设备读取脑信号来打字，目标每分钟 100 词，约为手机打字的 5 倍⁴。团队约 60 人，负责人 Regina Dugan 此前领导过美国国防高级研究计划局（DARPA）⁴。
动机来自设备形态：Facebook 想要一种在虚拟现实中不用双手的输入方式⁵，而眼镜上没有键盘和触屏。
要从头外读出词语，先要确认脑信号里有足够的语言信息。Facebook 为此分两路推进。

**⑥ ③ 2019 年，两路同时推进**
- **脑信号路**：资助加州大学旧金山分校（UCSF）Edward Chang 组。该组用贴在皮层表面的电极（ECoG）记录癫痫手术患者，2019 年在 3 名患者身上实时解码出问答对话中的问题和回答⁶。这一路回答的是：脑信号里有没有足够的语言信息。
- **肌电路**：2019 年 9 月收购纽约公司 CTRL-labs⁷。它做手腕表面肌电（sEMG），读取从脊髓传到手部肌肉的电信号，把手指动作转成指令。
两年后，两路走向不同结果。

**⑦ ③ 2021 年，停掉脑打字，转向手腕肌电**
2021 年 7 月，Facebook 停掉头戴光学「无声语音」项目，集中做手腕肌电，理由是后者离上市更近⁵。
原因在信号本身。据项目负责人 Mark Chevillet⁵：头戴光学设备测的是脑区血氧变化，空间分辨率不够；血氧变化在神经元放电后几秒才达峰，用来实时控制电脑太慢。
植入式那一路也没有通向产品。UCSF 同周在《新英格兰医学杂志》报告：一位脑干卒中后失去说话能力的患者，用皮层表面电极输出句子，速度中位数每分钟 15.2 词，词表 50 词⁸。Chevillet 的说法是，这可以用于临床辅助，但不是 Facebook 的业务⁵。

**⑧ ③ 2025 年，肌电手环随眼镜上市**（配 F2）
2025 年 9 月 30 日，Meta Neural Band 随 Ray-Ban Display 眼镜在美国上市，套装起价 799 美元⁹。如上图，手环戴在手腕，用拇指与食指相捏、拇指滑动等细小动作控制眼镜上的内容。
它的关键在于新用户无需个人校准：模型用数千名参与者的数据训练，能直接用于没见过的人¹⁰。闭环测试中，用手指在桌面写字的速度中位数为每分钟 20.9 词¹⁰。
手环的价值取决于眼镜能否普及。同一时期，FAIR 在另一条线上研究人脑。

**⑨ ④ FAIR 团队的初衷是研究人脑以改进 AI**
FAIR 是 Meta 内部的基础研究实验室，与产品部门分开。Brain & AI 是其中的团队，负责人 King 是法国国家科学研究中心（CNRS）研究员，借调到 Meta¹¹。
2022 年 4 月，Meta 宣布一项长期计划，与法国神经影像中心 NeuroSpin 和法国国家信息与自动化研究所（INRIA）合作，比较 AI 语言模型和人脑对同一句话的反应，用发现指导 AI 更高效地处理语音和文字¹²。早期结论之一：越擅长根据上下文预测下一个词的语言模型，与人脑反应越接近¹²。
这种比较需要一套方法，它有两个方向。

**⑩ ④ 编码与解码是同一套方法的两个方向**（配 F3）
做法是给人和 AI 模型同样的句子、声音或图像，取模型对刺激的内部表征，与同时记录的脑信号建立回归¹²：
- **编码**：从刺激的表征预测脑信号（刺激 → 脑）。
- **解码**：从脑信号预测刺激的表征，再判断被试听到的是哪段声音、看到的是哪张图（脑 → 刺激）。
两者用同一批脑磁图和功能磁共振数据，2022 年前后由同一团队并行开展¹¹。两者互相提升的证据有限：UBM 把预测刺激加进预训练目标后，解码得分平均只提高 1.6 分¹。
之后两个方向各自扩展。

**⑪ ④ 编码做成了模拟大脑反应的工具**
2025 年的 TRIBE 输入电影的画面、声音和台词，预测观看者的功能磁共振反应；它用 4 名被试的数据训练，获 Algonauts 2025 脑编码竞赛第一名¹³ ¹⁴。
2026 年 3 月的 TRIBE v2 把数据扩到 700 多名健康志愿者，能对没见过的被试、语言和任务直接预测¹⁴。Meta 称它为「人类神经活动的数字孪生」，研究者可以先在模型上检验假设，减少真人实验¹⁴。
这个方向的用途转向神经科学与临床研究，Meta 的介绍把改进 AI 放在了第二位¹⁴。

**⑫ ④ 解码从专用模型走到了通用模型**（配 F4）
此前三项工作各为一个任务设计模型，都用非侵入记录：2023 年从脑磁图和脑电识别听到的语音¹⁵，2024 年从脑磁图实时重建看到的图像¹⁶，2026 年从脑磁图解码健康被试打出的句子（Brain2Qwerty）²。
UBM 改为先在大规模数据上预训练一个模型，再微调到各任务¹。如上图，在 Brain2Qwerty 自己的数据集上，UBM 的字符准确率中位数为 0.71，Brain2Qwerty 为 0.63，23 名测试被试中每人都是 UBM 更高¹。
这只是单一任务的比较，UBM 的全面评测下期展开。

**⑬ ⑤ 两条线各自停在了哪一步**
- **消费输入线**：用脑打字 2021 年停止，产品落在手腕肌电；手环已上市，前景取决于眼镜能否普及。
- **基础研究线**：产出论文、开源模型和数据；对象是健康被试，设备是非侵入式；King 本人说看不到通往产品的路³。
两条线都在解码神经信号，但部门、目的、信号来源都不同。读到 Meta 下一次神经技术发布时，可以先看它属于哪条线。

**⑭⑮ 尾卡 · 参考文献**（16 条，拆两张）
学术论文：
¹ Banville H, et al. (2026). Universal Brain Model: a unified architecture to scale with human brain activity. Meta FAIR.
² Lévy J, et al. (2026). Noninvasive decoding of typed sentences from human brain activity. Nature Neuroscience 29:2438–2444.
⁶ Moses DA, et al. (2019). Real-time decoding of question-and-answer speech dialogue using human cortical activity. Nature Communications 10:3096.
⁸ Moses DA, et al. (2021). Neuroprosthesis for decoding speech in a paralyzed person with anarthria. New England Journal of Medicine 385:217–227.
¹⁰ Kaifosh P, Reardon TR, et al. (2025). A generic non-invasive neuromotor interface for human-computer interaction. Nature 645:702–711.
¹³ d'Ascoli S, et al. (2025). TRIBE: TRImodal Brain Encoder for whole-brain fMRI response prediction. arXiv 2507.22229.
¹⁵ Défossez A, et al. (2023). Decoding speech perception from non-invasive brain recordings. Nature Machine Intelligence 5:1097–1107.
¹⁶ Benchetrit Y, et al. (2024). Brain decoding: toward real-time reconstruction of visual perception. ICLR 2024.
媒体与官方发布：
³ MIT Technology Review (2025-02-07). Meta has an AI for brain typing, but it's stuck in the lab.
⁴ TechCrunch (2017-04-19). Facebook is building brain-computer interfaces for typing and skin-hearing.
⁵ MIT Technology Review (2021-07-14). Facebook is ditching plans to make an interface that reads the brain.
⁷ TechCrunch (2019-09-23). Facebook buys startup building neural monitoring armband.
⁹ Meta Newsroom (2025-09). Meta Ray-Ban Display: AI glasses with an EMG wristband.
¹¹ King J-R. 个人主页 kingjr.github.io.
¹² Meta AI (2022-04-28). Studying the brain to build AI that processes language as people do.
¹⁴ Meta AI (2026-03-26). Introducing TRIBE v2.
（尾卡排版：按 ¹–¹⁶ 顺序合并排列，学术/媒体分层用小标记区分。）

## 发布元数据（2026-12-10）
- 小红书实采（搜「meta 脑机接口」）：联想词 meta脑机接口准确率 · 目前脑机接口的现状 · 脑机接口受试者体验；近两天头部帖全部是 UBM 新闻转述（最高 186 赞「通用脑模型-11万小时预训练」），没有按两条线梳理 Meta 历史的帖。数值为可见信号估计。
- 推荐发布标题：Meta脑机接口十年：从读脑打字到肌电手环
- 标签：#脑机接口 #Meta #人工智能 #神经科学 #脑电 #肌电手环 #DailyBCI
- 待用户确认：标题「十年」为约数（2017-04 至 2026-12 约 9.7 年）。

---

## UBM 深挖（2026-12-11 起）· 文献池

领域综述与定基调文献已入知识库（ai-neural-modeling / motor-bci），原文文本在 `fulltext/`：
- 定基调：Monaco/Brunton/Mineault 2026 J Neurosci；Serre & Pavlick 2025；The Transmitter 2026-11-11 报道
- 综述：Kuruppu 2026（EEG FM）；Gu 2026（泛化解码）；Zhou 2025；Yang 2026 v3；Thölke 2026（MEG 路线图）；Ghamizi 2026（脑影像 FM，NeuroImage）；Mineault 2024（NeuroAI for AI safety）
- 节点实证：NDT3（Ye 2025）；BrainWideBench（Andre 2026）；Jeon 2026 / Chen 2026 / Lee 2025（EEG FM 评测）
- 未读原文：Wang 2025 Nature（小鼠视皮层基础模型）
- 已读原文（2026-12-11 补）：NIH BRAIN 2.0 工作组报告（2019），`fulltext/nih-2019-brain-2-0-report.txt`

### 领域地图 · 大规模神经数据模型的两条线（已确认，2026-12-11）

**领域口径**：Zhou 2025 综述把脑基础模型（brain foundation model）的任务定义为解码或模拟脑活动（decode or simulate brain activity）；COSYNE 2025 相关研讨会列出的方向是编码、解码、细胞类型分类、活动预测。下面两条线按这个口径划分。

**第一层分类轴：信息流的方向。**

| 线 | 方向 | 第二层分类轴 | 分支 |
|---|---|---|---|
| **线 1 · 解码** | 神经活动 → 意图或状态 | 解码结果拿来做什么 | **控制**：驱动外部设备（脑机接口、手势与打字输入）<br>**判读**：给出状态或诊断（癫痫检测、睡眠分期、注意力监测） |
| **线 2 · 正向模型（forward model）** | 刺激 → 神经活动 | 用它认识大脑，还是改变大脑 | **认识**：检验假设、发现机制<br>**干预**：算出能产生目标效果的刺激，用于治疗设计（远期） |

**两条线共用的手段**：神经信号的自监督预训练（self-supervised pretraining）。用神经活动预测被遮住的神经活动（masked prediction），属于预训练手段，最终服务线 1；UBM 属于这一类。

**边界项**：
- **数字孪生（digital twin）**：指一种做法，两条线都会用到，因此不单列。
- **医疗 / 消费**：属于应用场景，不作分类轴。
- **线 2 · 干预分支的依据**：Mineault（J Neurosci 2026，p.5–6）提出，可微分的正向模型可以用梯度下降反推出有治疗效果的刺激；BRAIN 2.0 优先领域 4 的远景是「调节全脑活动，产生预期且可预测的结果」（p.5）。反对意见来自 Brunton 与 Krakauer：现有模型不含受体与离子通道这一层。
- **两条线的分布**：线 1 是 EEG 与脑机接口圈的主流；线 2 主要是学术神经科学在投入（The Transmitter 2026-11-11 报道 Stanford、Enigma 等项目）。

### 线 1 · 长期愿景（已确认，2026-12-11）

**一句话**：在目标人群中，解码出的功能长期稳定、足够丰富，同时校准与维护的负担可以承受。（这句是我根据下表三处来源归纳的。）

| 场景 | 来源 | 原文要点 |
|---|---|---|
| 医疗（植入） | **iBCI-CC**：植入式脑机接口协作社区，由麻省总医院系统（Mass General Brigham）召集，FDA 器械中心参与 | 让患有神经系统疾病的人借助植入式脑机接口改善生活，「让每位用户过上更充实、更独立的生活」 |
| 医疗（植入） | **Gu 2026**（npj 综述，p.1） | 临床可扩展的条件有三条：在目标人群和目标场景中功能持续有效；风险和成本可以接受；训练、重新校准、维护的负担可以承受 |
| 消费（非侵入） | **Kaifosh 2025**（Meta 的 Nature 论文，摘要与引言第一段） | 解码要满足三条：单位时间解码出的信息多；用户用自然动作就能输入，不需要手持中间设备；任何人戴上就能用，不必为个人重新训练模型（跨人泛化，out-of-the-box generalization across people） |

**旁注**：
- Kaifosh 原文写的是计算机输入要「富于表达、直观、通用」（expressive, intuitive and universal），三个词原文没有逐个定义。上表是按引言第一段的「便携性、通量、可及性」三项权衡改写成解码要求的，对应关系是我的理解。
- Kaifosh 记录的是手腕表面肌电（surface electromyography, sEMG），不是脑信号；它是企业论文。消费场景目前还没有找到第三方权威机构的长期表述。
- BRAIN 2.0（2019，p.5）在人类神经科学部分提出植入器件被证明有效之后的长期管理（long-term management）问题，与 Gu 2026 的维护负担一条同向。
- 「判读」分支（癫痫检测、睡眠分期等）的长期目标尚未专门检索权威表述。

### 线 1 · 愿景翻成技术语言（讨论中，2026-12-11；用户定六维度全保留）

- 愿景核心词：「有用的功能，持续地保持」（Gu 2026 摘要 sustained functional benefit；p.1 whether useful function can be sustained under specified conditions）。准确率是功能有用的前提，不算愿景（我的推导）。
- 技术语言：泛化（generalization），Gu 2026 p.1 分六维：跨时段 / 跨被试 / 跨任务 / 跨设备 / 跨中心 / 跨模态；一维的证据不能推到其他维。迁移（transfer，解码器固定）与适配（adaptation，用目标数据再调）要分开。
- 权威团队印证：跨时段 ← BrainGate 两篇（Pun 2024 Commun Biol；Wilson 2026 Nat BME「major barriers to clinically translating BCIs」）；跨被试 ← NDT3 p.7。其余四维暂无权威团队印证，保留待查。
- Gu 2026 团队：复旦大学生物医学工程学院，通讯陈杰；BCI 领域影响力待核。原文：`fulltext/pun-2024-braingate-mindful-instability.txt`、`fulltext/wilson-2025-hmm-unsupervised-recalibration.txt`。
- 本节已转为图卡稿：`output/2026-12-11-neural-data-models-two-lines/draft.md`
