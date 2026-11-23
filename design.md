# Design — TynePlaces.com

Locked design system for the multi-page gazette. Every page redesign reads this
file before emitting code. Amend intentionally — the file is the rule.

## System
- Genre · editorial
- Theme · **Tide Press** (custom) — modern compact newspaper / news app
- Vibe · cool paper, condensed news, Tyne blue
- Axes · light (paper L 97 %) / display-condensed / cool (accent hue 250)
- Front-page macrostructure · **Bento Grid** (irregular story packing)
- Article / content pages · Photographic hero + Long Document body (content family)
- Next-7-days / Brand · Long Document within the same chrome
- Nav · **N6 Newspaper masthead** · Footer · **Ft4 Dense typographic colophon**
- Enrichment · Tier C generated stills (Gemini editorial photography) on stories

### Accent choice
**Deep Tyne blue** (`oklch(45% 0.13 250)`), not Guardian-adjacent coral/red.
Reason: TynePlaces is place-named for the river and coast; cool blue reads as
modern digital gazette DNA (The i / Guardian structure, not paint-match) and
differs from the prior Newsprint warm burgundy on the accent-hue axis.

## Tokens (canonical · `tokens.css` is the source of truth)
```css
:root {
  --color-paper:      oklch(97% 0.008 245);
  --color-paper-2:    oklch(94% 0.010 245);
  --color-ink:        oklch(18% 0.012 250);
  --color-ink-2:      oklch(24% 0.014 250);
  --color-rule:       oklch(82% 0.010 245);
  --color-accent:     oklch(45% 0.13 250);
  --color-accent-ink: oklch(97% 0.008 245);
  --color-focus:      oklch(50% 0.18 250);

  --font-display: "Barlow Condensed", "Arial Narrow", ui-sans-serif, sans-serif; /* 700, roman */
  --font-body:    "Source Serif 4", "Source Serif 4 Fallback", ui-serif, Georgia, serif;
  --font-label:   "IBM Plex Sans", ui-sans-serif, system-ui, sans-serif; /* kickers, datelines */

  --radius-card: 0;  --radius-pill: 0;  --radius-input: 0;
}
```

## Typography roles
- **Display** · Barlow Condensed 700 — headlines, wordmark, lead hed
- **Body** · Source Serif 4 400/700 — standfirsts and article prose
- **Label** · IBM Plex Sans — category kickers, datelines, nav, sources heads (small-caps / tracked)
- No Inter. No italic headers. Emphasis via weight or accent underline.

## CTA voice
- Primary · typographic link in accent (`--color-accent`), hairline underline, `white-space: nowrap`
- Secondary · same without emphasis class
- Accent fill reserved for deadline stamps and active nav underline (≤5 % viewport)

## Copy voice
- British English. Specific, dated, sourced. No invented metrics.
- Never put family names or private first-reader context in public HTML.

## Motion stance
- Motion-cut: no animation. Focus ring never animated.
- Reduced-motion · ≤150 ms opacity only if any motion is added later.

## Mobile floor
- `overflow-x: clip` on html and body
- Headings `overflow-wrap: anywhere; min-width: 0`
- Nav, footer, CTA links nowrap
- Bento / image grids use `minmax(0, 1fr)`
- Verify 320 / 375 / 414 / 768

## Macrostructure family
- **Marketing / front page:** Bento Grid — lead 2×2 cell + supporting story cards + side rail for Next 7 days
- **Content / articles:** cinematic hero image, kicker, hed, standfirst, body, Sources list, JSON-LD
- **Utility (Next 7 days, Brand):** Long Document under shared masthead chrome

## What pages MUST share
- Wordmark TynePlaces, Tide Press tokens, N6 masthead, Ft4 footer, accent ≤5 %

## What pages MAY differ on
- Front uses Bento; articles use Photographic + prose measure; Brand keeps Long Document sections

## Exports
`tokens.css` is the source of truth. See also `tokens.json`.
