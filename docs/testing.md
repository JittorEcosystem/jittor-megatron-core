# 测试与验收

候选版本CUDA8/19、Ascend8/19的完整验收记录已保留。通用框架修复尚未提交合入，固定框架版本没有自动继承这些状态。

```bash
python tools/upstream_inventory.py
python tools/support_matrix.py
python tools/run_host_tests.py
python -m build --outdir "$STATE/artifacts"
python tools/check_package.py "$STATE/artifacts"
```

U-ALL要求全部109个官方模块完成；T任务要求50步、评估、真实检查点及新进程续训5步；M任务是独立小模型Core API契约，要求声明的前向、梯度、更新和恢复字段全部完成且回退0。

[Support](support.md) · [Validation](validation.md)
