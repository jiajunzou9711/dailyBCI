---
title: "Universal Brain Model: a unified architecture to scale with human brain activity"
authors: Banville H, d'Ascoli S, Dahan S, Gadonneix J, et al., King J-R
year: 2026
venue: Meta FAIR 技术报告（2026-12-09）
url: https://github.com/facebookresearch/universal-brain
fulltext: fulltext/banville-2026-universal-brain-model.txt
subfield: ai-neural-modeling
tags: [foundation-model, multimodal, EEG, MEG, iEEG, fMRI, fNIRS, NeuralBench, Meta-FAIR]
---

## 解决了什么问题
人脑记录设备多样，临床与认知神经科学因此分散成各自的数据集与模型。UBM 尝试用一个架构统一五类人脑记录：EEG、MEG、iEEG、fMRI、fNIRS。

## 核心方法
- 单一架构，结合自监督与监督学习预训练；预训练数据 113.1k 小时、526 项研究、38.1k 名被试（正文 p.3；摘要写作 >100,000 小时、>35,000 人）。
- 预训练目标中加入刺激预测（编码方向），对解码平均只提高 1.6 分（附录 A.4）。
- 同时把评测基准 NeuralBench 扩展到五类设备、74 个认知/生理/临床任务，与 60 个基础模型和任务专用模型比较。

## 关键数据
- 每类设备上综合得分第一；在 73% 的任务-设备组合中进前三（摘要）。
- Brain2Qwerty 数据集（MEG 打字）上字符准确率中位数 0.71 vs Brain2Qwerty v1 0.63，23 名测试被试（Fig 5b，p.9）。
- 性能随模型规模和预训练计算量在五类设备上都持续提高（摘要）。
- 开源训练代码、较小版本权重与 NeuralBench。

## 为什么是 milestone
作者称其为首个统一五大人脑记录模态的基础模型（未经同行评审的自述，「首个」待核）。它是 FAIR Brain & AI 解码线从专用模型（[[defossez-2023-meta-meg-speech]]、[[brain2qwerty-2026-meg-typing-decoding]]）走到通用预训练模型的节点，入库作为多模态脑信号基础模型的对照基准；里程碑地位待独立复现与后续引用检验。2026-12-10 期引用，方法细节留待下期。
