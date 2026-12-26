# Tuki

**Hack 风 Mac 桌面 Agent 指挥小机** — 像摆在机械键盘旁边的迷你复古终端玩具，盯着所有 Coding Agent 的剩余额度、在需要你操作时第一时间叫你处理、并在重置/空闲时替你自动干活。

## 一眼看懂

- **多 Agent 额度燃料表**：聚合 Claude Code（5h / 7d）、Codex、Cursor / Copilot / Gemini CLI 剩余额度与重置倒计时，脸屏直接映射状态灯。
- **「等你操作」分级队列**：权限审批、提问决策、认证/异常、额度触顶、完成待查收；一键跳回对应终端 Tab，支持气泡原地 `[允许 / 拒绝 / 选 A·B]`。
- **自动干活助手**：防休眠守护、跨 Agent 任务队列与重置调度、**100% 离线 Apple Vision 截图智能分类**、拖文件跑微动作、一键轻扫桌面（原子级 Undo）。
- **编程氛围 & 定制**：听歌踩拍律动（`AudioHardwareCreateProcessTap` 免录屏权限）、6 槽位硬件外壳换肤、以及 `tuki` CLI / 本地 MCP。

## 文档入口

| 文档 | 内容 |
| --- | --- |
| [`docs/FEATURES.md`](./docs/FEATURES.md) | 完整功能列表（模块 / 交互 / 阶段 / 免费付费 / 验收标准） |
| [`docs/DESIGN.md`](./docs/DESIGN.md) | 完整产品与技术设计（竞品、Hack 风形象、状态机、Action Needed、Vision 分类、直发公证决策、2 周 MVP） |
| [`AGENTS.md`](./AGENTS.md) | 仓库协作与开发约定 |

## 分发路线

首发采用 **官网 DMG + `brew install --cask tuki`**（Developer ID 签名 + 公证 + Sparkle 自动更新），不上 Mac App Store（原因见 [`docs/DESIGN.md`](./docs/DESIGN.md#6-技术架构与分发决策)）。

## 状态

- 当前阶段：`design`（文档已就位，待启动 2 周 MVP 原型）
