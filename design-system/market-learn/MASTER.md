# Market Learn — Design System Master

Verified from ui-ux-pro-max (design-system + typography/color/style domain searches).
This is a personal adult learning site for reading courses, not a children's app and not a marketing landing page.

## Product
- Personal trading-basics course site (Chinese UI)
- Audience: one adult learner
- Platform: Nuxt 4 + Nuxt UI 4 + Tailwind CSS 4
- Pattern: curriculum index + sequential lesson reader (not a testimonial landing page)

## Style
- **Minimalism & Swiss Style**
- Light-first, dark mode supported
- Spacious reading density, subtle motion (200–250ms), sharp borders, no decorative shadows or gradients
- Grid-based, high contrast, essential elements only

## Typography (override)
The default education pairing (Baloo 2 / Comic Neue) is for children's apps and was rejected.
Verified alternatives used instead:
- **Headings / lesson titles:** Newsreader (News Editorial — designed for long-form reading)
- **UI chrome / body UI:** Inter (Minimal Swiss — documentation and tools)
- Lesson body text also uses Newsreader for comfortable reading measure (~65ch)
- Labels, tags, and meta use Inter, medium weight, slightly wider tracking

## Color (Knowledge Base / Documentation)
Neutral grey + link blue. LMS teal was considered but is louder than needed for long reading.

| Role | Hex | Usage |
|------|-----|-------|
| Primary (CTA / links / progress) | `#2563EB` | Tailwind `blue-600` |
| On primary | `#FFFFFF` | |
| Foreground | `#1E293B` | slate-800 |
| Background | `#F8FAFC` | slate-50 |
| Card | `#FFFFFF` | |
| Muted | `#EAEFF3` | |
| Muted foreground | `#475569` | slate-600 |
| Border | `#E2E8F0` | slate-200 |
| Destructive | `#DC2626` | |
| Ring | `#2563EB` | |

Nuxt UI mapping: `primary: 'blue'`, `neutral: 'slate'`.

Dark mode: near-black slate surfaces, same blue CTAs, body text contrast ≥ 4.5:1.

## Layout
- Home: short intro, resume CTA, ordered course list with progress
- Lesson: left section nav (3/12) + main column (9/12)
- Text and figures sit side by side from `md` up; stack on small screens
- Long-form measure is capped; do not run paragraphs edge-to-edge on large screens
- 8px spacing rhythm; section gaps are spacious
- Border radius stays modest (8–12px) for cards; controls can use the default Nuxt UI radius

## Motion
- Subtle hover/focus 150–250ms
- No scroll-triggered hide/reveal of content
- Honor `prefers-reduced-motion`

## Anti-patterns
- Children's typography or playful candy palettes
- Nuxt starter green theme
- Neon / terminal / “crypto dashboard” look
- AI purple-pink gradients
- Emoji used as icons (use Lucide)
- Placeholder-only form labels
