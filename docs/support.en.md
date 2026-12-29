# Feature and hardware support

[中文](support.md) · [English](support.en.md)

[Acceptance](testing.en.md) · [Validation](validation.en.md) · [Sources](sources.en.md)

[Megatron Core 0.12.1](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17). Select a task for the original NVIDIA source or a device status for the validation scope.

Device links show acceptance for the pinned framework. Notes below each link describe candidate builds.

[109 unit test files](sources.en.md) define 402 test functions and methods, including 8 empty placeholders. Public recipes name 144 of the [193 functional test configurations](sources.en.md#functional-configs).

[How parameterized cases are counted](sources.en.md#expanded-items)

<a id="candidate-progress"></a>
## Candidate validation progress

- **CUDA** · As of 2026-12-29, [reviewed 86/109 whole unit files](validation.en.md#official-unit-modules), with 23 outstanding. 23 workflows have separate records.
- **Ascend** · As of 2026-12-29, [reviewed 81/109 whole unit files](validation.en.md#official-unit-modules), with 28 outstanding. 24 workflows have separate records.

CUDA [U021](validation.en.md#unit-U021) ran 41 cases in three groups and is excluded from whole-file counts. Workflow records include host scripts and reduced configurations. See the scope for each row.

Ten pretraining scripts on each platform completed [small-model resume checks](validation.en.md#checkpoint-continuity). See [Ascend GPT and RACE comparisons](validation.en.md#ascend-numerics) and [earlier short runs](validation.en.md#short-training).

## Unit tests and pretraining entry points

The original 11 acceptance tasks cover one unit suite and 10 pretraining entry points.

| Task | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [Unit tests](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests) | [Unverified](validation.en.md#task-U-ALL)<br>Candidate reviewed 86/109 | [Unverified](validation.en.md#task-U-ALL) | [Unverified](validation.en.md#task-U-ALL)<br>Candidate reviewed 81/109 |
| [GPT pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_gpt.py) | [Unverified](validation.en.md#task-T002)<br>Small model, 50+5 steps | [Unverified](validation.en.md#task-T002) | [Unverified](validation.en.md#task-T002)<br>Small model, 50+5 steps |
| [BERT pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_bert.py) | [Unverified](validation.en.md#task-T001)<br>Small model, 50+5 steps | [Unverified](validation.en.md#task-T001) | [Unverified](validation.en.md#task-T001)<br>Small model, 50+5 steps |
| [T5 pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_t5.py) | [Unverified](validation.en.md#task-T006)<br>Small model, 50+5 steps | [Unverified](validation.en.md#task-T006) | [Unverified](validation.en.md#task-T006)<br>Small model, 50+5 steps |
| [Mamba pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_mamba.py) | [Unverified](validation.en.md#task-T004)<br>Small model, 50+5 steps | [Unverified](validation.en.md#task-T004) | [Unverified](validation.en.md#task-T004)<br>Small model, 50+5 steps |
| [RETRO pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_retro.py) | [Unverified](validation.en.md#task-T005)<br>Small model, 50+5 steps | [Unverified](validation.en.md#task-T005) | [Unverified](validation.en.md#task-T005)<br>Small model, 50+5 steps |
| [ICT retrieval pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_ict.py) | [Unverified](validation.en.md#task-T003)<br>Small model, 50+5 steps | [Unverified](validation.en.md#task-T003) | [Unverified](validation.en.md#task-T003)<br>Small model, 50+5 steps |
| [Vision-language pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vlm.py) | [Unverified](validation.en.md#task-T010)<br>Small model, 50+5 steps | [Unverified](validation.en.md#task-T010) | [Unverified](validation.en.md#task-T010)<br>Small model, 50+5 steps |
| [Vision classification pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_classify.py) | [Unverified](validation.en.md#task-T007)<br>Small model, 50+5 steps | [Unverified](validation.en.md#task-T007) | [Unverified](validation.en.md#task-T007)<br>Small model, 50+5 steps |
| [DINO pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_dino.py) | [Unverified](validation.en.md#task-T008)<br>Small model, 50+5 steps | [Unverified](validation.en.md#task-T008) | [Unverified](validation.en.md#task-T008)<br>Small model, 50+5 steps |
| [Vision inpainting pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_vision_inpaint.py) | [Unverified](validation.en.md#task-T009)<br>Small model, 50+5 steps | [Unverified](validation.en.md#task-T009) | [Unverified](validation.en.md#task-T009)<br>Small model, 50+5 steps |

## Training, inference and deployment examples

The next two tables group related models and launchers into 33 workflows. They are tracked separately from the original acceptance scope.

| Task | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [Basic Megatron Core training loop](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/run_simple_mcore_train_loop.py) | [Unverified](validation.en.md#task-E01)<br>Small model and checkpoint | [Unverified](validation.en.md#task-E01) | [Unverified](validation.en.md#task-E01)<br>Small model and checkpoint |
| [GPT static batching](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_static_inference.py) | [Unverified](validation.en.md#task-E02)<br>Small-model generation | [Unverified](validation.en.md#task-E02) | [Unverified](validation.en.md#task-E02)<br>Small-model generation |
| [GPT dynamic batching](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/gpt/gpt_dynamic_inference.py) | [Unverified](validation.en.md#task-E03) | [Unverified](validation.en.md#task-E03) | [Unverified](validation.en.md#task-E03) |
| [Text generation server](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/run_text_generation_server_345M.sh) | [Unverified](validation.en.md#task-E04)<br>In-process requests | [Unverified](validation.en.md#task-E04) | [Unverified](validation.en.md#task-E04)<br>In-process requests |
| [Llama and Mistral generation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/llama_mistral/run_text_generation_llama3.sh) | [Unverified](validation.en.md#task-E05)<br>Offline Llama reference | [Unverified](validation.en.md#task-E05) | [Unverified](validation.en.md#task-E05)<br>Offline Llama reference |
| [T5 batch inference](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/inference/t5/simple_t5_batch_inference.py) | [Unverified](validation.en.md#task-E06)<br>Small-model generation | [Unverified](validation.en.md#task-E06) | [Unverified](validation.en.md#task-E06)<br>Small-model generation |
| [RETRO data preprocessing](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/retro/preprocess_data.sh) | [Unverified](validation.en.md#task-E07)<br>Small preprocessing run | [Unverified](validation.en.md#task-E07) | [Unverified](validation.en.md#task-E07)<br>Small preprocessing run |
| [Multimodal data conversion](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/convert_llava_pretrain_to_wds.py) | [Unverified](validation.en.md#task-E08)<br>Host script | [Unverified](validation.en.md#task-E08) | [Unverified](validation.en.md#task-E08)<br>Host script |
| [Multimodal checkpoint merging](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/combine_state_dicts.py) | [Unverified](validation.en.md#task-E09)<br>Host script | [Unverified](validation.en.md#task-E09) | [Unverified](validation.en.md#task-E09)<br>Weight conversion |
| [Vision encoder conversion and checks](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/model_converter/clip_converter.py) | [Unverified](validation.en.md#task-E10)<br>Weight conversion | [Unverified](validation.en.md#task-E10) | [Unverified](validation.en.md#task-E10)<br>Weight conversion |
| [Multimodal pipeline checkpoint conversion](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/nvlm/pp_checkpoint_converter.py) | [Unverified](validation.en.md#task-E21)<br>Weight conversion | [Unverified](validation.en.md#task-E21) | [Unverified](validation.en.md#task-E21)<br>Weight conversion |
| [Multimodal pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/train.py) | [Unverified](validation.en.md#task-E11)<br>Small model with synthetic inputs | [Unverified](validation.en.md#task-E11) | [Unverified](validation.en.md#task-E11)<br>Small model with synthetic inputs |
| [Multimodal supervised fine-tuning](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/sft_mistral_clip.sh) | [Unverified](validation.en.md#task-E12) | [Unverified](validation.en.md#task-E12) | [Unverified](validation.en.md#task-E12) |
| [Image and video conditioned generation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/run_text_generation.py) | [Unverified](validation.en.md#task-E13) | [Unverified](validation.en.md#task-E13) | [Unverified](validation.en.md#task-E13) |
| [Image understanding evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_vqav2.py) | [Unverified](validation.en.md#task-E14)<br>Host scoring on fixtures | [Unverified](validation.en.md#task-E14) | [Unverified](validation.en.md#task-E14)<br>Synthetic sample scoring |
| [Video understanding evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/multimodal/evaluation/evaluate_video_mvbench.py) | [Unverified](validation.en.md#task-E15)<br>Host scoring on fixtures | [Unverified](validation.en.md#task-E15) | [Unverified](validation.en.md#task-E15)<br>Synthetic sample scoring |
| [GPT knowledge distillation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/knowledge_distillation/pretrain_gpt_modelopt.py) | [Unverified](validation.en.md#task-E16) | [Unverified](validation.en.md#task-E16) | [Unverified](validation.en.md#task-E16) |
| [ModelOpt model conversion](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/convert_model.py) | [Unverified](validation.en.md#task-E17) | [Unverified](validation.en.md#task-E17) | [Unverified](validation.en.md#task-E17) |
| [ModelOpt quantization](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/quantize.py) | [Unverified](validation.en.md#task-E18) | [Unverified](validation.en.md#task-E18) | [Unverified](validation.en.md#task-E18) |
| [ModelOpt model export](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/post_training/modelopt/export.py) | [Unverified](validation.en.md#task-E19) | [Unverified](validation.en.md#task-E19) | [Unverified](validation.en.md#task-E19) |
| [TensorRT-LLM export](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/export/trtllm_export/distributed_export/gpt_distributed_gpu_export.py) | [Unverified](validation.en.md#task-E20) | [Unverified](validation.en.md#task-E20) | [Unverified](validation.en.md#task-E20) |

## Downstream applications and research experiments

| Task | NVIDIA / CUDA | AMD / ROCm | Ascend |
|---|---|---|---|
| [Zero-shot language model evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/zeroshot_gpt/evaluate.py) | [Unverified](validation.en.md#task-D01)<br>Small evaluation sample | [Unverified](validation.en.md#task-D01) | [Unverified](validation.en.md#task-D01)<br>Small evaluation sample |
| [GLUE fine-tuning](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/glue/finetune.py) | [Unverified](validation.en.md#task-D02)<br>Short fine-tuning run | [Unverified](validation.en.md#task-D02) | [Unverified](validation.en.md#task-D02)<br>Short fine-tuning run |
| [RACE reading comprehension](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/race/finetune.py) | [Unverified](validation.en.md#task-D03)<br>Short fine-tuning run | [Unverified](validation.en.md#task-D03) | [Unverified](validation.en.md#task-D03)<br>Three-seed comparison |
| [Open-domain retrieval evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/evaluate_orqa.py) | [Unverified](validation.en.md#task-D04)<br>Small retrieval sample | [Unverified](validation.en.md#task-D04) | [Unverified](validation.en.md#task-D04)<br>Small retrieval sample |
| [Supervised retriever fine-tuning](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/orqa/supervised/finetune.py) | [Unverified](validation.en.md#task-D05)<br>Short fine-tuning run | [Unverified](validation.en.md#task-D05) | [Unverified](validation.en.md#task-D05)<br>Short fine-tuning run |
| [Image classification fine-tuning](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/classification/classification.py) | [Unverified](validation.en.md#task-D06)<br>Batch replay comparison | [Unverified](validation.en.md#task-D06) | [Unverified](validation.en.md#task-D06)<br>Short fine-tuning run |
| [Semantic segmentation fine-tuning](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/vision/segmentation/finetune_segformer.py) | [Unverified](validation.en.md#task-D07)<br>Short fine-tuning run | [Unverified](validation.en.md#task-D07) | [Unverified](validation.en.md#task-D07)<br>Short fine-tuning run |
| [GPT quantization calibration](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/quantize/calibrate_gpt.py) | [Unverified](validation.en.md#task-D08) | [Unverified](validation.en.md#task-D08) | [Unverified](validation.en.md#task-D08) |
| [Classifier ensemble evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/ensemble_classifier.py) | [Unverified](validation.en.md#task-D12)<br>Host script | [Unverified](validation.en.md#task-D12) | [Unverified](validation.en.md#task-D12)<br>Host script |
| [MSDP prompting and evaluation](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tasks/msdp/main.py) | [Unverified](validation.en.md#task-D09)<br>Dialogue fixtures | [Unverified](validation.en.md#task-D09) | [Unverified](validation.en.md#task-D09)<br>Dialogue fixtures |
| [Language model detoxification](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/detxoify_lm/finetune_gpt.py) | [Unverified](validation.en.md#task-D10)<br>Small offline GPT run | [Unverified](validation.en.md#task-D10) | [Unverified](validation.en.md#task-D10)<br>Small offline GPT run |
| [SC21 performance experiments](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/academic_paper_scripts/sc21/run_figure_11.sh) | [Unverified](validation.en.md#task-D11) | [Unverified](validation.en.md#task-D11) | [Unverified](validation.en.md#task-D11)<br>Reduced eight-device resume |
