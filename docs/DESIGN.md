# Tuki 设计文档（v2）

_更新日期：2026-12-26 · 功能验收表见 [`FEATURES.md`](./FEATURES.md)_

> **一句话定位**：**Tuki** — 住在 Mac 桌面上的 Hack 风 Agent 指挥小机：盯着所有 Coding Agent 的剩余额度、在需要你操作时第一时间叫你处理、并在重置/空闲时替你自动干活。

---

## 1. 定位与竞品切口

### 1.1 为什么切「Hack 风程序员 Agent 指挥小机」

单纯做“听歌跳舞 + 扫桌面”容易陷入两天新鲜感后卸载的情绪小物宿命。面向程序员的 **Hack 风 Agent 指挥小机** 同时抓住三个每天必触发的刚需：

1. **额度焦虑**：多开 Claude Code / Codex / Cursor / Gemini CLI 时，随时需要掌握 5h 窗口、7d 周限额与重置倒计时。
2. **并行阻塞**：开 3–5 个终端跑任务时，最浪费时间的是某个 Agent 早就卡在 `Bash` 审批或提问上干等 20 分钟。
3. **自动干活**：在额度重置、任务完成后、或文件落到桌面时，替你执行安全、可撤销的自动化动作。

### 1.2 现有生态与空白区（2026-12 调研）

| 类别 | 代表产品 | 优势 | 空白 / 不足 |
| --- | --- | --- | --- |
| **菜单栏额度条** | Headroom / CodexBar / OpenUsage / Usagebar (`$29`) / CodeQuota | 直接读本地 CLI 状态与 JSONL，无 Cookie 风险 | 只有冷冰冰的进度条；无角色陪伴、无阻塞审批交互、不自动干活 |
| **Agent 桌宠** | Masko / OpenPets / Burro Watch / Perch / Poko | 挂 Hook 提醒思考中 / 等审批 | 不做多 Agent 额度燃料表、不做任务调度与本地自动干活 |
| **听歌跳舞桌宠** | Sway / DeskBop / Desk Cubs / Dock Dancer | 实时节拍跳舞视觉讨喜 | 功能极薄，缺乏硬核工具留存 |
| **吃文件 / 整理桌宠** | Dockitty / Moppet | 拖文件喂猫或 3D 清理交互 | 仅停留在删进废纸篓或系统大扫除 |
| **综合效率桌宠** | Petodo | 2.5D 电影感角色 + 待办 + `@claude` MCP | 面向大众效率陪伴，走订阅制，无 Hack 氛围与额度仪表 |

**Tuki 的差异化卡位**：**Hack 风硬件玩具级主角 + 多 Agent 额度燃料表 + 「等你操作」分级队列 + 自动化微任务引擎 + 听歌律动彩蛋**。

### 1.3 命名排雷（定名 `Tuki`）

- 已排除撞名：`Sway`、`Bop / DeskBop`、`Moppet`、`Poko`、`Perch`、`Deskling`、`Puff`、`Boop`、`Pebble`、`Miso / Taro / Nori`、`Swish`、`Whisk`、`Tappo`。
- **`Tuki`**：短促清脆、无工具词包袱，适合做硬核外壳换肤与收藏 IP。上架前复核 `.com/.app` 域名与第 9 类商标。

---

## 2. 形象、视觉与皮肤系统

### 2.1 首推形象：Teenage Engineering × 迷你复古终端小机

- **造型**：圆角哑光铝壳机身 + 黑色小 CRT 脸屏 + 小天线 + 状态 LED。**拒绝中二黑客兜帽，做成想摆在机械键盘旁边的精品硬件小玩意。**
- **脸屏语言**：用简洁点阵/ASCII 表情表达状态（`^.^` 充裕、`o_O` 好奇、`[?]` 提问、`[!]` 等审批、`ERR` 报错、`RESET 42m` 触顶倒计时）。
- **状态语义色**：
  - 充裕 / 正常：`#34D399`（薄荷绿）
  - 警戒（`<20%` 额度）：`#FBBF24`（琥珀黄）
  - 告急 / 阻塞审批 / 报错：`#F43F5E`（脉冲红）
  - 品牌主强调色：`#FF6B2B`（燃橙）

