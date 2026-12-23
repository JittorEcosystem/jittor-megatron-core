# 官方测试与示例索引

[中文](sources.md) · [English](sources.en.md)

[功能支持](support.md) · [验收标准](testing.md) · [验证记录](validation.md)

[NVIDIA Megatron-LM · 0.12.1 · a845aa7e12b3](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17)

下列数字分别统计文件、定义和配置，不能相加当成测试用例总数。

| 官方目录 | 数量 | 统计范围 |
|---|---:|---|
| [tests/unit_tests](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests) | 112 | 匹配 `test_*.py`，其中 109 个文件含测试定义 |
| [tests/functional_tests/test_cases](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases) | 193 | 按 `model_config.yaml` 文件计数 |
| [examples](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples) | 116 | Python 和 Shell 文件，包含启动脚本和辅助文件 |
| [tasks](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks) | 41 | 下游任务与工具的 Python 文件 |
| [根目录的预训练脚本](support.md) | 10 | 按 `pretrain_*.py` 文件计数 |

[逐文件查看 109 个单测模块](validation.md#official-unit-modules) · [功能测试配置](#functional-configs) · [示例与任务脚本](#scripts)

## 如何计算单测数量

模块顶层和 Test 类直接定义了 402 个 `test_` 函数或方法，其中 8 个只有空函数体或说明文字。旧清单还计入了 4 个嵌套辅助函数。参数化会展开用例，依赖和硬件会影响收集与跳过情况。实际用例数以相应环境的 pytest 记录为准。

[官方单测计划](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/unit-tests.yaml)将单测分为 6 组执行。不同运行环境会筛选不同标记的用例。

### 没有活动测试定义的文件

- [tests/unit_tests/test_utilities.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_utilities.py) · 共用测试工具
- [tests/unit_tests/transformer/test_attention_packed_seq.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_attention_packed_seq.py) · 测试正文已注释或位于字符串内
- [tests/unit_tests/transformer/test_core_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_core_attention.py) · 测试正文已注释或位于字符串内

### 空占位

- [test_t5_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_t5_model.py) · TestT5Model::test_no_post_process_forward, TestT5Model::test_no_preprocess_forward, TestT5Model::test_state_dict_for_save_checkpoint, TestT5Model::test_load_state_dict
- [test_a2a_token_dispatcher.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_a2a_token_dispatcher.py) · test_placeholder
- [test_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_attention.py) · TestParallelAttention::test_cpu_forward
- [test_multi_latent_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_multi_latent_attention.py) · TestParallelMLAAttention::test_cpu_forward
- [test_retro_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_retro_attention.py) · TestRetroAttention::test_cpu_forward

### 嵌套辅助函数

- [test_local.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_local.py) · TestLocalCheckpointing::test_failed_save::test_save_wrapper
- [test_serialization.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_serialization.py) · TestNonStrictLoad::test_missing_keys_raises_error_during_validation::test_error, TestNonStrictLoad::test_unexpected_keys_handling_during_validation::test_error
- [test_random.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_random.py) · test_checkpoint::test_forward

<a id="expanded-items"></a>
## 参数展开后的用例数

例如，[test_model_configs.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_model_configs.py) 只有 1 个测试函数。它针对 193 份配置分别检查 3 个指标，展开后有 579 个用例。

假设全部依赖均能导入，且未按标记筛选，预计收集 **1,599** 个用例。若 Transformer Engine 达到 2.1.0 或更高版本，两个 MoE 文件会为 [permute_fusion_params](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_token_dispatcher.py) 增加一个选项，预计收集 **1,625** 个用例。

[逐文件估算](validation.md#official-unit-modules)包含参数化、测试夹具的参数、继承或导入后再次收集的测试类、空占位和可能跳过的用例。实际收集数及通过数请以[目标环境中的测试记录](testing.md)为准。


<a id="functional-configs"></a>
## 功能测试配置

同一任务可以有多种精度、并行方式和恢复配置。某个入口通过不代表所有变体都通过。

公开的[测试计划](#source-recipes)直接列出 144 个配置名，另有 49 份配置未在这些计划中直接列名。点击计划文件名可定位到对应行。上游[测试流程](#source-ci)还会加载外部测试计划，实际作业数随环境变化。

| 模型或分组 | 配置数 |
|---|---:|
| [bert](#config-bert) | 15 |
| [common](#config-common) | 1 |
| [gpt](#config-gpt) | 123 |
| [gpt-nemo](#config-gpt-nemo) | 3 |
| [mixtral](#config-mixtral) | 4 |
| [moe](#config-moe) | 24 |
| [multimodal-llava](#config-multimodal-llava) | 7 |
| [t5](#config-t5) | 16 |

常规测试 107 · 冻结参数后续训 4 · 检查点续训 74 · 发布测试 8

<a id="config-bert"></a>
### bert

| 官方配置 | 类型 | 公开测试计划 |
|---|---|---|
| [bert_mr_mcore_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_mcore_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L37) |
| [bert_mr_mcore_tp2_pp2_frozen_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_mcore_tp2_pp2_frozen_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | 冻结参数后续训 | 未直接列名 |
| [bert_mr_mcore_tp2_pp2_local_spec_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_mcore_tp2_pp2_local_spec_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L43) |
| [bert_mr_mcore_tp2_pp2_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_mcore_tp2_pp2_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L49) |
| [bert_mr_mcore_tp2_pp2_resume_torch_dist_local_spec_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_mcore_tp2_pp2_resume_torch_dist_local_spec_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L55) |
| [bert_mr_tp1_pp4_vp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_tp1_pp4_vp2_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L61) |
| [bert_mr_tp1_pp4_vp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_tp1_pp4_vp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L67) |
| [bert_mr_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L73) |
| [bert_mr_tp2_pp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_tp2_pp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L79) |
| [bert_nightly_dgx_a100_1N8G_mcore_tp1_pp2](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_nightly_dgx_a100_1N8G_mcore_tp1_pp2/model_config.yaml) | 常规测试 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L85) |
| [bert_nightly_dgx_a100_1N8G_mcore_tp1_pp4_vp2](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_nightly_dgx_a100_1N8G_mcore_tp1_pp4_vp2/model_config.yaml) | 常规测试 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L89) |
| [bert_nightly_dgx_a100_1N8G_mcore_tp4_pp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_nightly_dgx_a100_1N8G_mcore_tp4_pp1/model_config.yaml) | 常规测试 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L93) |
| [bert_nightly_dgx_a100_1N8G_tp1_pp2](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_nightly_dgx_a100_1N8G_tp1_pp2/model_config.yaml) | 常规测试 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L97) |
| [bert_nightly_dgx_a100_1N8G_tp4_pp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_nightly_dgx_a100_1N8G_tp4_pp1/model_config.yaml) | 常规测试 | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L103) |
| [bert_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_release/model_config.yaml) | 发布测试 | 未直接列名 |

<a id="config-common"></a>
### common

| 官方配置 | 类型 | 公开测试计划 |
|---|---|---|
| [ckpt_converter](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/common/ckpt_converter/model_config.yaml) | 常规测试 | [common.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/common.yaml#L18) |

<a id="config-gpt"></a>
### gpt

| 官方配置 | 类型 | 公开测试计划 |
|---|---|---|
| [gpt3_15b_8t_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_15b_8t_release/model_config.yaml) | 发布测试 | 未直接列名 |
| [gpt3_15b_8t_release_sm](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_15b_8t_release_sm/model_config.yaml) | 发布测试 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_dist_optimizer_overlap_grad_reduce_param_gather](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_dist_optimizer_overlap_grad_reduce_param_gather/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_fsdp2_resume_torch_dist_te](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_fsdp2_resume_torch_dist_te/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L42) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L46) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2_fp16](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2_fp16/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2_resume_torch_dist](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2_resume_torch_dist/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp4](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp4/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L54) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp4_resume_torch_dist](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp4_resume_torch_dist/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1_resume_torch/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L62) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1_resume_torch_dist](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1_resume_torch_dist/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L66) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp1_dist_optimizer_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp1_dist_optimizer_overlap_grad_reduce/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L70) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp1_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp1_overlap_grad_reduce/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L74) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp2](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp2/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp2_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp2_resume_torch/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L78) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_overlap_grad_reduce/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L82) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_resume_torch/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L86) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_vp1_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_vp1_overlap_grad_reduce/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L90) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_overlap_grad_reduce/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_resume_torch_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_resume_torch_overlap_grad_reduce/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L94) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1_overlap_grad_reduce/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L98) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1_resume_torch/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L102) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_nondet_tp1_pp1_fp8_no_model_parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_nondet_tp1_pp1_fp8_no_model_parallel/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L109) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp1_bf16_baseline](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp1_bf16_baseline/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L113) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp1_fp8_no_model_parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp1_fp8_no_model_parallel/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L117) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp2_fp8_pp](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp2_fp8_pp/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L121) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_fp8_tp_pp](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_fp8_tp_pp/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L125) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_fp8_tp_pp_sp](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_fp8_tp_pp_sp/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L129) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_native_fp8_tp_pp_sp](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_native_fp8_tp_pp_sp/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L133) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp4_pp2_fp8_tp_pp](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp4_pp2_fp8_tp_pp/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L137) |
| [gpt3_7b_mr_dgx_a100_1N8G_tp1_pp4_memory_speed](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_7b_mr_dgx_a100_1N8G_tp1_pp4_memory_speed/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L478) |
| [gpt3_7b_mr_dgx_a100_1N8G_tp4_pp1_memory_speed](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_7b_mr_dgx_a100_1N8G_tp4_pp1_memory_speed/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L484) |
| [gpt3_mr_mcore_te_tp1_pp1_dist_optimizer_no_mmap_bin_files_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_dist_optimizer_no_mmap_bin_files_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L145) |
| [gpt3_mr_mcore_te_tp1_pp1_frozen_resume_torch_dist_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_frozen_resume_torch_dist_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L549) |
| [gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L151) |
| [gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_dist_optimizer_no_mmap_bin_files_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_dist_optimizer_no_mmap_bin_files_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_uniform_full_recompute_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_uniform_full_recompute_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L157) |
| [gpt3_mr_mcore_te_tp1_pp1_uniform_full_recompute_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_uniform_full_recompute_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L163) |
| [gpt3_mr_mcore_te_tp1_pp2_cp4_a2a_p2p_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_cp4_a2a_p2p_nondeterministic_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L169) |
| [gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_cp4_a2a_p2p_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_cp4_a2a_p2p_nondeterministic_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L175) |
| [gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_rope_embeddings_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_rope_embeddings_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L181) |
| [gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_rope_embeddings_interleaved_no_fusion_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_rope_embeddings_interleaved_no_fusion_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L187) |
| [gpt3_mr_mcore_te_tp1_pp2_rope_embeddings_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_rope_embeddings_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L193) |
| [gpt3_mr_mcore_te_tp1_pp2_rope_embeddings_interleaved_no_fusion_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_rope_embeddings_interleaved_no_fusion_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L199) |
| [gpt3_mr_mcore_te_tp1_pp4_disable_bias_linear_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_disable_bias_linear_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L205) |
| [gpt3_mr_mcore_te_tp1_pp4_frozen_resume_torch_dist_swiglu_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_frozen_resume_torch_dist_swiglu_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L553) |
| [gpt3_mr_mcore_te_tp1_pp4_persistent_ckpt_disable_bias_linear_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_persistent_ckpt_disable_bias_linear_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L211) |
| [gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_disable_bias_linear_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_disable_bias_linear_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L217) |
| [gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_persistent_disable_bias_linear_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_persistent_disable_bias_linear_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L223) |
| [gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_sequence_parallel_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_sequence_parallel_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L229) |
| [gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_swiglu_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_swiglu_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_untie_embeddings_and_outputs_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_untie_embeddings_and_outputs_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L241) |
| [gpt3_mr_mcore_te_tp1_pp4_sequence_parallel_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_sequence_parallel_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L247) |
| [gpt3_mr_mcore_te_tp1_pp4_swiglu_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_swiglu_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L253) |
| [gpt3_mr_mcore_te_tp1_pp4_untie_embeddings_and_outputs_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_untie_embeddings_and_outputs_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L259) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_calculate_per_token_loss_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_calculate_per_token_loss_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L265) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_decoupled_lr_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_decoupled_lr_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L271) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_param_gather_overlap_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_param_gather_overlap_optimizer_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L509) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_untied_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_untied_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_decoupled_lr_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_decoupled_lr_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L277) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_calculate_per_token_loss_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_calculate_per_token_loss_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L283) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L289) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L295) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L301) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_untied_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_untied_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L307) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_tunable_overlap_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_tunable_overlap_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L313) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_tunable_overlap_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_tunable_overlap_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L319) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_uneven_pipeline_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_uneven_pipeline_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L325) |
| [gpt3_mr_mcore_te_tp1_pp4_vp2_account_for_embedding_loss_in_pipeline_split_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp2_account_for_embedding_loss_in_pipeline_split_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L331) |
| [gpt3_mr_mcore_te_tp2_pp1_cp2_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_cp2_nondeterministic_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L505) |
| [gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L558) |
| [gpt3_mr_mcore_te_tp2_pp1_fsdp2_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_fsdp2_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp1_multi_dist_optimizer_instances_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_multi_dist_optimizer_instances_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L337) |
| [gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_multi_dist_optimizer_instances_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_multi_dist_optimizer_instances_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L343) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_calculate_per_token_loss_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_calculate_per_token_loss_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L357) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_calculate_per_token_loss_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_calculate_per_token_loss_nondeterministic_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L377) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L349) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_calculate_per_token_loss_dp_last_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_calculate_per_token_loss_dp_last_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L361) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_calculate_per_token_loss_nondeterministic_dp_last_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_calculate_per_token_loss_nondeterministic_dp_last_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L383) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_dp_last_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_dp_last_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L353) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_nondeterministic_dp_last_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_nondeterministic_dp_last_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L371) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_nondeterministic_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L365) |
| [gpt3_mr_mcore_te_tp2_pp2_cross_entropy_loss_fusion_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cross_entropy_loss_fusion_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp2_ddp_average_in_collective_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_ddp_average_in_collective_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp2_defer_embedding_wgrad_compute_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_defer_embedding_wgrad_compute_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L515) |
| [gpt3_mr_mcore_te_tp2_pp2_mla_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_mla_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L414) |
| [gpt3_mr_mcore_te_tp2_pp2_no_create_attention_mask_in_dataloader_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_no_create_attention_mask_in_dataloader_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp2_no_mmap_bin_files_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_no_mmap_bin_files_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L396) |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_cross_entropy_loss_fusion_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_cross_entropy_loss_fusion_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_ddp_average_in_collective_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_ddp_average_in_collective_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L418) |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_defer_embedding_wgrad_compute_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_defer_embedding_wgrad_compute_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L424) |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L430) |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_no_create_attention_mask_in_dataloader_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_no_create_attention_mask_in_dataloader_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L436) |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_no_mmap_bin_files_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_no_mmap_bin_files_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_reshard_1x4xNone_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_reshard_1x4xNone_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L442) |
| [gpt3_mr_mcore_te_tp2_zp_z3_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_zp_z3_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L490) |
| [gpt3_mr_mcore_te_tp4_pp1_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp4_pp1_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L519) |
| [gpt3_mr_mcore_te_tp4_pp1_qk_layernorm_test_mode_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_qk_layernorm_test_mode_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L448) |
| [gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L523) |
| [gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_qk_layernorm_test_mode_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_qk_layernorm_test_mode_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L454) |
| [gpt3_mr_mcore_te_tp4_pp2_frozen_resume_torch_dist_reshard_8x1xNone_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp2_frozen_resume_torch_dist_reshard_8x1xNone_dgx_a100_1N8G/model_config.yaml) | 冻结参数后续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L545) |
| [gpt3_mr_mcore_te_tp4_pp2_resume_torch_dist_reshard_8x1xNone_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp2_resume_torch_dist_reshard_8x1xNone_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L533) |
| [gpt3_mr_mcore_tp2_pp2_resume_torch_dist_uninstall_te_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_tp2_pp2_resume_torch_dist_uninstall_te_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_mr_mcore_tp2_pp2_uninstall_te_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_tp2_pp2_uninstall_te_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L460) |
| [gpt3_mr_te_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_te_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L529) |
| [gpt3_mr_te_tp2_pp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_te_tp2_pp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L466) |
| [gpt3_mr_tp1_pp4_vp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_tp1_pp4_vp1_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L537) |
| [gpt3_mr_tp1_pp4_vp1_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_tp1_pp4_vp1_resume_torch_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L472) |
| [gpt3_mr_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L541) |
| [gpt3_mr_tp2_pp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_tp2_pp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_nightly_mcore_te_tp2_pp1_modelopt_distill_resume](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_nightly_mcore_te_tp2_pp1_modelopt_distill_resume/model_config.yaml) | 检查点续训 | [gpt-modelopt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt-modelopt.yaml#L36) |

<a id="config-gpt-nemo"></a>
### gpt-nemo

| 官方配置 | 类型 | 公开测试计划 |
|---|---|---|
| [gpt3-nemo_126m_mr_mbs1_gbs8_mcore_te_8experts_tp2_ep2_pp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt-nemo/gpt3-nemo_126m_mr_mbs1_gbs8_mcore_te_8experts_tp2_ep2_pp1_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt-nemo.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt-nemo.yaml#L42) |
| [gpt3-nemo_126m_mr_mbs1_gbs8_mcore_te_tp2_pp4_vp3_seq_par_overlap_p2p_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt-nemo/gpt3-nemo_126m_mr_mbs1_gbs8_mcore_te_tp2_pp4_vp3_seq_par_overlap_p2p_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt-nemo.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt-nemo.yaml#L34) |
| [gpt3-nemo_126m_mr_mbs4_gbs64_mcore_te_tp1_pp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt-nemo/gpt3-nemo_126m_mr_mbs4_gbs64_mcore_te_tp1_pp1_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [gpt-nemo.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt-nemo.yaml#L38) |

<a id="config-mixtral"></a>
### mixtral

| 官方配置 | 类型 | 公开测试计划 |
|---|---|---|
| [mixtral_8x22b_tp2pp8ep8vpp1_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/mixtral/mixtral_8x22b_tp2pp8ep8vpp1_release/model_config.yaml) | 发布测试 | 未直接列名 |
| [mixtral_8x7b_alltoall_tp2pp4ep4_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/mixtral/mixtral_8x7b_alltoall_tp2pp4ep4_release/model_config.yaml) | 发布测试 | 未直接列名 |
| [mixtral_8x7b_alltoall_tp2pp4ep4_release_sm](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/mixtral/mixtral_8x7b_alltoall_tp2pp4ep4_release_sm/model_config.yaml) | 发布测试 | 未直接列名 |
| [mixtral_8x7b_tp1pp4ep8vpp8_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/mixtral/mixtral_8x7b_tp1pp4ep8vpp8_release/model_config.yaml) | 发布测试 | 未直接列名 |

<a id="config-moe"></a>
### moe

| 官方配置 | 类型 | 公开测试计划 |
|---|---|---|
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_cp2_pp2_ep2_te_4experts2parallel_nondeterministic](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_cp2_pp2_ep2_te_4experts2parallel_nondeterministic/model_config.yaml) | 常规测试 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L59) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_cp2_pp2_ep2_te_4experts2parallel_nondeterministic_dp_last](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_cp2_pp2_ep2_te_4experts2parallel_nondeterministic_dp_last/model_config.yaml) | 常规测试 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L63) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_cp2_pp2_ep2_te_4experts2parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_cp2_pp2_ep2_te_4experts2parallel/model_config.yaml) | 常规测试 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L43) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_cp2_pp2_ep2_te_4experts2parallel_dp_last](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_cp2_pp2_ep2_te_4experts2parallel_dp_last/model_config.yaml) | 常规测试 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L55) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_etp2_te_4experts2parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_etp2_te_4experts2parallel/model_config.yaml) | 常规测试 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L47) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_etp2_te_4experts2parallel_dp_last](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_etp2_te_4experts2parallel_dp_last/model_config.yaml) | 常规测试 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L51) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_resume_torch_dist_te_4experts2parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_resume_torch_dist_te_4experts2parallel/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_te_4experts2parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_te_4experts2parallel/model_config.yaml) | 常规测试 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L39) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_resume_torch_dist_te_2experts](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_resume_torch_dist_te_2experts/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_resume_torch_4experts](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_resume_torch_4experts/model_config.yaml) | 检查点续训 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L67) |
| [gpt3_moe_mr_mcore_te_ep8_resume_torch_dist_dist_optimizer](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_moe_mr_mcore_te_ep8_resume_torch_dist_dist_optimizer/model_config.yaml) | 检查点续训 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L140) |
| [gpt3_moe_mr_mcore_te_tp4_ep2_etp2_pp2_resume_torch_dist_dist_optimizer](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_moe_mr_mcore_te_tp4_ep2_etp2_pp2_resume_torch_dist_dist_optimizer/model_config.yaml) | 检查点续训 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L144) |
| [gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_reshard_2x1x4_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_reshard_2x1x4_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L82) |
| [gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | 冻结参数后续训 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_te_8experts2parallel_groupedGEMM_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_te_8experts2parallel_groupedGEMM_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L86) |
| [gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_groupedGEMM_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_groupedGEMM_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_top2router_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_top2router_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_ddp_average_in_collective_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_ddp_average_in_collective_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_overlap_grad_reduce_param_gather_groupedGEMM_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_overlap_grad_reduce_param_gather_groupedGEMM_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L92) |
| [gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_top2router_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_top2router_dgx_a100_1N8G/model_config.yaml) | 常规测试 | 未直接列名 |
| [gpt3_mr_mcore_te_tp2_pp1_te_8experts_etp1_ep4_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_te_8experts_etp1_ep4_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L98) |
| [gpt3_mr_mcore_te_tp2_zp_z3_resume_torch_dist_te_8experts2parallel_top2router_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_zp_z3_resume_torch_dist_te_8experts2parallel_top2router_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | 未直接列名 |

<a id="config-multimodal-llava"></a>
### multimodal-llava

| 官方配置 | 类型 | 公开测试计划 |
|---|---|---|
| [multimodal_llava_mr_mcore_te_tp1_pp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp1_pp1_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L36) |
| [multimodal_llava_mr_mcore_te_tp2_pp3_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp2_pp3_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L42) |
| [multimodal_llava_mr_mcore_te_tp4_pp1_etp3_dgx_a100_1N7G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp4_pp1_etp3_dgx_a100_1N7G/model_config.yaml) | 常规测试 | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L48) |
| [multimodal_llava_mr_mcore_te_tp4_pp1_freeze_vit_freeze_lm_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp4_pp1_freeze_vit_freeze_lm_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L54) |
| [multimodal_llava_mr_mcore_te_tp4_pp1_freeze_vit_freeze_lm_dist_opt_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp4_pp1_freeze_vit_freeze_lm_dist_opt_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L60) |
| [multimodal_llava_mr_mcore_te_tp4_pp1_resume_torch_etp3_dgx_a100_1N7G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp4_pp1_resume_torch_etp3_dgx_a100_1N7G/model_config.yaml) | 检查点续训 | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L66) |
| [multimodal_llava_mr_mcore_te_tp4_sp_cp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp4_sp_cp2_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L72) |

