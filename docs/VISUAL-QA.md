# Sampled visual quality assurance

Run `python studio_tool.py review <id> --width 640 --height 360` (16:9). Repeat at final resolution. The browser captures the start and three relative times per scene (5%, 50%, 95%) and checks repeat-frame determinism. Reports and PNGs stay in the ignored project review directory. The report `visual-qa.json` contains scene ID, timestamp, screenshot filename, issue codes, counts and runtime errors. A failed or blocked browser run produces a report with failure details; a successful automatic sample is still `review_required`, not a production approval.

## Checks and severity

| Code | Severity | Meaning |
| --- | --- | --- |
| invalid-geometry | error | Invalid measured box |
| canvas-overflow | error | Box exceeds canvas (1 SVG px tolerance) |
| safe-area | warning | Box exceeds planned content region |
| text-overlap | warning | Two visible text bounding boxes intersect (more than 16 square SVG px and 8% of smaller box) |
| alignment | warning | Declared matching edges differ by more than 4 SVG px |
| static-contrast | error | Declared opaque text/background pair below 4.5:1 |

Text is measured using browser getBoundingClientRect, normalized to the 1920×1080 coordinate system at 16:9. Shapes are opt-in. The checks are deliberately conservative heuristics: text boxes are not painted glyph masks, strokes/clipping and nested viewports can complicate visual bounds, and a box intersection is not proof of illegibility. Group opacity is considered; nearly invisible elements are omitted. Only explicit solid background declarations are checked for opaque text. Unknown backgrounds and transitional opacity are counted as unverified, not passing. Titles and the starter process/comparison/focus labels declare known background pairs. Other patterns need further annotation or manual inspection. This does not certify WCAG conformance.

## Author annotations

- `data-qa-check`: include an important non-text SVG element in bounds and alignment checks.
- `data-qa-bg="#F8FAFC"`: declare the actual solid opaque background of a text element or group. Do not apply it to a gradient, raster image or uncertain composite.
- `data-qa-align="column:left"`: opt into an alignment group with a common left, center, right, top, middle or bottom edge. Use distinct group names for different edges.
- `data-qa-overlap="local-crossfade"`: allow intentional text overlap only between members of the same named group. Inspect intermediate frames and justify in review.md.
- `data-qa-allow-safe`: allow a deliberate safe-region exception; canvas overflow is still checked. Explain the exception in review.md.

A report with zero errors is not a full visual review. Inspect actual rendered frames at small and final sizes, longer labels, shapes/strokes, animation transitions and real caption overlays. Review the full encoded video. The current report does not yet include continuous sampling or actual subtitle collision measurements (turn 14). The browser collector has not been executed successfully in the managed environment; its evaluator is tested with synthetic geometry fixtures, not observed DOM metrics. Do not suppress legitimate problems to make a report green.