### 2.2 皮肤槽位（Rive Data Binding / Artboard）

- `chassis_shell`：外壳材质（太空银铝壳、炭黑磨砂、透明 GameBoy、复古米白 IBM、赛博紫）
- `screen_theme`：脸屏配色（绿磷光 CRT、琥珀单色、高对比黑白、冷青 OLED）
- `headwear_addon`：顶部配件（小天线、降噪耳机、警报灯帽、宇航面罩）
- `tool_prop`：干活道具（小叉车/机械臂、小扫把、放大镜、电焊枪）
- `desk_base`：底座（极简金属脚垫、黑胶垫、磁带底座）
- `music_fx`：律动特效（极简音符、波形柱、静音关闭）

### 2.3 Rive 状态机（优先序）

从高到低抢占：`dragged` > `action_needed` > `sweeping` > `drop_catch` > `quota_critical` > `dancing` > `interacting` > `sleeping` > `idle`。

核心 Inputs 草案：
- Triggers：`t_pet`、`t_drop_land`、`t_track_switch`、`t_task_done`、`t_error_smoke`
- Booleans：`b_dragging`、`b_action_needed`、`b_question`、`b_working`、`b_sleeping`、`b_low_battery`
- Numbers：`n_look_x` (`-1..1`)、`n_look_y` (`-1..1`)、`n_quota_pct` (`0..1`)、`n_beat_energy` (`0..1`)、`n_bpm_scale` (`0.6..1.8`)

---

## 3. 「等你操作（Action Needed）」机制

### 3.1 防打扰阶梯（Escalation）

1. **T+0s**：切换脸屏表情、更新待处理角标数字（不抢焦点、不弹巨大通知）。
2. **T+15s**（可配）：举小旗轻晃 + 播放对应提示音。
3. **T+60s+**：高优事件脉冲呼吸；多会话按「优先级 + 等待时长」排序。
4. **AFK 3–5min+**（V1.5）：检测离开电脑且仍未处理时，可选转发至手机（Bark / ntfy / Telegram / 微信 iLink）。

### 3.2 捕获源优先级

1. **Claude Code Lifecycle Hooks**：`Notification` / `PermissionRequest` / `PreToolUse` / `Stop`（最高可靠度，支持同步回传审批决定）。
2. **Codex / Cursor / Gemini CLI**：官方 notify / hooks + 轻量 wrapper。
3. **通用 CLI / 本地 Unix Socket / MCP**：任意脚本 1 行 `tuki ask` / `tuki notify` 接入。
4. **tmux / PTY 静止检测**（仅兜底，需用户主动开启）。

---

## 4. 额度监控与自动干活引擎

### 4.1 额度监控（无 Cookie 红线）

- 优先读本地 `~/.claude/` JSONL 与 StatusLine Hook、`~/.codex/` 等原生 CLI 登录态。
- **绝不引导用户提取浏览器 Cookie**。
- 注意 Claude Code v2.1.234+ 已内置 `"Continue automatically at usage limit"`（单会话重置续跑），因此 Tuki 的自动化核心价值聚焦在：**跨 Agent 仪表盘 + 任务队列与改派 + 防休眠守护 + 文件/脚本触发微动作**。

### 4.2 离线截图智能分类（三级流水线）

**安全底线**：默认 100% 本地离线；默认只归档不删除；只建有文件的目录；每次操作写入 JSON 回滚清单，支持 **100% 原子 Undo**。

