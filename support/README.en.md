# Task and evidence records

[中文](README.md) · [English](README.en.md) · [Documentation](../docs/index.en.md)

- `tasks.json` controls display order and bilingual labels. The unit suite comes first. Keep stable identifiers for training and workflow entries.
- `catalog.json` and `scope.json` preserve the original 11 acceptance tasks and 109 unit modules. The historical function count includes nested definitions. The [source index](../docs/sources.en.md) counts direct definitions.
- `source-index.json` maps upstream scripts and hashes to workflows. New source groups leave the original acceptance scope intact.
- `results.json` contains reviewed records. Only evidence for the pinned release can change published device status. Count each module once.

## Candidate evidence

- Preserve catalog, upstream source, candidate manifest and receipt SHA-256 digests on import. Look up bundled manifests by original digest and receipts by backend and module ID. Publish only relative source paths and summaries.
- The [historical snapshot](evidence/official-snapshots-20261223.json) preserves the reported IDs. Each device count is the disjoint union of reviewed and pending files. Short runs leave full acceptance unchanged.
- [Supplemental receipts](evidence/official-modules-20261223.json) use process digests ordered by runtime and rank. Check case IDs, process exits and Jittor fallback counts before importing. See [validation records](../docs/validation.en.md#official-unit-modules) for scope.

Follow the [maintenance instructions](../docs/development.en.md) to regenerate support, validation and source pages.
