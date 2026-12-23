# Upstream guide

[中文](upstream-guide.md) · [English](upstream-guide.en.md) · [Documentation](index.en.md)

Use a complete checkout of [NVIDIA Megatron-LM](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17) at `a845aa7e12b3a117e24c2352b9e3e60bad2e3a17`. Set `MEGATRON_ROOT` to that directory and check its files from this repository.

```bash
python tools/upstream_inventory.py --source-root "$MEGATRON_ROOT"
```

The vendored files in `upstream/` are audit snapshots. Select a task on the [support page](support.en.md) and prepare the model, tokenizer, data and parallel settings required by the NVIDIA script.

Common entry points

- [Unit tests](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/unit_tests)
- [GPT pretraining](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/pretrain_gpt.py)
- [Basic training loop](https://github.com/NVIDIA/Megatron-LM/blob/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/examples/run_simple_mcore_train_loop.py)
- [Functional configurations](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17/tests/functional_tests/test_cases)

[Source index](sources.en.md) · [Testing](testing.en.md)
