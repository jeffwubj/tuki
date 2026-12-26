# Tuki 仓库约定

Tuki 是面向程序员的 Hack 风 macOS 桌面 Agent 指挥小机（原生 Swift / AppKit / Rive）。

## 必读入口

- 功能清单与优先级：[`docs/FEATURES.md`](./docs/FEATURES.md)
- 产品与架构设计：[`docs/DESIGN.md`](./docs/DESIGN.md)
- 设计或修改 macOS 客户端 UI 时，先读 `.cursor/rules/macos-desktop-ui.mdc`
- 设计或修改官网落地页（`web/`）时，先读 `.cursor/rules/landing-page-ui.mdc`

## 工程与安全约束

- 自有文档默认中文；代码标识符、API、命令和 env 使用英文。
- **额度读取安全红线**：优先读取本地 JSONL、StatusLine Hook、原生 CLI 登录态；禁止引导用户提取浏览器 Cookie。
- **截图隐私红线**：默认 100% 本地离线（Spotlight 元数据 + Apple Vision）；绝不默认上传云端。
- **文件安全红线**：桌面整理默认只归档不删除，且每次操作必须写入可原子撤销（Undo）的清单日志。
- **分发约束**：依赖非沙盒能力（`AudioHardwareCreateProcessTap`、本地 Hook/CLI 监听、跨窗口切换），走 Developer ID + 公证 + Sparkle，不引入 MAS 沙盒假设。
- **边界**：专注 Agent 指挥、额度监控与 `~/Desktop` 表层轻量分拣，不做全盘垃圾扫描或重复文件清理。
- 修改功能范围或架构决策时同步更新 `docs/FEATURES.md` 与 `docs/DESIGN.md`。

## 可用技能

- `.cursor/skills/`（同步镜像于 `.claude/skills/` 与 `.agents/skills/`）：`implement-code`、`gh-fix-ci`、`frontend-design`、`copywriting`、`landing-page`、`webapp-testing`。
