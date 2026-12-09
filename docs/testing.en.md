# Tests and acceptance

Candidate CUDA8/19 and Ascend8/19 are retained with full source hashes. General framework fixes are uncommitted; the released framework pin has not earned these states.

```bash
python tools/upstream_inventory.py
python tools/support_matrix.py
python tools/run_host_tests.py
python -m build --outdir "$STATE/artifacts"
python tools/check_package.py "$STATE/artifacts"
```

U-ALL requires all109 official modules. T tasks require50 steps, evaluation, a real checkpoint and5 continuation steps in a new process. M tasks require all declared forward/gradient/update/restore fields and zero fallback; they are separate tiny Core API contracts.

[Support](support.en.md) · [Validation](validation.en.md)
