# Jittor Megatron Core

[中文](README.md) · [English](README.en.md) · [使用文档](docs/index.md)

通过 Jittor 和 jittor-compat 使用 [NVIDIA Megatron-LM](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17) 的 Megatron Core API 和官方训练脚本。

## 版本与状态

| 组件 | 配套版本 |
|---|---|
| Megatron Core | 0.12.1 ([a845aa7e](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17)) |
| Jittor / jittor-compat | 2.0.2 ([b5e88da1](https://github.com/Jittor/jittor/tree/b5e88da1d1f664c714e2feb7924cae15ad402ddb)) |
| jittor-megatron-core | 2.0.0.dev1 |

[查看各任务的验证状态](docs/support.md) · [本轮新增结果](docs/validation.md#workflow-runs) · [逐文件单测结果](docs/validation.md#official-unit-modules) · [官方来源](docs/sources.md)

支持页按候选源码的实测配置标注结果。CUDA 和昇腾的 10 个预训练入口均通过[小模型续训对照](docs/validation.md#checkpoint-continuity)。[固定版本验收](docs/validation.md#release-acceptance)单独统计。

## 开始使用

1. 按[安装与启用](docs/quickstart.md)安装依赖并检查模型配置。
2. 按[官方入口指南](docs/upstream-guide.md)准备固定版本的源码和数据。
3. 核对输出后，按[测速指南](docs/benchmarks.md)记录稳态性能。

## 文档

| 我要做什么 | 入口 |
|---|---|
| 安装并运行第一个示例 | [安装与启用](docs/quickstart.md) |
| 查看各芯片支持情况 | [功能与芯片支持](docs/support.md) |
| 了解验收标准与测试命令 | [测试与验收](docs/testing.md) |
| 查看逐任务记录和候选证据 | [验证记录](docs/validation.md) |
| 测量运行时间和吞吐量 | [测速指南](docs/benchmarks.md) |
| 补充任务或修复适配 | [开发与维护](docs/development.md) |

## 仓库结构

```text
jittor_megatron_core/   入口注册和版本检查
upstream/               固定版本官方文件快照
tests/                  集成包测试
examples/               本仓配置检查示例
support/                任务、来源和验证证据
tools/                  核对、运行和生成文档的工具
docs/                   中英文使用文档
```

本仓维护 Megatron Core 集成与验证。通用计算和 Torch 公共接口修复提交到 [Jittor 主仓](https://github.com/Jittor/jittor)。

[许可证](LICENSE.txt) · [NVIDIA Megatron-LM](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17)
