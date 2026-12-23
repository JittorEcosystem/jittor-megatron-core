# 安装与启用

[中文](quickstart.md) · [English](quickstart.en.md) · [文档首页](index.md)

在独立的 Python 3.10 或更高版本环境中，从仓库根目录执行以下命令。

```bash
python -m pip install .
python examples/inspect_config.py
```

示例会启用 Jittor 并创建两层 Transformer 配置。成功打印配置只说明初始化完成。训练和推理需要按[官方入口指南](upstream-guide.md)单独运行。

在自己的 Python 程序中，请先启用兼容层，再导入 Megatron 或 torch。仅导入集成包不会启用兼容层。

```python
from jittor_megatron_core.bootstrap import activate
activate()
```
