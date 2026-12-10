# Jittor Megatron Core

[English](README.en.md) · [文档](docs/index.md)

通过Jittor和jittor-compat接入固定版本Megatron Core，沿用官方API及训练入口。

## 版本与状态

| Component | Version |
| --- | --- |
| Megatron Core |0.12.1 (`a845aa7e12b3a117e24c2352b9e3e60bad2e3a17`)|
| Jittor / jittor-compat |2.0.2 (`b5e88da1d1f664c714e2feb7924cae15ad402ddb`)|
| Integration |2.0.0.dev1|

仅统计官方任务：每端 11 项（1 个官方单测套件、10 个训练入口）。候选 CUDA 单测已完整通过 31/109 个模块，Ascend 17/109 个模块。主任务均待完成，未合入框架候选结果不授予固定发布版本支持。

官方单测作为一个主任务，109 个文件分别登记子进度；全部必测模块完成后才标记套件通过。自建小模型验收脚本与记录已从当前清单移除，历史证据留在服务器归档。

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
