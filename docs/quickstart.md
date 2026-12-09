# 安装与启用

候选版本CUDA8/19、Ascend8/19的完整验收记录已保留。通用框架修复尚未提交合入，固定框架版本没有自动继承这些状态。

```bash
python -m pip install .
export JITTOR_TORCH_SHIM=1
python examples/inspect_config.py
```

复现历史实测时需另行准备清单绑定的候选源码。普通固定版本安装尚未完成相同验收。单独导入本包不激活运行时；通过jittor_megatron_core.bootstrap.activate()显式发现入口并启用版本守卫。

[Support](support.md) · [Validation](validation.md)
