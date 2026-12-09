# 功能与芯片支持

当前版本锁状态与候选模型证据分别列出，具体配置和源码范围见验证页。

## 官方任务

| Task | CUDA | ROCm | Ascend |
| --- | --- | --- | --- |
| 官方单测套件 | [未验证](validation.md#task-U-ALL) | [未验证](validation.md#task-U-ALL) | [未验证](validation.md#task-U-ALL) |
| BERT 官方预训练入口 | [未验证](validation.md#task-T001) | [未验证](validation.md#task-T001) | [未验证](validation.md#task-T001) |
| GPT 官方预训练入口 | [未验证](validation.md#task-T002) | [未验证](validation.md#task-T002) | [未验证](validation.md#task-T002) |
| ICT 检索双编码器官方训练入口 | [未验证](validation.md#task-T003) | [未验证](validation.md#task-T003) | [未验证](validation.md#task-T003) |
| Mamba 官方预训练入口 | [未验证](validation.md#task-T004) | [未验证](validation.md#task-T004) | [未验证](validation.md#task-T004) |
| RETRO 检索增强官方训练入口 | [未验证](validation.md#task-T005) | [未验证](validation.md#task-T005) | [未验证](validation.md#task-T005) |
| T5 官方预训练入口 | [未验证](validation.md#task-T006) | [未验证](validation.md#task-T006) | [未验证](validation.md#task-T006) |
| 视觉分类官方训练入口 | [未验证](validation.md#task-T007) | [未验证](validation.md#task-T007) | [未验证](validation.md#task-T007) |
| DINO 官方训练入口 | [未验证](validation.md#task-T008) | [未验证](validation.md#task-T008) | [未验证](validation.md#task-T008) |
| 视觉修复官方训练入口 | [未验证](validation.md#task-T009) | [未验证](validation.md#task-T009) | [未验证](validation.md#task-T009) |
| 视觉语言官方预训练入口 | [未验证](validation.md#task-T010) | [未验证](validation.md#task-T010) | [未验证](validation.md#task-T010) |

## Core API 模型契约——自建验收配方

候选版本已完成 CUDA8/19、Ascend8/19。以下模型配方独立于官方训练入口验收。

| Task | CUDA | ROCm | Ascend |
| --- | --- | --- | --- |
| MLP 精确 GELU：单卡 FP32 训练与恢复 | [候选完整验证](validation.md#task-M001) | [未验证](validation.md#task-M001) | [候选完整验证](validation.md#task-M001) |
| MLP tanh GELU：单卡 FP32 训练与恢复 | [候选完整验证](validation.md#task-M002) | [未验证](validation.md#task-M002) | [候选完整验证](validation.md#task-M002) |
| GPT LayerNorm：单卡 FP32 训练与恢复 | [候选完整验证](validation.md#task-M003) | [未验证](validation.md#task-M003) | [候选完整验证](validation.md#task-M003) |
| GPT LayerNorm：双卡 TP=2 训练与恢复 | [候选完整验证](validation.md#task-M004) | [未验证](validation.md#task-M004) | [候选完整验证](validation.md#task-M004) |
| GPT 双卡：full/uniform 激活重计算 | [候选完整验证](validation.md#task-M005) | [未验证](validation.md#task-M005) | [候选完整验证](validation.md#task-M005) |
| GPT 双卡：full/block 激活重计算 | [候选完整验证](validation.md#task-M006) | [未验证](validation.md#task-M006) | [候选完整验证](validation.md#task-M006) |
| GPT 双卡：selective/core_attn 重计算 | [候选完整验证](validation.md#task-M007) | [未验证](validation.md#task-M007) | [候选完整验证](validation.md#task-M007) |
| GPT 双卡：保存激活分片并重计算 | [候选完整验证](validation.md#task-M008) | [未验证](validation.md#task-M008) | [候选完整验证](validation.md#task-M008) |
