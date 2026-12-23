# 仓库维护规则

- 本仓负责 Megatron Core 集成、版本检查、官方源码快照和验证记录。通用计算与 Torch 公共接口修复提交至 Jittor/jittor 的 `2.0-refactor` 分支，每项任务单独提 PR。
- 修改前同步主分支，保留本地工作和冻结证据。禁止使用 `git stash`、`git reset` 和 `git add -A`。
- 导入 `jittor_megatron_core` 不能隐式加载运行时或启用补丁。注册必须检查版本，必要步骤失败时向调用方报告错误。
- 保持上游文件和许可证逐字节不变。模型、数据、日志和缓存放在仓库外。
- `support/tasks.json` 决定顺序和双语名称。单测排在第一行，按一个套件统计，下设 109 个模块。
- v3 验收清单在每个实测后端包含 11 项，分别为 1 个官方单测套件和 10 个预训练入口。自建验收用例已移除，原始记录在仓库外归档。新增的官方示例和下游任务按用途列出，来源见 `support/source-index.json`，不改写 v3 清单。
- 候选实测须保留源码哈希。候选结果与固定版本支持状态单独记录，禁止用候选通过数替换固定版本的未验证状态。
- 中文文档使用 `.md`，英文对应页使用 `.en.md`。执行 `python tools/support_matrix.py --update` 生成双语支持页、验证页和来源索引，禁止手改生成页。
- 发布前运行 `tools/upstream_inventory.py`、`tools/support_matrix.py`、`tools/run_host_tests.py` 及 wheel 与源码包检查。
- 仅提交明确列出的任务文件，提交信息用简洁中文。仅首次发布获准直接写入主分支，后续使用任务分支和 PR。
