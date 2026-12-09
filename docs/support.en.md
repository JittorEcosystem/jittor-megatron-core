# Feature and hardware support

The released-pin matrix and candidate model evidence are separate. See the linked records.

## Official tasks

| Task | CUDA | ROCm | Ascend |
| --- | --- | --- | --- |
| Official unit-test suite | [Unverified](validation.en.md#task-U-ALL) | [Unverified](validation.en.md#task-U-ALL) | [Unverified](validation.en.md#task-U-ALL) |
| BERT pretraining | [Unverified](validation.en.md#task-T001) | [Unverified](validation.en.md#task-T001) | [Unverified](validation.en.md#task-T001) |
| GPT pretraining | [Unverified](validation.en.md#task-T002) | [Unverified](validation.en.md#task-T002) | [Unverified](validation.en.md#task-T002) |
| ICT retrieval pretraining | [Unverified](validation.en.md#task-T003) | [Unverified](validation.en.md#task-T003) | [Unverified](validation.en.md#task-T003) |
| Mamba pretraining | [Unverified](validation.en.md#task-T004) | [Unverified](validation.en.md#task-T004) | [Unverified](validation.en.md#task-T004) |
| RETRO pretraining | [Unverified](validation.en.md#task-T005) | [Unverified](validation.en.md#task-T005) | [Unverified](validation.en.md#task-T005) |
| T5 pretraining | [Unverified](validation.en.md#task-T006) | [Unverified](validation.en.md#task-T006) | [Unverified](validation.en.md#task-T006) |
| Vision classification pretraining | [Unverified](validation.en.md#task-T007) | [Unverified](validation.en.md#task-T007) | [Unverified](validation.en.md#task-T007) |
| DINO pretraining | [Unverified](validation.en.md#task-T008) | [Unverified](validation.en.md#task-T008) | [Unverified](validation.en.md#task-T008) |
| Vision inpainting pretraining | [Unverified](validation.en.md#task-T009) | [Unverified](validation.en.md#task-T009) | [Unverified](validation.en.md#task-T009) |
| Vision-language pretraining | [Unverified](validation.en.md#task-T010) | [Unverified](validation.en.md#task-T010) | [Unverified](validation.en.md#task-T010) |

## Core API model contracts — local acceptance recipes

Candidate runs: CUDA8/19, Ascend8/19. These model recipes do not replace official training-entry acceptance.

| Task | CUDA | ROCm | Ascend |
| --- | --- | --- | --- |
| MLP exact GELU, FP32 | [Candidate complete](validation.en.md#task-M001) | [Unverified](validation.en.md#task-M001) | [Candidate complete](validation.en.md#task-M001) |
| MLP tanh GELU, FP32 | [Candidate complete](validation.en.md#task-M002) | [Unverified](validation.en.md#task-M002) | [Candidate complete](validation.en.md#task-M002) |
| GPT LayerNorm, single device | [Candidate complete](validation.en.md#task-M003) | [Unverified](validation.en.md#task-M003) | [Candidate complete](validation.en.md#task-M003) |
| GPT LayerNorm, TP2 | [Candidate complete](validation.en.md#task-M004) | [Unverified](validation.en.md#task-M004) | [Candidate complete](validation.en.md#task-M004) |
| GPT TP2 full/uniform recomputation | [Candidate complete](validation.en.md#task-M005) | [Unverified](validation.en.md#task-M005) | [Candidate complete](validation.en.md#task-M005) |
| GPT TP2 full/block recomputation | [Candidate complete](validation.en.md#task-M006) | [Unverified](validation.en.md#task-M006) | [Candidate complete](validation.en.md#task-M006) |
| GPT TP2 selective/core-attention recomputation | [Candidate complete](validation.en.md#task-M007) | [Unverified](validation.en.md#task-M007) | [Candidate complete](validation.en.md#task-M007) |
| GPT TP2 sharded saved activations | [Candidate complete](validation.en.md#task-M008) | [Unverified](validation.en.md#task-M008) | [Candidate complete](validation.en.md#task-M008) |
