# Market Learn — Design System Master

Rebuilt after the warm-paper journal look was rejected as too plain, with careless typography-as-icons and a red-up / green-down chart convention that did not match the learner's habit.

This is a personal adult learning site for long-form Chinese reading plus teaching charts. The visual language is a **dark financial terminal crossed with a modern learning product**: the restraint of TradingView, Linear, Vercel, and Stripe Dark — not a plain document, and not a neon crypto dashboard.

## Product
- Personal trading-basics course site (Chinese UI)
- Audience: one adult learner
- Platform: Nuxt 4 + Nuxt UI 4 + Tailwind CSS 4
- Pattern: curriculum path + sequential lesson reader

## Style
- Deep charcoal / obsidian canvas with layered cards, 1px hairline borders, inset top highlights, and restrained ambient glow
- One locked dark theme
- Spacious reading density, 200–250ms micro-motion, hover lift and border glow on course cards
- Custom dual-color linear SVG icon system for the mark, nine courses, and section navigation — no letter-block logos, no bare numbered rows

## Typography
- **UI and headings:** Inter + PingFang SC / Noto Sans CJK SC, tight tracking on large titles
- **Body:** 17px, 1.85 line-height, ~42rem measure, `#E5E7EB` / `#9CA3AF`
- **Numbers:** `tabular-nums` throughout
- Kickers use ice cyan, small sans, wide tracking, uppercase Latin or compact Chinese stage labels

## Color

| Role | Hex | Usage |
|------|-----|-------|
| Canvas | `#0B0F17` | Page background |
| Card / elevated | `#111827` / `#141B29` | Surfaces, glass cards |
| Border | `rgba(255,255,255,0.08)` | Hairline + inset highlight |
| Foreground | `#E5E7EB` | Body and titles |
| Muted foreground | `#9CA3AF` | Captions, meta; keep readable on canvas |
| Primary / ice cyan | `#22D3EE` | CTA, progress, kickers |
| Secondary / amber | `#F59E0B` | In-progress accents |
| Up / long / support / profit (绿涨) | `#10B981` / `#22C55E` | Yang candles, bids, longs |
| Down / short / resistance / loss (红跌) | `#F43F5E` / `#EF4444` | Yin candles, asks, shorts |
| Destructive | `#F43F5E` | Errors, incorrect answers |

Software may customize candle colors. This site uses **绿涨红跌** (international / crypto / US habit) and labels that convention in the candle lesson and on teaching plates.

Nuxt UI mapping: `primary: 'cyan'`, `secondary: 'amber'`, `neutral: 'ink'`, `success: 'emerald'`, `error: 'rose'`.

## Layout
- Home: atmospheric hero (grid + candle motif) with a progress dashboard (ring, section counts, continue CTA, three-stage milestones); nine lessons as icon cards grouped into 基础认知 / 读盘核心 / 交易系统
- Lesson: breadcrumb, sticky left section nav with current-section indicator bar (3/12), main column (9/12)
- Body text is measure-capped; figures use a terminal chart frame (tag, dark plate, caption) and span the main column
- 8px spacing rhythm; 12–16px radius on cards

## Motion
- Course cards: 200ms lift + cyan border glow
- Pager and option cards: 200ms color / 1–2px translate
- Honor `prefers-reduced-motion`
- No scroll-triggered hide/reveal of content

## Anti-patterns
- Warm-paper document look, crude character-block logos, or bare “01” path rows without icons
- Children's typography or playful candy palettes
- Nuxt starter green, default sky-blue-on-slate-50
- Neon / unreadable crypto-dashboard clutter
- AI purple-pink gradients
- Emoji used as icons (use the custom SVG set or Lucide)
- Dual unpolished light/dark themes
- 红涨绿跌 in copy or figures
- Placeholder blocks or “待撰写” copy in the reader
- Grey, low-contrast teaching SVGs
