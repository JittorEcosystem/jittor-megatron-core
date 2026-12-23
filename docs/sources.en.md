# Upstream tests and examples

[中文](sources.md) · [English](sources.en.md)

[Support](support.en.md) · [Acceptance](testing.en.md) · [Validation](validation.en.md)

[NVIDIA Megatron-LM · 0.12.1 · a845aa7e12b3](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17)

Files, definitions and configurations measure different things. They cannot be added to obtain a test count.

| Upstream directory | Count | Scope |
|---|---:|---|
| [tests/unit_tests](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests) | 112 | Files matching `test_*.py`, of which 109 contain test definitions |
| [tests/functional_tests/test_cases](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases) | 193 | One per `model_config.yaml` |
| [examples](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples) | 116 | Python and shell files, including launchers and helpers |
| [tasks](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks) | 41 | Python files for downstream tasks and utilities |
| [Root pretraining scripts](support.en.md) | 10 | One per `pretrain_*.py` file |

[All 109 unit modules](validation.en.md#official-unit-modules) · [Functional test configurations](#functional-configs) · [Examples and task scripts](#scripts)

## How unit tests are counted

Modules and Test classes directly define 402 `test_` functions or methods, including 8 empty placeholders. The historical catalog also included 4 nested helpers. Parametrization expands cases, and dependencies and hardware affect collection and skips. Use the pytest report for the actual case count in each environment.

The [Unit test recipe](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/unit-tests.yaml) splits the suite into six groups. Each environment filters tests by marker.

### Files without active test definitions

- [tests/unit_tests/test_utilities.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_utilities.py) · Shared utilities
- [tests/unit_tests/transformer/test_attention_packed_seq.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_attention_packed_seq.py) · Tests are commented out or enclosed in strings
- [tests/unit_tests/transformer/test_core_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_core_attention.py) · Tests are commented out or enclosed in strings

### Empty placeholders

- [test_t5_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_t5_model.py) · TestT5Model::test_no_post_process_forward, TestT5Model::test_no_preprocess_forward, TestT5Model::test_state_dict_for_save_checkpoint, TestT5Model::test_load_state_dict
- [test_a2a_token_dispatcher.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_a2a_token_dispatcher.py) · test_placeholder
- [test_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_attention.py) · TestParallelAttention::test_cpu_forward
- [test_multi_latent_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_multi_latent_attention.py) · TestParallelMLAAttention::test_cpu_forward
- [test_retro_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_retro_attention.py) · TestRetroAttention::test_cpu_forward

### Nested helpers

- [test_local.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_local.py) · TestLocalCheckpointing::test_failed_save::test_save_wrapper
- [test_serialization.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_serialization.py) · TestNonStrictLoad::test_missing_keys_raises_error_during_validation::test_error, TestNonStrictLoad::test_unexpected_keys_handling_during_validation::test_error
- [test_random.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_random.py) · test_checkpoint::test_forward

<a id="expanded-items"></a>
## Expanded test cases

For example, [test_model_configs.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_model_configs.py) has one test function. It checks three metrics for each of 193 configurations, yielding 579 cases.

With all imports available and no marker filters, the estimate is **1,599** items. With Transformer Engine 2.1.0 or later, two MoE files add a second [permute_fusion_params](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_token_dispatcher.py) option, giving **1,625** items.

[Per-file estimates](validation.en.md#official-unit-modules) include parametrization, fixture variants, inherited and re-exported tests, empty placeholders and items that may be skipped. Use [pytest in the target environment](testing.en.md) to measure collection and pass counts.


<a id="functional-configs"></a>
## Functional test configurations

Precision, parallel layout and restart options vary. Each configuration needs its own evidence.

The [public recipes](#source-recipes) name 144 configurations directly. The other 49 have no direct entry in those files. Select a recipe to see the matching line. [Upstream CI](#source-ci) also loads external recipes, so actual job counts vary.

| Family | Configurations |
|---|---:|
| [bert](#config-bert) | 15 |
| [common](#config-common) | 1 |
| [gpt](#config-gpt) | 123 |
| [gpt-nemo](#config-gpt-nemo) | 3 |
| [mixtral](#config-mixtral) | 4 |
| [moe](#config-moe) | 24 |
| [multimodal-llava](#config-multimodal-llava) | 7 |
| [t5](#config-t5) | 16 |

Regular 107 · Frozen resume 4 · Checkpoint resume 74 · Release 8

<a id="config-bert"></a>
### bert

| Upstream configuration | Type | Public recipe |
|---|---|---|
| [bert_mr_mcore_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_mcore_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | Regular | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L37) |
| [bert_mr_mcore_tp2_pp2_frozen_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_mcore_tp2_pp2_frozen_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | Frozen resume | Not listed |
| [bert_mr_mcore_tp2_pp2_local_spec_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_mcore_tp2_pp2_local_spec_dgx_a100_1N8G/model_config.yaml) | Regular | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L43) |
| [bert_mr_mcore_tp2_pp2_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_mcore_tp2_pp2_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L49) |
| [bert_mr_mcore_tp2_pp2_resume_torch_dist_local_spec_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_mcore_tp2_pp2_resume_torch_dist_local_spec_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L55) |
| [bert_mr_tp1_pp4_vp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_tp1_pp4_vp2_dgx_a100_1N8G/model_config.yaml) | Regular | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L61) |
| [bert_mr_tp1_pp4_vp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_tp1_pp4_vp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L67) |
| [bert_mr_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | Regular | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L73) |
| [bert_mr_tp2_pp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_mr_tp2_pp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L79) |
| [bert_nightly_dgx_a100_1N8G_mcore_tp1_pp2](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_nightly_dgx_a100_1N8G_mcore_tp1_pp2/model_config.yaml) | Regular | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L85) |
| [bert_nightly_dgx_a100_1N8G_mcore_tp1_pp4_vp2](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_nightly_dgx_a100_1N8G_mcore_tp1_pp4_vp2/model_config.yaml) | Regular | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L89) |
| [bert_nightly_dgx_a100_1N8G_mcore_tp4_pp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_nightly_dgx_a100_1N8G_mcore_tp4_pp1/model_config.yaml) | Regular | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L93) |
| [bert_nightly_dgx_a100_1N8G_tp1_pp2](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_nightly_dgx_a100_1N8G_tp1_pp2/model_config.yaml) | Regular | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L97) |
| [bert_nightly_dgx_a100_1N8G_tp4_pp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_nightly_dgx_a100_1N8G_tp4_pp1/model_config.yaml) | Regular | [bert.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/bert.yaml#L103) |
| [bert_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/bert/bert_release/model_config.yaml) | Release | Not listed |

<a id="config-common"></a>
### common

| Upstream configuration | Type | Public recipe |
|---|---|---|
| [ckpt_converter](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/common/ckpt_converter/model_config.yaml) | Regular | [common.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/common.yaml#L18) |

<a id="config-gpt"></a>
### gpt

| Upstream configuration | Type | Public recipe |
|---|---|---|
| [gpt3_15b_8t_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_15b_8t_release/model_config.yaml) | Release | Not listed |
| [gpt3_15b_8t_release_sm](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_15b_8t_release_sm/model_config.yaml) | Release | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_dist_optimizer_overlap_grad_reduce_param_gather](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_dist_optimizer_overlap_grad_reduce_param_gather/model_config.yaml) | Regular | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_fsdp2_resume_torch_dist_te](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_fsdp2_resume_torch_dist_te/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L42) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L46) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2_fp16](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2_fp16/model_config.yaml) | Regular | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2_resume_torch_dist](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp2_resume_torch_dist/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp4](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp4/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L54) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp4_resume_torch_dist](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp1_pp4_resume_torch_dist/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1/model_config.yaml) | Regular | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1_resume_torch/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L62) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1_resume_torch_dist](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp4_pp1_resume_torch_dist/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L66) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp1_dist_optimizer_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp1_dist_optimizer_overlap_grad_reduce/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L70) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp1_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp1_overlap_grad_reduce/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L74) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp2](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp2/model_config.yaml) | Regular | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp2_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp2_resume_torch/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L78) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4/model_config.yaml) | Regular | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_overlap_grad_reduce/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L82) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_resume_torch/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L86) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_vp1_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp1_pp4_vp1_overlap_grad_reduce/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L90) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_overlap_grad_reduce/model_config.yaml) | Regular | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_resume_torch_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_resume_torch_overlap_grad_reduce/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L94) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1/model_config.yaml) | Regular | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1_overlap_grad_reduce](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1_overlap_grad_reduce/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L98) |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_nightly_dgx_a100_1N8G_tp4_pp1_resume_torch/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L102) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_nondet_tp1_pp1_fp8_no_model_parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_nondet_tp1_pp1_fp8_no_model_parallel/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L109) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp1_bf16_baseline](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp1_bf16_baseline/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L113) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp1_fp8_no_model_parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp1_fp8_no_model_parallel/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L117) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp2_fp8_pp](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp1_pp2_fp8_pp/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L121) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_fp8_tp_pp](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_fp8_tp_pp/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L125) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_fp8_tp_pp_sp](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_fp8_tp_pp_sp/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L129) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_native_fp8_tp_pp_sp](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp2_pp2_native_fp8_tp_pp_sp/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L133) |
| [gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp4_pp2_fp8_tp_pp](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_345m_weekly_dgx_h100_1N8G_mcore_tp4_pp2_fp8_tp_pp/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L137) |
| [gpt3_7b_mr_dgx_a100_1N8G_tp1_pp4_memory_speed](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_7b_mr_dgx_a100_1N8G_tp1_pp4_memory_speed/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L478) |
| [gpt3_7b_mr_dgx_a100_1N8G_tp4_pp1_memory_speed](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_7b_mr_dgx_a100_1N8G_tp4_pp1_memory_speed/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L484) |
| [gpt3_mr_mcore_te_tp1_pp1_dist_optimizer_no_mmap_bin_files_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_dist_optimizer_no_mmap_bin_files_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L145) |
| [gpt3_mr_mcore_te_tp1_pp1_frozen_resume_torch_dist_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_frozen_resume_torch_dist_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L549) |
| [gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L151) |
| [gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_dist_optimizer_no_mmap_bin_files_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_dist_optimizer_no_mmap_bin_files_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_uniform_full_recompute_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_resume_torch_dist_uniform_full_recompute_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L157) |
| [gpt3_mr_mcore_te_tp1_pp1_uniform_full_recompute_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp1_uniform_full_recompute_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L163) |
| [gpt3_mr_mcore_te_tp1_pp2_cp4_a2a_p2p_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_cp4_a2a_p2p_nondeterministic_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L169) |
| [gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_cp4_a2a_p2p_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_cp4_a2a_p2p_nondeterministic_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L175) |
| [gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_rope_embeddings_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_rope_embeddings_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L181) |
| [gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_rope_embeddings_interleaved_no_fusion_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_rope_embeddings_interleaved_no_fusion_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L187) |
| [gpt3_mr_mcore_te_tp1_pp2_rope_embeddings_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_rope_embeddings_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L193) |
| [gpt3_mr_mcore_te_tp1_pp2_rope_embeddings_interleaved_no_fusion_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp2_rope_embeddings_interleaved_no_fusion_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L199) |
| [gpt3_mr_mcore_te_tp1_pp4_disable_bias_linear_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_disable_bias_linear_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L205) |
| [gpt3_mr_mcore_te_tp1_pp4_frozen_resume_torch_dist_swiglu_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_frozen_resume_torch_dist_swiglu_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L553) |
| [gpt3_mr_mcore_te_tp1_pp4_persistent_ckpt_disable_bias_linear_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_persistent_ckpt_disable_bias_linear_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L211) |
| [gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_disable_bias_linear_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_disable_bias_linear_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L217) |
| [gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_persistent_disable_bias_linear_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_persistent_disable_bias_linear_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L223) |
| [gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_sequence_parallel_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_sequence_parallel_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L229) |
| [gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_swiglu_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_swiglu_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_untie_embeddings_and_outputs_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_resume_torch_dist_untie_embeddings_and_outputs_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L241) |
| [gpt3_mr_mcore_te_tp1_pp4_sequence_parallel_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_sequence_parallel_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L247) |
| [gpt3_mr_mcore_te_tp1_pp4_swiglu_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_swiglu_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L253) |
| [gpt3_mr_mcore_te_tp1_pp4_untie_embeddings_and_outputs_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_untie_embeddings_and_outputs_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L259) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_calculate_per_token_loss_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_calculate_per_token_loss_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L265) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_decoupled_lr_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_decoupled_lr_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L271) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_param_gather_overlap_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_param_gather_overlap_optimizer_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L509) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_untied_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_dist_optimizer_overlap_grad_reduce_untied_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_decoupled_lr_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_decoupled_lr_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L277) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_calculate_per_token_loss_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_calculate_per_token_loss_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L283) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L289) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L295) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L301) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_untied_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_untied_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L307) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_tunable_overlap_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_resume_torch_dist_tunable_overlap_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L313) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_tunable_overlap_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_tunable_overlap_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L319) |
| [gpt3_mr_mcore_te_tp1_pp4_vp1_uneven_pipeline_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp1_uneven_pipeline_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L325) |
| [gpt3_mr_mcore_te_tp1_pp4_vp2_account_for_embedding_loss_in_pipeline_split_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp1_pp4_vp2_account_for_embedding_loss_in_pipeline_split_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L331) |
| [gpt3_mr_mcore_te_tp2_pp1_cp2_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_cp2_nondeterministic_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L505) |
| [gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L558) |
| [gpt3_mr_mcore_te_tp2_pp1_fsdp2_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_fsdp2_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_mr_mcore_te_tp2_pp1_multi_dist_optimizer_instances_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_multi_dist_optimizer_instances_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L337) |
| [gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_multi_dist_optimizer_instances_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_multi_dist_optimizer_instances_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L343) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_calculate_per_token_loss_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_calculate_per_token_loss_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L357) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_calculate_per_token_loss_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_calculate_per_token_loss_nondeterministic_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L377) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L349) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_calculate_per_token_loss_dp_last_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_calculate_per_token_loss_dp_last_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L361) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_calculate_per_token_loss_nondeterministic_dp_last_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_calculate_per_token_loss_nondeterministic_dp_last_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L383) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_dp_last_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_dp_last_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L353) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_nondeterministic_dp_last_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_etp4_nondeterministic_dp_last_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L371) |
| [gpt3_mr_mcore_te_tp2_pp2_cp2_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cp2_nondeterministic_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L365) |
| [gpt3_mr_mcore_te_tp2_pp2_cross_entropy_loss_fusion_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_cross_entropy_loss_fusion_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp2_pp2_ddp_average_in_collective_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_ddp_average_in_collective_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp2_pp2_defer_embedding_wgrad_compute_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_defer_embedding_wgrad_compute_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L515) |
| [gpt3_mr_mcore_te_tp2_pp2_mla_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_mla_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L414) |
| [gpt3_mr_mcore_te_tp2_pp2_no_create_attention_mask_in_dataloader_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_no_create_attention_mask_in_dataloader_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp2_pp2_no_mmap_bin_files_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_no_mmap_bin_files_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L396) |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_cp2_nondeterministic_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_cross_entropy_loss_fusion_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_cross_entropy_loss_fusion_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_ddp_average_in_collective_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_ddp_average_in_collective_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L418) |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_defer_embedding_wgrad_compute_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_defer_embedding_wgrad_compute_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L424) |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L430) |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_no_create_attention_mask_in_dataloader_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_no_create_attention_mask_in_dataloader_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L436) |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_no_mmap_bin_files_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_no_mmap_bin_files_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_reshard_1x4xNone_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_pp2_resume_torch_dist_reshard_1x4xNone_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L442) |
| [gpt3_mr_mcore_te_tp2_zp_z3_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp2_zp_z3_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L490) |
| [gpt3_mr_mcore_te_tp4_pp1_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp4_pp1_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L519) |
| [gpt3_mr_mcore_te_tp4_pp1_qk_layernorm_test_mode_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_qk_layernorm_test_mode_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L448) |
| [gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_dist_optimizer_overlap_grad_reduce_param_gather_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L523) |
| [gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_qk_layernorm_test_mode_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp1_resume_torch_dist_qk_layernorm_test_mode_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L454) |
| [gpt3_mr_mcore_te_tp4_pp2_frozen_resume_torch_dist_reshard_8x1xNone_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp2_frozen_resume_torch_dist_reshard_8x1xNone_dgx_a100_1N8G/model_config.yaml) | Frozen resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L545) |
| [gpt3_mr_mcore_te_tp4_pp2_resume_torch_dist_reshard_8x1xNone_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_te_tp4_pp2_resume_torch_dist_reshard_8x1xNone_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L533) |
| [gpt3_mr_mcore_tp2_pp2_resume_torch_dist_uninstall_te_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_tp2_pp2_resume_torch_dist_uninstall_te_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_mr_mcore_tp2_pp2_uninstall_te_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_mcore_tp2_pp2_uninstall_te_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L460) |
| [gpt3_mr_te_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_te_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L529) |
| [gpt3_mr_te_tp2_pp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_te_tp2_pp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L466) |
| [gpt3_mr_tp1_pp4_vp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_tp1_pp4_vp1_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L537) |
| [gpt3_mr_tp1_pp4_vp1_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_tp1_pp4_vp1_resume_torch_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L472) |
| [gpt3_mr_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt.yaml#L541) |
| [gpt3_mr_tp2_pp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_mr_tp2_pp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_nightly_mcore_te_tp2_pp1_modelopt_distill_resume](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt/gpt3_nightly_mcore_te_tp2_pp1_modelopt_distill_resume/model_config.yaml) | Checkpoint resume | [gpt-modelopt.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt-modelopt.yaml#L36) |

<a id="config-gpt-nemo"></a>
### gpt-nemo

| Upstream configuration | Type | Public recipe |
|---|---|---|
| [gpt3-nemo_126m_mr_mbs1_gbs8_mcore_te_8experts_tp2_ep2_pp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt-nemo/gpt3-nemo_126m_mr_mbs1_gbs8_mcore_te_8experts_tp2_ep2_pp1_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt-nemo.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt-nemo.yaml#L42) |
| [gpt3-nemo_126m_mr_mbs1_gbs8_mcore_te_tp2_pp4_vp3_seq_par_overlap_p2p_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt-nemo/gpt3-nemo_126m_mr_mbs1_gbs8_mcore_te_tp2_pp4_vp3_seq_par_overlap_p2p_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt-nemo.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt-nemo.yaml#L34) |
| [gpt3-nemo_126m_mr_mbs4_gbs64_mcore_te_tp1_pp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/gpt-nemo/gpt3-nemo_126m_mr_mbs4_gbs64_mcore_te_tp1_pp1_dgx_a100_1N8G/model_config.yaml) | Regular | [gpt-nemo.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/gpt-nemo.yaml#L38) |

<a id="config-mixtral"></a>
### mixtral

| Upstream configuration | Type | Public recipe |
|---|---|---|
| [mixtral_8x22b_tp2pp8ep8vpp1_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/mixtral/mixtral_8x22b_tp2pp8ep8vpp1_release/model_config.yaml) | Release | Not listed |
| [mixtral_8x7b_alltoall_tp2pp4ep4_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/mixtral/mixtral_8x7b_alltoall_tp2pp4ep4_release/model_config.yaml) | Release | Not listed |
| [mixtral_8x7b_alltoall_tp2pp4ep4_release_sm](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/mixtral/mixtral_8x7b_alltoall_tp2pp4ep4_release_sm/model_config.yaml) | Release | Not listed |
| [mixtral_8x7b_tp1pp4ep8vpp8_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/mixtral/mixtral_8x7b_tp1pp4ep8vpp8_release/model_config.yaml) | Release | Not listed |

<a id="config-moe"></a>
### moe

| Upstream configuration | Type | Public recipe |
|---|---|---|
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_cp2_pp2_ep2_te_4experts2parallel_nondeterministic](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_cp2_pp2_ep2_te_4experts2parallel_nondeterministic/model_config.yaml) | Regular | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L59) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_cp2_pp2_ep2_te_4experts2parallel_nondeterministic_dp_last](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_cp2_pp2_ep2_te_4experts2parallel_nondeterministic_dp_last/model_config.yaml) | Regular | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L63) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_cp2_pp2_ep2_te_4experts2parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_cp2_pp2_ep2_te_4experts2parallel/model_config.yaml) | Regular | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L43) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_cp2_pp2_ep2_te_4experts2parallel_dp_last](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_cp2_pp2_ep2_te_4experts2parallel_dp_last/model_config.yaml) | Regular | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L55) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_etp2_te_4experts2parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_etp2_te_4experts2parallel/model_config.yaml) | Regular | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L47) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_etp2_te_4experts2parallel_dp_last](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_etp2_te_4experts2parallel_dp_last/model_config.yaml) | Regular | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L51) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_resume_torch_dist_te_4experts2parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_resume_torch_dist_te_4experts2parallel/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_te_4experts2parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_ep2_te_4experts2parallel/model_config.yaml) | Regular | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L39) |
| [gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_resume_torch_dist_te_2experts](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_mcore_tp2_pp2_resume_torch_dist_te_2experts/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_resume_torch_4experts](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_345m_nightly_dgx_a100_1N8G_tp2_pp2_resume_torch_4experts/model_config.yaml) | Checkpoint resume | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L67) |
| [gpt3_moe_mr_mcore_te_ep8_resume_torch_dist_dist_optimizer](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_moe_mr_mcore_te_ep8_resume_torch_dist_dist_optimizer/model_config.yaml) | Checkpoint resume | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L140) |
| [gpt3_moe_mr_mcore_te_tp4_ep2_etp2_pp2_resume_torch_dist_dist_optimizer](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_moe_mr_mcore_te_tp4_ep2_etp2_pp2_resume_torch_dist_dist_optimizer/model_config.yaml) | Checkpoint resume | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L144) |
| [gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_reshard_2x1x4_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp1_pp2_resume_torch_dist_reshard_2x1x4_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L82) |
| [gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | Frozen resume | Not listed |
| [gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_te_8experts2parallel_groupedGEMM_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_frozen_resume_torch_dist_te_8experts2parallel_groupedGEMM_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L86) |
| [gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_groupedGEMM_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_groupedGEMM_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_top2router_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_resume_torch_dist_te_8experts2parallel_top2router_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |
| [gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_ddp_average_in_collective_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_ddp_average_in_collective_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_dist_optimizer_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_overlap_grad_reduce_param_gather_groupedGEMM_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_overlap_grad_reduce_param_gather_groupedGEMM_dgx_a100_1N8G/model_config.yaml) | Regular | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L92) |
| [gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_top2router_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_te_8experts2parallel_top2router_dgx_a100_1N8G/model_config.yaml) | Regular | Not listed |
| [gpt3_mr_mcore_te_tp2_pp1_te_8experts_etp1_ep4_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_pp1_te_8experts_etp1_ep4_dgx_a100_1N8G/model_config.yaml) | Regular | [moe.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/moe.yaml#L98) |
| [gpt3_mr_mcore_te_tp2_zp_z3_resume_torch_dist_te_8experts2parallel_top2router_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/moe/gpt3_mr_mcore_te_tp2_zp_z3_resume_torch_dist_te_8experts2parallel_top2router_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | Not listed |

<a id="config-multimodal-llava"></a>
### multimodal-llava

| Upstream configuration | Type | Public recipe |
|---|---|---|
| [multimodal_llava_mr_mcore_te_tp1_pp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp1_pp1_dgx_a100_1N8G/model_config.yaml) | Regular | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L36) |
| [multimodal_llava_mr_mcore_te_tp2_pp3_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp2_pp3_dgx_a100_1N8G/model_config.yaml) | Regular | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L42) |
| [multimodal_llava_mr_mcore_te_tp4_pp1_etp3_dgx_a100_1N7G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp4_pp1_etp3_dgx_a100_1N7G/model_config.yaml) | Regular | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L48) |
| [multimodal_llava_mr_mcore_te_tp4_pp1_freeze_vit_freeze_lm_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp4_pp1_freeze_vit_freeze_lm_dgx_a100_1N8G/model_config.yaml) | Regular | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L54) |
| [multimodal_llava_mr_mcore_te_tp4_pp1_freeze_vit_freeze_lm_dist_opt_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp4_pp1_freeze_vit_freeze_lm_dist_opt_dgx_a100_1N8G/model_config.yaml) | Regular | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L60) |
| [multimodal_llava_mr_mcore_te_tp4_pp1_resume_torch_etp3_dgx_a100_1N7G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp4_pp1_resume_torch_etp3_dgx_a100_1N7G/model_config.yaml) | Checkpoint resume | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L66) |
| [multimodal_llava_mr_mcore_te_tp4_sp_cp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/multimodal-llava/multimodal_llava_mr_mcore_te_tp4_sp_cp2_dgx_a100_1N8G/model_config.yaml) | Regular | [multimodal-llava.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/multimodal-llava.yaml#L72) |

<a id="config-t5"></a>
### t5

| Upstream configuration | Type | Public recipe |
|---|---|---|
| [t5_220m_mr_mcore_te_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_te_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | Regular | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L35) |
| [t5_220m_mr_mcore_te_tp2_pp2_frozen_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_te_tp2_pp2_frozen_resume_torch_dgx_a100_1N8G/model_config.yaml) | Frozen resume | Not listed |
| [t5_220m_mr_mcore_te_tp2_pp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_te_tp2_pp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L41) |
| [t5_220m_mr_mcore_te_tp4_pp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_te_tp4_pp1_dgx_a100_1N8G/model_config.yaml) | Regular | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L47) |
| [t5_220m_mr_mcore_te_tp4_pp1_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_te_tp4_pp1_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L53) |
| [t5_220m_mr_mcore_tp2_pp2_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_tp2_pp2_dgx_a100_1N8G/model_config.yaml) | Regular | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L59) |
| [t5_220m_mr_mcore_tp2_pp2_resume_torch_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_tp2_pp2_resume_torch_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L63) |
| [t5_220m_mr_mcore_tp4_pp1_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_tp4_pp1_dgx_a100_1N8G/model_config.yaml) | Regular | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L69) |
| [t5_220m_mr_mcore_tp4_pp1_resume_torch_dist_dgx_a100_1N8G](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_mr_mcore_tp4_pp1_resume_torch_dist_dgx_a100_1N8G/model_config.yaml) | Checkpoint resume | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L75) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp1_pp1_vp1_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp1_pp1_vp1_resume_torch/model_config.yaml) | Checkpoint resume | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L81) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp2_pp1_vp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp2_pp1_vp1/model_config.yaml) | Regular | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L85) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp2_pp1_vp1_sequence_parallel](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_te_tp2_pp1_vp1_sequence_parallel/model_config.yaml) | Regular | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L89) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_vp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_vp1/model_config.yaml) | Regular | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L93) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_vp1_resume_torch](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_tp1_pp1_vp1_resume_torch/model_config.yaml) | Checkpoint resume | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L97) |
| [t5_220m_nightly_dgx_a100_1N8G_mcore_tp2_pp1_vp1](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_220m_nightly_dgx_a100_1N8G_mcore_tp2_pp1_vp1/model_config.yaml) | Regular | [t5.yaml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/test_utils/recipes/t5.yaml#L101) |
| [t5_release](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/t5/t5_release/model_config.yaml) | Release | Not listed |

<a id="scripts"></a>
## Examples, tasks and shared files

Each workflow groups related models and launchers. Shared utilities, functional runners and legacy tests are listed separately.

<a id="source-T002"></a>
### GPT pretraining

[View validation record](validation.en.md#task-T002)

- [examples/gpt3/train_gpt3_175b_distributed.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/gpt3/train_gpt3_175b_distributed.sh)
- [examples/mixtral/train_mixtral_8x7b_distributed.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/mixtral/train_mixtral_8x7b_distributed.sh)

<a id="source-T001"></a>
### BERT pretraining

[View validation record](validation.en.md#task-T001)

- [examples/bert/train_bert_340m_distributed.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/bert/train_bert_340m_distributed.sh)

<a id="source-T006"></a>
### T5 pretraining

[View validation record](validation.en.md#task-T006)

- [examples/t5/train_t5_220m_distributed.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/t5/train_t5_220m_distributed.sh)

<a id="source-T004"></a>
### Mamba pretraining

[View validation record](validation.en.md#task-T004)

- [examples/mamba/train.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/mamba/train.sh)

<a id="source-T005"></a>
### RETRO pretraining

[View validation record](validation.en.md#task-T005)

- [examples/retro/train_retro_2b_distributed.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/retro/train_retro_2b_distributed.sh)

<a id="source-E01"></a>
### Basic Megatron Core training loop

[View validation record](validation.en.md#task-E01)

- [examples/run_simple_mcore_train_loop.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/run_simple_mcore_train_loop.py)

<a id="source-E02"></a>
### GPT static batching

[View validation record](validation.en.md#task-E02)

- [examples/inference/gpt/gpt_static_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_static_inference.py)

<a id="source-E03"></a>
### GPT dynamic batching

[View validation record](validation.en.md#task-E03)

- [examples/inference/gpt/gpt_dynamic_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference.py)
- [examples/inference/gpt/gpt_dynamic_inference_12b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference_12b.sh)
- [examples/inference/gpt/gpt_dynamic_inference_357m.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference_357m.sh)

<a id="source-E04"></a>
### Text generation server

[View validation record](validation.en.md#task-E04)

- [examples/inference/run_text_generation_server_345M.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/run_text_generation_server_345M.sh)
- [examples/inference/run_text_generation_server_345M_8_tensor_parallel.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/run_text_generation_server_345M_8_tensor_parallel.sh)
- [examples/mamba/run_text_gen_server_8b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/mamba/run_text_gen_server_8b.sh)
- [examples/mamba/run_text_gen_server_8b_gpt3.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/mamba/run_text_gen_server_8b_gpt3.sh)

<a id="source-E05"></a>
### Llama and Mistral generation

[View validation record](validation.en.md#task-E05)

- [examples/inference/llama_mistral/huggingface_reference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/huggingface_reference.py)
- [examples/inference/llama_mistral/run_text_generation_llama3.1.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_llama3.1.sh)
- [examples/inference/llama_mistral/run_text_generation_llama3.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_llama3.sh)
- [examples/inference/llama_mistral/run_text_generation_mistral.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_mistral.sh)

<a id="source-E06"></a>
### T5 batch inference

[View validation record](validation.en.md#task-E06)

- [examples/inference/t5/simple_t5_batch_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/t5/simple_t5_batch_inference.py)

<a id="source-E07"></a>
### RETRO data preprocessing

[View validation record](validation.en.md#task-E07)

- [examples/retro/preprocess_data.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/retro/preprocess_data.sh)

<a id="source-E08"></a>
### Multimodal data conversion

[View validation record](validation.en.md#task-E08)

- [examples/multimodal/convert_llava_pretrain_to_wds.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/convert_llava_pretrain_to_wds.py)

<a id="source-E09"></a>
### Multimodal checkpoint merging

[View validation record](validation.en.md#task-E09)

- [examples/multimodal/combine_lm_vision_checkpoints.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/combine_lm_vision_checkpoints.sh)
- [examples/multimodal/combine_state_dicts.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/combine_state_dicts.py)

<a id="source-E10"></a>
### Vision encoder conversion and checks

[View validation record](validation.en.md#task-E10)

- [examples/multimodal/model_converter/clip_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/clip_converter.py)
- [examples/multimodal/model_converter/internvit_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/internvit_converter.py)
- [examples/multimodal/model_converter/radio_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/radio_converter.py)
- [examples/multimodal/model_converter/siglip_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/siglip_converter.py)
- [examples/multimodal/model_converter/vision_model_tester.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/vision_model_tester.py)

<a id="source-E21"></a>
### Multimodal pipeline checkpoint conversion

[View validation record](validation.en.md#task-E21)

- [examples/multimodal/nvlm/pp_checkpoint_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pp_checkpoint_converter.py)

<a id="source-E11"></a>
### Multimodal pretraining

[View validation record](validation.en.md#task-E11)

- [examples/multimodal/nvlm/pretrain_qwen20_72b_internvit_6b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pretrain_qwen20_72b_internvit_6b.sh)
- [examples/multimodal/nvlm/pretrain_yi_34b_internvit_6b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pretrain_yi_34b_internvit_6b.sh)
- [examples/multimodal/pretrain_mistral_clip.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/pretrain_mistral_clip.sh)
- [examples/multimodal/train.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/train.py)

<a id="source-E12"></a>
### Multimodal supervised fine-tuning

[View validation record](validation.en.md#task-E12)

- [examples/multimodal/nvlm/sft_34b_internvit.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/sft_34b_internvit.sh)
- [examples/multimodal/nvlm/sft_qwen20_72b_internvit_6b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/sft_qwen20_72b_internvit_6b.sh)
- [examples/multimodal/nvlm/sft_qwen2p5_7b_internvit_6b_video.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/sft_qwen2p5_7b_internvit_6b_video.sh)
- [examples/multimodal/sft_mistral_clip.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/sft_mistral_clip.sh)

<a id="source-E13"></a>
### Image and video conditioned generation

[View validation record](validation.en.md#task-E13)

- [examples/multimodal/nvlm/run_text_generation_qwen20_72b_internvit_6b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/run_text_generation_qwen20_72b_internvit_6b.sh)
- [examples/multimodal/nvlm/run_text_generation_qwen25_7b_internvit_video.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/run_text_generation_qwen25_7b_internvit_video.sh)
- [examples/multimodal/nvlm/run_text_generation_qwen25_7b_siglip.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/run_text_generation_qwen25_7b_siglip.sh)
- [examples/multimodal/nvlm/run_text_generation_yi_34b_internvit_6b.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/run_text_generation_yi_34b_internvit_6b.sh)
- [examples/multimodal/run_text_generation.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/run_text_generation.py)
- [examples/multimodal/text_generation_mistral_clip.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/text_generation_mistral_clip.sh)

<a id="source-E14"></a>
### Image understanding evaluation

[View validation record](validation.en.md#task-E14)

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
### Video understanding evaluation

[View validation record](validation.en.md#task-E15)

- [examples/multimodal/evaluation/evaluate_video_motionbench.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_motionbench.py)
- [examples/multimodal/evaluation/evaluate_video_mvbench.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_mvbench.py)
- [examples/multimodal/evaluation/evaluate_video_phys_game_bench.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_phys_game_bench.py)

<a id="source-E16"></a>
### GPT knowledge distillation

[View validation record](validation.en.md#task-E16)

- [examples/export/knowledge_distillation/pretrain_gpt_modelopt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/knowledge_distillation/pretrain_gpt_modelopt.py)

<a id="source-E17"></a>
### ModelOpt model conversion

[View validation record](validation.en.md#task-E17)

- [examples/post_training/modelopt/convert.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/convert.sh)
- [examples/post_training/modelopt/convert_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/convert_model.py)

<a id="source-E18"></a>
### ModelOpt quantization

[View validation record](validation.en.md#task-E18)

- [examples/post_training/modelopt/quantize.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/quantize.py)
- [examples/post_training/modelopt/quantize.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/quantize.sh)

<a id="source-E19"></a>
### ModelOpt model export

[View validation record](validation.en.md#task-E19)

- [examples/post_training/modelopt/export.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/export.py)
- [examples/post_training/modelopt/export.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/export.sh)

<a id="source-E20"></a>
### TensorRT-LLM export

[View validation record](validation.en.md#task-E20)

- [examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py)
- [examples/export/trtllm_export/single_device_export/gpt_single_device_cpu_export.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/trtllm_export/single_device_export/gpt_single_device_cpu_export.py)

<a id="source-D01"></a>
### Zero-shot language model evaluation

[View validation record](validation.en.md#task-D01)

- [tasks/zeroshot_gpt/datasets.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/datasets.py)
- [tasks/zeroshot_gpt/detokenizer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/detokenizer.py)
- [tasks/zeroshot_gpt/evaluate.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/evaluate.py)

<a id="source-D02"></a>
### GLUE fine-tuning

[View validation record](validation.en.md#task-D02)

- [tasks/glue/data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/data.py)
- [tasks/glue/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/finetune.py)
- [tasks/glue/mnli.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/mnli.py)
- [tasks/glue/qqp.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/qqp.py)

<a id="source-D03"></a>
### RACE reading comprehension

[View validation record](validation.en.md#task-D03)

- [tasks/race/data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/race/data.py)
- [tasks/race/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/race/finetune.py)

<a id="source-D04"></a>
### Open-domain retrieval evaluation

[View validation record](validation.en.md#task-D04)

- [tasks/orqa/evaluate_orqa.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/evaluate_orqa.py)
- [tasks/orqa/evaluate_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/evaluate_utils.py)
- [tasks/orqa/unsupervised/nq.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/unsupervised/nq.py)
- [tasks/orqa/unsupervised/qa_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/unsupervised/qa_utils.py)
- [tasks/orqa/unsupervised/tokenizers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/unsupervised/tokenizers.py)

<a id="source-D05"></a>
### Supervised retriever fine-tuning

[View validation record](validation.en.md#task-D05)

- [tasks/orqa/supervised/data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/data.py)
- [tasks/orqa/supervised/eval_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/eval_utils.py)
- [tasks/orqa/supervised/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/finetune.py)

<a id="source-D06"></a>
### Image classification fine-tuning

[View validation record](validation.en.md#task-D06)

- [tasks/vision/classification/classification.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/classification/classification.py)
- [tasks/vision/classification/eval_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/classification/eval_utils.py)

<a id="source-D07"></a>
### Semantic segmentation fine-tuning

[View validation record](validation.en.md#task-D07)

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
### GPT quantization calibration

[View validation record](validation.en.md#task-D08)

- [tasks/quantize/calibrate_gpt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/quantize/calibrate_gpt.py)

<a id="source-D12"></a>
### Classifier ensemble evaluation

[View validation record](validation.en.md#task-D12)

- [tasks/ensemble_classifier.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/ensemble_classifier.py)

<a id="source-D09"></a>
### MSDP prompting and evaluation

[View validation record](validation.en.md#task-D09)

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
### Language model detoxification

[View validation record](validation.en.md#task-D10)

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
### SC21 performance experiments

[View validation record](validation.en.md#task-D11)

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
### Inference utilities

- [examples/inference/gpt/utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/utils.py)

<a id="source-multimodal-utils"></a>
### Multimodal data and model components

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
### ModelOpt launch settings

- [examples/post_training/modelopt/conf/arguments.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/arguments.sh)
- [examples/post_training/modelopt/conf/deepseek-ai/DeepSeek-R1.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/deepseek-ai/DeepSeek-R1.sh)
- [examples/post_training/modelopt/conf/deepseek-ai/DeepSeek-V2-Lite.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/deepseek-ai/DeepSeek-V2-Lite.sh)
- [examples/post_training/modelopt/conf/meta-llama/Llama-3.1-8B-Instruct.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/meta-llama/Llama-3.1-8B-Instruct.sh)
- [examples/post_training/modelopt/conf/meta-llama/Llama-3.2-1B-Instruct.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/meta-llama/Llama-3.2-1B-Instruct.sh)
- [examples/post_training/modelopt/conf/nvidia/Nemotron-Mini-4B-Instruct.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/conf/nvidia/Nemotron-Mini-4B-Instruct.sh)

<a id="source-task-utils"></a>
### Shared entry points and task utilities

- [tasks/data_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/data_utils.py)
- [tasks/eval_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/eval_utils.py)
- [tasks/finetune_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/finetune_utils.py)
- [tasks/main.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/main.py)
- [tasks/vision/finetune_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/finetune_utils.py)
- [tasks/vision/main.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/main.py)

<a id="source-pipelines"></a>
### Functional test runners

- [tests/functional_tests/python_test_utils/test_regular_pipeline.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/python_test_utils/test_regular_pipeline.py)
- [tests/functional_tests/python_test_utils/test_resume_checkpoint_pipeline.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/python_test_utils/test_resume_checkpoint_pipeline.py)
- [tests/functional_tests/test_cases/common/ckpt_converter/__main__.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases/common/ckpt_converter/__main__.py)

<a id="source-legacy"></a>
### Legacy Megatron tests

- [megatron/legacy/fused_kernels/tests/test_fused_kernels.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/fused_kernels/tests/test_fused_kernels.py)
- [megatron/legacy/mpu/tests/test_cross_entropy.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/mpu/tests/test_cross_entropy.py)
- [megatron/legacy/mpu/tests/test_data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/mpu/tests/test_data.py)
- [megatron/legacy/mpu/tests/test_initialize.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/mpu/tests/test_initialize.py)
- [megatron/legacy/mpu/tests/test_layers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/mpu/tests/test_layers.py)
- [megatron/legacy/mpu/tests/test_random.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/megatron/legacy/mpu/tests/test_random.py)

<a id="source-recipes"></a>
### Public test recipes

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
### Upstream CI stages

- [.gitlab/stages/02.test.yml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/.gitlab/stages/02.test.yml)
- [.gitlab/stages/03.integration-tests.yml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/.gitlab/stages/03.integration-tests.yml)
- [.gitlab/stages/04.functional-tests.yml](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/.gitlab/stages/04.functional-tests.yml)
