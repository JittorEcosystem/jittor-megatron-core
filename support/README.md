# 任务与验证记录

[中文](README.md) · [English](README.en.md) · [文档首页](../docs/index.md)

- `tasks.json` 决定中英文名称和显示顺序。单测固定为第一行，预训练和新增工作流保留稳定编号。
- `catalog.json` 与 `scope.json` 保存原有 11 项验收标准和 109 个单测模块。历史清单中的函数计数包含嵌套定义，[来源索引](../docs/sources.md)按直接定义重新统计。
- `source-index.json` 按用途关联官方脚本和文件哈希。新增工作流只登记来源，不改变既有验收分母。
- `results.json` 保存已审阅记录。只有与固定版本匹配的证据可以更新正式设备状态。每个子模块只计一次。

按[维护步骤](../docs/development.md)重新生成支持页、验证页和来源索引。
