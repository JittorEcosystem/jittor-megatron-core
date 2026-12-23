# 官方入口指南

[中文](upstream-guide.md) · [English](upstream-guide.en.md) · [文档首页](index.md)

使用 [NVIDIA Megatron-LM](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17) 的完整源码，提交固定为 `a845aa7e12b3a117e24c2352b9e3e60bad2e3a17`。将源码目录设置为 `MEGATRON_ROOT`，在本仓根目录核对文件。

```bash
python tools/upstream_inventory.py --source-root "$MEGATRON_ROOT"
```

本仓 `upstream/` 只保存审计快照。请在[支持页](support.md)点击任务名，按对应的 NVIDIA 脚本准备模型、分词器、数据和并行参数。

常用入口

- [单测](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests)
- [GPT 预训练](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_gpt.py)
- [基础训练循环](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/run_simple_mcore_train_loop.py)
- [功能测试配置](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases)

[官方来源索引](sources.md) · [测试与验收](testing.md)
