# Development

[中文](development.md) · [English](development.en.md) · [Documentation](index.en.md)

Use an external `STATE` directory and install the build tools and pinned jittor-compat. After updating [task and source data](../support/README.en.md), regenerate both languages and run these checks from the repository root.

```bash
python tools/upstream_inventory.py
python tools/support_matrix.py --update
python tools/support_matrix.py
python tools/run_host_tests.py
python -m build --outdir "${STATE:?}/artifacts"
python tools/check_package.py "$STATE/artifacts"
```

Follow the [upstream guide](upstream-guide.en.md) to verify the full checkout before publication. Preserve original snapshot and license bytes. Submit general runtime and compatibility fixes by task in [Jittor](https://github.com/Jittor/jittor) and retest affected workflows after changing framework versions.
