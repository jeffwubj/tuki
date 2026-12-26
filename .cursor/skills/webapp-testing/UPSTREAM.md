# Upstream provenance

- Source: https://github.com/anthropics/skills/tree/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/webapp-testing
- Author: anthropics (and upstream contributors).
- Revision: `dbd4588f9e1033efb41dad4bef2f7947c8993d44`.
- Retrieved and adapted: 2026-10-17.
- License: **Apache-2.0**; see [LICENSE.txt](LICENSE.txt).
- This standalone package includes only the selected skill and its support files; sibling plugins/agents are optional.

## Local changes

用具体 locator/状态替代强制 networkidle；沿已有测试工具；helper 处理进程树、退出码、端口冲突、日志和超时；新增行为回归。

Local adaptations to upstream material retain the same license. The workspace's
actual task scope and authorization govern execution. Original text, examples and
assets remain attributed to the upstream authors.

## Update

Use the pinned source path to download a new candidate into a temporary directory.
Compare with this revision, review scripts and references, reapply required local
adaptations, run relevant tests and client synchronization, then refresh the workspace
public-skills lock. Do not overwrite an installed directory with an unreviewed update.
