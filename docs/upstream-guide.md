# 固定版本官方入口

候选版本CUDA8/19、Ascend8/19的完整验收记录已保留。通用框架修复尚未提交合入，固定框架版本没有自动继承这些状态。

[NVIDIA Megatron-LM a845aa7e12b3a117e24c2352b9e3e60bad2e3a17](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17)

执行使用该提交的独立完整源码树；upstream目录是来源审计快照，不替代实际安装库。

[Support](support.md) · [Validation](validation.md)

Core 模型复现脚本还使用固定 Jittor 完整源码中的 `compat/tests/torch/_ecosystem_runner.py`，因此 `--framework-root` 必须指向完整源码树。先安装本仓 wheel，再执行 `tools/run_upstream_tests.py`；输出目录必须位于仓库外。
