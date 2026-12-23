# Testing and acceptance

[中文](testing.md) · [English](testing.en.md) · [Documentation](index.en.md)

## Official test scope

The unit suite contains 109 files with test definitions. Check the original case IDs, all ranks and process exits for each file. Keep missing dependencies, insufficient hardware and failures visible. Subsets, imports and CLI help cannot qualify a file.

The [source index](sources.en.md) distinguishes definitions, parameterized cases and functional configurations. To inspect collection in a specific native PyTorch environment, start at the root of the pinned upstream checkout.

The upstream test helpers read the rank environment during import. Use single-process settings for collection only. The first command checks configuration discovery. The second collects the entire suite and reports missing dependencies.

```bash
WORLD_SIZE=1 RANK=0 LOCAL_RANK=0 python -m pytest --collect-only -q -p no:cacheprovider tests/unit_tests/test_model_configs.py
WORLD_SIZE=1 RANK=0 LOCAL_RANK=0 python -m pytest --collect-only -q -p no:cacheprovider --continue-on-collection-errors tests/unit_tests
```

Collection errors make totals incomplete. Run native PyTorch and Jittor separately on matching hardware. Record devices, versions, case IDs, results and fallbacks. All required cases must pass with zero Jittor backend fallbacks.

## Pretraining and resume

Fix the model, precision, parallel layout and inputs for each of the ten training entries. Train for 50 steps, evaluate at least once and save model, optimizer, random number and iteration state. Resume in a new process for five steps. Compare losses, updates and restored state. Record reduced runs separately.

Freeze the official architecture, data, precision and parallel layout before running. Declare any overrides to data paths, evaluation length and single-node launch arguments. Record the provenance and hash of generated samples. Keep the upstream data pipeline and forward pass intact.

## Other official workflows

Use the [source list](sources.en.md#scripts) to prepare a suitable environment. Launchers and model variants share a workflow. Each workflow needs independent evidence.
