---
title: "Long-term unsupervised recalibration of cursor-based intracortical brain–computer interfaces using a hidden Markov model"
authors: Wilson GH, et al.
year: 2025
venue: Nature Biomedical Engineering（期刊页 citation_publication_date 2026/07）
url: https://doi.org/10.1038/s41551-025-01536-z
fulltext: fulltext/wilson-2025-hmm-unsupervised-recalibration.txt
subfield: motor-bci
tags: [intracortical, recalibration, unsupervised, hidden-Markov-model, target-inference, long-term]
---

## 解决了什么问题
皮层内脑机接口因神经活动随时间变化需要频繁重校准，校准期间用户无法使用设备。

## 核心方法
用隐马尔可夫模型推断用户在使用中正朝哪个目标移动，再用推断出的目标重训解码器，实现无监督适应；与分布对齐类方法对比。

## 关键数据
- 两个月大规模闭环仿真、一名人类用户一个月闭环中，优于分布对齐方法（摘要）
- 跨五年的离线皮层内数据：目标推断类方法看来能长期无监督重校准，分布匹配方法看来会累积误差（摘要）
- 离线验证了居家自由使用电脑的数据（摘要）

## 为什么入库
「跨时段持续」这一维度的方法侧证据：利用任务结构做无监督重校准。原文全文为网页抽取，无页码。
