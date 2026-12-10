# 开发与维护

仅统计官方任务：每端 11 项（1 个官方单测套件、10 个训练入口）。候选 CUDA 单测已完整通过 31/109 个模块，Ascend 17/109 个模块。主任务均待完成，未合入框架候选结果不授予固定发布版本支持。

通用计算和公共Torch语义修复提交到Jittor/jittor的2.0-refactor。本包只维护库守卫、来源锁和验证。主仓修复合入后同步两个依赖pin，复验受影响任务，再生成支持页。

[Support](support.md) · [Validation](validation.md)
