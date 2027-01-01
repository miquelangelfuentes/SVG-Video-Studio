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

## Turn 10: screenshot and document demonstrations

Three additional patterns in `studio/guided-patterns.js` bring the portfolio to thirteen components.

| Pattern | Educational purpose | Data / event targets | Limitations |
| --- | --- | --- | --- |
| screenshotFocus | Preserve context and enlarge a selected region | {asset,area,note}; screenshotTargets = highlight, detail | PNG, one crop; no invented UI |
| guidedScreenshot | Guide attention through successive areas of one image | {asset,steps:[{area,label}]}; guidedTargets(n), 1–3 steps | Static screenshot, not an interactive or multi-screen walkthrough |
| documentExcerpt | Highlight quoted text without altering its wording | {lines,source}; excerptTargets(n), 1–4 short lines | Manual line breaks; verify quotation and publication rights |

Areas use original image pixels: {x,y,width,height}. The renderer fits the full image and the crop without distortion, with dual-stroke outlines. Cropping is a viewing technique, not redaction: embedded image bytes retain the entire supplied PNG, including pixels outside the crop. Permanently remove all sensitive information and metadata from a separate approved derivative before it is embedded; do not rely on overlays, blur, or viewport clipping. Keep original assets private. The code checks a local path, SHA-256, header/dimension limits and explicit human attestations of provenance, permission, redaction review and use approval; it does not determine whether an image is authentic, fully valid, free of private data, or legal to publish.

Use `loadRaster(new URL('./',import.meta.url),record)` once at the top level of a trusted scene module. Store the approved PNG in the ignored `input/assets/` directory and the record privately if needed. The record includes path, source, permission, redactionReviewed, useApproved and sha256. Fetching is same-origin under the project and redirects are refused. Pass the approved object to the renderer; do not insert arbitrary remote URLs or unreviewed SVG. Keep captures high-resolution and limit their size. Do not mark user content publication-approved without separate permission. Ensure steps and cue anchors progress in intended order; the latest started numbered step is selected.

The sample uses a real raster of the project's own hierarchy diagram (not an external application screenshot) and a line-broken excerpt of AGENTS.md. No third-party interface or personal data is depicted. Reproduce locally:
```sh
node tests/export-concept-frames.js output/guided-source
ffmpeg -v error -y -i output/guided-source/059.svg -frames:v 1 output/guided-source.png
node tests/export-guided-frames.js output/guided-frames output/guided-source.png
ffmpeg -framerate 10 -i output/guided-frames/%03d.svg -c:v libx264 -pix_fmt yuv420p output/guided-demo.mp4
```

Three six-second examples were encoded and six representative frames inspected. The browser loader, actual software screenshots, real captions, image decoding in Chromium and production performance of embedded PNGs remain unverified. No automated redaction or screenshot capture feature is claimed.

## Turn 11: central registry and animated gallery

The thirteen existing patterns are indexed in `studio/registry.js`, grouped into processes, concepts/data and demonstrations. Each entry supplies module/function, parameters, example target IDs, didactic use, constraints, a six-second sample and a deterministic draw function. The original selective-focus pattern has no editable event targets; the others expose the targets of the sample. This is a catalogue of examples, not a complete schema or free-form scene editor.

Run `node tests/prepare-gallery.js` from the repository root to generate the project-owned sample PNG and machine-readable `studio/generated/registry.json` (FFmpeg with librsvg required). Start the local studio server and open `/studio/gallery.html`. The interface is in Catalan and starts paused at the final state; select a pattern, play/pause, restart or seek manually. The generator can export a complete sequence of frames using an optional output directory. Generated files are ignored, and no private media is needed.

The local SVG-only integration encoded all thirteen six-second samples into a 78-second video, with 780 frames at 640×360. Thirteen decoded final-state frames were inspected. Windows acceptance verified filtering, selection, restart and play/pause at 960×540. Responsive layout still needs review. The raster sample depicts our own hierarchy composition, and the chart data are explicitly fictitious.