<a id="config-t5"></a>
### t5

| 官方配置 | 类型 | 公开测试计划 |
|---|---|---|
| [t5_220m_mr_mcore_te_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_te_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L35) |
| [t5_220m_mr_mcore_te_tp2_pp2_frozen_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_te_tp2_pp2_frozen_resume_torch_dgx_a100_1N8G/model_config.yaml) | 冻结参数后续训 | 未直接列名 |
| [t5_220m_mr_mcore_te_tp2_pp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_te_tp2_pp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L41) |
| [t5_220m_mr_mcore_te_tp4_pp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_te_tp4_pp1_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L47) |
| [t5_220m_mr_mcore_te_tp4_pp1_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_te_tp4_pp1_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L53) |
| [t5_220m_mr_mcore_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L59) |
| [t5_220m_mr_mcore_tp2_pp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_tp2_pp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L63) |
| [t5_220m_mr_mcore_tp4_pp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_tp4_pp1_dgx_a100_1N8G/model_config.yaml) | 常规测试 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L69) |
| [t5_220m_mr_mcore_tp4_pp1_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_tp4_pp1_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | 检查点续训 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L75) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp1_pp1_vp1_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp1_pp1_vp1_resume_torch/model_config.yaml) | 检查点续训 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L81) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp2_pp1_vp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp2_pp1_vp1/model_config.yaml) | 常规测试 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L85) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp2_pp1_vp1_sequence_parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp2_pp1_vp1_sequence_parallel/model_config.yaml) | 常规测试 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L89) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_vp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_vp1/model_config.yaml) | 常规测试 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L93) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_vp1_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_vp1_resume_torch/model_config.yaml) | 检查点续训 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L97) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_tp2_pp1_vp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_tp2_pp1_vp1/model_config.yaml) | 常规测试 | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L101) |
| [t5_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_release/model_config.yaml) | 发布测试 | 未直接列名 |

