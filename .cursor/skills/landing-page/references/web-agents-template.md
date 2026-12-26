# `projects/<slug>/web/AGENTS.md` 模板

把 `<slug>`、产品名与项目专用字段替换后写入目标目录。美学规格从 [aesthetic-spec.md](./aesthetic-spec.md) **原样**粘贴，勿删减 banned / grid / palette / type / archetypes 五节。

```markdown
# <Product> Marketing Site (Landing Page)

本目录是 **营销落地页**，不是产品应用壳，也不是原生 macOS 客户端代码。

- Cursor：编辑本目录源码时由 `.cursor/rules/landing-page-ui.mdc`（path-scoped globs）加载美学规则。
- Codex / OpenCode：在本子树作业时读本文件；根目录 `AGENTS.md` 只含一行路由指针。
- 工作流：仓库 skill `landing-page`（分析项目 → brief → 确认目录 → 实现）。
- 禁止把本美学套进 `Sources/`、桌面 UI、`apps/web` 产品界面或后端。

## 项目专用

| 字段 | 值 |
| --- | --- |
| slug | `<slug>` |
| 产品一句话 | … |
| 主 CTA | 例如 Download `.dmg` / Buy Pro / Join waitlist |
| 安装命令 | Homebrew / 直链 / Agent setup（可空） |
| `--accent` | 默认 `#FF4F00`，可按品牌覆盖 |
| 域名 / 部署 | … |
| 声明边界 | 哪些能力可写进信任区；未证实的指标不要写 |

## 美学规格

（粘贴 aesthetic-spec.md 全文）
```
