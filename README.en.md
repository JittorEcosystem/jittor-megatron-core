# Jittor Megatron Core

[中文](README.md) · [English](README.en.md) · [Documentation](docs/index.en.md)

Use the Megatron Core API and training scripts from [NVIDIA Megatron-LM](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17) through Jittor and jittor-compat.

## Versions and status

| Component | Pinned version |
|---|---|
| Megatron Core | 0.12.1 ([a845aa7e](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17)) |
| Jittor / jittor-compat | 2.0.2 ([b5e88da1](https://github.com/Jittor/jittor/tree/b5e88da1d1f664c714e2feb7924cae15ad402ddb)) |
| jittor-megatron-core | 2.0.0.dev1 |

[Task status](docs/support.en.md) · [Latest results](docs/validation.en.md#workflow-runs) · [Unit tests by file](docs/validation.en.md#official-unit-modules) · [Upstream sources](docs/sources.en.md)

The support page shows the tested configuration for each candidate result. All ten pretraining scripts passed [small-model resume checks](docs/validation.en.md#checkpoint-continuity) on both CUDA and Ascend. [Pinned release acceptance](docs/validation.en.md#release-acceptance) is tracked separately.

## Get started

1. Follow the [quickstart](docs/quickstart.en.md) to install dependencies and inspect a model configuration.
2. Prepare the pinned source and data using the [upstream guide](docs/upstream-guide.en.md).
3. Verify outputs before [measuring performance](docs/benchmarks.en.md).

## Documentation

| Goal | Guide |
|---|---|
| Install and run the first example | [Quickstart](docs/quickstart.en.md) |
| Check support by device | [Support](docs/support.en.md) |
| Review acceptance criteria and commands | [Testing](docs/testing.en.md) |
| Inspect task results and candidate evidence | [Validation](docs/validation.en.md) |
| Measure latency and throughput | [Benchmarking](docs/benchmarks.en.md) |
| Add workflows or fix the integration | [Development](docs/development.en.md) |

## Repository layout

```text
jittor_megatron_core/   Registration and version guards
upstream/               Pinned upstream snapshots
tests/                  Integration tests
examples/               Local configuration example
support/                Tasks, sources and evidence
tools/                  Audit, execution and documentation tools
docs/                   Chinese and English documentation
```

This repository maintains the Megatron Core integration and validation records. General runtime and Torch compatibility fixes belong in [Jittor](https://github.com/Jittor/jittor).

[License](LICENSE.txt) · [NVIDIA Megatron-LM](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17)
