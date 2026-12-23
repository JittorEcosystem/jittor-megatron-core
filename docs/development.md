# 开发与维护

[中文](development.md) · [English](development.en.md) · [文档首页](index.md)

在仓库外创建独立的 `STATE` 目录，安装打包工具及仓库锁定的 jittor-compat。修改[任务与来源清单](../support/README.md)后，在本仓根目录生成双语文档并检查。

```bash
python tools/upstream_inventory.py
python tools/support_matrix.py --update
python tools/support_matrix.py
python tools/run_host_tests.py
python -m build --outdir "${STATE:?}/artifacts"
python tools/check_package.py "$STATE/artifacts"
```

发布前按[官方入口指南](upstream-guide.md)核对完整源码。上游快照和许可证保留原始字节。通用计算及兼容层修复在 [Jittor 主仓](https://github.com/Jittor/jittor)按任务单独提交，更新框架版本后复验受影响的功能。