<a id="scripts"></a>
## 示例、任务与共用文件

同一场景下的模型和启动方式合并列出。共用工具、功能测试执行脚本与旧版测试单列供查阅。

<a id="source-T002"></a>
### GPT 预训练

[查看验证记录](validation.md#task-T002)

- [examples/gpt3/train_gpt3_175b_distributed.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/gpt3/train_gpt3_175b_distributed.sh)
- [examples/mixtral/train_mixtral_8x7b_distributed.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/mixtral/train_mixtral_8x7b_distributed.sh)

<a id="source-T001"></a>
### BERT 预训练

[查看验证记录](validation.md#task-T001)

- [examples/bert/train_bert_340m_distributed.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/bert/train_bert_340m_distributed.sh)

<a id="source-T006"></a>
### T5 预训练

[查看验证记录](validation.md#task-T006)

- [examples/t5/train_t5_220m_distributed.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/t5/train_t5_220m_distributed.sh)

<a id="source-T004"></a>
### Mamba 预训练

[查看验证记录](validation.md#task-T004)

- [examples/mamba/train.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/mamba/train.sh)

<a id="source-T005"></a>
### RETRO 检索增强预训练

[查看验证记录](validation.md#task-T005)

- [examples/retro/train_retro_2b_distributed.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/retro/train_retro_2b_distributed.sh)

<a id="source-E01"></a>
### Megatron Core 基础训练循环

[查看验证记录](validation.md#task-E01)

- [examples/run_simple_mcore_train_loop.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/run_simple_mcore_train_loop.py)

<a id="source-E02"></a>
### GPT 静态批处理推理

[查看验证记录](validation.md#task-E02)

- [examples/inference/gpt/gpt_static_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_static_inference.py)

<a id="source-E03"></a>
### GPT 动态批处理推理

[查看验证记录](validation.md#task-E03)

- [examples/inference/gpt/gpt_dynamic_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference.py)
- [examples/inference/gpt/gpt_dynamic_inference_12b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference_12b.sh)
- [examples/inference/gpt/gpt_dynamic_inference_357m.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference_357m.sh)

<a id="source-E04"></a>
### 文本生成服务

[查看验证记录](validation.md#task-E04)

- [examples/inference/run_text_generation_server_345M.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/run_text_generation_server_345M.sh)
- [examples/inference/run_text_generation_server_345M_8_tensor_parallel.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/run_text_generation_server_345M_8_tensor_parallel.sh)
- [examples/mamba/run_text_gen_server_8b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/mamba/run_text_gen_server_8b.sh)
- [examples/mamba/run_text_gen_server_8b_gpt3.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/mamba/run_text_gen_server_8b_gpt3.sh)

<a id="source-E05"></a>
### Llama 与 Mistral 文本生成

[查看验证记录](validation.md#task-E05)

- [examples/inference/llama_mistral/huggingface_reference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/huggingface_reference.py)
- [examples/inference/llama_mistral/run_text_generation_llama3.1.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_llama3.1.sh)
- [examples/inference/llama_mistral/run_text_generation_llama3.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_llama3.sh)
- [examples/inference/llama_mistral/run_text_generation_mistral.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_mistral.sh)

<a id="source-E06"></a>
### T5 批量推理

[查看验证记录](validation.md#task-E06)

- [examples/inference/t5/simple_t5_batch_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/t5/simple_t5_batch_inference.py)

<a id="source-E07"></a>
### RETRO 数据预处理

[查看验证记录](validation.md#task-E07)

- [examples/retro/preprocess_data.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/retro/preprocess_data.sh)

<a id="source-E08"></a>
### 多模态数据转换

[查看验证记录](validation.md#task-E08)

- [examples/multimodal/convert_llava_pretrain_to_wds.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/convert_llava_pretrain_to_wds.py)

<a id="source-E09"></a>
### 多模态检查点合并

[查看验证记录](validation.md#task-E09)

- [examples/multimodal/combine_lm_vision_checkpoints.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/combine_lm_vision_checkpoints.sh)
- [examples/multimodal/combine_state_dicts.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/combine_state_dicts.py)

<a id="source-E10"></a>
### 视觉编码器转换与校验

[查看验证记录](validation.md#task-E10)

- [examples/multimodal/model_converter/clip_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/clip_converter.py)
- [examples/multimodal/model_converter/internvit_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/internvit_converter.py)
- [examples/multimodal/model_converter/radio_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/radio_converter.py)
- [examples/multimodal/model_converter/siglip_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/siglip_converter.py)
- [examples/multimodal/model_converter/vision_model_tester.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/vision_model_tester.py)

<a id="source-E21"></a>
### 多模态流水线检查点转换

[查看验证记录](validation.md#task-E21)

- [examples/multimodal/nvlm/pp_checkpoint_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pp_checkpoint_converter.py)

<a id="source-E11"></a>
### 多模态预训练

[查看验证记录](validation.md#task-E11)

- [examples/multimodal/nvlm/pretrain_qwen20_72b_internvit_6b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pretrain_qwen20_72b_internvit_6b.sh)
- [examples/multimodal/nvlm/pretrain_yi_34b_internvit_6b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pretrain_yi_34b_internvit_6b.sh)
- [examples/multimodal/pretrain_mistral_clip.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/pretrain_mistral_clip.sh)
- [examples/multimodal/train.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/train.py)

<a id="source-E12"></a>
### 多模态监督微调

[查看验证记录](validation.md#task-E12)

- [examples/multimodal/nvlm/sft_34b_internvit.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/sft_34b_internvit.sh)
- [examples/multimodal/nvlm/sft_qwen20_72b_internvit_6b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/sft_qwen20_72b_internvit_6b.sh)
- [examples/multimodal/nvlm/sft_qwen2p5_7b_internvit_6b_video.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/sft_qwen2p5_7b_internvit_6b_video.sh)
- [examples/multimodal/sft_mistral_clip.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/sft_mistral_clip.sh)

<a id="source-E13"></a>
### 图像与视频文本生成

[查看验证记录](validation.md#task-E13)

- [examples/multimodal/nvlm/run_text_generation_qwen20_72b_internvit_6b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/run_text_generation_qwen20_72b_internvit_6b.sh)
- [examples/multimodal/nvlm/run_text_generation_qwen25_7b_internvit_video.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/run_text_generation_qwen25_7b_internvit_video.sh)
- [examples/multimodal/nvlm/run_text_generation_qwen25_7b_siglip.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/run_text_generation_qwen25_7b_siglip.sh)
- [examples/multimodal/nvlm/run_text_generation_yi_34b_internvit_6b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/run_text_generation_yi_34b_internvit_6b.sh)
- [examples/multimodal/run_text_generation.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/run_text_generation.py)
- [examples/multimodal/text_generation_mistral_clip.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/text_generation_mistral_clip.sh)

<a id="source-E14"></a>
### 图像理解评测

[查看验证记录](validation.md#task-E14)

- [examples/multimodal/evaluation/evaluate_ai2d.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_ai2d.py)
- [examples/multimodal/evaluation/evaluate_chartqa.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_chartqa.py)
- [examples/multimodal/evaluation/evaluate_coco.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_coco.py)
- [examples/multimodal/evaluation/evaluate_infovqa.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_infovqa.py)
- [examples/multimodal/evaluation/evaluate_mathvista.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_mathvista.py)
- [examples/multimodal/evaluation/evaluate_mmmu.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_mmmu.py)
- [examples/multimodal/evaluation/evaluate_ocrbench.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_ocrbench.py)
- [examples/multimodal/evaluation/evaluate_ocrbench_v2.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_ocrbench_v2.py)
- [examples/multimodal/evaluation/evaluate_rd_tablebench.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_rd_tablebench.py)
- [examples/multimodal/evaluation/evaluate_realworldqa.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_realworldqa.py)
- [examples/multimodal/evaluation/evaluate_spdocvqa.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_spdocvqa.py)
- [examples/multimodal/evaluation/evaluate_textvqa.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_textvqa.py)
- [examples/multimodal/evaluation/evaluate_vqav2.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_vqav2.py)

<a id="source-E15"></a>
### 视频理解评测

[查看验证记录](validation.md#task-E15)

- [examples/multimodal/evaluation/evaluate_video_motionbench.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_motionbench.py)
- [examples/multimodal/evaluation/evaluate_video_mvbench.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_mvbench.py)
- [examples/multimodal/evaluation/evaluate_video_phys_game_bench.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_phys_game_bench.py)

<a id="source-E16"></a>
### GPT 知识蒸馏

[查看验证记录](validation.md#task-E16)

- [examples/export/knowledge_distillation/pretrain_gpt_modelopt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/knowledge_distillation/pretrain_gpt_modelopt.py)

<a id="source-E17"></a>
### ModelOpt 模型转换

[查看验证记录](validation.md#task-E17)

- [examples/post_training/modelopt/convert.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/convert.sh)
- [examples/post_training/modelopt/convert_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/convert_model.py)

<a id="source-E18"></a>
### ModelOpt 量化

[查看验证记录](validation.md#task-E18)

- [examples/post_training/modelopt/quantize.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/quantize.py)
- [examples/post_training/modelopt/quantize.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/quantize.sh)

<a id="source-E19"></a>
### ModelOpt 模型导出

[查看验证记录](validation.md#task-E19)

- [examples/post_training/modelopt/export.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/export.py)
- [examples/post_training/modelopt/export.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/export.sh)

<a id="source-E20"></a>
### TensorRT-LLM 模型导出

[查看验证记录](validation.md#task-E20)

- [examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py)
- [examples/export/trtllm_export/single_device_export/gpt_single_device_cpu_export.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/trtllm_export/single_device_export/gpt_single_device_cpu_export.py)

<a id="source-D01"></a>
### 零样本语言模型评测

[查看验证记录](validation.md#task-D01)

- [tasks/zeroshot_gpt/datasets.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/datasets.py)
- [tasks/zeroshot_gpt/detokenizer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/detokenizer.py)
- [tasks/zeroshot_gpt/evaluate.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/evaluate.py)

<a id="source-D02"></a>
### GLUE 文本分类微调

[查看验证记录](validation.md#task-D02)

- [tasks/glue/data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/data.py)
- [tasks/glue/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/finetune.py)
- [tasks/glue/mnli.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/mnli.py)
- [tasks/glue/qqp.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/qqp.py)

<a id="source-D03"></a>
### RACE 阅读理解微调

[查看验证记录](validation.md#task-D03)

- [tasks/race/data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/race/data.py)
- [tasks/race/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/race/finetune.py)

<a id="source-D04"></a>
### 开放域问答检索评测

[查看验证记录](validation.md#task-D04)

- [tasks/orqa/evaluate_orqa.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/evaluate_orqa.py)
- [tasks/orqa/evaluate_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/evaluate_utils.py)
- [tasks/orqa/unsupervised/nq.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/unsupervised/nq.py)
- [tasks/orqa/unsupervised/qa_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/unsupervised/qa_utils.py)
- [tasks/orqa/unsupervised/tokenizers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/unsupervised/tokenizers.py)

<a id="source-D05"></a>
### 问答检索器监督微调

[查看验证记录](validation.md#task-D05)

- [tasks/orqa/supervised/data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/data.py)
- [tasks/orqa/supervised/eval_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/eval_utils.py)
- [tasks/orqa/supervised/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/finetune.py)

<a id="source-D06"></a>
### 视觉分类微调

[查看验证记录](validation.md#task-D06)

- [tasks/vision/classification/classification.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/classification/classification.py)
- [tasks/vision/classification/eval_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/classification/eval_utils.py)

<a id="source-D07"></a>
### 语义分割微调

[查看验证记录](validation.md#task-D07)

- [tasks/vision/segmentation/cityscapes.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/cityscapes.py)
- [tasks/vision/segmentation/data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/data.py)
- [tasks/vision/segmentation/finetune_segformer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/finetune_segformer.py)
- [tasks/vision/segmentation/finetune_setr.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/finetune_setr.py)
- [tasks/vision/segmentation/metrics.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/metrics.py)
- [tasks/vision/segmentation/seg_heads.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/seg_heads.py)
- [tasks/vision/segmentation/seg_models.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/seg_models.py)
- [tasks/vision/segmentation/transforms.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/transforms.py)
- [tasks/vision/segmentation/utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/utils.py)

<a id="source-D08"></a>
### GPT 量化校准

[查看验证记录](validation.md#task-D08)

- [tasks/quantize/calibrate_gpt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/quantize/calibrate_gpt.py)

<a id="source-D12"></a>
### 分类器集成评测

[查看验证记录](validation.md#task-D12)

- [tasks/ensemble_classifier.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/ensemble_classifier.py)

<a id="source-D09"></a>
### MSDP 提示生成与评测

[查看验证记录](validation.md#task-D09)

- [examples/academic_paper_scripts/msdp/data_processing.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/msdp/data_processing.sh)
- [examples/academic_paper_scripts/msdp/eval_knwl_generation.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/msdp/eval_knwl_generation.sh)
- [examples/academic_paper_scripts/msdp/eval_resp_generation.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/msdp/eval_resp_generation.sh)
- [examples/academic_paper_scripts/msdp/prep_resp_gen.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/msdp/prep_resp_gen.sh)
- [examples/academic_paper_scripts/msdp/prompt_knwl_gen.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/msdp/prompt_knwl_gen.sh)
- [examples/academic_paper_scripts/msdp/prompt_resp_gen.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/msdp/prompt_resp_gen.sh)
- [tasks/msdp/evaluate.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/msdp/evaluate.py)
- [tasks/msdp/main.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/msdp/main.py)
- [tasks/msdp/metrics.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/msdp/metrics.py)
- [tasks/msdp/preprocessing.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/msdp/preprocessing.py)
- [tasks/msdp/prompt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/msdp/prompt.py)

<a id="source-D10"></a>
### 语言模型去毒训练与生成

[查看验证记录](validation.md#task-D10)

- [examples/academic_paper_scripts/detxoify_lm/annotations/filter-selfgeneration.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/annotations/filter-selfgeneration.py)
- [examples/academic_paper_scripts/detxoify_lm/annotations/perspective_api_annotate.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/annotations/perspective_api_annotate.py)
- [examples/academic_paper_scripts/detxoify_lm/annotations/preprocess.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/annotations/preprocess.sh)
- [examples/academic_paper_scripts/detxoify_lm/finetune_gpt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/finetune_gpt.py)
- [examples/academic_paper_scripts/detxoify_lm/finetune_gpt_distributed-1.3b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/finetune_gpt_distributed-1.3b.sh)
- [examples/academic_paper_scripts/detxoify_lm/generate-1.3b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/generate-1.3b.sh)
- [examples/academic_paper_scripts/detxoify_lm/generate_samples_gpt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/generate_samples_gpt.py)
- [examples/academic_paper_scripts/detxoify_lm/perspective_api.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/perspective_api.py)
- [examples/academic_paper_scripts/detxoify_lm/self_generation/selfgenerate-1.3b-unconditional.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/self_generation/selfgenerate-1.3b-unconditional.sh)

<a id="source-D11"></a>
### SC21 论文性能实验

[查看验证记录](validation.md#task-D11)

- [examples/academic_paper_scripts/sc21/CONFIG.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/CONFIG.sh)
- [examples/academic_paper_scripts/sc21/SBATCH.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/SBATCH.sh)
- [examples/academic_paper_scripts/sc21/SRUN.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/SRUN.sh)
- [examples/academic_paper_scripts/sc21/run_figure_11.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_11.sh)
- [examples/academic_paper_scripts/sc21/run_figure_12.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_12.sh)
- [examples/academic_paper_scripts/sc21/run_figure_13.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_13.sh)
- [examples/academic_paper_scripts/sc21/run_figure_14.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_14.sh)
- [examples/academic_paper_scripts/sc21/run_figure_15.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_15.sh)
- [examples/academic_paper_scripts/sc21/run_figure_16.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_16.sh)
- [examples/academic_paper_scripts/sc21/run_figure_17.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_17.sh)
- [examples/academic_paper_scripts/sc21/run_figure_18.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_18.sh)
- [examples/academic_paper_scripts/sc21/run_table_1.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_table_1.sh)

<a id="source-inference-utils"></a>
### 推理辅助代码

- [examples/inference/gpt/utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/utils.py)

<a id="source-multimodal-utils"></a>
### 多模态数据及模型组件

- [examples/multimodal/config.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/config.py)
- [examples/multimodal/dataloader_provider.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/dataloader_provider.py)
- [examples/multimodal/dataset_helpers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/dataset_helpers.py)
- [examples/multimodal/energon_util.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/energon_util.py)
- [examples/multimodal/evaluation/evaluation_datasets.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluation_datasets.py)
- [examples/multimodal/evaluation/mmmu_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/mmmu_utils.py)
- [examples/multimodal/image_processing.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/image_processing.py)
- [examples/multimodal/layer_scaling.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/layer_scaling.py)
- [examples/multimodal/layer_specs.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/layer_specs.py)
- [examples/multimodal/model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model.py)
- [examples/multimodal/multimodal_args.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/multimodal_args.py)
- [examples/multimodal/nvlm/internvit.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/internvit.py)
- [examples/multimodal/radio/radio_g.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/radio/radio_g.py)

<a id="source-modelopt-config"></a>
### ModelOpt 启动配置

- [examples/post_training/modelopt/conf/arguments.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/arguments.sh)
- [examples/post_training/modelopt/conf/deepseek-ai/DeepSeek-R1.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/deepseek-ai/DeepSeek-R1.sh)
- [examples/post_training/modelopt/conf/deepseek-ai/DeepSeek-V2-Lite.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/deepseek-ai/DeepSeek-V2-Lite.sh)
- [examples/post_training/modelopt/conf/meta-llama/Llama-3.1-8B-Instruct.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/meta-llama/Llama-3.1-8B-Instruct.sh)
- [examples/post_training/modelopt/conf/meta-llama/Llama-3.2-1B-Instruct.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/meta-llama/Llama-3.2-1B-Instruct.sh)
- [examples/post_training/modelopt/conf/nvidia/Nemotron-Mini-4B-Instruct.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/nvidia/Nemotron-Mini-4B-Instruct.sh)

<a id="source-task-utils"></a>
### 下游任务的共用入口及工具

- [tasks/data_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/data_utils.py)
- [tasks/eval_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/eval_utils.py)
- [tasks/finetune_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/finetune_utils.py)
- [tasks/main.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/main.py)
- [tasks/vision/finetune_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/finetune_utils.py)
- [tasks/vision/main.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/main.py)

<a id="source-pipelines"></a>
### 功能测试执行脚本

- [tests/functional_tests/python_test_utils/test_regular_pipeline.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/python_test_utils/test_regular_pipeline.py)
- [tests/functional_tests/python_test_utils/test_resume_checkpoint_pipeline.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/python_test_utils/test_resume_checkpoint_pipeline.py)
- [tests/functional_tests/test_cases/common/ckpt_converter/__main__.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/common/ckpt_converter/__main__.py)

<a id="source-legacy"></a>
### 旧版 Megatron 测试

- [megatron/legacy/fused_kernels/tests/test_fused_kernels.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/fused_kernels/tests/test_fused_kernels.py)
- [megatron/legacy/mpu/tests/test_cross_entropy.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/mpu/tests/test_cross_entropy.py)
- [megatron/legacy/mpu/tests/test_data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/mpu/tests/test_data.py)
- [megatron/legacy/mpu/tests/test_initialize.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/mpu/tests/test_initialize.py)
- [megatron/legacy/mpu/tests/test_layers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/mpu/tests/test_layers.py)
- [megatron/legacy/mpu/tests/test_random.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/mpu/tests/test_random.py)

<a id="source-recipes"></a>
### 公开测试计划

- [tests/test_utils/recipes/bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml)
- [tests/test_utils/recipes/common.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/common.yaml)
- [tests/test_utils/recipes/gpt-modelopt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt-modelopt.yaml)
- [tests/test_utils/recipes/gpt-nemo.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt-nemo.yaml)
- [tests/test_utils/recipes/gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml)
- [tests/test_utils/recipes/moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml)
- [tests/test_utils/recipes/multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml)
- [tests/test_utils/recipes/t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml)
- [tests/test_utils/recipes/unit-tests.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/unit-tests.yaml)

<a id="source-ci"></a>
### 上游测试流程

- [.gitlab/stages/02.test.yml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/.gitlab/stages/02.test.yml)
- [.gitlab/stages/03.integration-tests.yml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/.gitlab/stages/03.integration-tests.yml)
- [.gitlab/stages/04.functional-tests.yml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/.gitlab/stages/04.functional-tests.yml)
