# Sampled visual quality assurance

Run `python studio_tool.py review <id> --width 640 --height 360` (16:9). Repeat at final resolution. The browser captures actual frame indices at scene, subtitle and explicit event boundaries and relative positions (5%, 50%, 95%), deduplicates them and checks repeat-frame determinism. Reports and PNGs stay in the ignored project review directory. The report `visual-qa.json` contains scene ID, timestamp, screenshot filename, issue codes, counts and runtime errors. A failed or blocked browser run produces a report with failure details; a successful automatic sample is still `review_required`, not a production approval.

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

A report with zero errors is not a full visual review. Inspect actual rendered frames at small and final sizes, longer labels, shapes/strokes, animation transitions and real caption overlays. Review the full encoded video. The report includes a caption measurement hook and critical-frame sampling, but does not check every frame. The Windows acceptance fixture exercises actual DOM metrics as well as synthetic tests. Do not suppress legitimate problems to make a report green.

## Turn 14: temporal preflight, assets and captions

Run `python studio_tool.py preflight <id>` to validate temporal coverage and declared PNG assets without Chromium. The output contains the planned frame count at the manifest FPS, selected frame indices, cue/event counts, timing warnings and asset-check scope. The preflight also runs before the review browser opens. It checks audio duration and imported input hashes through the existing CLI checks; validates subtitle intervals; rejects noncontinuous scenes, invalid or duplicate events, bad cue anchors and events extending outside their scenes. Sub-frame events or cues and overlapping subtitle cues generate warnings. The browser independently checks declared event targets. This does not verify semantic alignment with speech or unregistered fallback animation times.

At each scene, cue and event boundary, the sampler includes the first frame at/after the boundary and its neighbors, plus internal relative samples. All indices are bounded to actual output frames. A review at a different viewport uses the same manifest FPS; FPS overrides during render are not covered by that review.

For project PNG derivatives, keep an `input/assets.json` array of records with `path`, `source`, `permission`, `redactionReviewed`, `useApproved` and `sha256`, matching the existing approved-raster contract. The preflight rejects duplicate, missing, changed, symlinked and unregistered files in `input/assets/` and checks PNG headers, size and recorded human approvals. The checks verify declared inventory and bytes, not whether permissions or redaction statements are true, full image decoding, or which images are actually used. Projects without registered assets report that fact separately. Keep the inventory private by default.

Review mode uses the preview caption placement. The default overlay must fit within the image. Set `"captionPlacement": "below"` in `project.json` to display independent captions below the stage. In that mode the review captures the full page and checks that the caption starts below the canvas, fits its width and has no clipped text. Both modes check for intersections with measured content. The encoder captures the original canvas and writes a separate SRT.

No active caption and unmeasurable layout are distinct statuses. Box geometry cannot certify legibility, semantic accuracy or collisions with unannotated shapes. Pause on a comparison and toggle captions in the destination player. Check the framing, line breaks and visibility in both states. External players may overlay the same SRT on the image.
