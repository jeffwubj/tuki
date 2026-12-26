---
name: landing-page
description: >-
  Analyze an Ideas project and build or refresh its marketing Landing Page under
  projects/<slug>/web/ (or site/landing) with Swiss-Grid industrial aesthetic and
  a high craft bar (Linear/Raycast/pinku-level density). Use when Jeff says
  做落地页, landing page, marketing site, 官网, or asks to ship a high-quality
  product page. Do not use for native macOS app UI, product app shells (apps/web),
  backend, or CLI.
---

# Landing Page（按项目隔离）

本仓有多个 idea；落地页是 **项目子任务**。美学 path-scoped；**完成度**按 [craft-quality.md](references/craft-quality.md)，不要交付「有网格但空」的简陋页。

## 目录约定

| 用途 | 路径 | 是否加载本美学 |
| --- | --- | --- |
| **首选营销落地页** | `projects/<slug>/web/` | 是 |
| 备选营销目录 | `projects/<slug>/site/`、`projects/<slug>/landing/` | 是 |
| 产品 Web App | `apps/web`、业务 `src/` 等 | **否** |
| 原生桌面 UI | `Sources/`、SwiftUI 等 | **否**（用 `macos-desktop-ui`） |

已有营销目录则沿用；没有则先问 Jeff 确认路径（默认 `projects/<slug>/web/`），**确认前不生成页面代码**。

## 何时用本 skill

- 「给 Cleat / `<slug>` 做落地页 / 官网」
- 「对照 Linear / Raycast / pinku 提升落地页」
- 从 `PROJECT.md` 分析卖点 → Brief → 实现

相关：`copywriting`、`cro`、`frontend-design`、`webapp-testing`。

## 工作流

### 1. 定位项目

读 `PROJECT.md`、局部 `AGENTS.md`、`README`、现有 `web/`。功能清单以真实能力为准（README 模块表），**禁止**用「N-in-1 / host 哲学」代替模块能力。

### 2. Brief（授权「直接做」时可边写边调，但仍要心里有这张表）

1. 谁用 / 场景  
2. 一句核心承诺（用户能做的事）  
3. **每个核心模块**：promise + 3–5 条可验证能力 + 专属 DOM 场景 id  
4. Hero 剧场状态机（自播 + 键盘）  
5. 信任事实 / CTA / `--accent` / 深浅色  

### 3. 目录与隔离

1. 确认 `web/`（或 site/landing）。  
2. 缺则按 [web-agents-template.md](references/web-agents-template.md) 写 `AGENTS.md` + [aesthetic-spec.md](references/aesthetic-spec.md)。  
3. 文案进 `site.config.js`（或 `site.config.ts`）。  
4. 实现时同时遵守 [aesthetic-spec.md](references/aesthetic-spec.md) 与 [craft-quality.md](references/craft-quality.md)。

### 4. 实现结构（默认骨架）

```
Hero          一句承诺 + 主 CTA + 全宽产品剧场（可键控）
Features × N  每模块：大标题能力句 + 短文 + 全宽专属 mockup + 能力索引
Trust         可验证事实（Local-First / 权限 / 二进制…）
Pricing       按能力列名，Freemium 边界写清
Final CTA     再给一次下载/购买
FAQ           短答
```

- Feature 段用 **纵向全宽重复模板**（Linear 节奏），不要只用左侧列表挤掉 mockup 面积。  
- 侧栏导航可作为辅助，但每个模块仍须有独立、够密的舞台。  
- Banned：霓虹 blob、三列图标圆、库存图、重阴影、空洞营销腔、用「七个工具」当标题而不写能力。

### 5. 验证与收尾

- 浏览器：首屏、模块切换/键盘、复制安装命令、浅深色、reduced-motion。  
- 自检 [craft-quality.md](references/craft-quality.md) 验收清单。  
- 规则/技能改动后同步 Codex 镜像。

## 反例

- 编辑 `Sources/**` 时加载本美学  
- 把产品 `apps/web` 当落地页套营销网格  
- Hero 只有口号没有产品剧场  
- 功能区只列模块名、没有专属 mockup  
- 用 `<video>` / 库存 PNG 冒充能力演示  
