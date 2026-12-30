# Validation records

[中文](validation.md) · [English](validation.en.md)

[Support](support.en.md) · [Acceptance](testing.en.md) · [Sources](sources.en.md)

**Verified** means the candidate passed the listed configuration. Small-model checks cover only the stated scale. **Partially verified** covers part of a workflow. **Host only** does not count as a device pass.

[Browse tasks by device](support.en.md) · [Latest runs](#workflow-runs)

See [acceptance criteria](testing.en.md), [original specifications](../support/scope.json) and [recorded evidence](../support/results.json).

[Jump to candidate unit test records](#official-unit-modules)

<a id="workflow-runs"></a>
## Latest runs · 2026-12-30

[Run records and source hashes](../support/evidence/official-workflows-20261230.json). Successful runs were compared with PyTorch and had zero Jittor fallbacks. Errors are maximum absolute differences.

<a id="run-E12"></a>
### [E12 · Multimodal supervised fine-tuning](#task-E12)

Single-device small Mistral/CLIP with synthetic inputs and an adapted training driver. After two projector warm-up steps, training resumed from a checkpoint for six fine-tuning steps. Twelve tensors changed each step. Loss matched after reloading all 29 tensors.

- **NVIDIA / CUDA** (319972) · Loss, gradient and weight errors were 0 / 5.96e-08 / 1.86e-09
- **Ascend** (23886) · Loss, gradient and weight errors were 9.54e-07 / 6.8e-07 / 1.3e-08

<a id="run-E13"></a>
### [E13 · Image and video conditioned generation](#task-E13)

Small Mistral/CLIP with random weights. Tokens and logits were compared on two single-frame and two double-frame synthetic samples using local layers and input or sampling adapters. No dataset accuracy was measured.

- **NVIDIA / CUDA** (319972) · MCore · All 16 tokens matched, logit error 4.47e-08
- **Ascend** (23888) · MCore · All 16 tokens matched, logit error 4.17e-07
- **Ascend** (23891) · Legacy · All 16 tokens matched, logit error 4.17e-07

<a id="run-E03"></a>
### [E03 · GPT dynamic batching](#task-E03)

Small GPT with the same checkpoint and normal, reversed and repeated requests. On Ascend both runtimes used per-request matrix multiplication and softmax in place of CUDA-specific attention, with adaptations for request length and cache reordering.

- **NVIDIA / CUDA** (320033) · The normal order matched. In reverse order Jittor indexed position 2 on axis 1 of size 2.
- **Ascend** (23897) · All 24 tokens matched, logit error 0.000977

<a id="checkpoint-continuity"></a>
## Small-model checkpoint continuity

[Receipts and candidate source hashes by entry point](../support/evidence/official-followup-20261229.json)

Each runtime compared 55 continuous steps with five more steps after restoring step 50. For all ten entries per trial, model and optimizer tensors matched exactly and the last five losses matched at log precision. Jittor recorded zero fallbacks. These small synthetic runs cover neither full-size acceptance nor every training state across runtimes.

| Device | Jobs | Entries per runtime | Model tensors | Optimizer tensors |
|---|---|---:|---:|---:|
| NVIDIA / CUDA | 312100 | 10 | 471 | 1720 |
| NVIDIA / CUDA | 312121 | 10 | 471 | 1720 |
| Ascend | 23238, 23251 | 10 | 471 | 1720 |

Ascend ICT uses both runtimes from retry 23251. Separate BERT and T5 restore checks matched on all eight ranks in each runtime. Jittor used deterministic HCCL for T5.

Across two independent CUDA trials, Jittor Mamba logged a maximum loss difference of 0.000018 over the last five steps. In a separate RTX 4090 check, fixing one Triton backward kernel configuration for the tested shape in Jittor gave reproducible model, optimizer and logged losses within each runtime over three launches.

<a id="ascend-numerics"></a>
## Cross-runtime numerical comparisons on Ascend

- [Four-expert GPT](#task-T002) ran for 50 steps on eight devices. PyTorch retained its default AdamW and norms. Adjusting the order of FP32 updates and norm reductions in the Jittor candidate reduced routing mismatches from 299,496 to zero across 19,660,800 rank-level decisions in each of two trials. Training and evaluation losses matched. The second trial compared 400 gradient and parameter digests each, sampling elements at steps 1, 2, 3, 5 and 50. Optimizer internals were not checked at every step.
- [RACE](#task-D03) used adapted legacy interfaces and deterministic execution. Two trials ran three seeds for 8 steps each. Each trial matched 432 gradients, 432 updated parameters, 24 losses and option scores for 36 synthetic questions. Real-data accuracy was not measured.

Both comparisons used synthetic inputs and candidate implementations with zero Jittor fallbacks. Separately, [U048](#unit-U048) failed on both runtimes due to an exact floating-point assertion and first-step end tokens.

<a id="short-training"></a>
## Short candidate training runs

Each backend used one device and small FP16 models for two training steps and one resumed step. The tables show final loss and updated parameter tensor counts. Initialization differed across runs, so losses cannot establish numerical parity.

Short runs are tracked separately. Full acceptance requires 50 training steps, five resumed steps and a numerical comparison.

### CUDA

| Script | PyTorch loss | Jittor loss | Updated tensors (PyTorch / Jittor) |
|---|---:|---:|---:|
| [BERT pretraining](#task-T001) | 7.08231 | 7.0585 | 38 / 38 |
| [GPT pretraining](#task-T002) | 10.8567 | 10.8534 | 28 / 28 |
| [ICT retrieval pretraining](#task-T003) | 1.81847 | 5.41134 | 57 / 57 |
| [Mamba pretraining](#task-T004) | 9.73637 | 9.76337 | 10 / 9 |
| [RETRO pretraining](#task-T005) | 7.04908 | 7.04937 | 114 / 114 |
| [T5 pretraining](#task-T006) | 6.96087 | 6.98358 | 41 / 41 |
| [Vision classification pretraining](#task-T007) | 0.350562 | 0.613013 | 33 / 33 |
| [DINO pretraining](#task-T008) | 10.9872 | 10.7328 | 71 / 71 |
| [Vision inpainting pretraining](#task-T009) | 0.573393 | 0.579375 | 26 / 26 |
| [Vision-language pretraining](#task-T010) | 9.71912 | 9.74962 | 37 / 37 |

### Ascend

| Script | PyTorch loss | Jittor loss | Updated tensors (PyTorch / Jittor) |
|---|---:|---:|---:|
| [BERT pretraining](#task-T001) | 7.06636 | 7.02786 | 38 / 38 |
| [GPT pretraining](#task-T002) | 10.8462 | 10.8543 | 28 / 28 |
| [ICT retrieval pretraining](#task-T003) | 1.28877 | 0.692642 | 58 / 57 |
| [Mamba pretraining](#task-T004) | 9.71365 | 9.73168 | 10 / 9 |
| [RETRO pretraining](#task-T005) | 7.05023 | 7.04796 | 114 / 114 |
| [T5 pretraining](#task-T006) | 6.99372 | 7.03216 | 41 / 41 |
| [Vision classification pretraining](#task-T007) | 0.844968 | 0.622227 | 33 / 33 |
| [DINO pretraining](#task-T008) | 11.1341 | 10.9898 | 71 / 71 |
| [Vision inpainting pretraining](#task-T009) | 0.69713 | 0.719046 | 26 / 26 |
| [Vision-language pretraining](#task-T010) | 9.71518 | 9.73458 | 37 / 37 |

The Mamba row counts changes in low-precision model tensors. All 12 FP32 master tensors changed in both runtimes on both devices.

[Short run data and receipt digests](../support/evidence/official-snapshots-20261223.json)

<a id="release-acceptance"></a>
## Pinned release acceptance

The pinned release awaits full-scale acceptance for the unit suite and ten pretraining scripts. The tables below report the configurations tested on candidate builds.

<a id="task-U-ALL"></a>
## U-ALL · Unit tests

[tests/unit_tests](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests)

Acceptance requires all mandatory cases in 109 modules. [Candidate results by file](#official-unit-modules).

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Partially verified<br>86/109 files | Unverified | Partially verified<br>81/109 files |

<a id="task-T002"></a>
## T002 · GPT pretraining

[pretrain_gpt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_gpt.py)

[Small-model resume checks](#checkpoint-continuity) · [Earlier short runs](#short-training)

[Eight-device Ascend comparison](#ascend-numerics)

For full-scale acceptance, train for 50 steps, evaluate at least once, save a checkpoint and resume for 5 steps in a new process. Compare loss, updates and restored state against native PyTorch.

[Related upstream files](sources.en.md#source-T002)

Related test configurations · [gpt](sources.en.md#config-gpt) · [mixtral](sources.en.md#config-mixtral) · [moe](sources.en.md#config-moe)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · 50+5 steps with resume | Unverified | Verified<br>Small model · 50+5 steps with resume |

<a id="task-T001"></a>
## T001 · BERT pretraining

[pretrain_bert.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_bert.py)

[Small-model resume checks](#checkpoint-continuity) · [Earlier short runs](#short-training)

For full-scale acceptance, train for 50 steps, evaluate at least once, save a checkpoint and resume for 5 steps in a new process. Compare loss, updates and restored state against native PyTorch.

[Related upstream files](sources.en.md#source-T001)

Related test configurations · [bert](sources.en.md#config-bert)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · 50+5 steps with resume | Unverified | Verified<br>Small model · 50+5 steps with resume |

<a id="task-T006"></a>
## T006 · T5 pretraining

[pretrain_t5.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_t5.py)

[Small-model resume checks](#checkpoint-continuity) · [Earlier short runs](#short-training)

For full-scale acceptance, train for 50 steps, evaluate at least once, save a checkpoint and resume for 5 steps in a new process. Compare loss, updates and restored state against native PyTorch.

[Related upstream files](sources.en.md#source-T006)

Related test configurations · [t5](sources.en.md#config-t5)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · 50+5 steps with resume | Unverified | Verified<br>Small model · 50+5 steps with resume |

<a id="task-T004"></a>
## T004 · Mamba pretraining

[pretrain_mamba.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_mamba.py)

[Small-model resume checks](#checkpoint-continuity) · [Earlier short runs](#short-training)

For full-scale acceptance, train for 50 steps, evaluate at least once, save a checkpoint and resume for 5 steps in a new process. Compare loss, updates and restored state against native PyTorch.

[Related upstream files](sources.en.md#source-T004)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · 50+5 steps with resume | Unverified | Verified<br>Small model · 50+5 steps with resume |

<a id="task-T005"></a>
## T005 · RETRO pretraining

[pretrain_retro.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_retro.py)

[Small-model resume checks](#checkpoint-continuity) · [Earlier short runs](#short-training)

For full-scale acceptance, train for 50 steps, evaluate at least once, save a checkpoint and resume for 5 steps in a new process. Compare loss, updates and restored state against native PyTorch.

[Related upstream files](sources.en.md#source-T005)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · 50+5 steps with resume | Unverified | Verified<br>Small model · 50+5 steps with resume |

<a id="task-T003"></a>
## T003 · ICT retrieval pretraining

[pretrain_ict.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_ict.py)

[Small-model resume checks](#checkpoint-continuity) · [Earlier short runs](#short-training)

For full-scale acceptance, train for 50 steps, evaluate at least once, save a checkpoint and resume for 5 steps in a new process. Compare loss, updates and restored state against native PyTorch.

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · 50+5 steps with resume | Unverified | Verified<br>Small model · 50+5 steps with resume |

<a id="task-T010"></a>
## T010 · Vision-language pretraining

[pretrain_vlm.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vlm.py)

[Small-model resume checks](#checkpoint-continuity) · [Earlier short runs](#short-training)

For full-scale acceptance, train for 50 steps, evaluate at least once, save a checkpoint and resume for 5 steps in a new process. Compare loss, updates and restored state against native PyTorch.

Related test configurations · [multimodal-llava](sources.en.md#config-multimodal-llava)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · 50+5 steps with resume | Unverified | Verified<br>Small model · 50+5 steps with resume |

<a id="task-T007"></a>
## T007 · Vision classification pretraining

[pretrain_vision_classify.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_classify.py)

[Small-model resume checks](#checkpoint-continuity) · [Earlier short runs](#short-training)

For full-scale acceptance, train for 50 steps, evaluate at least once, save a checkpoint and resume for 5 steps in a new process. Compare loss, updates and restored state against native PyTorch.

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · 50+5 steps with resume | Unverified | Verified<br>Small model · 50+5 steps with resume |

<a id="task-T008"></a>
## T008 · DINO pretraining

[pretrain_vision_dino.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_dino.py)

[Small-model resume checks](#checkpoint-continuity) · [Earlier short runs](#short-training)

For full-scale acceptance, train for 50 steps, evaluate at least once, save a checkpoint and resume for 5 steps in a new process. Compare loss, updates and restored state against native PyTorch.

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · 50+5 steps with resume | Unverified | Verified<br>Small model · 50+5 steps with resume |

<a id="task-T009"></a>
## T009 · Vision inpainting pretraining

[pretrain_vision_inpaint.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_inpaint.py)

[Small-model resume checks](#checkpoint-continuity) · [Earlier short runs](#short-training)

For full-scale acceptance, train for 50 steps, evaluate at least once, save a checkpoint and resume for 5 steps in a new process. Compare loss, updates and restored state against native PyTorch.

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · 50+5 steps with resume | Unverified | Verified<br>Small model · 50+5 steps with resume |

<a id="task-E01"></a>
## E01 · Basic Megatron Core training loop

[examples/run_simple_mcore_train_loop.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/run_simple_mcore_train_loop.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model and checkpoint (294159) / Ascend · Small model and checkpoint

[Related upstream files](sources.en.md#source-E01)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model and checkpoint | Unverified | Verified<br>Small model and checkpoint |

<a id="task-E02"></a>
## E02 · GPT static batching

[examples/inference/gpt/gpt_static_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_static_inference.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small-model generation (299619) / Ascend · Small-model generation

[Related upstream files](sources.en.md#source-E02)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small-model generation | Unverified | Verified<br>Small-model generation |

<a id="task-E03"></a>
## E03 · GPT dynamic batching

[examples/inference/gpt/gpt_dynamic_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference.py)

[Run results and conditions](#run-E03)

[Related upstream files](sources.en.md#source-E03)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Failed<br>Small model · reverse order index error | Unverified | Verified<br>Small model · adapted attention |

<a id="task-E04"></a>
## E04 · Text generation server

[examples/inference/run_text_generation_server_345M.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/run_text_generation_server_345M.sh)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model · in-process requests / Ascend · Small model · in-process requests (22832)

[Related upstream files](sources.en.md#source-E04)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Partially verified<br>Small model · in-process requests | Unverified | Partially verified<br>Small model · in-process requests |

<a id="task-E05"></a>
## E05 · Llama and Mistral generation

[examples/inference/llama_mistral/run_text_generation_llama3.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_llama3.sh)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model · offline Llama only (306738) / Ascend · Small model · offline Llama only (22844)

[Related upstream files](sources.en.md#source-E05)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Partially verified<br>Small model · offline Llama only | Unverified | Partially verified<br>Small model · offline Llama only |

<a id="task-E06"></a>
## E06 · T5 batch inference

[examples/inference/t5/simple_t5_batch_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/t5/simple_t5_batch_inference.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small-model generation (299619) / Ascend · Small-model generation

[Related upstream files](sources.en.md#source-E06)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small-model generation | Unverified | Verified<br>Small-model generation |

<a id="task-E07"></a>
## E07 · RETRO data preprocessing

[examples/retro/preprocess_data.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/retro/preprocess_data.sh)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model · BERT and CPU FAISS (306864) / Ascend · Small model · BERT and CPU FAISS (22869)

[Related upstream files](sources.en.md#source-E07)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · BERT and CPU FAISS | Unverified | Verified<br>Small model · BERT and CPU FAISS |

<a id="task-E08"></a>
## E08 · Multimodal data conversion

[examples/multimodal/convert_llava_pretrain_to_wds.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/convert_llava_pretrain_to_wds.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Host script (300174) / Ascend · Host script (22392)

[Related upstream files](sources.en.md#source-E08)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Host only<br>Host script | Unverified | Host only<br>Host script |

<a id="task-E09"></a>
## E09 · Multimodal checkpoint merging

[examples/multimodal/combine_state_dicts.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/combine_state_dicts.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Host script (293741) / Ascend · Weight conversion

[Related upstream files](sources.en.md#source-E09)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Host only<br>Host script | Unverified | Verified<br>Weight conversion |

<a id="task-E10"></a>
## E10 · Vision encoder conversion and checks

[examples/multimodal/model_converter/clip_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/clip_converter.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Weight conversion (306747) / Ascend · Weight conversion (22870)

[Related upstream files](sources.en.md#source-E10)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Weight conversion | Unverified | Verified<br>Weight conversion |

<a id="task-E21"></a>
## E21 · Multimodal pipeline checkpoint conversion

[examples/multimodal/nvlm/pp_checkpoint_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pp_checkpoint_converter.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Weight conversion (293841) / Ascend · Weight conversion

[Related upstream files](sources.en.md#source-E21)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Weight conversion | Unverified | Verified<br>Weight conversion |

<a id="task-E11"></a>
## E11 · Multimodal pretraining

[examples/multimodal/train.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/train.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model with synthetic inputs (306891) / Ascend · Small model with synthetic inputs (23022)

[Related upstream files](sources.en.md#source-E11)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model with synthetic inputs | Unverified | Verified<br>Small model with synthetic inputs |

<a id="task-E12"></a>
## E12 · Multimodal supervised fine-tuning

[examples/multimodal/sft_mistral_clip.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/sft_mistral_clip.sh)

[Run results and conditions](#run-E12)

[Related upstream files](sources.en.md#source-E12)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · 2 warm-up + 6 fine-tuning steps | Unverified | Verified<br>Small model · 2 warm-up + 6 fine-tuning steps |

<a id="task-E13"></a>
## E13 · Image and video conditioned generation

[examples/multimodal/run_text_generation.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/run_text_generation.py)

[Run results and conditions](#run-E13)

[Related upstream files](sources.en.md#source-E13)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · one- and two-frame generation | Unverified | Verified<br>Small model · one- and two-frame generation |

<a id="task-E14"></a>
## E14 · Image understanding evaluation

[examples/multimodal/evaluation/evaluate_vqav2.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_vqav2.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Host scoring on fixtures / Ascend · Synthetic sample scoring (23141)

[Related upstream files](sources.en.md#source-E14)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Host only<br>Host scoring on fixtures | Unverified | Partially verified<br>Synthetic sample scoring |

<a id="task-E15"></a>
## E15 · Video understanding evaluation

[examples/multimodal/evaluation/evaluate_video_mvbench.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_mvbench.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Host scoring on fixtures / Ascend · Synthetic sample scoring (23141)

[Related upstream files](sources.en.md#source-E15)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Host only<br>Host scoring on fixtures | Unverified | Partially verified<br>Synthetic sample scoring |

<a id="task-E16"></a>
## E16 · GPT knowledge distillation

[examples/export/knowledge_distillation/pretrain_gpt_modelopt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/knowledge_distillation/pretrain_gpt_modelopt.py)

The official entry and related files are indexed. No device verification has been recorded for this workflow.

[Related upstream files](sources.en.md#source-E16)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Unverified | Unverified | Unverified |

<a id="task-E17"></a>
## E17 · ModelOpt model conversion

[examples/post_training/modelopt/convert_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/convert_model.py)

The official entry and related files are indexed. No device verification has been recorded for this workflow.

[Related upstream files](sources.en.md#source-E17)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Unverified | Unverified | Unverified |

<a id="task-E18"></a>
## E18 · ModelOpt quantization

[examples/post_training/modelopt/quantize.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/quantize.py)

The official entry and related files are indexed. No device verification has been recorded for this workflow.

[Related upstream files](sources.en.md#source-E18)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Unverified | Unverified | Unverified |

<a id="task-E19"></a>
## E19 · ModelOpt model export

[examples/post_training/modelopt/export.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/export.py)

The official entry and related files are indexed. No device verification has been recorded for this workflow.

[Related upstream files](sources.en.md#source-E19)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Unverified | Unverified | Unverified |

<a id="task-E20"></a>
## E20 · TensorRT-LLM export

[examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py)

The official entry and related files are indexed. No device verification has been recorded for this workflow.

[Related upstream files](sources.en.md#source-E20)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Unverified | Unverified | Unverified |

<a id="task-D01"></a>
## D01 · Zero-shot language model evaluation

[tasks/zeroshot_gpt/evaluate.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/evaluate.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model · evaluation sample (294192) / Ascend · Small model · evaluation sample

[Related upstream files](sources.en.md#source-D01)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · evaluation sample | Unverified | Verified<br>Small model · evaluation sample |

<a id="task-D02"></a>
## D02 · GLUE fine-tuning

[tasks/glue/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/finetune.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model · short fine-tuning (294022) / Ascend · Small model · short fine-tuning

[Related upstream files](sources.en.md#source-D02)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · short fine-tuning | Unverified | Verified<br>Small model · short fine-tuning |

<a id="task-D03"></a>
## D03 · RACE reading comprehension

[tasks/race/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/race/finetune.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model · short fine-tuning (294027) / Ascend · Small model · three seeds (23461)

[Three-seed Ascend comparison](#ascend-numerics)

[Related upstream files](sources.en.md#source-D03)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · short fine-tuning | Unverified | Verified<br>Small model · three seeds |

<a id="task-D04"></a>
## D04 · Open-domain retrieval evaluation

[tasks/orqa/evaluate_orqa.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/evaluate_orqa.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model · retrieval with CPU FAISS (306705) / Ascend · Small model · retrieval with CPU FAISS (22860)

[Related upstream files](sources.en.md#source-D04)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · retrieval with CPU FAISS | Unverified | Verified<br>Small model · retrieval with CPU FAISS |

<a id="task-D05"></a>
## D05 · Supervised retriever fine-tuning

[tasks/orqa/supervised/finetune.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/finetune.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model · short fine-tuning (306704) / Ascend · Small model · short fine-tuning (22856)

[Related upstream files](sources.en.md#source-D05)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · short fine-tuning | Unverified | Verified<br>Small model · short fine-tuning |

<a id="task-D06"></a>
## D06 · Image classification fine-tuning

[tasks/vision/classification/classification.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/classification/classification.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model · batch replay (300174) / Ascend · Small model · short fine-tuning (22391)

[Related upstream files](sources.en.md#source-D06)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Partially verified<br>Small model · batch replay | Unverified | Verified<br>Small model · short fine-tuning |

<a id="task-D07"></a>
## D07 · Semantic segmentation fine-tuning

[tasks/vision/segmentation/finetune_segformer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/finetune_segformer.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model · short fine-tuning (306680) / Ascend · Small model · short fine-tuning (22849)

[Related upstream files](sources.en.md#source-D07)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · short fine-tuning | Unverified | Verified<br>Small model · short fine-tuning |

<a id="task-D08"></a>
## D08 · GPT quantization calibration

[tasks/quantize/calibrate_gpt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/quantize/calibrate_gpt.py)

The official entry and related files are indexed. No device verification has been recorded for this workflow.

[Related upstream files](sources.en.md#source-D08)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Unverified | Unverified | Unverified |

<a id="task-D12"></a>
## D12 · Classifier ensemble evaluation

[tasks/ensemble_classifier.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/ensemble_classifier.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Host script (293741) / Ascend · Host script (22373)

[Related upstream files](sources.en.md#source-D12)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Host only<br>Host script | Unverified | Host only<br>Host script |

<a id="task-D09"></a>
## D09 · MSDP prompting and evaluation

[tasks/msdp/main.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/msdp/main.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small model · dialogue fixtures (300160) / Ascend · Small model · dialogue fixtures (22392)

[Related upstream files](sources.en.md#source-D09)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Verified<br>Small model · dialogue fixtures | Unverified | Verified<br>Small model · dialogue fixtures |

<a id="task-D10"></a>
## D10 · Language model detoxification

[examples/academic_paper_scripts/detxoify_lm/finetune_gpt.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/finetune_gpt.py)

[Candidate records](../support/evidence/official-followup-20261229.json) · NVIDIA / CUDA · Small offline GPT run (306753) / Ascend · Small offline GPT run (22875)

[Related upstream files](sources.en.md#source-D10)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Partially verified<br>Small offline GPT run | Unverified | Partially verified<br>Small offline GPT run |

<a id="task-D11"></a>
## D11 · SC21 performance experiments

[examples/academic_paper_scripts/sc21/run_figure_11.sh](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_11.sh)

[Candidate records](../support/evidence/official-followup-20261229.json) · Ascend · Small model · eight-device resume (23066)

[Related upstream files](sources.en.md#source-D11)

| NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|
| Unverified | Unverified | Partially verified<br>Small model · eight-device resume |

<a id="official-unit-modules"></a>
## Candidate unit test records

Reviewed candidate files total 86 on CUDA and 81 on Ascend. Pending files are listed in the [historical ledger](../support/evidence/official-snapshots-20261223.json) and excluded from reviewed counts. Host-only assertions retain host scope.

Ascend references include 43 files with matching cases and outcomes per rank on torch_npu, 36 with PyTorch CUDA cases and 2 with PyTorch CPU host assertions. See the [initial records](../support/evidence/official-ascend-modules-20261210.json) and [supplement](../support/evidence/official-modules-20261223.json).

Candidates include compatibility changes and some tests use unfused layers. Native Transformer Engine kernel coverage is unverified. Reviewed records show zero Jittor fallbacks. U028 excludes invalid upstream combinations. U064 checks expected exceptions. Empty placeholders count only toward collection.

Estimates use the [parameter expansion rules](sources.en.md#expanded-items). Two numbers indicate one or two permutation fusion choices respectively.

| ID | NVIDIA unit test file | Definitions | Estimated cases | CUDA candidate | Ascend candidate |
|---|---|---:|---:|---|---|
| <a id="unit-U001"></a>U001 | [data/test_bin_reader.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_bin_reader.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U002"></a>U002 | [data/test_builder.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_builder.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U003"></a>U003 | [data/test_gpt_dataset.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_gpt_dataset.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U004"></a>U004 | [data/test_multimodal_dataset.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_multimodal_dataset.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U005"></a>U005 | [data/test_preprocess_data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_preprocess_data.py) | 2 | 2 | Verified · 2 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Host only · 2 cases, 1 rank · Reference PyTorch CPU · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U006"></a>U006 | [data/test_preprocess_mmdata.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/data/test_preprocess_mmdata.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U007"></a>U007 | [dist_checkpointing/models/test_bert_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_bert_model.py) | 4 | 17 | Verified · 17 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 17 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U008"></a>U008 | [dist_checkpointing/models/test_gpt_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_gpt_model.py) | 4 | 19 | Verified · 19 cases, 8 ranks · [Review](../support/evidence/official-followup-20261229.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 19 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U009"></a>U009 | [dist_checkpointing/models/test_mamba.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_mamba.py) | 1 | 11 | Verified · 11 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 11 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U010"></a>U010 | [dist_checkpointing/models/test_mlp_glu.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_mlp_glu.py) | 1 | 4 | Verified · 4 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 4 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U011"></a>U011 | [dist_checkpointing/models/test_moe_experts.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_moe_experts.py) | 4 | 58 | No record | No record |
| <a id="unit-U012"></a>U012 | [dist_checkpointing/models/test_t5_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/models/test_t5_model.py) | 3 | 11 | Verified · 11 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 11 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U013"></a>U013 | [dist_checkpointing/test_async_save.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_async_save.py) | 2 | 4 | Verified · 4 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 4 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U014"></a>U014 | [dist_checkpointing/test_flattened_resharding.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_flattened_resharding.py) | 4 | 11 | Verified · 11 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 11 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U015"></a>U015 | [dist_checkpointing/test_fp8.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_fp8.py) | 2 | 9 | No record | No record |
| <a id="unit-U016"></a>U016 | [dist_checkpointing/test_fully_parallel.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_fully_parallel.py) | 5 | 8 | No record | No record |
| <a id="unit-U017"></a>U017 | [dist_checkpointing/test_global_metadata_reuse.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_global_metadata_reuse.py) | 2 | 2 | Verified · 2 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 2 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U018"></a>U018 | [dist_checkpointing/test_local.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_local.py) | 5 | 36 | Verified · 36 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 36 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U019"></a>U019 | [dist_checkpointing/test_mapping.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_mapping.py) | 7 | 7 | Verified · 7 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 7 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U020"></a>U020 | [dist_checkpointing/test_nonpersistent.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_nonpersistent.py) | 2 | 2 | Verified · 2 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 2 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U021"></a>U021 | [dist_checkpointing/test_optimizer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_optimizer.py) | 6 | 41 | [Groups of 13+12+16, whole file timed out](../support/evidence/official-followup-20261229.json) | Verified · 41 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U022"></a>U022 | [dist_checkpointing/test_replication.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_replication.py) | 2 | 18 | Verified · 18 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 18 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U023"></a>U023 | [dist_checkpointing/test_serialization.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_serialization.py) | 15 | 19 | Verified · 19 cases, 8 ranks · [Review](../support/evidence/official-followup-20261229.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 19 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U024"></a>U024 | [dist_checkpointing/test_torch_dist.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/dist_checkpointing/test_torch_dist.py) | 2 | 2 | Verified · 2 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 2 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U025"></a>U025 | [distributed/test_finalize_model_grads.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/distributed/test_finalize_model_grads.py) | 1 | 2 | Verified · 2 cases, 2 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 2 cases, 2 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U026"></a>U026 | [distributed/test_grad_reduce_for_replicated_embedder.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/distributed/test_grad_reduce_for_replicated_embedder.py) | 1 | 1 | Verified · 1 case, 8 ranks · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 8 ranks · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U027"></a>U027 | [distributed/test_grad_sync_with_expert_parallel.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/distributed/test_grad_sync_with_expert_parallel.py) | 1 | 32 | Verified · 32 cases, 4 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 32 cases, 4 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U028"></a>U028 | [distributed/test_param_and_grad_buffer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/distributed/test_param_and_grad_buffer.py) | 2 | 72 | Verified · 72 cases, 2 ranks · 68 applicable passes, 4 invalid combinations · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 72 cases, 2 ranks · Reference PyTorch CUDA · 68 applicable passes, 4 invalid combinations · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U029"></a>U029 | [distributed/test_torch_fully_sharded_parallel.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/distributed/test_torch_fully_sharded_parallel.py) | 2 | 2 | Verified · 2 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 2 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U030"></a>U030 | [export/trtllm/test_distributed_fp8.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_distributed_fp8.py) | 1 | 1 | No record | No record |
| <a id="unit-U031"></a>U031 | [export/trtllm/test_single_device_fp8.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_single_device_fp8.py) | 1 | 1 | No record | No record |
| <a id="unit-U032"></a>U032 | [export/trtllm/test_trtllm_distributed_gpu_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_trtllm_distributed_gpu_converter.py) | 1 | 1 | Verified · 1 case, 2 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 1 case, 2 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U033"></a>U033 | [export/trtllm/test_trtllm_helper.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_trtllm_helper.py) | 1 | 1 | No record | No record |
| <a id="unit-U034"></a>U034 | [export/trtllm/test_trtllm_layers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_trtllm_layers.py) | 4 | 4 | Verified · 4 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 4 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U035"></a>U035 | [export/trtllm/test_trtllm_single_device_converter.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/export/trtllm/test_trtllm_single_device_converter.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U036"></a>U036 | [fusions/test_swiglu_fusion.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/fusions/test_swiglu_fusion.py) | 1 | 2 | Verified · 2 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 2 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U037"></a>U037 | [fusions/test_torch_softmax.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/fusions/test_torch_softmax.py) | 3 | 3 | Verified · 3 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 3 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U038"></a>U038 | [inference/engines/test_dynamic_engine.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/engines/test_dynamic_engine.py) | 7 | 7 | No record | No record |
| <a id="unit-U039"></a>U039 | [inference/engines/test_static_engine.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/engines/test_static_engine.py) | 2 | 6 | Verified · 6 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 6 cases, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U040"></a>U040 | [inference/model_inference_wrappers/gpt/test_gpt_inference_wrapper.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/model_inference_wrappers/gpt/test_gpt_inference_wrapper.py) | 3 | 6 | Verified · 6 cases, 4 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 6 cases, 4 ranks · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U041"></a>U041 | [inference/model_inference_wrappers/t5/test_t5_inference_wrapper.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/model_inference_wrappers/t5/test_t5_inference_wrapper.py) | 1 | 1 | Verified · 1 case, 4 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 1 case, 4 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U042"></a>U042 | [inference/model_inference_wrappers/test_model_inference_wrapper_config.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/model_inference_wrappers/test_model_inference_wrapper_config.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U043"></a>U043 | [inference/test_common_inference_params.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/test_common_inference_params.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U044"></a>U044 | [inference/test_flash_decode.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/test_flash_decode.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U045"></a>U045 | [inference/test_inference_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/test_inference_utils.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U046"></a>U046 | [inference/test_scheduler.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/test_scheduler.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U047"></a>U047 | [inference/text_generation_controllers/test_encoder_decoder_text_generation_controller.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/text_generation_controllers/test_encoder_decoder_text_generation_controller.py) | 1 | 1 | Verified · 1 case, 4 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 1 case, 4 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U048"></a>U048 | [inference/text_generation_controllers/test_simple_text_generation_controller.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/text_generation_controllers/test_simple_text_generation_controller.py) | 4 | 6 | Verified · 6 cases, 4 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | [3/6 passed in each runtime](../support/evidence/official-followup-20261229.json) |
| <a id="unit-U049"></a>U049 | [inference/text_generation_controllers/test_vlm_text_generation_controller.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/inference/text_generation_controllers/test_vlm_text_generation_controller.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 1 case, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U050"></a>U050 | [models/test_base_embedding.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_base_embedding.py) | 4 | 4 | Verified · 4 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | No record |
| <a id="unit-U051"></a>U051 | [models/test_bert_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_bert_model.py) | 10 | 10 | No record | No record |
| <a id="unit-U052"></a>U052 | [models/test_clip_vit_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_clip_vit_model.py) | 5 | 8 | Verified · 8 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 8 cases, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U053"></a>U053 | [models/test_gpt_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_gpt_model.py) | 4 | 4 | Verified · 4 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 4 cases, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U054"></a>U054 | [models/test_heterogeneous_gpt_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_heterogeneous_gpt_model.py) | 2 | 20 | Verified · 20 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 20 cases, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U055"></a>U055 | [models/test_llava_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_llava_model.py) | 13 | 25 | Verified · 25 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 25 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U056"></a>U056 | [models/test_mamba_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_mamba_model.py) | 6 | 6 | Verified · 6 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 6 cases, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U057"></a>U057 | [models/test_multimodal_projector.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_multimodal_projector.py) | 3 | 3 | Verified · 3 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 3 cases, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U058"></a>U058 | [models/test_radio_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_radio_model.py) | 4 | 4 | Verified · 4 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 4 cases, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U059"></a>U059 | [models/test_t5_model.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/models/test_t5_model.py) | 14 | 14 | Verified · 14 cases, 8 ranks · Includes 4 empty placeholders · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 14 cases, 8 ranks · Reference torch_npu · Includes 4 empty placeholders · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U060"></a>U060 | [pipeline_parallel/test_helpers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/pipeline_parallel/test_helpers.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U061"></a>U061 | [pipeline_parallel/test_schedules.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/pipeline_parallel/test_schedules.py) | 6 | 6 | Verified · 6 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 6 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U062"></a>U062 | [post_training/test_modelopt_module_spec.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/post_training/test_modelopt_module_spec.py) | 4 | 10 | No record | No record |
| <a id="unit-U063"></a>U063 | [ssm/test_mamba_block.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/ssm/test_mamba_block.py) | 3 | 3 | Verified · 3 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 3 cases, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U064"></a>U064 | [ssm/test_mamba_hybrid_layer_allocation.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/ssm/test_mamba_hybrid_layer_allocation.py) | 3 | 3 | Verified · 3 cases, 1 rank · Includes 2 expected exceptions · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Host only · 3 cases, 1 rank · Reference PyTorch CPU · Includes 2 expected exceptions · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U065"></a>U065 | [ssm/test_mamba_layer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/ssm/test_mamba_layer.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 1 case, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U066"></a>U066 | [ssm/test_mamba_mixer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/ssm/test_mamba_mixer.py) | 1 | 2 | Verified · 2 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 2 cases, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U067"></a>U067 | [tensor_parallel/test_cross_entropy.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_cross_entropy.py) | 1 | 1 | Verified · 1 case, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 1 case, 8 ranks · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U068"></a>U068 | [tensor_parallel/test_data.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_data.py) | 1 | 1 | Verified · 1 case, 8 ranks · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 8 ranks · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U069"></a>U069 | [tensor_parallel/test_initialization.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_initialization.py) | 5 | 5 | Verified · 5 cases, 4 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 5 cases, 4 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U070"></a>U070 | [tensor_parallel/test_layers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_layers.py) | 1 | 2 | Verified · 2 cases, 8 ranks · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 2 cases, 8 ranks · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U071"></a>U071 | [tensor_parallel/test_mappings.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_mappings.py) | 7 | 7 | Verified · 7 cases, 8 ranks · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 7 cases, 8 ranks · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U072"></a>U072 | [tensor_parallel/test_random.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_random.py) | 4 | 4 | Verified · 4 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 4 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U073"></a>U073 | [tensor_parallel/test_tensor_parallel_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/tensor_parallel/test_tensor_parallel_utils.py) | 4 | 4 | Verified · 4 cases, 8 ranks · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 4 cases, 8 ranks · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U074"></a>U074 | [test_basic.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_basic.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U075"></a>U075 | [test_checkpointing.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_checkpointing.py) | 3 | 4 | Verified · 4 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 4 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U076"></a>U076 | [test_imports.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_imports.py) | 1 | 1 | Verified · 1 case, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 1 case, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U077"></a>U077 | [test_inference.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_inference.py) | 1 | 7 | Verified · 7 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 7 cases, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U078"></a>U078 | [test_local_multi_tensor_fns.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_local_multi_tensor_fns.py) | 2 | 2 | Verified · 2 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | No record |
| <a id="unit-U079"></a>U079 | [test_model_configs.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_model_configs.py) | 1 | 579 | No record | No record |
| <a id="unit-U080"></a>U080 | [test_num_microbatches_calculator.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_num_microbatches_calculator.py) | 14 | 14 | Verified · 14 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 14 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U081"></a>U081 | [test_optimizer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_optimizer.py) | 3 | 6 | No record | No record |
| <a id="unit-U082"></a>U082 | [test_optimizer_cpu_offloading.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_optimizer_cpu_offloading.py) | 1 | 48 | Verified · 48 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 48 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U083"></a>U083 | [test_optimizer_param_scheduler.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_optimizer_param_scheduler.py) | 9 | 9 | Verified · 9 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 9 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U084"></a>U084 | [test_parallel_state.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_parallel_state.py) | 20 | 83 | Timed out | Verified · 83 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U085"></a>U085 | [test_process_groups_config.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_process_groups_config.py) | 3 | 3 | Verified · 3 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 3 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U086"></a>U086 | [test_tokenizer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_tokenizer.py) | 4 | 8 | No record | No record |
| <a id="unit-U087"></a>U087 | [test_training.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_training.py) | 2 | 2 | Verified · 2 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 2 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U088"></a>U088 | [test_utils.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/test_utils.py) | 14 | 15 | Verified · 15 cases, 2 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 15 cases, 2 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U089"></a>U089 | [transformer/moe/test_a2a_token_dispatcher.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_a2a_token_dispatcher.py) | 5 | 17 / 29 | Timed out | Verified · 17 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U090"></a>U090 | [transformer/moe/test_aux_loss.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_aux_loss.py) | 3 | 15 | Verified · 15 cases, 8 ranks · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 15 cases, 8 ranks · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U091"></a>U091 | [transformer/moe/test_grouped_mlp.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_grouped_mlp.py) | 8 | 8 | No record | No record |
| <a id="unit-U092"></a>U092 | [transformer/moe/test_moe_layer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_moe_layer.py) | 4 | 27 | No record | No record |
| <a id="unit-U093"></a>U093 | [transformer/moe/test_moe_layer_discrepancy.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_moe_layer_discrepancy.py) | 3 | 32 | Verified · 32 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | No record |
| <a id="unit-U094"></a>U094 | [transformer/moe/test_routers.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_routers.py) | 7 | 17 | Verified · 17 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | No record |
| <a id="unit-U095"></a>U095 | [transformer/moe/test_sequential_mlp.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_sequential_mlp.py) | 6 | 6 | No record | No record |
| <a id="unit-U096"></a>U096 | [transformer/moe/test_shared_experts.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_shared_experts.py) | 2 | 2 | Verified · 2 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | No record |
| <a id="unit-U097"></a>U097 | [transformer/moe/test_token_dispatcher.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_token_dispatcher.py) | 4 | 14 / 28 | No record | No record |
| <a id="unit-U098"></a>U098 | [transformer/moe/test_upcycling.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/moe/test_upcycling.py) | 1 | 1 | Verified · 1 case, 2 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 1 case, 2 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U099"></a>U099 | [transformer/test_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_attention.py) | 5 | 5 | Verified · 5 cases, 1 rank · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 5 cases, 1 rank · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U100"></a>U100 | [transformer/test_mlp.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_mlp.py) | 2 | 2 | Verified · 2 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | No record |
| <a id="unit-U101"></a>U101 | [transformer/test_module.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_module.py) | 3 | 3 | Verified · 3 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 3 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-ascend-modules-20261210.json) · [Manifest](../support/candidates/official-ascend-source-20261210.json) |
| <a id="unit-U102"></a>U102 | [transformer/test_multi_latent_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_multi_latent_attention.py) | 8 | 14 | No record | No record |
| <a id="unit-U103"></a>U103 | [transformer/test_multi_token_prediction.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_multi_token_prediction.py) | 7 | 15 | No record | No record |
| <a id="unit-U104"></a>U104 | [transformer/test_relative_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_relative_attention.py) | 2 | 2 | Verified · 2 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | Verified · 2 cases, 1 rank · Reference PyTorch CUDA · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U105"></a>U105 | [transformer/test_retro_attention.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_retro_attention.py) | 3 | 3 | Verified · 3 cases, 1 rank · Includes 1 empty placeholder · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 3 cases, 1 rank · Reference torch_npu · Includes 1 empty placeholder · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
| <a id="unit-U106"></a>U106 | [transformer/test_rope.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_rope.py) | 5 | 5 | Verified · 5 cases, 1 rank · [Review](../support/evidence/official-cuda-modules-20261210.json) · [Manifest](../support/candidates/official-cuda-source-20261210.json) | No record |
| <a id="unit-U107"></a>U107 | [transformer/test_spec_customization.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_spec_customization.py) | 5 | 5 | No record | No record |
| <a id="unit-U108"></a>U108 | [transformer/test_transformer_block.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_transformer_block.py) | 7 | 23 | No record | No record |
| <a id="unit-U109"></a>U109 | [transformer/test_transformer_layer.py](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests/transformer/test_transformer_layer.py) | 4 | 11 | Verified · 11 cases, 8 ranks · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) | Verified · 11 cases, 8 ranks · Reference torch_npu · [Review](../support/evidence/official-modules-20261223.json) · [Manifest](../support/candidates/official-sources-20261223.json) |
