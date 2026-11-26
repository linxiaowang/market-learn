# Market Learn — Design System Master

Rebuilt after the first Swiss-grey implementation was rejected as generic and lifeless.
This is a personal adult learning site for long-form Chinese reading plus teaching charts.

## Product
- Personal trading-basics course site (Chinese UI)
- Audience: one adult learner
- Platform: Nuxt 4 + Nuxt UI 4 + Tailwind CSS 4
- Pattern: curriculum path + sequential lesson reader

## Style
- **Warm-paper financial research journal**
- Scholarly navy + citation brass on ivory paper
- One locked light theme, polished in place of a second rough dark theme
- Spacious reading density, 200–250ms micro-motion, hairline rules, restrained shadow
- Not a marketing landing page, not a crypto terminal, not a default Nuxt starter

## Typography
- **Headings:** Newsreader + Songti SC / Noto Serif CJK SC
- **Body and UI:** Inter + PingFang SC / Noto Sans CJK SC, 17px, 1.85 line-height, ~42rem measure
- **Numbers:** `tabular-nums` throughout
- Kickers use brass, small sans, wide tracking — not children's typography

## Color

| Role | Hex | Usage |
|------|-----|-------|
| Primary (CTA, completed progress) | `#1E3A5F` | Navy |
| On primary | `#FFFFFF` | |
| Secondary / citation accent | `#B45309` | Brass, kickers, in-progress |
| Background (paper) | `#F3EEE4` | Page canvas |
| Card / elevated paper | `#FCFAF4` | Surfaces |
| Foreground / ink | `#261F18` | |
| Muted foreground | `#524A3D` | Must stay ≥ 4.5:1 on paper |
| Border | `#D6CBB6` | Warm hairline |
| Up / long (teaching charts, 红涨) | `#C0362C` | Always labeled in figures |
| Down / short (teaching charts, 绿跌) | `#1B7A52` | Always labeled in figures |
| Destructive | `#DC2626` | Errors, incorrect answers |

Nuxt UI mapping: `primary: 'navy'`, `secondary: 'brass'`, `neutral: 'paper'`.

## Layout
- Home: journal masthead with typographic progress + continue CTA; nine lessons grouped into three stages as a numbered path, not a flat card grid
- Lesson: breadcrumb, left section nav (3/12), main column (9/12)
- Body text is measure-capped; figures use a research-plate frame and can span the main column
- 8px spacing rhythm; modest radius (2–4px) to stay closer to print than to soft SaaS cards

## Motion
- Hover on path rows and pager: 200ms color / 1–2px translate
- Honor `prefers-reduced-motion`
- No scroll-triggered hide/reveal of content

## Anti-patterns
- Children's typography or playful candy palettes
- Nuxt starter green, default sky-blue-on-slate-50
- Neon / terminal / crypto dashboard look
- AI purple-pink gradients
- Emoji used as icons (use Lucide)
- Dual unpolished light/dark themes
- Placeholder blocks or “待撰写” copy in the reader
