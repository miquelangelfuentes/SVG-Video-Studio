# Audiovisual design system v0.2 (provisional)

The visual system is defined in `studio/design.js`. It applies to the actual video composition, not the editor chrome. This baseline retains the existing light theme and blue accent; the final identity for a teaching series must be approved separately. No images or fonts are generated or downloaded by the engine.

## Composition and spatial tokens

| Token | Value in the 1920 × 1080 SVG |
| --- | --- |
| Canvas | 16:9 |
| Main safe bounds | x 120–1800, y 72–864 |
| Caption planning zone | x 192–1728, y 886–1048 |
| Spacing | 12 / 24 / 36 / 60 / 96 px |
| Corner radius | 12 px (use only where grouping requires it) |
| Meaningful connector stroke | 8 px |

Use `columns(count,gap)` for evenly spaced aligned layouts and `insideSafe(rect)` to check planned bounds. These helpers do not measure actual text or animated transforms. The caption zone is a planning reservation, not a guarantee of collision-free playback with arbitrary real SRT or players. Review with subtitles on and off; captions may need more room, especially when cues overlap. Keep essential visuals above the reserved region, including during transitions.

Establish one focal point and a clear reading order. Prefer direct diagrams, relations, changes of state and annotated evidence to generic cards or grids. Align related labels and preserve the position of comparable objects. Use whitespace to communicate grouping; avoid ornamental gradients, shadows, badges and repeated framing. Use the existing components only when their form serves the explanation.

## Typography

| Role | Default |
| --- | --- |
| Typeface | locally installed DejaVu Sans, sans-serif fallback |
| Title | 68 px, weight 700 |
| Diagram label | 52 px nominal; component variations 48–55 px |
| Supporting text | 44 px |
| Small secondary annotation | 36 px |
| Multiline leading | 1.15 |

Use editable SVG text and explicit one- or two-line labels (newline converted to tspan). Avoid copying the spoken script onto the canvas. Do not truncate silently or automatically shrink below the legibility target. Recompose or shorten labels if they do not fit; actual glyph measurement and all-frame overflow checks are later milestones. Titles should be short single lines. Check accents, apostrophes, numerals and other language-specific glyphs at final size and at 640 × 360; do not assume installed font versions or fallback metrics are identical across machines. Record exact font and version at render time. No font files distributed yet.

## Palette and semantic contrast

| Role | Hex | Use |
| --- | --- | --- |
| Paper | #F8FAFC | canvas |
| Ink | #182536 | primary text |
| Accent | #245F85 | focal element |
| On accent | #FFFFFF | text on accent |
| Surface | #DBE7EE | neutral grouping |
| Alternate surface | #E3EBF0 | secondary grouping |
| Connector | #526E80 | meaningful lines |
| Muted | #45596A | secondary text |

Use a neutral palette with one accent unless a pedagogical distinction warrants another colour. Preserve semantic meaning across a sequence. Do not encode differences only with hue: add a label, shape, pattern, arrow or position as appropriate. The focus component includes an explicit pointer.

Use WCAG contrast thresholds as conservative design targets for static text (4.5:1) and meaningful non-text boundaries (3:1), not as a claim of full video accessibility or WCAG conformance. The reusable `contrast` helper tests opaque six-digit RGB pairs. Text on paper is 14.79:1; white on accent 6.88:1; connectors on paper 5.15:1. The tests cover the specified palette pairs, not every rendered pixel or intermediate opacity. Review legibility while fading, image overlays and non-text states separately. Reference: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html and https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html.

## Visual language and imagery

Use native SVG paths and editable text. Icons should clarify a concept or role, never replace necessary labels. Prefer locally stored, openly licensed consistent line icons; record provenance before inclusion. No external icon package is installed. Real software demonstrations require authentic, correctly cropped screenshots; redact personal data and verify interface version. Do not fabricate interface details or use generated illustrations unless requested. Avoid decorative movement or repetition of narration.

## Review checklist

- Does the arrangement explain the relevant relationship?
- Are labels legible without reading the full narration?
- Are comparisons aligned and visual focus indicated without relying on colour alone?
- Are all essential elements inside the safe region, including animated transforms?
- Do the captions collide with content, and are they readable on small playback?
- Are fonts, assets and rights recorded?

Four representative compositions using Catalan labels (process, comparison, selective focus and two-line process labels) were rasterized at 640 × 360 using FFmpeg's SVG decoder and visually reviewed. They are demonstration patterns rather than an approved series style. Windows acceptance measured actual Chromium demo text and caption overlays using DejaVu Sans. See [WINDOWS.md](WINDOWS.md) for local font setup.
