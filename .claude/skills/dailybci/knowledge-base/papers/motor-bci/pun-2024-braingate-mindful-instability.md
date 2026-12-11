---
title: "Measuring instability in chronic human intracortical neural recordings towards stable, long-term brain-computer interfaces"
authors: Pun TK, et al. (BrainGate)
year: 2024
venue: Communications Biology 7:1363
url: https://doi.org/10.1038/s42003-024-06784-4
fulltext: fulltext/pun-2024-braingate-mindful-instability.txt
subfield: motor-bci
tags: [intracortical, Utah-array, nonstationarity, decoder-stability, KL-divergence, unsupervised-monitoring]
---

## 解决了什么问题
皮层内脑机接口的解码性能会随神经记录的不稳定而下降，但实际使用中往往拿不到用户意图的标签，无法直接计算解码误差来判断何时该重校准。

## 核心方法
两名 BrainGate2 四肢瘫痪参与者（T11、T5；各两块 96 通道微电极阵列，植入优势侧中央前回手/臂区），用**固定解码器**控制光标，分别跨 142 天与 28 天。MINDFUL 用 KL 散度比较当前神经特征分布与参考分布（解码器部署首日、角度误差 < 4° 的时间窗），只依赖神经数据、不需要意图标签。

## 关键数据
- KL 散度与闭环光标性能相关：Pearson r = 0.93（T11）与 0.72（T5）（摘要）
- Fig. 1c：T11 固定解码器 142 天里中位角度误差逐步升高，末次 session 轨迹明显杂乱

## 为什么入库
给「解码功能能否持续」提供了人体长期、固定解码器的直接证据，并给出无标签监测不稳定的指标。2026-12-11 两条线那期卡 8 用其 Fig. 1c。
