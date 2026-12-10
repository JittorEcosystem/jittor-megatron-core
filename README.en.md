# Jittor Megatron Core

[中文](README.md) · [Documentation](docs/index.en.md)

Pinned Megatron Core integration through Jittor and jittor-compat, retaining upstream APIs and CLI entries.

## Versions and status

| Component | Version |
| --- | --- |
| Megatron Core |0.12.1 (`a845aa7e12b3a117e24c2352b9e3e60bad2e3a17`)|
| Jittor / jittor-compat |2.0.2 (`b5e88da1d1f664c714e2feb7924cae15ad402ddb`)|
| Integration |2.0.0.dev1|

Official tasks only: 11 per backend (one unit suite and ten training entries). Candidate complete official modules: CUDA 31/109; Ascend 17/109. Parent acceptance is unfinished; unmerged candidate results do not grant released-pin support.

The official suite is one parent with 109 module children; it passes only after every required module passes. Custom tiny-model recipes and records are removed from the active catalog and retained in a server archive.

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
