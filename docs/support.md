# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

[验收标准](testing.md) · [验证记录](validation.md) · [官方来源](sources.md)

[Megatron Core 0.12.1](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17)。点击任务名查看 NVIDIA 原始代码，点击芯片状态查看验证范围。

**已验证**指候选源码在所列配置下通过。小模型结果只覆盖标注的规模。**部分验证**表示仅覆盖部分流程，**仅主机验证**不计入设备通过。

[固定版本验收状态](validation.md#release-acceptance)单独列出。

[109 个单测文件](sources.md)共定义 402 个测试函数和方法，含 8 个空占位。另有 [193 份功能测试配置](sources.md#functional-configs)，其中 144 份在公开测试计划中直接列名。

[查看参数展开后的用例数及计算方法](sources.md#expanded-items)

<a id="candidate-progress"></a>
## 候选源码验证进度

截至 2026-12-30，下表按实测配置统计。单测文件数单独列出。

| 设备 | 单测文件已核对 | 小模型预训练已验证 | 示例已验证 | 示例部分验证 | 仅主机验证 | 示例未通过 | 示例未验证 |
|---|---:|---:|---:|---:|---:|---:|---:|
| CUDA | [86/109](validation.md#official-unit-modules) | 10/10 | 16/33 | 4 | 5 | 1 | 7 |
| Ascend | [81/109](validation.md#official-unit-modules) | 10/10 | 19/33 | 6 | 2 | 0 | 6 |

CUDA [U021](validation.md#unit-U021) 分三组跑完 41 个用例，未计入整文件数。昇腾已核对文件中有 2 个只含主机断言。

两端各 10 个预训练入口均完成[小模型续训对照](validation.md#checkpoint-continuity)。另见[昇腾 GPT 与 RACE 数值对照](validation.md#ascend-numerics)和[早期短程记录](validation.md#short-training)。

## 单测与官方预训练入口

原验收清单共 11 项，单测按一个套件统计，另有 10 个预训练入口。

| 任务 | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [单测](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests) | [部分验证](validation.md#task-U-ALL)<br>86/109 个文件 | [未验证](validation.md#task-U-ALL) | [部分验证](validation.md#task-U-ALL)<br>81/109 个文件 |
| [GPT 预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_gpt.py) | [已验证](validation.md#task-T002)<br>小模型 · 50+5 步续训 | [未验证](validation.md#task-T002) | [已验证](validation.md#task-T002)<br>小模型 · 50+5 步续训 |
| [BERT 预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_bert.py) | [已验证](validation.md#task-T001)<br>小模型 · 50+5 步续训 | [未验证](validation.md#task-T001) | [已验证](validation.md#task-T001)<br>小模型 · 50+5 步续训 |
| [T5 预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_t5.py) | [已验证](validation.md#task-T006)<br>小模型 · 50+5 步续训 | [未验证](validation.md#task-T006) | [已验证](validation.md#task-T006)<br>小模型 · 50+5 步续训 |
| [Mamba 预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_mamba.py) | [已验证](validation.md#task-T004)<br>小模型 · 50+5 步续训 | [未验证](validation.md#task-T004) | [已验证](validation.md#task-T004)<br>小模型 · 50+5 步续训 |
| [RETRO 检索增强预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_retro.py) | [已验证](validation.md#task-T005)<br>小模型 · 50+5 步续训 | [未验证](validation.md#task-T005) | [已验证](validation.md#task-T005)<br>小模型 · 50+5 步续训 |
| [ICT 检索双编码器训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_ict.py) | [已验证](validation.md#task-T003)<br>小模型 · 50+5 步续训 | [未验证](validation.md#task-T003) | [已验证](validation.md#task-T003)<br>小模型 · 50+5 步续训 |
| [视觉语言模型预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vlm.py) | [已验证](validation.md#task-T010)<br>小模型 · 50+5 步续训 | [未验证](validation.md#task-T010) | [已验证](validation.md#task-T010)<br>小模型 · 50+5 步续训 |
| [图像分类预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_classify.py) | [已验证](validation.md#task-T007)<br>小模型 · 50+5 步续训 | [未验证](validation.md#task-T007) | [已验证](validation.md#task-T007)<br>小模型 · 50+5 步续训 |
| [DINO 自监督训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_dino.py) | [已验证](validation.md#task-T008)<br>小模型 · 50+5 步续训 | [未验证](validation.md#task-T008) | [已验证](validation.md#task-T008)<br>小模型 · 50+5 步续训 |
| [图像修复预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_inpaint.py) | [已验证](validation.md#task-T009)<br>小模型 · 50+5 步续训 | [未验证](validation.md#task-T009) | [已验证](validation.md#task-T009)<br>小模型 · 50+5 步续训 |

## 训练、推理与部署示例

以下两表按用途归为 33 组。相同任务的模型和启动配置合并展示，这些分组单独跟踪，不改变原验收范围。

| 任务 | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [Megatron Core 基础训练循环](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/run_simple_mcore_train_loop.py) | [已验证](validation.md#task-E01)<br>小模型训练与检查点 | [未验证](validation.md#task-E01) | [已验证](validation.md#task-E01)<br>小模型训练与检查点 |
| [GPT 静态批处理推理](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_static_inference.py) | [已验证](validation.md#task-E02)<br>小模型生成 | [未验证](validation.md#task-E02) | [已验证](validation.md#task-E02)<br>小模型生成 |
| [GPT 动态批处理推理](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference.py) | [未通过](validation.md#task-E03)<br>小模型 · 反序请求越界 | [未验证](validation.md#task-E03) | [已验证](validation.md#task-E03)<br>小模型 · 替换注意力实现 |
| [文本生成服务](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/run_text_generation_server_345M.sh) | [部分验证](validation.md#task-E04)<br>小模型 · 进程内请求 | [未验证](validation.md#task-E04) | [部分验证](validation.md#task-E04)<br>小模型 · 进程内请求 |
| [Llama 与 Mistral 文本生成](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_llama3.sh) | [部分验证](validation.md#task-E05)<br>小模型 · 仅离线 Llama | [未验证](validation.md#task-E05) | [部分验证](validation.md#task-E05)<br>小模型 · 仅离线 Llama |
| [T5 批量推理](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/t5/simple_t5_batch_inference.py) | [已验证](validation.md#task-E06)<br>小模型生成 | [未验证](validation.md#task-E06) | [已验证](validation.md#task-E06)<br>小模型生成 |
| [RETRO 数据预处理](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/retro/preprocess_data.sh) | [已验证](validation.md#task-E07)<br>小模型 · BERT 与 CPU FAISS | [未验证](validation.md#task-E07) | [已验证](validation.md#task-E07)<br>小模型 · BERT 与 CPU FAISS |
| [多模态数据转换](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/convert_llava_pretrain_to_wds.py) | [仅主机验证](validation.md#task-E08)<br>主机脚本 | [未验证](validation.md#task-E08) | [仅主机验证](validation.md#task-E08)<br>主机脚本 |
| [多模态检查点合并](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/combine_state_dicts.py) | [仅主机验证](validation.md#task-E09)<br>主机脚本 | [未验证](validation.md#task-E09) | [已验证](validation.md#task-E09)<br>权重转换 |
| [视觉编码器转换与校验](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/clip_converter.py) | [已验证](validation.md#task-E10)<br>权重转换 | [未验证](validation.md#task-E10) | [已验证](validation.md#task-E10)<br>权重转换 |
| [多模态流水线检查点转换](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pp_checkpoint_converter.py) | [已验证](validation.md#task-E21)<br>权重转换 | [未验证](validation.md#task-E21) | [已验证](validation.md#task-E21)<br>权重转换 |
| [多模态预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/train.py) | [已验证](validation.md#task-E11)<br>小模型合成输入 | [未验证](validation.md#task-E11) | [已验证](validation.md#task-E11)<br>小模型合成输入 |
| [多模态监督微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/sft_mistral_clip.sh) | [已验证](validation.md#task-E12)<br>小模型 · 2 步预热 + 6 步微调 | [未验证](validation.md#task-E12) | [已验证](validation.md#task-E12)<br>小模型 · 2 步预热 + 6 步微调 |
| [图像与视频文本生成](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/run_text_generation.py) | [已验证](validation.md#task-E13)<br>小模型 · 单帧与双帧生成 | [未验证](validation.md#task-E13) | [已验证](validation.md#task-E13)<br>小模型 · 单帧与双帧生成 |
| [图像理解评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_vqav2.py) | [仅主机验证](validation.md#task-E14)<br>主机构造样本计分 | [未验证](validation.md#task-E14) | [部分验证](validation.md#task-E14)<br>合成样本计分 |
| [视频理解评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_mvbench.py) | [仅主机验证](validation.md#task-E15)<br>主机构造样本计分 | [未验证](validation.md#task-E15) | [部分验证](validation.md#task-E15)<br>合成样本计分 |
| [GPT 知识蒸馏](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/knowledge_distillation/pretrain_gpt_modelopt.py) | [未验证](validation.md#task-E16) | [未验证](validation.md#task-E16) | [未验证](validation.md#task-E16) |
| [ModelOpt 模型转换](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/convert_model.py) | [未验证](validation.md#task-E17) | [未验证](validation.md#task-E17) | [未验证](validation.md#task-E17) |
| [ModelOpt 量化](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/quantize.py) | [未验证](validation.md#task-E18) | [未验证](validation.md#task-E18) | [未验证](validation.md#task-E18) |
| [ModelOpt 模型导出](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/export.py) | [未验证](validation.md#task-E19) | [未验证](validation.md#task-E19) | [未验证](validation.md#task-E19) |
| [TensorRT-LLM 模型导出](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py) | [未验证](validation.md#task-E20) | [未验证](validation.md#task-E20) | [未验证](validation.md#task-E20) |

## 下游应用与论文实验

| 任务 | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [零样本语言模型评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/evaluate.py) | [已验证](validation.md#task-D01)<br>小模型 · 小样本评估 | [未验证](validation.md#task-D01) | [已验证](validation.md#task-D01)<br>小模型 · 小样本评估 |
| [GLUE 文本分类微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/finetune.py) | [已验证](validation.md#task-D02)<br>小模型短程微调 | [未验证](validation.md#task-D02) | [已验证](validation.md#task-D02)<br>小模型短程微调 |
| [RACE 阅读理解微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/race/finetune.py) | [已验证](validation.md#task-D03)<br>小模型短程微调 | [未验证](validation.md#task-D03) | [已验证](validation.md#task-D03)<br>小模型 · 三组种子对照 |
| [开放域问答检索评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/evaluate_orqa.py) | [已验证](validation.md#task-D04)<br>小模型 · 检索与 CPU FAISS | [未验证](validation.md#task-D04) | [已验证](validation.md#task-D04)<br>小模型 · 检索与 CPU FAISS |
| [问答检索器监督微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/finetune.py) | [已验证](validation.md#task-D05)<br>小模型短程微调 | [未验证](validation.md#task-D05) | [已验证](validation.md#task-D05)<br>小模型短程微调 |
| [视觉分类微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/classification/classification.py) | [部分验证](validation.md#task-D06)<br>小模型 · 批次回放对照 | [未验证](validation.md#task-D06) | [已验证](validation.md#task-D06)<br>小模型短程微调 |
| [语义分割微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/finetune_segformer.py) | [已验证](validation.md#task-D07)<br>小模型短程微调 | [未验证](validation.md#task-D07) | [已验证](validation.md#task-D07)<br>小模型短程微调 |
| [GPT 量化校准](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/quantize/calibrate_gpt.py) | [未验证](validation.md#task-D08) | [未验证](validation.md#task-D08) | [未验证](validation.md#task-D08) |
| [分类器集成评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/ensemble_classifier.py) | [仅主机验证](validation.md#task-D12)<br>主机脚本 | [未验证](validation.md#task-D12) | [仅主机验证](validation.md#task-D12)<br>主机脚本 |
| [MSDP 提示生成与评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/msdp/main.py) | [已验证](validation.md#task-D09)<br>小模型 · 构造对话样本 | [未验证](validation.md#task-D09) | [已验证](validation.md#task-D09)<br>小模型 · 构造对话样本 |
| [语言模型去毒训练与生成](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/finetune_gpt.py) | [部分验证](validation.md#task-D10)<br>离线小模型生成 | [未验证](validation.md#task-D10) | [部分验证](validation.md#task-D10)<br>离线小模型生成 |
| [SC21 论文性能实验](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_11.sh) | [未验证](validation.md#task-D11) | [未验证](validation.md#task-D11) | [部分验证](validation.md#task-D11)<br>小模型 · 八卡续训 |
