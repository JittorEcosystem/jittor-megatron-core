# Jittor Megatron Core

[中文](README.md) · [Documentation](docs/index.en.md)

Pinned Megatron Core integration through Jittor and jittor-compat, retaining upstream APIs and CLI entries.

## Versions and status

| Component | Version |
| --- | --- |
| Megatron Core |0.12.1 (`a845aa7e12b3a117e24c2352b9e3e60bad2e3a17`)|
| Jittor / jittor-compat |2.0.2 (`b5e88da1d1f664c714e2feb7924cae15ad402ddb`)|
| Integration |2.0.0.dev1|

Candidate CUDA8/19 and Ascend8/19 are retained with full source hashes. General framework fixes are uncommitted; the released framework pin has not earned these states.

The fixed catalog has19 tasks per backend:1 unit suite,10 official training entries,8 separate Core model contracts. Candidate model contracts are8/8 on each measured backend; official training entries and complete unit suite remain unfinished.

[Support](docs/support.en.md) · [Validation](docs/validation.en.md)

## Getting started

1. [Installation and activation](docs/quickstart.en.md)
2. [Pinned official entries](docs/upstream-guide.en.md)
3. [Benchmark scope](docs/benchmarks.en.md)

## Documentation

| Task | Guide |
| --- | --- |
| Installation | [quickstart](docs/quickstart.en.md) |
| Feature/hardware support | [support](docs/support.en.md) |
| Tests | [testing](docs/testing.en.md) |
| Evidence | [validation](docs/validation.en.md) |
| Benchmarks | [benchmarks](docs/benchmarks.en.md) |
| Development | [development](docs/development.en.md) |

## Repository layout

```text
jittor_megatron_core/  optional guard/entry point
upstream/              original audit snapshots
tests/                 host contracts
examples/              minimal integration examples
support/               tasks and reviewed evidence
tools/                 checks and execution recipes
docs/                  paired usage/validation pages
```

General framework fixes are maintained in Jittor; this repository retains the integration and evidence.

[License](LICENSE.txt) · [NVIDIA Megatron-LM](https://github.com/NVIDIA/Megatron-LM)
