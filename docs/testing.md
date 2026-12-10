# 测试与验收

仅统计官方任务：每端 11 项（1 个官方单测套件、10 个训练入口）。候选 CUDA 单测已完整通过 31/109 个模块，Ascend 17/109 个模块。主任务均待完成，未合入框架候选结果不授予固定发布版本支持。

```bash
python tools/upstream_inventory.py
python tools/support_matrix.py
python tools/run_host_tests.py
python -m build --outdir "$STATE/artifacts"
python tools/check_package.py "$STATE/artifacts"
```

U-ALL 要求全部 109 个官方模块完成；T 任务要求 50 步、评估、真实检查点及新进程续训 5 步。仅 import、--help 或任选几个函数通过不构成完整验收。

[Support](support.md) · [Validation](validation.md)
