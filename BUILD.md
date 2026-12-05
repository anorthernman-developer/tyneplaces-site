# TynePlaces.com — Hallmark build record

Hallmark v1.1.0 · default Design flow (page build) + explicit lock (design.md + DTCG tokens.json), 4 October 2026.

## Pre-flight

No pre-flight signals. Empty project: no `package.json`, no `index.html`, no CSS, no `design.md`, no `.hallmark/log.json`.
Nothing to preserve. Hallmark introduces the full stack: tokens, macrostructure, nav and footer archetypes, slop-test gates.

## Design-context gate

The user asked us not to ask, so we inferred these:
audience = Craig Stanley first (choosing where to live north of the Tyne), then other households weighing a move to North Tyneside ·
use = read the brand system and the place taxonomy; jump to the voice guide and the assistant prompt ·
tone = editorial, specifically a plain-spoken coastal gazette.

## Picks (stated before any page code was written)

- **Genre** · editorial (no modern-minimal, atmospheric or playful signal in the brief)
- **Macrostructure** · Long Document (02). A brand book about places is a story to read, not a list of features. Continuous single column, inline section heads, negative space and a centred ornament as dividers, typographic links instead of buttons, no reveal.
- **Theme** · Newsprint (catalog): broadsheet salmon paper (light band, L 92 %), roman-serif display, warm burgundy accent (hue 28). We chose it over Almanac (cool encyclopaedic slate, reference-book register, and its stack falls back to Inter) and Specimen (foundry register; Specimen fall-through is discouraged). One deviation: Newsprint's `--font-label` stack uses Inter, which the brief bans, so labels use Crimson Pro small caps and the outlier is IBM Plex Mono.
- **Nav** · N6 Newspaper masthead (editorial default). Previous nav: none, as this is the first run. This build uses N6 because the site is framed as a gazette with editions.
- **Footer** · Ft4 Dense typographic colophon (fits the Newsprint voice).
- **Enrichment** · none (typography only). We have no real photographs and will not invent stock imagery.
- **Motion** · none. The page does not move. Link colour and underline change instantly; there is no animation.
- **Fonts** · Playfair Display 700 (display, roman only) · Crimson Pro 400/700, italic 400 for body emphasis only · IBM Plex Mono 400 as the outlier, used in two slots (masthead dateline, footer colophon). All three load from Google Fonts. No Inter.
- **Rotation** · First Hallmark run for this project, so there are no constraints. Logged to `.hallmark/log.json`.

## Preview

**Hallmark · v1.1.0**

- **Macrostructure** · Long Document
- **Theme** · Newsprint (salmon broadsheet paper · burgundy accent hue 28 · roman serif display)
- **Enrichment** · none (typography only)
- **Sections** · Masthead · Opening · What we cover · The river · Place taxonomy · Public sources · Voice · Colour · Type · Paying for it (plan) · What would make it fail · The assistant · Colophon
- **Motion** · none — typography only
- **Slop test** · 58 / 58 ✓ (run after Build; see below)

## Pre-emit self-critique (six axes, 1–5)

| Axis | Score | Note |
| --- | --- | --- |
| Philosophy | 5 | One position: the river is the spine, and every claim names a public source or says we don't know yet. |
| Hierarchy | 4 | Masthead, then H1, then lede, then inline H2s. The place entries are dense, which is deliberate and costs a point. |
| Execution | 4 | Tokens only, hairlines, contrast checked numerically. The fallback metric overrides are approximate. |
| Specificity | 5 | Named streets, quays, Metro stations, the ferry, and the dated consultation deadline. No generic copy. |
| Restraint | 4 | No imagery, no motion, the accent used on links plus one small deadline stamp. The taxonomy is long because the brief requires it. |
| Variety | 5 | First build in this project. Long Document plus N6 plus Ft4 avoids the hero → three features → CTA template. |

Stamp: `/* Hallmark · pre-emit critique: P5 H4 E4 S5 R4 V5 */`. Nothing scored below 3, so no forced revision pass was needed.

## Slop test (Step 7) · result 58 / 58 ✓ after fixes

How we checked: we read the CSS, ran a script over the three HTML files (no raw colour values or font-family declarations outside the tokens, no `transition: all`, no inline styles, no straight quotes, `...` or `--`), computed WCAG contrast from the OKLCH values, and rendered the pages in headless Chrome at 320, 375, 414, 768 and 1280 px. At every width there was no horizontal overflow and no nav, footer or CTA link wrapped.

### Gates failed and fixed
1. **Gate 48 (tokens) and the brief's font ban.** The catalog Newsprint `--font-label` stack begins with Inter. We removed it. Labels now use Crimson Pro small caps, and IBM Plex Mono is the outlier, used in two slots only (gates 37 and 38).
2. **Gate 46 (honest copy).** The first draft of the voice-guide examples invented a dated observation ("Saturday 3 October, low tide…"), a future-dated visit cited as a source, and a "records to August 2026" Price Paid date. All three are now bracketed patterns or today's check date.
3. **Gate 44 (hero fits the fold), system-prompt page.** The lede was the full identity paragraph, which ran past four lines. It is now one sentence, and the identity text has moved into its own "Who it is" section.
4. **Mobile table (responsive floor, 49–50).** In stacked mode the revenue table's empty total-row cells showed orphan " · " labels. They are now hidden with `td:empty` below 40rem and restored as table cells above it.
5. **Copy self-consistency.** The public brand page named the children, which broke our own voice rule that family details stay private. Their names now appear only in the internal system prompt and in `brand-guide.json` → `brand.first_reader`, which is flagged as private.

### Contrast (WCAG 2.1, computed from OKLCH)
ink/paper 15.4:1 · muted/paper 5.6:1 · accent/paper 10.3:1 · focus/paper 5.6:1 · accent-ink/accent 11.3:1 · neutral/paper-2 9.8:1.
Muted text never sits on paper-3, where it would be 4.3:1.

### Known soft spots (not gate failures)
- The fallback-font metric overrides (`size-adjust` and the rest) are approximate.
- The place entries list what each page will cover, not findings. Real data still has to be gathered.
