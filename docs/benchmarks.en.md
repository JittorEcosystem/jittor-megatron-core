# Benchmarking

[中文](benchmarks.md) · [English](benchmarks.en.md) · [Documentation](index.en.md)

Check results against the [acceptance criteria](testing.en.md) first. Match devices, model, precision, parallel layout, inputs and random seeds between Jittor and native PyTorch.

1. Report initialization and first compilation separately.
2. Time the same number of steps after warmup. Synchronize devices at timing boundaries and use the slowest rank for distributed timing.
3. Report median step time, throughput and peak device memory over repeated runs. Retain raw measurements.

No full-model performance results are published here.
