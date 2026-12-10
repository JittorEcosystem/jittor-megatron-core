# Installation and activation

Official tasks only: 11 per backend (one unit suite and ten training entries). Candidate complete official modules: CUDA 31/109; Ascend 17/109. Parent acceptance is unfinished; unmerged candidate results do not grant released-pin support.

```bash
python -m pip install .
export JITTOR_TORCH_SHIM=1
python examples/inspect_config.py
```

Prepare the exact candidate source separately when reproducing recorded runs. A stock pinned install remains unverified. Import this package alone activates nothing; Call jittor_megatron_core.bootstrap.activate() explicitly to discover the entry point and enable version guards.

[Support](support.en.md) · [Validation](validation.en.md)
