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

## Turn 8: processes, comparisons and transformations

Three additional patterns in `studio/process-patterns.js` bring the catalogue to six reusable components.

| Pattern | Educational purpose | Data / event targets | Limitations |
| --- | --- | --- | --- |
| sequence | Progressive explanation of a procedure, with brief details and stable numbered steps | 2–4 {label,detail} objects; sequenceTargets(n) gives step-0… | Short single-line labels; do not use for non-sequential relationships |
| comparisonMatrix | Compare equivalent criteria row by row | Two headings and 1–3 {criterion,left,right} rows; matrixTargets(n) gives row-0… | Short single-line cells; do not imply that a revision is necessarily correct |
| transformation | Retain the source state while showing the operation and outcome | {before,action,after}; transformationTargets gives input, change, output | A conceptual input-operation-output diagram, not arbitrary SVG path morphing |

Import the pattern in the scene module, declare the corresponding targets and pass the third renderer argument through to the component. Default timings are placeholders; use approved narration anchors and ensure that dependent states appear in a sensible order. Keep label lengths short, inspect actual glyph widths and do not treat the sample claims as teaching evidence. 

Reproduce the silent Catalan sample locally:
```sh
node tests/export-process-frames.js output/process-frames
ffmpeg -framerate 10 -i output/process-frames/%03d.svg -c:v libx264 -pix_fmt yuv420p output/process-demo.mp4
```
The three examples (verification sequence, comparison by criteria, revision transformation) each occupy six seconds. The 180-frame sample and six representative decoded frames were inspected independently of Chromium. The fixtures are source-editable and use no external assets. Real captions, long labels and browser playback remain unverified.

## Turn 9: conceptual diagrams, relationships and data

Four additional patterns in `studio/concept-patterns.js` bring the catalogue to ten reusable components.

| Pattern | Educational purpose | Data / event targets | Limitations |
| --- | --- | --- | --- |
| hierarchy | Explain categories or a parent-child structure | {parent,children}; 2–3 children; hierarchyTargets(n) | One level; do not imply hierarchy where none exists |
| decisionTree | Explain a binary decision with labelled conditions and outcomes | {question,branches:[{condition,outcome},...]}; decisionTargets | Exactly two distinct conditions; not an arbitrary-depth tree |
| relationships | Explain labelled connections from a central concept | {center,links:[{relation,label},...]}; relationshipTargets(n) | Two or three spokes; not a general graph layout |
| barChart | Compare nonnegative quantities with a fixed zero-based scale | {items:[{label,value},...],max,unit,source}; barTargets(n) | 2–4 values; short labels and source; numeric labels displayed to at most 10 significant digits |

Use explicit semantic relations and branch labels. Reveal children/branches/links only after their parent has begun appearing. Use subtitle anchors for the educational sequence. A chart requires a positive explicit maximum, nonnegative finite values within it, units and source text. Keep the same axis across comparable scenes; use source-grounded data and label fictional examples clearly. Bars grow towards their final lengths; final numeric labels appear when growth finishes. Do not interpret animation frames as intermediate measured values. Review numeric precision, font bounds, and source/units before production. Provide the underlying data in the accessible transcript or accompanying materials. 

Reproduce the silent Catalan example locally:
```sh
node tests/export-concept-frames.js output/concept-frames
ffmpeg -framerate 10 -i output/concept-frames/%03d.svg -c:v libx264 -pix_fmt yuv420p output/concept-demo.mp4
```
Four six-second examples, 240 frames. Eight decoded intermediate/final frames were inspected. No visible clipping in those samples. Actual browser rendering, longer labels, source accuracy for real datasets and real captions remain to be verified.
