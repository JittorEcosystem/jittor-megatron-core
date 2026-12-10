# 安装与启用

仅统计官方任务：每端 11 项（1 个官方单测套件、10 个训练入口）。候选 CUDA 单测已完整通过 31/109 个模块，Ascend 17/109 个模块。主任务均待完成，未合入框架候选结果不授予固定发布版本支持。

```bash
python -m pip install .
export JITTOR_TORCH_SHIM=1
python examples/inspect_config.py
```

复现历史实测时需另行准备清单绑定的候选源码。普通固定版本安装尚未完成相同验收。单独导入本包不激活运行时；通过jittor_megatron_core.bootstrap.activate()显式发现入口并启用版本守卫。

[Support](support.md) · [Validation](validation.md)
