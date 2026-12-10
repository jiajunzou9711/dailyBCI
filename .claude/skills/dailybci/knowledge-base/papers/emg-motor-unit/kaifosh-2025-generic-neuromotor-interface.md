---
title: "A generic non-invasive neuromotor interface for human-computer interaction"
authors: Kaifosh P, Reardon TR & CTRL-labs at Reality Labs
year: 2025
venue: Nature 645:702–711
url: https://doi.org/10.1038/s41586-025-09255-w
fulltext: fulltext/kaifosh-2025-generic-neuromotor-interface.txt
subfield: emg-motor-unit
tags: [sEMG, wristband, cross-participant-generalization, Meta-Reality-Labs, CTRL-labs, Neural-Band]
---

## 解决了什么问题
此前高带宽的神经/神经肌肉接口只在侵入式、且为单个用户定制解码器的条件下实现过（论文摘要原话）。这篇要回答：非侵入的手腕表面肌电（sEMG）能否训练出无需个人校准、直接用于新用户的通用解码模型。

## 核心方法
- 硬件：腕带 48 个电极针，组成 16 个双极通道，沿前臂近远轴排列；计算单元数字化后经蓝牙传输（Fig 1b）。
- 数据：自建大规模采集流程，按任务 162–6,627 名参与者（Extended Data Fig 3），会话之间摘下再戴上以覆盖佩戴位置变化。
- 三类任务：腕部动作控制光标、离散手势（捏、拇指点、拇指滑）、手指在桌面写字。用跨人数据训练通用模型，在未见过的被试上闭环测试。

## 关键数据
- 闭环中位数：连续导航 0.66 次目标获取/秒；离散手势 0.88 次检测/秒；手写 20.9 词/分钟（人类健康被试）。
- 手写模型做个人化微调后性能再提高 16%。
- 作者称这是首个跨人开箱即用、高带宽的神经运动接口（"to our knowledge"）。

## 为什么是 milestone
它是 Meta 消费输入线 2021 年放弃头戴光学脑打字、转向手腕肌电之后的正式成果，2025-09-30 以 Meta Neural Band 产品上市。在本库 emg-motor-unit 方向里，它接 [[farina-2017-manmachine-interface-motor-neurons]] 一类运动单元解码工作，把问题从单人分解推进到跨人通用模型。里程碑地位以正刊与产品化为依据，学界共识尚待时间检验。2026-12-10 期「Meta 十年脑机走了哪两条路」卡⑧引用。
