# 测试与验收

[中文](testing.md) · [English](testing.en.md) · [文档首页](index.md)

## 官方测试范围

一个官方单测套件包含 109 个有测试定义的文件。每个文件必须核对原始用例编号、所有进程和退出状态。缺少依赖、缺卡或运行失败的模块继续保留。仅运行部分函数、导入库或查看命令帮助均不能完成验收。

[官方测试索引](sources.md)区分函数定义、参数化用例和功能测试配置。要查看指定环境中实际收集的用例，请先在独立的原生 PyTorch 环境中进入固定源码根目录。

上游测试工具在导入时读取进程环境变量。以下单进程设置仅用于收集用例。第一条命令核对配置文件，第二条收集整个套件并列出缺失依赖。

```bash
WORLD_SIZE=1 RANK=0 LOCAL_RANK=0 python -m pytest --collect-only -q -p no:cacheprovider tests/unit_tests/test_model_configs.py
WORLD_SIZE=1 RANK=0 LOCAL_RANK=0 python -m pytest --collect-only -q -p no:cacheprovider --continue-on-collection-errors tests/unit_tests
```

收集错误会导致数量不完整。设备验证需要在同一类硬件上用原生 PyTorch 和 Jittor 分别执行，记录设备、版本、用例、结果和回退次数。完整验收要求全部必测用例通过，Jittor 后端回退为零。

## 预训练与续训

10 个预训练入口分别固定模型、精度、并行配置和输入。每项训练 50 步，至少评估一次，保存模型、优化器、随机数和迭代状态，再启动新进程续训 5 步。核对损失、参数更新与恢复结果。缩小模型或步数的运行单独记录。

执行前固定官方模型结构、输入、精度和并行方式。数据路径、验证迭代数和单机启动参数如有调整须提前声明。生成样本要保留来源及哈希，保留上游的数据读取和前向计算逻辑。

## 其他官方示例

按[任务来源](sources.md#scripts)准备实际运行环境。启动器和模型变体归入相同用途的条目。每项需要独立验证，不能继承预训练入口的结果。
