---
title: "A Generalist Intracortical Motor Decoder (NDT3)"
authors: Ye J, Rizzoglio F, …, Miller LE, Collinger JL, Gaunt RA, et al. (CMU / U Pittsburgh / Northwestern)
year: 2025
venue: NeurIPS 2025; bioRxiv 10.1101/2025.02.02.634313
url: https://www.biorxiv.org/content/10.1101/2025.02.02.634313
fulltext: fulltext/ye-2025-ndt3-generalist-intracortical-decoder.txt
subfield: motor-bci
tags: [foundation-model, intracortical, spikes, autoregressive-transformer, scaling, cross-subject]
---

## 核心
在 2000 小时皮层内动作电位群体活动（配运动协变量，30 多只猴子与人类）上预训练自回归 Transformer；8 个下游解码任务都受益，并能应对多种神经分布偏移（摘要）。

## 关键结论
扩大自回归 Transformer 规模，看来解决不了神经数据集中传感器差异与输出动作刻板化带来的限制（摘要）；跨被试迁移的上限低。

## 为什么入库
皮层内脑机接口团队（Collinger/Gaunt）对「scaling 能否解决解码泛化」的实测答案，是解码线的反面证据节点。
