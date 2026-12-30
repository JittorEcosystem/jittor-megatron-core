# 验证记录

[中文](validation.md) · [English](validation.en.md)

[功能支持](support.md) · [验收标准](testing.md) · [官方来源](sources.md)

**已验证**指候选源码在所列配置下通过。小模型结果只覆盖标注的规模。**部分验证**表示仅覆盖部分流程，**仅主机验证**不计入设备通过。

[按设备查看全部任务](support.md) · [本轮新增实测](#workflow-runs)

查看[验收标准](testing.md)、[原始验收配置](../support/scope.json)与[已收录证据清单](../support/results.json)。

[直接查看候选源码的单测明细](#official-unit-modules)

<a id="workflow-runs"></a>
## 新增实测 · 2026-12-30

[运行记录与源码哈希](../support/evidence/official-workflows-20261230.json)。通过的配置均对照 PyTorch，Jittor 回退为零。下列误差为最大绝对误差。

<a id="run-E12"></a>
### [E12 · 多模态监督微调](#task-E12)

单卡小模型 Mistral/CLIP，使用合成输入和适配后的训练入口。投影层预热 2 步后恢复检查点，再微调 6 步。每步更新 12 个张量，重载 29 个张量后复测损失一致。

- **NVIDIA / CUDA** (319972) · 损失、梯度、权重误差分别为 0 / 5.96e-08 / 1.86e-09
- **Ascend** (23886) · 损失、梯度、权重误差分别为 9.54e-07 / 6.8e-07 / 1.3e-08

<a id="run-E13"></a>
### [E13 · 图像与视频文本生成](#task-E13)

小模型 Mistral/CLIP 使用随机权重。单帧和双帧合成输入各两条，逐个对照生成的词元和分数。使用本地层配置及输入或采样适配，未评估真实数据集精度。

- **NVIDIA / CUDA** (319972) · MCore · 16 个词元全部一致，输出分数误差 4.47e-08
- **Ascend** (23888) · MCore · 16 个词元全部一致，输出分数误差 4.17e-07
- **Ascend** (23891) · Legacy · 16 个词元全部一致，输出分数误差 4.17e-07

<a id="run-E03"></a>
### [E03 · GPT 动态批处理推理](#task-E03)

小模型 GPT 使用同一检查点，检查正序、反序、重复请求。昇腾两端均按请求用矩阵乘法和 softmax 替代 CUDA 专用注意力，并适配请求长度和缓存重排。

- **NVIDIA / CUDA** (320033) · 未通过。正序一致，反序时 Jittor 访问长度为 2 的维度上的索引 2。
- **Ascend** (23897) · 24 个词元全部一致，输出分数误差 0.000977

<a id="checkpoint-continuity"></a>
## 小模型检查点续训

[查看各入口回执摘要及候选源码哈希](../support/evidence/official-followup-20261229.json)

在每个框架内，分别比较连续训练 55 步与从第 50 步检查点恢复后再训练 5 步的结果。每轮 10 个入口的模型张量、优化器张量逐项相同，最后 5 步的损失在日志精度下一致。Jittor 回退为零。使用小模型和构造样本，未按原规模验收，也未逐项比较两个框架的全部训练状态。

| 设备 | 作业 | 每个框架的入口数 | 模型张量 | 优化器张量 |
|---|---|---:|---:|---:|
| NVIDIA / CUDA | 312100 | 10 | 471 | 1720 |
| NVIDIA / CUDA | 312121 | 10 | 471 | 1720 |
| Ascend | 23238, 23251 | 10 | 471 | 1720 |

昇腾 ICT 使用 23251 重跑的两端结果。另在八卡上检查 BERT 和 T5 的恢复状态，各框架 8 个进程全部一致。T5 的 Jittor 进程启用了 HCCL 确定性计算。

CUDA 两轮独立启动之间，Jittor Mamba 的末五步损失最大差为 0.000018。另在 RTX 4090 上为该形状固定一个 Triton 反向内核配置，三个独立进程的模型、优化器和日志损失在各框架内均可复现。

<a id="ascend-numerics"></a>
## 昇腾跨框架数值对照

- [GPT 四专家模型](#task-T002)在八卡上训练 50 步。保留 PyTorch 默认 AdamW 和范数计算，调整 Jittor 候选的 FP32 更新及范数归约顺序。两轮各有 19,660,800 条按进程统计的专家选择记录，差异由原先的 299,496 条降至零。训练和评估损失一致。第二轮逐步核对梯度、参数摘要各 400 份，并在第 1、2、3、5、50 步逐元素抽查。未逐步核对优化器内部状态。
- [RACE](#task-D03) 适配旧接口并启用确定性计算。两轮各用三个种子，每个种子训练 8 步。每轮的 432 份梯度、432 份更新后参数、24 条损失和 36 道合成题的选项分数均一致。未测真实语料准确率。

两项均使用构造输入和候选实现，Jittor 回退为零。另有 [U048](#unit-U048) 在两个框架上均未通过，涉及精确浮点断言和首步生成结束符。

<a id="short-training"></a>
## 候选源码短程训练

CUDA 和昇腾均在单卡上使用 FP16 小模型训练 2 步，再从检查点续训 1 步。下表列出续训后的损失和更新过的参数张量数。各次运行初始化不同，损失不能直接用于判断数值一致性。

短程记录单独统计。完整验收要求训练 50 步、续训 5 步并进行数值对照。

### CUDA

| 官方入口 | PyTorch 损失 | Jittor 损失 | 更新张量数（PyTorch / Jittor） |
|---|---:|---:|---:|
| [BERT 预训练](#task-T001) | 7.08231 | 7.0585 | 38 / 38 |
| [GPT 预训练](#task-T002) | 10.8567 | 10.8534 | 28 / 28 |
| [ICT 检索双编码器训练](#task-T003) | 1.81847 | 5.41134 | 57 / 57 |
| [Mamba 预训练](#task-T004) | 9.73637 | 9.76337 | 10 / 9 |
| [RETRO 检索增强预训练](#task-T005) | 7.04908 | 7.04937 | 114 / 114 |
| [T5 预训练](#task-T006) | 6.96087 | 6.98358 | 41 / 41 |
| [图像分类预训练](#task-T007) | 0.350562 | 0.613013 | 33 / 33 |
| [DINO 自监督训练](#task-T008) | 10.9872 | 10.7328 | 71 / 71 |
| [图像修复预训练](#task-T009) | 0.573393 | 0.579375 | 26 / 26 |
| [视觉语言模型预训练](#task-T010) | 9.71912 | 9.74962 | 37 / 37 |

### Ascend

| 官方入口 | PyTorch 损失 | Jittor 损失 | 更新张量数（PyTorch / Jittor） |
|---|---:|---:|---:|
| [BERT 预训练](#task-T001) | 7.06636 | 7.02786 | 38 / 38 |
| [GPT 预训练](#task-T002) | 10.8462 | 10.8543 | 28 / 28 |
| [ICT 检索双编码器训练](#task-T003) | 1.28877 | 0.692642 | 58 / 57 |
| [Mamba 预训练](#task-T004) | 9.71365 | 9.73168 | 10 / 9 |
| [RETRO 检索增强预训练](#task-T005) | 7.05023 | 7.04796 | 114 / 114 |
| [T5 预训练](#task-T006) | 6.99372 | 7.03216 | 41 / 41 |
| [图像分类预训练](#task-T007) | 0.844968 | 0.622227 | 33 / 33 |
| [DINO 自监督训练](#task-T008) | 11.1341 | 10.9898 | 71 / 71 |
| [图像修复预训练](#task-T009) | 0.69713 | 0.719046 | 26 / 26 |
| [视觉语言模型预训练](#task-T010) | 9.71518 | 9.73458 | 37 / 37 |

Mamba 行统计低精度模型参数的变化。另查优化器的 FP32 主参数，两种设备上两个框架均有 12 个张量更新。

[查看短程运行数据和回执摘要](../support/evidence/official-snapshots-20261223.json)

<a id="release-acceptance"></a>
## 固定版本验收

固定版本的单测套件和 10 个预训练入口尚未完成原规模验收。下表按候选源码的实际配置记录验证结果。

<a id="task-U-ALL"></a>
## U-ALL · 单测

[tests/unit_tests](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests)

全部 109 个模块的必测用例通过后，才计为套件通过。[查看候选源码逐文件结果](#official-unit-modules)。

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 部分验证<br>86/109 个文件 | 未验证 | 部分验证<br>81/109 个文件 |

<a id="task-T002"></a>
## T002 · GPT 预训练

[pretrain_gpt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_gpt.py)

[小模型续训对照](#checkpoint-continuity) · [早期短程训练](#short-training)

[昇腾八卡数值对照](#ascend-numerics)

原规模验收要求按官方配置训练 50 步，至少评估一次，保存检查点后用新进程续训 5 步。与原生 PyTorch 对照损失、参数更新及恢复结果。

[相关官方文件](sources.md#source-T002)

相关功能测试配置 · [gpt](sources.md#config-gpt) · [mixtral](sources.md#config-mixtral) · [moe](sources.md#config-moe)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 50+5 步续训 | 未验证 | 已验证<br>小模型 · 50+5 步续训 |

<a id="task-T001"></a>
## T001 · BERT 预训练

[pretrain_bert.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_bert.py)

[小模型续训对照](#checkpoint-continuity) · [早期短程训练](#short-training)

原规模验收要求按官方配置训练 50 步，至少评估一次，保存检查点后用新进程续训 5 步。与原生 PyTorch 对照损失、参数更新及恢复结果。

[相关官方文件](sources.md#source-T001)

相关功能测试配置 · [bert](sources.md#config-bert)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 50+5 步续训 | 未验证 | 已验证<br>小模型 · 50+5 步续训 |

<a id="task-T006"></a>
## T006 · T5 预训练

[pretrain_t5.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_t5.py)

[小模型续训对照](#checkpoint-continuity) · [早期短程训练](#short-training)

原规模验收要求按官方配置训练 50 步，至少评估一次，保存检查点后用新进程续训 5 步。与原生 PyTorch 对照损失、参数更新及恢复结果。

[相关官方文件](sources.md#source-T006)

相关功能测试配置 · [t5](sources.md#config-t5)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 50+5 步续训 | 未验证 | 已验证<br>小模型 · 50+5 步续训 |

<a id="task-T004"></a>
## T004 · Mamba 预训练

[pretrain_mamba.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_mamba.py)

[小模型续训对照](#checkpoint-continuity) · [早期短程训练](#short-training)

原规模验收要求按官方配置训练 50 步，至少评估一次，保存检查点后用新进程续训 5 步。与原生 PyTorch 对照损失、参数更新及恢复结果。

[相关官方文件](sources.md#source-T004)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 50+5 步续训 | 未验证 | 已验证<br>小模型 · 50+5 步续训 |

<a id="task-T005"></a>
## T005 · RETRO 检索增强预训练

[pretrain_retro.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_retro.py)

[小模型续训对照](#checkpoint-continuity) · [早期短程训练](#short-training)

原规模验收要求按官方配置训练 50 步，至少评估一次，保存检查点后用新进程续训 5 步。与原生 PyTorch 对照损失、参数更新及恢复结果。

[相关官方文件](sources.md#source-T005)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 50+5 步续训 | 未验证 | 已验证<br>小模型 · 50+5 步续训 |

<a id="task-T003"></a>
## T003 · ICT 检索双编码器训练

[pretrain_ict.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_ict.py)

[小模型续训对照](#checkpoint-continuity) · [早期短程训练](#short-training)

原规模验收要求按官方配置训练 50 步，至少评估一次，保存检查点后用新进程续训 5 步。与原生 PyTorch 对照损失、参数更新及恢复结果。

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 50+5 步续训 | 未验证 | 已验证<br>小模型 · 50+5 步续训 |

<a id="task-T010"></a>
## T010 · 视觉语言模型预训练

[pretrain_vlm.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vlm.py)

[小模型续训对照](#checkpoint-continuity) · [早期短程训练](#short-training)

原规模验收要求按官方配置训练 50 步，至少评估一次，保存检查点后用新进程续训 5 步。与原生 PyTorch 对照损失、参数更新及恢复结果。

相关功能测试配置 · [multimodal-llava](sources.md#config-multimodal-llava)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 50+5 步续训 | 未验证 | 已验证<br>小模型 · 50+5 步续训 |

<a id="task-T007"></a>
## T007 · 图像分类预训练

[pretrain_vision_classify.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_classify.py)

[小模型续训对照](#checkpoint-continuity) · [早期短程训练](#short-training)

原规模验收要求按官方配置训练 50 步，至少评估一次，保存检查点后用新进程续训 5 步。与原生 PyTorch 对照损失、参数更新及恢复结果。

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 50+5 步续训 | 未验证 | 已验证<br>小模型 · 50+5 步续训 |

<a id="task-T008"></a>
## T008 · DINO 自监督训练

[pretrain_vision_dino.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_dino.py)

[小模型续训对照](#checkpoint-continuity) · [早期短程训练](#short-training)

原规模验收要求按官方配置训练 50 步，至少评估一次，保存检查点后用新进程续训 5 步。与原生 PyTorch 对照损失、参数更新及恢复结果。

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 50+5 步续训 | 未验证 | 已验证<br>小模型 · 50+5 步续训 |

<a id="task-T009"></a>
## T009 · 图像修复预训练

[pretrain_vision_inpaint.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_inpaint.py)

[小模型续训对照](#checkpoint-continuity) · [早期短程训练](#short-training)

原规模验收要求按官方配置训练 50 步，至少评估一次，保存检查点后用新进程续训 5 步。与原生 PyTorch 对照损失、参数更新及恢复结果。

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 50+5 步续训 | 未验证 | 已验证<br>小模型 · 50+5 步续训 |

<a id="task-E01"></a>
## E01 · Megatron Core 基础训练循环

[examples/run_simple_mcore_train_loop.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/run_simple_mcore_train_loop.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型训练与检查点 (294159) / Ascend · 小模型训练与检查点

[相关官方文件](sources.md#source-E01)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型训练与检查点 | 未验证 | 已验证<br>小模型训练与检查点 |

<a id="task-E02"></a>
## E02 · GPT 静态批处理推理

[examples/inference/gpt/gpt_static_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_static_inference.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型生成 (299619) / Ascend · 小模型生成

[相关官方文件](sources.md#source-E02)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型生成 | 未验证 | 已验证<br>小模型生成 |

<a id="task-E03"></a>
## E03 · GPT 动态批处理推理

[examples/inference/gpt/gpt_dynamic_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference.py)

[实测结果与运行条件](#run-E03)

[相关官方文件](sources.md#source-E03)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 未通过<br>小模型 · 反序请求越界 | 未验证 | 已验证<br>小模型 · 替换注意力实现 |

<a id="task-E04"></a>
## E04 · 文本生成服务

[examples/inference/run_text_generation_server_345M.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/run_text_generation_server_345M.sh)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型 · 进程内请求 / Ascend · 小模型 · 进程内请求 (22832)

[相关官方文件](sources.md#source-E04)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 部分验证<br>小模型 · 进程内请求 | 未验证 | 部分验证<br>小模型 · 进程内请求 |

<a id="task-E05"></a>
## E05 · Llama 与 Mistral 文本生成

[examples/inference/llama_mistral/run_text_generation_llama3.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_llama3.sh)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型 · 仅离线 Llama (306738) / Ascend · 小模型 · 仅离线 Llama (22844)

[相关官方文件](sources.md#source-E05)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 部分验证<br>小模型 · 仅离线 Llama | 未验证 | 部分验证<br>小模型 · 仅离线 Llama |

<a id="task-E06"></a>
## E06 · T5 批量推理

[examples/inference/t5/simple_t5_batch_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/t5/simple_t5_batch_inference.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型生成 (299619) / Ascend · 小模型生成

[相关官方文件](sources.md#source-E06)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型生成 | 未验证 | 已验证<br>小模型生成 |

<a id="task-E07"></a>
## E07 · RETRO 数据预处理

[examples/retro/preprocess_data.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/retro/preprocess_data.sh)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型 · BERT 与 CPU FAISS (306864) / Ascend · 小模型 · BERT 与 CPU FAISS (22869)

[相关官方文件](sources.md#source-E07)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · BERT 与 CPU FAISS | 未验证 | 已验证<br>小模型 · BERT 与 CPU FAISS |

<a id="task-E08"></a>
## E08 · 多模态数据转换

[examples/multimodal/convert_llava_pretrain_to_wds.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/convert_llava_pretrain_to_wds.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 主机脚本 (300174) / Ascend · 主机脚本 (22392)

[相关官方文件](sources.md#source-E08)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 仅主机验证<br>主机脚本 | 未验证 | 仅主机验证<br>主机脚本 |

<a id="task-E09"></a>
## E09 · 多模态检查点合并

[examples/multimodal/combine_state_dicts.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/combine_state_dicts.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 主机脚本 (293741) / Ascend · 权重转换

[相关官方文件](sources.md#source-E09)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 仅主机验证<br>主机脚本 | 未验证 | 已验证<br>权重转换 |

<a id="task-E10"></a>
## E10 · 视觉编码器转换与校验

[examples/multimodal/model_converter/clip_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/clip_converter.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 权重转换 (306747) / Ascend · 权重转换 (22870)

[相关官方文件](sources.md#source-E10)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>权重转换 | 未验证 | 已验证<br>权重转换 |

<a id="task-E21"></a>
## E21 · 多模态流水线检查点转换

[examples/multimodal/nvlm/pp_checkpoint_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pp_checkpoint_converter.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 权重转换 (293841) / Ascend · 权重转换

[相关官方文件](sources.md#source-E21)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>权重转换 | 未验证 | 已验证<br>权重转换 |

<a id="task-E11"></a>
## E11 · 多模态预训练

[examples/multimodal/train.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/train.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型合成输入 (306891) / Ascend · 小模型合成输入 (23022)

[相关官方文件](sources.md#source-E11)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型合成输入 | 未验证 | 已验证<br>小模型合成输入 |

<a id="task-E12"></a>
## E12 · 多模态监督微调

[examples/multimodal/sft_mistral_clip.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/sft_mistral_clip.sh)

[实测结果与运行条件](#run-E12)

[相关官方文件](sources.md#source-E12)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 2 步预热 + 6 步微调 | 未验证 | 已验证<br>小模型 · 2 步预热 + 6 步微调 |

<a id="task-E13"></a>
## E13 · 图像与视频文本生成

[examples/multimodal/run_text_generation.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/run_text_generation.py)

[实测结果与运行条件](#run-E13)

[相关官方文件](sources.md#source-E13)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 单帧与双帧生成 | 未验证 | 已验证<br>小模型 · 单帧与双帧生成 |

<a id="task-E14"></a>
## E14 · 图像理解评测

[examples/multimodal/evaluation/evaluate_vqav2.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_vqav2.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 主机构造样本计分 / Ascend · 合成样本计分 (23141)

[相关官方文件](sources.md#source-E14)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 仅主机验证<br>主机构造样本计分 | 未验证 | 部分验证<br>合成样本计分 |

<a id="task-E15"></a>
## E15 · 视频理解评测

[examples/multimodal/evaluation/evaluate_video_mvbench.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_mvbench.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 主机构造样本计分 / Ascend · 合成样本计分 (23141)

[相关官方文件](sources.md#source-E15)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 仅主机验证<br>主机构造样本计分 | 未验证 | 部分验证<br>合成样本计分 |

<a id="task-E16"></a>
## E16 · GPT 知识蒸馏

[examples/export/knowledge_distillation/pretrain_gpt_modelopt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/knowledge_distillation/pretrain_gpt_modelopt.py)

目前仅收录官方入口及相关脚本，尚无独立设备验收记录。

[相关官方文件](sources.md#source-E16)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 未验证 | 未验证 | 未验证 |

<a id="task-E17"></a>
## E17 · ModelOpt 模型转换

[examples/post_training/modelopt/convert_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/convert_model.py)

目前仅收录官方入口及相关脚本，尚无独立设备验收记录。

[相关官方文件](sources.md#source-E17)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 未验证 | 未验证 | 未验证 |

<a id="task-E18"></a>
## E18 · ModelOpt 量化

[examples/post_training/modelopt/quantize.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/quantize.py)

目前仅收录官方入口及相关脚本，尚无独立设备验收记录。

[相关官方文件](sources.md#source-E18)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 未验证 | 未验证 | 未验证 |

<a id="task-E19"></a>
## E19 · ModelOpt 模型导出

[examples/post_training/modelopt/export.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/export.py)

目前仅收录官方入口及相关脚本，尚无独立设备验收记录。

[相关官方文件](sources.md#source-E19)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 未验证 | 未验证 | 未验证 |

<a id="task-E20"></a>
## E20 · TensorRT-LLM 模型导出

[examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py)

目前仅收录官方入口及相关脚本，尚无独立设备验收记录。

[相关官方文件](sources.md#source-E20)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 未验证 | 未验证 | 未验证 |

<a id="task-D01"></a>
## D01 · 零样本语言模型评测

[tasks/zeroshot_gpt/evaluate.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/evaluate.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型 · 小样本评估 (294192) / Ascend · 小模型 · 小样本评估

[相关官方文件](sources.md#source-D01)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 小样本评估 | 未验证 | 已验证<br>小模型 · 小样本评估 |

<a id="task-D02"></a>
## D02 · GLUE 文本分类微调

[tasks/glue/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/finetune.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型短程微调 (294022) / Ascend · 小模型短程微调

[相关官方文件](sources.md#source-D02)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型短程微调 | 未验证 | 已验证<br>小模型短程微调 |

<a id="task-D03"></a>
## D03 · RACE 阅读理解微调

[tasks/race/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/race/finetune.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型短程微调 (294027) / Ascend · 小模型 · 三组种子对照 (23461)

[昇腾三组种子数值对照](#ascend-numerics)

[相关官方文件](sources.md#source-D03)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型短程微调 | 未验证 | 已验证<br>小模型 · 三组种子对照 |

<a id="task-D04"></a>
## D04 · 开放域问答检索评测

[tasks/orqa/evaluate_orqa.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/evaluate_orqa.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型 · 检索与 CPU FAISS (306705) / Ascend · 小模型 · 检索与 CPU FAISS (22860)

[相关官方文件](sources.md#source-D04)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 检索与 CPU FAISS | 未验证 | 已验证<br>小模型 · 检索与 CPU FAISS |

<a id="task-D05"></a>
## D05 · 问答检索器监督微调

[tasks/orqa/supervised/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/finetune.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型短程微调 (306704) / Ascend · 小模型短程微调 (22856)

[相关官方文件](sources.md#source-D05)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型短程微调 | 未验证 | 已验证<br>小模型短程微调 |

<a id="task-D06"></a>
## D06 · 视觉分类微调

[tasks/vision/classification/classification.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/classification/classification.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型 · 批次回放对照 (300174) / Ascend · 小模型短程微调 (22391)

[相关官方文件](sources.md#source-D06)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 部分验证<br>小模型 · 批次回放对照 | 未验证 | 已验证<br>小模型短程微调 |

<a id="task-D07"></a>
## D07 · 语义分割微调

[tasks/vision/segmentation/finetune_segformer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/finetune_segformer.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型短程微调 (306680) / Ascend · 小模型短程微调 (22849)

[相关官方文件](sources.md#source-D07)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型短程微调 | 未验证 | 已验证<br>小模型短程微调 |

<a id="task-D08"></a>
## D08 · GPT 量化校准

[tasks/quantize/calibrate_gpt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/quantize/calibrate_gpt.py)

目前仅收录官方入口及相关脚本，尚无独立设备验收记录。

[相关官方文件](sources.md#source-D08)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 未验证 | 未验证 | 未验证 |

<a id="task-D12"></a>
## D12 · 分类器集成评测

[tasks/ensemble_classifier.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/ensemble_classifier.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 主机脚本 (293741) / Ascend · 主机脚本 (22373)

[相关官方文件](sources.md#source-D12)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 仅主机验证<br>主机脚本 | 未验证 | 仅主机验证<br>主机脚本 |

<a id="task-D09"></a>
## D09 · MSDP 提示生成与评测

[tasks/msdp/main.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/msdp/main.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 小模型 · 构造对话样本 (300160) / Ascend · 小模型 · 构造对话样本 (22392)

[相关官方文件](sources.md#source-D09)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 已验证<br>小模型 · 构造对话样本 | 未验证 | 已验证<br>小模型 · 构造对话样本 |

<a id="task-D10"></a>
## D10 · 语言模型去毒训练与生成

[examples/academic_paper_scripts/detxoify_lm/finetune_gpt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/finetune_gpt.py)

[候选记录](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · 离线小模型生成 (306753) / Ascend · 离线小模型生成 (22875)

[相关官方文件](sources.md#source-D10)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 部分验证<br>离线小模型生成 | 未验证 | 部分验证<br>离线小模型生成 |

<a id="task-D11"></a>
## D11 · SC21 论文性能实验

[examples/academic_paper_scripts/sc21/run_figure_11.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_11.sh)

[候选记录](../support/evidence/official-followup-20261229.json) · Ascend · 小模型 · 八卡续训 (23066)

[相关官方文件](sources.md#source-D11)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| 未验证 | 未验证 | 部分验证<br>小模型 · 八卡续训 |

<a id="official-unit-modules"></a>
## 候选源码单测明细

候选源码按官方文件统计。CUDA 已核对 86 个，昇腾已核对 81 个。标为待补或待核的文件仅来自[历史台账](../support/evidence/official-snapshots-20261223.json)，不计入已核对数。仅在主机执行的断言只覆盖主机行为。

昇腾已核对文件中，43 个与同设备的 torch_npu 逐进程核对用例及结果，36 个参照 PyTorch CUDA 用例，2 个参照 PyTorch CPU 主机端断言。见[首批记录](../support/evidence/official-ascend-modules-20261210.json)和[补充记录](../support/evidence/official-modules-20261223.json)。

候选版本包含兼容性修复，部分测试使用非融合层，不代表原生 Transformer Engine 内核覆盖。各条记录的 Jittor 回退数为零。U028 排除上游明确无效的组合，U064 核对预期异常。空占位只计收集数。

预计用例数按运行前的[参数展开规则](sources.md#expanded-items)计算。两个数分别对应置换融合参数有一个和两个选项的情形。

| 编号 | NVIDIA 单测文件 | 定义数 | 预计用例数 | CUDA 候选记录 | Ascend 候选记录 |
|---|---|---:|---:|---|---|
| <a id="unit-U001"></a>U001 | [data/test_bin_reader.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_bin_reader.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U002"></a>U002 | [data/test_builder.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_builder.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U003"></a>U003 | [data/test_gpt_dataset.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_gpt_dataset.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U004"></a>U004 | [data/test_multimodal_dataset.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_multimodal_dataset.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U005"></a>U005 | [data/test_preprocess_data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_preprocess_data.py) | 2 | 2 | 已验证 · 2 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 仅主机验证 · 2 个用例，1 个进程 · 参照 PyTorch CPU · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U006"></a>U006 | [data/test_preprocess_mmdata.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_preprocess_mmdata.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U007"></a>U007 | [dist_checkpointing/models/test_bert_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_bert_model.py) | 4 | 17 | 已验证 · 17 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 17 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U008"></a>U008 | [dist_checkpointing/models/test_gpt_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_gpt_model.py) | 4 | 19 | 已验证 · 19 个用例，8 个进程 · [记录](../support/evidence/official-followup-20261229.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 19 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U009"></a>U009 | [dist_checkpointing/models/test_mamba.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_mamba.py) | 1 | 11 | 已验证 · 11 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 11 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U010"></a>U010 | [dist_checkpointing/models/test_mlp_glu.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_mlp_glu.py) | 1 | 4 | 已验证 · 4 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 4 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U011"></a>U011 | [dist_checkpointing/models/test_moe_experts.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_moe_experts.py) | 4 | 58 | 未收录 | 未收录 |
| <a id="unit-U012"></a>U012 | [dist_checkpointing/models/test_t5_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_t5_model.py) | 3 | 11 | 已验证 · 11 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 11 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U013"></a>U013 | [dist_checkpointing/test_async_save.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_async_save.py) | 2 | 4 | 已验证 · 4 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 4 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U014"></a>U014 | [dist_checkpointing/test_flattened_resharding.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_flattened_resharding.py) | 4 | 11 | 已验证 · 11 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 11 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U015"></a>U015 | [dist_checkpointing/test_fp8.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_fp8.py) | 2 | 9 | 未收录 | 未收录 |
| <a id="unit-U016"></a>U016 | [dist_checkpointing/test_fully_parallel.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_fully_parallel.py) | 5 | 8 | 未收录 | 未收录 |
| <a id="unit-U017"></a>U017 | [dist_checkpointing/test_global_metadata_reuse.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_global_metadata_reuse.py) | 2 | 2 | 已验证 · 2 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 2 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U018"></a>U018 | [dist_checkpointing/test_local.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_local.py) | 5 | 36 | 已验证 · 36 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 36 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U019"></a>U019 | [dist_checkpointing/test_mapping.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_mapping.py) | 7 | 7 | 已验证 · 7 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 7 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U020"></a>U020 | [dist_checkpointing/test_nonpersistent.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_nonpersistent.py) | 2 | 2 | 已验证 · 2 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 2 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U021"></a>U021 | [dist_checkpointing/test_optimizer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_optimizer.py) | 6 | 41 | [分组 13+12+16，整文件超时](../support/evidence/official-followup-20261229.json) | 已验证 · 41 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U022"></a>U022 | [dist_checkpointing/test_replication.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_replication.py) | 2 | 18 | 已验证 · 18 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 18 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U023"></a>U023 | [dist_checkpointing/test_serialization.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_serialization.py) | 15 | 19 | 已验证 · 19 个用例，8 个进程 · [记录](../support/evidence/official-followup-20261229.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 19 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U024"></a>U024 | [dist_checkpointing/test_torch_dist.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_torch_dist.py) | 2 | 2 | 已验证 · 2 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 2 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U025"></a>U025 | [distributed/test_finalize_model_grads.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/distributed/test_finalize_model_grads.py) | 1 | 2 | 已验证 · 2 个用例，2 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 2 个用例，2 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U026"></a>U026 | [distributed/test_grad_reduce_for_replicated_embedder.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/distributed/test_grad_reduce_for_replicated_embedder.py) | 1 | 1 | 已验证 · 1 个用例，8 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，8 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U027"></a>U027 | [distributed/test_grad_sync_with_expert_parallel.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/distributed/test_grad_sync_with_expert_parallel.py) | 1 | 32 | 已验证 · 32 个用例，4 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 32 个用例，4 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U028"></a>U028 | [distributed/test_param_and_grad_buffer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/distributed/test_param_and_grad_buffer.py) | 2 | 72 | 已验证 · 72 个用例，2 个进程 · 68 个适用用例通过，4 个无效组合 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 72 个用例，2 个进程 · 参照 PyTorch CUDA · 68 个适用用例通过，4 个无效组合 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U029"></a>U029 | [distributed/test_torch_fully_sharded_parallel.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/distributed/test_torch_fully_sharded_parallel.py) | 2 | 2 | 已验证 · 2 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 2 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U030"></a>U030 | [export/trtllm/test_distributed_fp8.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_distributed_fp8.py) | 1 | 1 | 未收录 | 未收录 |
| <a id="unit-U031"></a>U031 | [export/trtllm/test_single_device_fp8.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_single_device_fp8.py) | 1 | 1 | 未收录 | 未收录 |
| <a id="unit-U032"></a>U032 | [export/trtllm/test_trtllm_distributed_gpu_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_trtllm_distributed_gpu_converter.py) | 1 | 1 | 已验证 · 1 个用例，2 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 1 个用例，2 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U033"></a>U033 | [export/trtllm/test_trtllm_helper.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_trtllm_helper.py) | 1 | 1 | 未收录 | 未收录 |
| <a id="unit-U034"></a>U034 | [export/trtllm/test_trtllm_layers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_trtllm_layers.py) | 4 | 4 | 已验证 · 4 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 4 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U035"></a>U035 | [export/trtllm/test_trtllm_single_device_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_trtllm_single_device_converter.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U036"></a>U036 | [fusions/test_swiglu_fusion.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/fusions/test_swiglu_fusion.py) | 1 | 2 | 已验证 · 2 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 2 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U037"></a>U037 | [fusions/test_torch_softmax.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/fusions/test_torch_softmax.py) | 3 | 3 | 已验证 · 3 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 3 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U038"></a>U038 | [inference/engines/test_dynamic_engine.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/engines/test_dynamic_engine.py) | 7 | 7 | 未收录 | 未收录 |
| <a id="unit-U039"></a>U039 | [inference/engines/test_static_engine.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/engines/test_static_engine.py) | 2 | 6 | 已验证 · 6 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 6 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U040"></a>U040 | [inference/model_inference_wrappers/gpt/test_gpt_inference_wrapper.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/model_inference_wrappers/gpt/test_gpt_inference_wrapper.py) | 3 | 6 | 已验证 · 6 个用例，4 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 6 个用例，4 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U041"></a>U041 | [inference/model_inference_wrappers/t5/test_t5_inference_wrapper.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/model_inference_wrappers/t5/test_t5_inference_wrapper.py) | 1 | 1 | 已验证 · 1 个用例，4 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 1 个用例，4 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U042"></a>U042 | [inference/model_inference_wrappers/test_model_inference_wrapper_config.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/model_inference_wrappers/test_model_inference_wrapper_config.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U043"></a>U043 | [inference/test_common_inference_params.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/test_common_inference_params.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U044"></a>U044 | [inference/test_flash_decode.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/test_flash_decode.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U045"></a>U045 | [inference/test_inference_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/test_inference_utils.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U046"></a>U046 | [inference/test_scheduler.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/test_scheduler.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U047"></a>U047 | [inference/text_generation_controllers/test_encoder_decoder_text_generation_controller.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/text_generation_controllers/test_encoder_decoder_text_generation_controller.py) | 1 | 1 | 已验证 · 1 个用例，4 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 1 个用例，4 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U048"></a>U048 | [inference/text_generation_controllers/test_simple_text_generation_controller.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/text_generation_controllers/test_simple_text_generation_controller.py) | 4 | 6 | 已验证 · 6 个用例，4 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | [两框架各 3/6 通过](../support/evidence/official-followup-20261229.json) |
| <a id="unit-U049"></a>U049 | [inference/text_generation_controllers/test_vlm_text_generation_controller.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/text_generation_controllers/test_vlm_text_generation_controller.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 1 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U050"></a>U050 | [models/test_base_embedding.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_base_embedding.py) | 4 | 4 | 已验证 · 4 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 未收录 |
| <a id="unit-U051"></a>U051 | [models/test_bert_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_bert_model.py) | 10 | 10 | 未收录 | 未收录 |
| <a id="unit-U052"></a>U052 | [models/test_clip_vit_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_clip_vit_model.py) | 5 | 8 | 已验证 · 8 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 8 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U053"></a>U053 | [models/test_gpt_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_gpt_model.py) | 4 | 4 | 已验证 · 4 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 4 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U054"></a>U054 | [models/test_heterogeneous_gpt_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_heterogeneous_gpt_model.py) | 2 | 20 | 已验证 · 20 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 20 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U055"></a>U055 | [models/test_llava_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_llava_model.py) | 13 | 25 | 已验证 · 25 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 25 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U056"></a>U056 | [models/test_mamba_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_mamba_model.py) | 6 | 6 | 已验证 · 6 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 6 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U057"></a>U057 | [models/test_multimodal_projector.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_multimodal_projector.py) | 3 | 3 | 已验证 · 3 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 3 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U058"></a>U058 | [models/test_radio_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_radio_model.py) | 4 | 4 | 已验证 · 4 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 4 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U059"></a>U059 | [models/test_t5_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_t5_model.py) | 14 | 14 | 已验证 · 14 个用例，8 个进程 · 含 4 个空占位 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 14 个用例，8 个进程 · 参照 torch_npu · 含 4 个空占位 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U060"></a>U060 | [pipeline_parallel/test_helpers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/pipeline_parallel/test_helpers.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U061"></a>U061 | [pipeline_parallel/test_schedules.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/pipeline_parallel/test_schedules.py) | 6 | 6 | 已验证 · 6 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 6 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U062"></a>U062 | [post_training/test_modelopt_module_spec.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/post_training/test_modelopt_module_spec.py) | 4 | 10 | 未收录 | 未收录 |
| <a id="unit-U063"></a>U063 | [ssm/test_mamba_block.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/ssm/test_mamba_block.py) | 3 | 3 | 已验证 · 3 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 3 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U064"></a>U064 | [ssm/test_mamba_hybrid_layer_allocation.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/ssm/test_mamba_hybrid_layer_allocation.py) | 3 | 3 | 已验证 · 3 个用例，1 个进程 · 含 2 个符合预期的异常 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 仅主机验证 · 3 个用例，1 个进程 · 参照 PyTorch CPU · 含 2 个符合预期的异常 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U065"></a>U065 | [ssm/test_mamba_layer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/ssm/test_mamba_layer.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 1 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U066"></a>U066 | [ssm/test_mamba_mixer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/ssm/test_mamba_mixer.py) | 1 | 2 | 已验证 · 2 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 2 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U067"></a>U067 | [tensor_parallel/test_cross_entropy.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_cross_entropy.py) | 1 | 1 | 已验证 · 1 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 1 个用例，8 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U068"></a>U068 | [tensor_parallel/test_data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_data.py) | 1 | 1 | 已验证 · 1 个用例，8 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，8 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U069"></a>U069 | [tensor_parallel/test_initialization.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_initialization.py) | 5 | 5 | 已验证 · 5 个用例，4 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 5 个用例，4 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U070"></a>U070 | [tensor_parallel/test_layers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_layers.py) | 1 | 2 | 已验证 · 2 个用例，8 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 2 个用例，8 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U071"></a>U071 | [tensor_parallel/test_mappings.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_mappings.py) | 7 | 7 | 已验证 · 7 个用例，8 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 7 个用例，8 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U072"></a>U072 | [tensor_parallel/test_random.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_random.py) | 4 | 4 | 已验证 · 4 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 4 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U073"></a>U073 | [tensor_parallel/test_tensor_parallel_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_tensor_parallel_utils.py) | 4 | 4 | 已验证 · 4 个用例，8 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 4 个用例，8 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U074"></a>U074 | [test_basic.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_basic.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U075"></a>U075 | [test_checkpointing.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_checkpointing.py) | 3 | 4 | 已验证 · 4 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 4 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U076"></a>U076 | [test_imports.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_imports.py) | 1 | 1 | 已验证 · 1 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 1 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U077"></a>U077 | [test_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_inference.py) | 1 | 7 | 已验证 · 7 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 7 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U078"></a>U078 | [test_local_multi_tensor_fns.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_local_multi_tensor_fns.py) | 2 | 2 | 已验证 · 2 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 未收录 |
| <a id="unit-U079"></a>U079 | [test_model_configs.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_model_configs.py) | 1 | 579 | 未收录 | 未收录 |
| <a id="unit-U080"></a>U080 | [test_num_microbatches_calculator.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_num_microbatches_calculator.py) | 14 | 14 | 已验证 · 14 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 14 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U081"></a>U081 | [test_optimizer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_optimizer.py) | 3 | 6 | 未收录 | 未收录 |
| <a id="unit-U082"></a>U082 | [test_optimizer_cpu_offloading.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_optimizer_cpu_offloading.py) | 1 | 48 | 已验证 · 48 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 48 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U083"></a>U083 | [test_optimizer_param_scheduler.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_optimizer_param_scheduler.py) | 9 | 9 | 已验证 · 9 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 9 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U084"></a>U084 | [test_parallel_state.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_parallel_state.py) | 20 | 83 | 运行超时 | 已验证 · 83 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U085"></a>U085 | [test_process_groups_config.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_process_groups_config.py) | 3 | 3 | 已验证 · 3 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 3 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U086"></a>U086 | [test_tokenizer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_tokenizer.py) | 4 | 8 | 未收录 | 未收录 |
| <a id="unit-U087"></a>U087 | [test_training.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_training.py) | 2 | 2 | 已验证 · 2 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 2 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U088"></a>U088 | [test_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_utils.py) | 14 | 15 | 已验证 · 15 个用例，2 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 15 个用例，2 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U089"></a>U089 | [transformer/moe/test_a2a_token_dispatcher.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_a2a_token_dispatcher.py) | 5 | 17 / 29 | 运行超时 | 已验证 · 17 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U090"></a>U090 | [transformer/moe/test_aux_loss.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_aux_loss.py) | 3 | 15 | 已验证 · 15 个用例，8 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 15 个用例，8 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U091"></a>U091 | [transformer/moe/test_grouped_mlp.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_grouped_mlp.py) | 8 | 8 | 未收录 | 未收录 |
| <a id="unit-U092"></a>U092 | [transformer/moe/test_moe_layer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_moe_layer.py) | 4 | 27 | 未收录 | 未收录 |
| <a id="unit-U093"></a>U093 | [transformer/moe/test_moe_layer_discrepancy.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_moe_layer_discrepancy.py) | 3 | 32 | 已验证 · 32 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 未收录 |
| <a id="unit-U094"></a>U094 | [transformer/moe/test_routers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_routers.py) | 7 | 17 | 已验证 · 17 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 未收录 |
| <a id="unit-U095"></a>U095 | [transformer/moe/test_sequential_mlp.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_sequential_mlp.py) | 6 | 6 | 未收录 | 未收录 |
| <a id="unit-U096"></a>U096 | [transformer/moe/test_shared_experts.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_shared_experts.py) | 2 | 2 | 已验证 · 2 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 未收录 |
| <a id="unit-U097"></a>U097 | [transformer/moe/test_token_dispatcher.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_token_dispatcher.py) | 4 | 14 / 28 | 未收录 | 未收录 |
| <a id="unit-U098"></a>U098 | [transformer/moe/test_upcycling.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_upcycling.py) | 1 | 1 | 已验证 · 1 个用例，2 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 1 个用例，2 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U099"></a>U099 | [transformer/test_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_attention.py) | 5 | 5 | 已验证 · 5 个用例，1 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 5 个用例，1 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U100"></a>U100 | [transformer/test_mlp.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_mlp.py) | 2 | 2 | 已验证 · 2 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 未收录 |
| <a id="unit-U101"></a>U101 | [transformer/test_module.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_module.py) | 3 | 3 | 已验证 · 3 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 3 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-ascend-modules-20261210.json) · [源码清单](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U102"></a>U102 | [transformer/test_multi_latent_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_multi_latent_attention.py) | 8 | 14 | 未收录 | 未收录 |
| <a id="unit-U103"></a>U103 | [transformer/test_multi_token_prediction.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_multi_token_prediction.py) | 7 | 15 | 未收录 | 未收录 |
| <a id="unit-U104"></a>U104 | [transformer/test_relative_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_relative_attention.py) | 2 | 2 | 已验证 · 2 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 已验证 · 2 个用例，1 个进程 · 参照 PyTorch CUDA · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U105"></a>U105 | [transformer/test_retro_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_retro_attention.py) | 3 | 3 | 已验证 · 3 个用例，1 个进程 · 含 1 个空占位 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 3 个用例，1 个进程 · 参照 torch_npu · 含 1 个空占位 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U106"></a>U106 | [transformer/test_rope.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_rope.py) | 5 | 5 | 已验证 · 5 个用例，1 个进程 · [记录](../support/evidence/official-cuda-modules-20261210.json) · [源码清单](../support/candidates/official-cuda-source-20261210.json) | 未收录 |
| <a id="unit-U107"></a>U107 | [transformer/test_spec_customization.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_spec_customization.py) | 5 | 5 | 未收录 | 未收录 |
| <a id="unit-U108"></a>U108 | [transformer/test_transformer_block.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_transformer_block.py) | 7 | 23 | 未收录 | 未收录 |
| <a id="unit-U109"></a>U109 | [transformer/test_transformer_layer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_transformer_layer.py) | 4 | 11 | 已验证 · 11 个用例，8 个进程 · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) | 已验证 · 11 个用例，8 个进程 · 参照 torch_npu · [记录](../support/evidence/official-modules-20261223.json) · [源码清单](../support/candidates/official-sources-20261223.json) |
