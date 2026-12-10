# 固定版本官方入口

仅统计官方任务：每端 11 项（1 个官方单测套件、10 个训练入口）。候选 CUDA 单测已完整通过 31/109 个模块，Ascend 17/109 个模块。主任务均待完成，未合入框架候选结果不授予固定发布版本支持。

[NVIDIA Megatron-LM a845aa7e12b3a117e24c2352b9e3e60bad2e3a17](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17)

执行使用该提交的独立完整源码树；upstream目录是来源审计快照，不替代实际安装库。

[Support](support.md) · [Validation](validation.md)

先安装本仓 wheel，再以完整固定源码树执行 `tools/run_upstream_tests.py`。保持官方脚本原样，按官方配置准备数据和启动器；输出、缓存及日志目录位于仓库外。
