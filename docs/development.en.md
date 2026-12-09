# Development

Candidate CUDA8/19 and Ascend8/19 are retained with full source hashes. General framework fixes are uncommitted; the released framework pin has not earned these states.

General computation and public Torch repairs belong in Jittor/jittor:2.0-refactor. This package owns only library guards, source locks and validation. After framework PRs merge, update both pins, rerun affected tasks, then regenerate support pages.

[Support](support.en.md) · [Validation](validation.en.md)