1. **第 1 层（确定性识别）**：Spotlight 元数据 `kMDItemIsScreenCapture` + 文件名兜底（`CleanShot` / `Snipaste` / `Shottr` / `PixPin`）。
2. **第 2 层（Apple 原生 Vision 离线分类，主力）**：
   - `VNDetectBarcodesRequest` → `二维码与链接/`
   - `VNRecognizeTextRequest`（中英文 OCR）→ `票据与订单/`、`代码与报错/`、`文档与资料/`
   - 长图比例 + 气泡/时间戳特征 → `聊天记录/`
   - `VNClassifyImageRequest` → `设计与灵感/`
   - 低置信度统一 → `待整理/`
3. **第 3 层（可选 Pro）**：Apple Intelligence 端侧模型 / Ollama / 用户自填 API Key 做语义归类与可读重命名（保留原名于撤销清单）。

---

## 5. 技术架构

| 层级 | 选型 | 关键说明 |
| --- | --- | --- |
| **渲染** | `Rive`（Swift / Metal Runtime） | 矢量几十 KB、无损缩放、内置 State Machine 与 Data Binding 换肤、极低能耗 |
| **窗口** | AppKit 无边框透明 `NSPanel` | `.floating` 置顶 + 自定义 `hitTest(_:)` 逐像素 alpha 穿透 + 全屏避让 |
| **音频律动** | Core Audio Process Taps（macOS 14.2+） | `AudioHardwareCreateProcessTap` 免录屏权限、可按 App 过滤、FFT 低频瞬态踩拍 |
| **Agent 桥接** | Local Unix Socket / HTTP + CLI + Hooks | 统一事件协议，供 Claude Code / Codex / Cursor / 自定义脚本写入 |
| **离线分类** | Spotlight `kMDItemIsScreenCapture` + Apple `Vision` | 纯本地、零云端上传、M 系列芯片单张几十毫秒 |
| **分发更新** | Developer ID + 公证 + Sparkle + `brew cask` | 官网直发 + 自动化发版 |

---

## 6. 技术架构与分发决策

### 为什么不走 Mac App Store

1. `AudioHardwareCreateProcessTap`（免录屏权限抓系统音频）在 **App Sandbox (`com.apple.security.app-sandbox = true`) 下直接失败**，必须非沙盒运行。
2. 私有 `MediaRemote` 在 **macOS 15.4+** 已锁死且 MAS 必拒；监听 Spotify / Apple Music 分布式通知受严格 entitlement 审查。
3. 读 `~/.claude/` / `~/.codex/`、挂 Terminal Hooks、跑本地脚本、切回任意终端 Tab 在 MAS 沙盒下均受限。

### 结论

- **首发直接放弃 MAS**，采用 **官网 DMG + `brew install --cask tuki`**（Developer ID 签名 + 公证 + Sparkle 自动更新），收款走 Lemon Squeezy / Paddle。

---

## 7. 2 周 MVP 与商业化假设

### 2 周 MVP
1. **Week 1**：透明穿透 `NSPanel` + 简约 Hack 风 CRT 脸屏原型 + Claude Code 额度读取（5h/7d）+ 预警/回血提醒 + 防休眠守护。
2. **Week 2**：Claude Code Hooks 接入「等你操作」队列 + 一键跳回终端 Tab + 原地 `[允许/拒绝]` + 可选 `AudioHardwareCreateProcessTap` 听歌踩拍。
3. **验证动作**：录 30 秒真实多开 Agent 演示视频发 X / V2EX / 小红书 / PH，看候补与购买意愿。

### 商业化假设
- **Free**：单 Agent 额度监控 + 审批提醒 + 防休眠 + 基础皮肤 + CLI Hook。
- **Pro（`$19–$29` 一次性买断，对标 Usagebar `$29`）**：多 Agent 聚合 + 跨 Agent 任务队列与调度 + 离线 Vision 截图分类 + 拖文件微动作 + 多屏高级设置。
- **皮肤包（`$2.99–$4.99`/套）**：太空银 TE 风、透明掌机、IBM 米白、CRT 绿磷光等外壳与主题。
