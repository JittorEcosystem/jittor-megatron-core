# Installation and activation

Candidate CUDA8/19 and Ascend8/19 are retained with full source hashes. General framework fixes are uncommitted; the released framework pin has not earned these states.

```bash
python -m pip install .
export JITTOR_TORCH_SHIM=1
python examples/inspect_config.py
```

Prepare the exact candidate source separately when reproducing recorded runs. A stock pinned install remains unverified. Import this package alone activates nothing; Call jittor_megatron_core.bootstrap.activate() explicitly to discover the entry point and enable version guards.

[Support](support.en.md) · [Validation](validation.en.md)
