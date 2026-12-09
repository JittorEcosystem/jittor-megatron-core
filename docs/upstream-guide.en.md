# Pinned official sources

Candidate CUDA8/19 and Ascend8/19 are retained with full source hashes. General framework fixes are uncommitted; the released framework pin has not earned these states.

[NVIDIA Megatron-LM a845aa7e12b3a117e24c2352b9e3e60bad2e3a17](https://github.com/NVIDIA/Megatron-LM/tree/a845aa7e12b3a117e24c2352b9e3e60bad2e3a17)

Keep the complete external checkout at this commit. Vendored snapshots are audit copies, not a replacement installed library.

[Support](support.en.md) · [Validation](validation.en.md)

The Core model recipes also use `compat/tests/torch/_ecosystem_runner.py` from the full pinned Jittor checkout. `--framework-root` must therefore point to a full source tree. Install this integration wheel before invoking `tools/run_upstream_tests.py`, and keep its output directory outside the checkout.
