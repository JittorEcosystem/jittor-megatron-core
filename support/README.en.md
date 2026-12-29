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
- The [follow-up review](evidence/official-followup-20261229.json) retains the earlier snapshot digest. Only whole-file reruns in `reviews` extend the ledger. Grouped cases, small-model resume checks, workflow samples and failure diagnostics stay separate.
- For this batch, sort process records by group index, runtime name and rank. Hash the complete array of `[group index, runtime, rank, receipt digest, JUnit file digest]` rows with SHA-256. Whole files use group zero. For case IDs, hash the sorted list of `class::test` names including parameter suffixes. Serialize both arrays with Python's `json.dumps(rows, separators=(",", ":")).encode()`.

Follow the [maintenance instructions](../docs/development.en.md) to regenerate support, validation and source pages.
