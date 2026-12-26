# Landing craft quality bar（从一线产品页蒸馏）

参考（结构与完成度，不抄品牌色/文案）：[Linear](https://linear.app/)、[Raycast](https://www.raycast.com/)、[pinku.chat](https://pinku.chat/)、Style Gallery [Developer Tool Direction](https://style.gallery/library/expression/directions/developer-tool/index.md)、[best SaaS landings 2026](https://funky-rabbit.com/blog/best-saas-landing-pages-2026/)。

本仓美学仍走 Swiss-Grid / 工业单色 + `--accent`（见 [aesthetic-spec.md](./aesthetic-spec.md)）。下面是**完成度**，不是配色菜谱。

## 四条不可破

1. **首屏一个承诺** — 一句能站得住的主张 + 一个主 CTA + **可见的产品本体**。不要首屏 logo 墙、三列卖点、省钱计算器。
2. **产品解释产品** — Hero 与每个功能区必须是可感知的 UI 剧场（DOM mock / 可键控 demo），不是插画或空线框。开发者在脑内「用一下」之后才愿意下载。
3. **功能 > 宿主哲学** — 每个模块单独成段：大标题（能力动词）+ 短承诺 + 3–5 条具体能力 + **全宽**专属 mockup。禁止用「七合一 / host / 热键哲学」代替「这七个分别干什么」。
4. **证明放在承诺之后** — 信任格、权限 pill、定价、FAQ 在功能剧场之后；不要抢首屏。

## 版式节奏（Linear 式重复模板）

每个功能段统一骨架，制造滚动韵律：

```
[ eyebrow / 01 // NAME ]
[ 大标题（能力）     ]   [ 右侧短段落 + CTA 链 ]
[ 全宽产品 UI 复合层 — 密度要够，可键控或自播 ]
[ 可选：能力索引行  Features · a · b · c · d ]
```

- 字号：标题约 body 的 4×（`clamp(2.4rem … 4rem)`），字重 500–600，tracking ≈ `-0.02em`（过紧会挤）。
- 段间距要「贵」：`py-24`–`py-32`，mockup 内部却要密。
- 暗底用 1px hairline，不用大阴影；可用 **一次** 极弱径向光托住 hero 产品（不是霓虹 blob）。

## 剧场密度清单

| 要有 | 不要 |
| --- | --- |
| 真实控件层级：标题栏、侧栏、列表、选中态、kbd | 空矩形 + 一句 caption |
| 每模块独立场景（snap / scroll / shelf…） | 一个 Settings 壳复用充数 |
| 键控路径：←→ 或字符过滤 palette | 只能干瞪眼的静帧 |
| 遮罩/裁切边缘（fade to canvas） | 生硬贴图感 |
| 状态色只用 accent（选中、● live、focus） | 装饰渐变当主视觉 |

Raycast 启示：桌面工具要在下载前让人「已经看过使用过程」。pinku 启示：左侧分步叙事 + 右侧持续演进舞台，但内容必须是**功能**，不是口号。

## 文案

- 标题用用户能做的事（Snap windows / Stage files），少用品类黑话。
- 能力列表写可验证行为（「SHA-256 twins → Trash」），不写「强大 / 智能 / 无缝」。
- CTA 说结果：`Download Free` / `Buy Pro Lifetime`，旁注格式用 mono（`.dmg` / `$29`）。

## 验收（实现后自检）

- [ ] 关掉文案只看图，能否说出至少 4 个模块在干什么？
- [ ] Hero 是否只有一个主承诺 + 产品剧场？
- [ ] 每个模块是否有独立全宽 mockup（不是共用一个壳）？
- [ ] 键盘能否切换/驱动 demo？`prefers-reduced-motion` 是否停自动播？
- [ ] 有无 banned patterns（霓虹、三列图标圆、库存图、重阴影）？
- [ ] 定价区是否按能力列名，而非「解锁全部七件套」空话？
