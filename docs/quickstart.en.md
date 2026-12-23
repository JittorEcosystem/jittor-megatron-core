# Installation and activation

[中文](quickstart.md) · [English](quickstart.en.md) · [Documentation](index.en.md)

Run these commands from the repository root in a separate Python 3.10 or newer environment.

```bash
python -m pip install .
python examples/inspect_config.py
```

The example activates Jittor and constructs a two-layer Transformer configuration. Printing the configuration confirms initialization only. Follow the [upstream guide](upstream-guide.en.md) to run training or inference.

In your program, activate the compatibility layer before importing Megatron or torch. Importing the integration package alone has no activation side effects.

```python
from jittor_megatron_core.bootstrap import activate
activate()
```
