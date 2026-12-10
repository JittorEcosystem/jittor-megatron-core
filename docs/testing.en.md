# Tests and acceptance

Official tasks only: 11 per backend (one unit suite and ten training entries). Candidate complete official modules: CUDA 31/109; Ascend 17/109. Parent acceptance is unfinished; unmerged candidate results do not grant released-pin support.

```bash
python tools/upstream_inventory.py
python tools/support_matrix.py
python tools/run_host_tests.py
python -m build --outdir "$STATE/artifacts"
python tools/check_package.py "$STATE/artifacts"
```

U-ALL requires all 109 official modules. T tasks require 50 steps, evaluation, a real checkpoint and five continuation steps in a new process. Imports, --help and selected test functions do not complete acceptance.

[Support](support.en.md) · [Validation](validation.en.md)
