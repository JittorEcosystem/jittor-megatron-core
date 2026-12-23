# Task and evidence records

[中文](README.md) · [English](README.en.md) · [Documentation](../docs/index.en.md)

- `tasks.json` controls display order and bilingual labels. The unit suite comes first. Keep stable identifiers for training and workflow entries.
- `catalog.json` and `scope.json` preserve the original 11 acceptance tasks and 109 unit modules. The historical function count includes nested definitions. The [source index](../docs/sources.en.md) counts direct definitions.
- `source-index.json` maps upstream scripts and hashes to workflows. New source groups leave the original acceptance scope intact.
- `results.json` contains reviewed records. Only evidence for the pinned release can change published device status. Count each module once.

Follow the [maintenance instructions](../docs/development.en.md) to regenerate support, validation and source pages.
