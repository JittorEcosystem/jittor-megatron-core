# Feature and hardware support

[中文](support.md) · [English](support.en.md)

[Acceptance](testing.en.md) · [Validation](validation.en.md) · [Sources](sources.en.md)

[Megatron Core 0.12.1](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17). Select a task for the original NVIDIA source or a device status for the validation scope.

**Verified** means the candidate passed the listed configuration. Small-model checks cover only the stated scale. **Partially verified** covers part of a workflow. **Host only** does not count as a device pass.

[Pinned release acceptance](validation.en.md#release-acceptance) is tracked separately.

[109 unit test files](sources.en.md) define 402 test functions and methods, including 8 empty placeholders. Public recipes name 144 of the [193 functional test configurations](sources.en.md#functional-configs).

[How parameterized cases are counted](sources.en.md#expanded-items)

<a id="candidate-progress"></a>
## Candidate validation progress

Results as of 2026-12-30 cover the listed configurations. Unit files are counted separately.

| Device | Unit files reviewed | Small-model pretraining verified | Workflows verified | Partial | Host only | Failed | Unverified |
|---|---:|---:|---:|---:|---:|---:|---:|
| CUDA | [86/109](validation.en.md#official-unit-modules) | 10/10 | 16/33 | 4 | 5 | 1 | 7 |
| Ascend | [81/109](validation.en.md#official-unit-modules) | 10/10 | 19/33 | 6 | 2 | 0 | 6 |

CUDA [U021](validation.en.md#unit-U021) ran 41 cases in three groups and is excluded from whole-file counts. Two reviewed Ascend files cover only host assertions.

Ten pretraining scripts on each platform completed [small-model resume checks](validation.en.md#checkpoint-continuity). See [Ascend GPT and RACE comparisons](validation.en.md#ascend-numerics) and [earlier short runs](validation.en.md#short-training).

## Unit tests and pretraining entry points

The original 11 acceptance tasks cover one unit suite and 10 pretraining entry points.

| Task | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [Unit tests](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests) | [Partially verified](validation.en.md#task-U-ALL)<br>86/109 files | [Unverified](validation.en.md#task-U-ALL) | [Partially verified](validation.en.md#task-U-ALL)<br>81/109 files |
| [GPT pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_gpt.py) | [Verified](validation.en.md#task-T002)<br>Small model · 50+5 steps with resume | [Unverified](validation.en.md#task-T002) | [Verified](validation.en.md#task-T002)<br>Small model · 50+5 steps with resume |
| [BERT pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_bert.py) | [Verified](validation.en.md#task-T001)<br>Small model · 50+5 steps with resume | [Unverified](validation.en.md#task-T001) | [Verified](validation.en.md#task-T001)<br>Small model · 50+5 steps with resume |
| [T5 pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_t5.py) | [Verified](validation.en.md#task-T006)<br>Small model · 50+5 steps with resume | [Unverified](validation.en.md#task-T006) | [Verified](validation.en.md#task-T006)<br>Small model · 50+5 steps with resume |
| [Mamba pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_mamba.py) | [Verified](validation.en.md#task-T004)<br>Small model · 50+5 steps with resume | [Unverified](validation.en.md#task-T004) | [Verified](validation.en.md#task-T004)<br>Small model · 50+5 steps with resume |
| [RETRO pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_retro.py) | [Verified](validation.en.md#task-T005)<br>Small model · 50+5 steps with resume | [Unverified](validation.en.md#task-T005) | [Verified](validation.en.md#task-T005)<br>Small model · 50+5 steps with resume |
| [ICT retrieval pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_ict.py) | [Verified](validation.en.md#task-T003)<br>Small model · 50+5 steps with resume | [Unverified](validation.en.md#task-T003) | [Verified](validation.en.md#task-T003)<br>Small model · 50+5 steps with resume |
| [Vision-language pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vlm.py) | [Verified](validation.en.md#task-T010)<br>Small model · 50+5 steps with resume | [Unverified](validation.en.md#task-T010) | [Verified](validation.en.md#task-T010)<br>Small model · 50+5 steps with resume |
| [Vision classification pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_classify.py) | [Verified](validation.en.md#task-T007)<br>Small model · 50+5 steps with resume | [Unverified](validation.en.md#task-T007) | [Verified](validation.en.md#task-T007)<br>Small model · 50+5 steps with resume |
| [DINO pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_dino.py) | [Verified](validation.en.md#task-T008)<br>Small model · 50+5 steps with resume | [Unverified](validation.en.md#task-T008) | [Verified](validation.en.md#task-T008)<br>Small model · 50+5 steps with resume |
| [Vision inpainting pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_inpaint.py) | [Verified](validation.en.md#task-T009)<br>Small model · 50+5 steps with resume | [Unverified](validation.en.md#task-T009) | [Verified](validation.en.md#task-T009)<br>Small model · 50+5 steps with resume |

## Training, inference and deployment examples

The next two tables group related models and launchers into 33 workflows. They are tracked separately from the original acceptance scope.

| Task | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [Basic Megatron Core training loop](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/run_simple_mcore_train_loop.py) | [Verified](validation.en.md#task-E01)<br>Small model and checkpoint | [Unverified](validation.en.md#task-E01) | [Verified](validation.en.md#task-E01)<br>Small model and checkpoint |
| [GPT static batching](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_static_inference.py) | [Verified](validation.en.md#task-E02)<br>Small-model generation | [Unverified](validation.en.md#task-E02) | [Verified](validation.en.md#task-E02)<br>Small-model generation |
| [GPT dynamic batching](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference.py) | [Failed](validation.en.md#task-E03)<br>Small model · reverse order index error | [Unverified](validation.en.md#task-E03) | [Verified](validation.en.md#task-E03)<br>Small model · adapted attention |
| [Text generation server](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/run_text_generation_server_345M.sh) | [Partially verified](validation.en.md#task-E04)<br>Small model · in-process requests | [Unverified](validation.en.md#task-E04) | [Partially verified](validation.en.md#task-E04)<br>Small model · in-process requests |
| [Llama and Mistral generation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_llama3.sh) | [Partially verified](validation.en.md#task-E05)<br>Small model · offline Llama only | [Unverified](validation.en.md#task-E05) | [Partially verified](validation.en.md#task-E05)<br>Small model · offline Llama only |
| [T5 batch inference](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/t5/simple_t5_batch_inference.py) | [Verified](validation.en.md#task-E06)<br>Small-model generation | [Unverified](validation.en.md#task-E06) | [Verified](validation.en.md#task-E06)<br>Small-model generation |
| [RETRO data preprocessing](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/retro/preprocess_data.sh) | [Verified](validation.en.md#task-E07)<br>Small model · BERT and CPU FAISS | [Unverified](validation.en.md#task-E07) | [Verified](validation.en.md#task-E07)<br>Small model · BERT and CPU FAISS |
| [Multimodal data conversion](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/convert_llava_pretrain_to_wds.py) | [Host only](validation.en.md#task-E08)<br>Host script | [Unverified](validation.en.md#task-E08) | [Host only](validation.en.md#task-E08)<br>Host script |
| [Multimodal checkpoint merging](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/combine_state_dicts.py) | [Host only](validation.en.md#task-E09)<br>Host script | [Unverified](validation.en.md#task-E09) | [Verified](validation.en.md#task-E09)<br>Weight conversion |
| [Vision encoder conversion and checks](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/clip_converter.py) | [Verified](validation.en.md#task-E10)<br>Weight conversion | [Unverified](validation.en.md#task-E10) | [Verified](validation.en.md#task-E10)<br>Weight conversion |
| [Multimodal pipeline checkpoint conversion](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pp_checkpoint_converter.py) | [Verified](validation.en.md#task-E21)<br>Weight conversion | [Unverified](validation.en.md#task-E21) | [Verified](validation.en.md#task-E21)<br>Weight conversion |
| [Multimodal pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/train.py) | [Verified](validation.en.md#task-E11)<br>Small model with synthetic inputs | [Unverified](validation.en.md#task-E11) | [Verified](validation.en.md#task-E11)<br>Small model with synthetic inputs |
| [Multimodal supervised fine-tuning](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/sft_mistral_clip.sh) | [Verified](validation.en.md#task-E12)<br>Small model · 2 warm-up + 6 fine-tuning steps | [Unverified](validation.en.md#task-E12) | [Verified](validation.en.md#task-E12)<br>Small model · 2 warm-up + 6 fine-tuning steps |
| [Image and video conditioned generation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/run_text_generation.py) | [Verified](validation.en.md#task-E13)<br>Small model · one- and two-frame generation | [Unverified](validation.en.md#task-E13) | [Verified](validation.en.md#task-E13)<br>Small model · one- and two-frame generation |
| [Image understanding evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_vqav2.py) | [Host only](validation.en.md#task-E14)<br>Host scoring on fixtures | [Unverified](validation.en.md#task-E14) | [Partially verified](validation.en.md#task-E14)<br>Synthetic sample scoring |
| [Video understanding evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_mvbench.py) | [Host only](validation.en.md#task-E15)<br>Host scoring on fixtures | [Unverified](validation.en.md#task-E15) | [Partially verified](validation.en.md#task-E15)<br>Synthetic sample scoring |
| [GPT knowledge distillation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/knowledge_distillation/pretrain_gpt_modelopt.py) | [Unverified](validation.en.md#task-E16) | [Unverified](validation.en.md#task-E16) | [Unverified](validation.en.md#task-E16) |
| [ModelOpt model conversion](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/convert_model.py) | [Unverified](validation.en.md#task-E17) | [Unverified](validation.en.md#task-E17) | [Unverified](validation.en.md#task-E17) |
| [ModelOpt quantization](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/quantize.py) | [Unverified](validation.en.md#task-E18) | [Unverified](validation.en.md#task-E18) | [Unverified](validation.en.md#task-E18) |
| [ModelOpt model export](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/export.py) | [Unverified](validation.en.md#task-E19) | [Unverified](validation.en.md#task-E19) | [Unverified](validation.en.md#task-E19) |
| [TensorRT-LLM export](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py) | [Unverified](validation.en.md#task-E20) | [Unverified](validation.en.md#task-E20) | [Unverified](validation.en.md#task-E20) |

## Downstream applications and research experiments

| Task | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [Zero-shot language model evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/evaluate.py) | [Verified](validation.en.md#task-D01)<br>Small model · evaluation sample | [Unverified](validation.en.md#task-D01) | [Verified](validation.en.md#task-D01)<br>Small model · evaluation sample |
| [GLUE fine-tuning](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/finetune.py) | [Verified](validation.en.md#task-D02)<br>Small model · short fine-tuning | [Unverified](validation.en.md#task-D02) | [Verified](validation.en.md#task-D02)<br>Small model · short fine-tuning |
| [RACE reading comprehension](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/race/finetune.py) | [Verified](validation.en.md#task-D03)<br>Small model · short fine-tuning | [Unverified](validation.en.md#task-D03) | [Verified](validation.en.md#task-D03)<br>Small model · three seeds |
| [Open-domain retrieval evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/evaluate_orqa.py) | [Verified](validation.en.md#task-D04)<br>Small model · retrieval with CPU FAISS | [Unverified](validation.en.md#task-D04) | [Verified](validation.en.md#task-D04)<br>Small model · retrieval with CPU FAISS |
| [Supervised retriever fine-tuning](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/finetune.py) | [Verified](validation.en.md#task-D05)<br>Small model · short fine-tuning | [Unverified](validation.en.md#task-D05) | [Verified](validation.en.md#task-D05)<br>Small model · short fine-tuning |
| [Image classification fine-tuning](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/classification/classification.py) | [Partially verified](validation.en.md#task-D06)<br>Small model · batch replay | [Unverified](validation.en.md#task-D06) | [Verified](validation.en.md#task-D06)<br>Small model · short fine-tuning |
| [Semantic segmentation fine-tuning](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/finetune_segformer.py) | [Verified](validation.en.md#task-D07)<br>Small model · short fine-tuning | [Unverified](validation.en.md#task-D07) | [Verified](validation.en.md#task-D07)<br>Small model · short fine-tuning |
| [GPT quantization calibration](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/quantize/calibrate_gpt.py) | [Unverified](validation.en.md#task-D08) | [Unverified](validation.en.md#task-D08) | [Unverified](validation.en.md#task-D08) |
| [Classifier ensemble evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/ensemble_classifier.py) | [Host only](validation.en.md#task-D12)<br>Host script | [Unverified](validation.en.md#task-D12) | [Host only](validation.en.md#task-D12)<br>Host script |
| [MSDP prompting and evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/msdp/main.py) | [Verified](validation.en.md#task-D09)<br>Small model · dialogue fixtures | [Unverified](validation.en.md#task-D09) | [Verified](validation.en.md#task-D09)<br>Small model · dialogue fixtures |
| [Language model detoxification](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/finetune_gpt.py) | [Partially verified](validation.en.md#task-D10)<br>Small offline GPT run | [Unverified](validation.en.md#task-D10) | [Partially verified](validation.en.md#task-D10)<br>Small offline GPT run |
| [SC21 performance experiments](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_11.sh) | [Unverified](validation.en.md#task-D11) | [Unverified](validation.en.md#task-D11) | [Partially verified](validation.en.md#task-D11)<br>Small model · eight-device resume |
