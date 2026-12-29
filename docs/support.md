# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

[验收标准](testing.md) · [验证记录](validation.md) · [官方来源](sources.md)

[Megatron Core 0.12.1](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17)。点击任务名查看 NVIDIA 原始代码，点击芯片状态查看验证范围。

芯片列的链接表示仓库固定版本的验收状态，链接下方列出候选源码的记录。

[109 个单测文件](sources.md)共定义 402 个测试函数和方法，含 8 个空占位。另有 [193 份功能测试配置](sources.md#functional-configs)，其中 144 份在公开测试计划中直接列名。

[查看参数展开后的用例数及计算方法](sources.md#expanded-items)

<a id="candidate-progress"></a>
## 候选源码验证进度

- **CUDA** · 截至 2026-12-29，[单测整文件已核对 86/109](validation.md#official-unit-modules)，剩余 23 个。另有 23 组示例记录。
- **Ascend** · 截至 2026-12-29，[单测整文件已核对 81/109](validation.md#official-unit-modules)，剩余 28 个。另有 24 组示例记录。

CUDA [U021](validation.md#unit-U021) 分三组跑完 41 个用例，未计入整文件数。示例记录包含主机脚本和缩小配置，具体范围见各任务行。

两端各 10 个预训练入口均完成[小模型续训对照](validation.md#checkpoint-continuity)。另见[昇腾 GPT 与 RACE 数值对照](validation.md#ascend-numerics)和[早期短程记录](validation.md#short-training)。

## 单测与官方预训练入口

原验收清单共 11 项，单测按一个套件统计，另有 10 个预训练入口。

| 任务 | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [单测](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests) | [未验证](validation.md#task-U-ALL)<br>候选已核 86/109 | [未验证](validation.md#task-U-ALL) | [未验证](validation.md#task-U-ALL)<br>候选已核 81/109 |
| [GPT 预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_gpt.py) | [未验证](validation.md#task-T002)<br>小模型续训 50+5 步 | [未验证](validation.md#task-T002) | [未验证](validation.md#task-T002)<br>小模型续训 50+5 步 |
| [BERT 预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_bert.py) | [未验证](validation.md#task-T001)<br>小模型续训 50+5 步 | [未验证](validation.md#task-T001) | [未验证](validation.md#task-T001)<br>小模型续训 50+5 步 |
| [T5 预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_t5.py) | [未验证](validation.md#task-T006)<br>小模型续训 50+5 步 | [未验证](validation.md#task-T006) | [未验证](validation.md#task-T006)<br>小模型续训 50+5 步 |
| [Mamba 预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_mamba.py) | [未验证](validation.md#task-T004)<br>小模型续训 50+5 步 | [未验证](validation.md#task-T004) | [未验证](validation.md#task-T004)<br>小模型续训 50+5 步 |
| [RETRO 检索增强预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_retro.py) | [未验证](validation.md#task-T005)<br>小模型续训 50+5 步 | [未验证](validation.md#task-T005) | [未验证](validation.md#task-T005)<br>小模型续训 50+5 步 |
| [ICT 检索双编码器训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_ict.py) | [未验证](validation.md#task-T003)<br>小模型续训 50+5 步 | [未验证](validation.md#task-T003) | [未验证](validation.md#task-T003)<br>小模型续训 50+5 步 |
| [视觉语言模型预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vlm.py) | [未验证](validation.md#task-T010)<br>小模型续训 50+5 步 | [未验证](validation.md#task-T010) | [未验证](validation.md#task-T010)<br>小模型续训 50+5 步 |
| [图像分类预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_classify.py) | [未验证](validation.md#task-T007)<br>小模型续训 50+5 步 | [未验证](validation.md#task-T007) | [未验证](validation.md#task-T007)<br>小模型续训 50+5 步 |
| [DINO 自监督训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_dino.py) | [未验证](validation.md#task-T008)<br>小模型续训 50+5 步 | [未验证](validation.md#task-T008) | [未验证](validation.md#task-T008)<br>小模型续训 50+5 步 |
| [图像修复预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_inpaint.py) | [未验证](validation.md#task-T009)<br>小模型续训 50+5 步 | [未验证](validation.md#task-T009) | [未验证](validation.md#task-T009)<br>小模型续训 50+5 步 |

## 训练、推理与部署示例

以下两表按用途归为 33 组。相同任务的模型和启动配置合并展示，这些分组单独跟踪，不改变原验收范围。

| 任务 | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [Megatron Core 基础训练循环](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/run_simple_mcore_train_loop.py) | [未验证](validation.md#task-E01)<br>小模型训练与检查点 | [未验证](validation.md#task-E01) | [未验证](validation.md#task-E01)<br>小模型训练与检查点 |
| [GPT 静态批处理推理](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_static_inference.py) | [未验证](validation.md#task-E02)<br>小模型生成 | [未验证](validation.md#task-E02) | [未验证](validation.md#task-E02)<br>小模型生成 |
| [GPT 动态批处理推理](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference.py) | [未验证](validation.md#task-E03) | [未验证](validation.md#task-E03) | [未验证](validation.md#task-E03) |
| [文本生成服务](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/run_text_generation_server_345M.sh) | [未验证](validation.md#task-E04)<br>进程内请求 | [未验证](validation.md#task-E04) | [未验证](validation.md#task-E04)<br>进程内请求 |
| [Llama 与 Mistral 文本生成](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_llama3.sh) | [未验证](validation.md#task-E05)<br>离线 Llama 参考 | [未验证](validation.md#task-E05) | [未验证](validation.md#task-E05)<br>离线 Llama 参考 |
| [T5 批量推理](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/t5/simple_t5_batch_inference.py) | [未验证](validation.md#task-E06)<br>小模型生成 | [未验证](validation.md#task-E06) | [未验证](validation.md#task-E06)<br>小模型生成 |
| [RETRO 数据预处理](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/retro/preprocess_data.sh) | [未验证](validation.md#task-E07)<br>小规模预处理 | [未验证](validation.md#task-E07) | [未验证](validation.md#task-E07)<br>小规模预处理 |
| [多模态数据转换](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/convert_llava_pretrain_to_wds.py) | [未验证](validation.md#task-E08)<br>主机脚本 | [未验证](validation.md#task-E08) | [未验证](validation.md#task-E08)<br>主机脚本 |
| [多模态检查点合并](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/combine_state_dicts.py) | [未验证](validation.md#task-E09)<br>主机脚本 | [未验证](validation.md#task-E09) | [未验证](validation.md#task-E09)<br>权重转换 |
| [视觉编码器转换与校验](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/clip_converter.py) | [未验证](validation.md#task-E10)<br>权重转换 | [未验证](validation.md#task-E10) | [未验证](validation.md#task-E10)<br>权重转换 |
| [多模态流水线检查点转换](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pp_checkpoint_converter.py) | [未验证](validation.md#task-E21)<br>权重转换 | [未验证](validation.md#task-E21) | [未验证](validation.md#task-E21)<br>权重转换 |
| [多模态预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/train.py) | [未验证](validation.md#task-E11)<br>小模型合成输入 | [未验证](validation.md#task-E11) | [未验证](validation.md#task-E11)<br>小模型合成输入 |
| [多模态监督微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/sft_mistral_clip.sh) | [未验证](validation.md#task-E12) | [未验证](validation.md#task-E12) | [未验证](validation.md#task-E12) |
| [图像与视频文本生成](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/run_text_generation.py) | [未验证](validation.md#task-E13) | [未验证](validation.md#task-E13) | [未验证](validation.md#task-E13) |
| [图像理解评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_vqav2.py) | [未验证](validation.md#task-E14)<br>主机构造样本计分 | [未验证](validation.md#task-E14) | [未验证](validation.md#task-E14)<br>合成样本计分 |
| [视频理解评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_mvbench.py) | [未验证](validation.md#task-E15)<br>主机构造样本计分 | [未验证](validation.md#task-E15) | [未验证](validation.md#task-E15)<br>合成样本计分 |
| [GPT 知识蒸馏](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/knowledge_distillation/pretrain_gpt_modelopt.py) | [未验证](validation.md#task-E16) | [未验证](validation.md#task-E16) | [未验证](validation.md#task-E16) |
| [ModelOpt 模型转换](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/convert_model.py) | [未验证](validation.md#task-E17) | [未验证](validation.md#task-E17) | [未验证](validation.md#task-E17) |
| [ModelOpt 量化](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/quantize.py) | [未验证](validation.md#task-E18) | [未验证](validation.md#task-E18) | [未验证](validation.md#task-E18) |
| [ModelOpt 模型导出](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/export.py) | [未验证](validation.md#task-E19) | [未验证](validation.md#task-E19) | [未验证](validation.md#task-E19) |
| [TensorRT-LLM 模型导出](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py) | [未验证](validation.md#task-E20) | [未验证](validation.md#task-E20) | [未验证](validation.md#task-E20) |

## 下游应用与论文实验

| 任务 | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [零样本语言模型评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/evaluate.py) | [未验证](validation.md#task-D01)<br>小样本评估 | [未验证](validation.md#task-D01) | [未验证](validation.md#task-D01)<br>小样本评估 |
| [GLUE 文本分类微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/finetune.py) | [未验证](validation.md#task-D02)<br>小模型短程微调 | [未验证](validation.md#task-D02) | [未验证](validation.md#task-D02)<br>小模型短程微调 |
| [RACE 阅读理解微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/race/finetune.py) | [未验证](validation.md#task-D03)<br>小模型短程微调 | [未验证](validation.md#task-D03) | [未验证](validation.md#task-D03)<br>三组种子数值对照 |
| [开放域问答检索评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/evaluate_orqa.py) | [未验证](validation.md#task-D04)<br>小样本检索 | [未验证](validation.md#task-D04) | [未验证](validation.md#task-D04)<br>小样本检索 |
| [问答检索器监督微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/finetune.py) | [未验证](validation.md#task-D05)<br>小模型短程微调 | [未验证](validation.md#task-D05) | [未验证](validation.md#task-D05)<br>小模型短程微调 |
| [视觉分类微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/classification/classification.py) | [未验证](validation.md#task-D06)<br>批次回放对照 | [未验证](validation.md#task-D06) | [未验证](validation.md#task-D06)<br>小模型短程微调 |
| [语义分割微调](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/finetune_segformer.py) | [未验证](validation.md#task-D07)<br>小模型短程微调 | [未验证](validation.md#task-D07) | [未验证](validation.md#task-D07)<br>小模型短程微调 |
| [GPT 量化校准](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/quantize/calibrate_gpt.py) | [未验证](validation.md#task-D08) | [未验证](validation.md#task-D08) | [未验证](validation.md#task-D08) |
| [分类器集成评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/ensemble_classifier.py) | [未验证](validation.md#task-D12)<br>主机脚本 | [未验证](validation.md#task-D12) | [未验证](validation.md#task-D12)<br>主机脚本 |
| [MSDP 提示生成与评测](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/msdp/main.py) | [未验证](validation.md#task-D09)<br>构造对话样本 | [未验证](validation.md#task-D09) | [未验证](validation.md#task-D09)<br>构造对话样本 |
| [语言模型去毒训练与生成](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/finetune_gpt.py) | [未验证](validation.md#task-D10)<br>离线小模型生成 | [未验证](validation.md#task-D10) | [未验证](validation.md#task-D10)<br>离线小模型生成 |
| [SC21 论文性能实验](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_11.sh) | [未验证](validation.md#task-D11) | [未验证](validation.md#task-D11) | [未验证](validation.md#task-D11)<br>八卡缩小配置续训 |
