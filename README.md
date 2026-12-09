# Jittor Megatron Core

[English](README.en.md) · [文档](docs/index.md)

通过Jittor和jittor-compat接入固定版本Megatron Core，沿用官方API及训练入口。

## 版本与状态

| Component | Version |
| --- | --- |
| Megatron Core |0.12.1 (`a845aa7e12b3a117e24c2352b9e3e60bad2e3a17`)|
| Jittor / jittor-compat |2.0.2 (`b5e88da1d1f664c714e2feb7924cae15ad402ddb`)|
| Integration |2.0.0.dev1|

候选版本CUDA8/19、Ascend8/19的完整验收记录已保留。通用框架修复尚未提交合入，固定框架版本没有自动继承这些状态。

固定清单每端19项：1个官方单测套件、10个官方训练入口、8个独立Core模型契约。两端候选模型契约均为8/8；官方训练入口及完整单测套件仍待完成。

[支持状态](docs/support.md) · [验证记录](docs/validation.md)

## 开始使用

1. [安装与启用](docs/quickstart.md)
2. [固定官方入口](docs/upstream-guide.md)
3. [测速范围](docs/benchmarks.md)

## 文档

| Task | Guide |
| --- | --- |
| Installation | [quickstart](docs/quickstart.md) |
| Feature/hardware support | [support](docs/support.md) |
| Tests | [testing](docs/testing.md) |
| Evidence | [validation](docs/validation.md) |
| Benchmarks | [benchmarks](docs/benchmarks.md) |
| Development | [development](docs/development.md) |

## 仓库结构

```text
jittor_megatron_core/  optional guard/entry point
upstream/              original audit snapshots
tests/                 host contracts
examples/              minimal integration examples
support/               tasks and reviewed evidence
tools/                 checks and execution recipes
docs/                  paired usage/validation pages
```

通用框架修复归Jittor主仓，本仓维护集成及证据。

[License](LICENSE.txt) · [NVIDIA Megatron-LM](https://github.com/NVIDIA/Megatron-LM)
