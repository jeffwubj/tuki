# Swiss-Grid / Industrial Landing Aesthetic

真源也写入 `.cursor/rules/landing-page-ui.mdc`。新建或刷新 `projects/<slug>/web/AGENTS.md` 时，把下列章节原样放入「美学规格」一节（可另加项目专用段落）。

## 1. BANNED PATTERNS (Anti-AI Slop)

- NO purple/blue/magenta neon gradients or blurry glowing background blobs (`blur-3xl`).
- NO generic 3-column feature cards with icons in colored circles.
- NO heavy drop shadows (`shadow-xl`, `shadow-2xl`).
- NO static `<img>` placeholders or stock photos. Every feature showcase MUST be a live, minimal HTML/CSS/Framer-Motion DOM mockup.
- NO cliché marketing fluff. Use calm, concrete, engineer-to-user copywriting.

## 2. Structural Grid ("Exposed Hairline Architecture")

- Wrap content in a `max-w-6xl mx-auto border-x border-zinc-200/80 dark:border-white/[0.08]` container.
- Separate vertical sections with full-bleed `border-b border-zinc-200/80 dark:border-white/[0.08]`.
- Render subtle `1px` crosshair `+` markers at key grid intersections.
- Use generous section padding (`py-20` to `py-28`) contrasted against dense, crisp miniature UI mockups.

## 3. Color Palette (95% Monochrome + 5% Functional Accent)

- Light Mode ("Studio Silver"): Canvas `#FAFAFA` (`bg-zinc-50`), Surface `#FFFFFF`, Subtle Well `#F4F4F5`, Primary Text `#09090B`, Secondary `#52525B`, Muted `#A1A1AA`, Border `#E4E4E7`.
- Dark Mode ("macOS Pro Obsidian"): Canvas `#09090B` (`bg-zinc-950`), Surface `#121214`, Subtle Well `#18181B`, Primary Text `#FAFAFA`, Secondary `#A1A1AA`, Muted `#52525B`, Border `rgba(255,255,255,0.08)`.
- Brand Accent (`--accent`, default `#FF4F00`): Defined as a CSS variable for easy theme swapping across our macOS tool suite. Use ONLY for active status dots (`●`), timeline overlaps, active tabs, and focus rings. Primary CTAs remain monochrome (`bg-zinc-900 text-white dark:bg-zinc-100 dark:text-zinc-900`).

## 4. Typography & Physical Keycaps

- Sans: `'Inter', 'Geist', -apple-system, 'PingFang SC', sans-serif` (`antialiased`, `tracking-tight`, `text-balance`).
- Mono: `'JetBrains Mono', 'Geist Mono', 'SF Mono', monospace` for all section indices (`01 // CAPTURE`), shortcuts (`⌘K`), version badges (`v1.0 · macOS 14+`), and latency metrics (`12ms`).
- Style `<kbd>` tags as physical scissor-switch keycaps (`px-1.5 py-0.5 text-[11px] font-mono bg-white dark:bg-zinc-800 border border-zinc-300 dark:border-zinc-700 rounded shadow-[0_1px_0_0_rgba(0,0,0,0.08)]`).

## 5. Signature Interactive DOM Archetypes

- **Centralized Config (`site.config.ts`)**: Keep all copy, shortcuts, install commands, and `--accent` color in one config file for suite-wide reuse.
- **`<HeroLiveMockup>` & `<InstallCommandBar>`**: Abstracted macOS window header (muted traffic lights) running a self-playing state-machine demo (hotkey trigger -> HUD palette -> instant result), paired with a `.dmg` CTA + one-click copyable `Homebrew` / `Agent setup` command box.
- **`01 ~ 04` Step Workflow**: Monospace-indexed steps paired with bespoke HTML/CSS miniature UI cards (timeline overlap bars, status pills, latency comparisons).
- **`<InteractiveTourPlayer>`**: Pure-DOM state-machine walkthrough player (NOT a `<video>`) with scrubbable chapter nodes (`01 00:00`, `02 00:12`...), keyboard controls (`Space`, `←/→`), and synchronized captions.
- **`<SpecAndTrustGrid>`**: 2x3 Swiss-grid spec block showing Local-First storage, Apple Silicon native metrics, 100% keyboard operability, and transparent macOS permission pills (`[ Accessibility: Local Only ]`).
