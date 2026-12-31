# Animated component portfolio v0.1

Implemented in `studio/components.js`:

| Pattern | Intended use | Constraints |
| --- | --- | --- |
| process | Reveal a meaningful three-step process | up to three short labels; provisional equal intervals; replace with cue-specific timings for production |
| compare | Introduce two comparable states | two short labels; preserve equivalent spatial positions |
| focus | Shift emphasis through a stable list | up to three short labels; no use of colour alone for factual differences |

Demo exercises process and compare; focus is implemented but not demonstrated in a browser. These are starter patterns, not ready-made final layouts. Before reusing, check visual purpose, label lengths, reading time, colour contrast and subtitle space. Add reference examples and preview clips after browser validation. Planned: transformations, branching decision trees, conceptual networks, annotated screenshots, data charts and semantic path animations.

## Turn 6 visual system

All three starter components use the shared design tokens. Process and focus support one to three labels; comparison requires exactly two. Each label supports one or two explicit lines. The focus pattern uses a pointer as well as a colour change. The three patterns and a multiline variant were rendered at 640 × 360 and visually inspected independently of Chromium. Review actual glyph widths and caption collisions before use; these examples are not a complete animated portfolio.

## Turn 7 motion foundation

Process and comparison use the shared phase/timing functions and declared reveal targets. The separate motion fixture demonstrates reveal, straight-line tracing, translation, local crossfade and a single emphasis pulse. See `docs/MOTION.md` for reproduction. This fixture is not a fourth production component; the expanded catalogue begins in turn 8.
