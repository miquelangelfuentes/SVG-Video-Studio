# Development roadmap

Progress is tracked by acceptance criteria, not an estimated percentage of total effort.

| Phase | Status | Acceptance / remaining work |
| --- | --- | --- |
| 1. Research baseline | Initial complete | Extend comparative research into visual storytelling and animation patterns |
| 2. Architecture/licensing | Partial | Audit exact dependency tree, codecs and installed binaries |
| 3. Core engine and import | Partial; SVG-only integration and import tests pass | Run integrated Chromium render and playback on normal local installation; validate other audio codecs |
| 4. Preview and timeline | Partial | Verify playback, seeking, keyboard and subtitle toggles; add visual cue tracks and editable scene boundaries/events |
| 5. Design and motion guides | Draft | Approve series identity and reusable tokens |
| 6. Portfolio | Starter | Validate three initial patterns; extend with animated examples |
| 7. Codex skill | Draft | Test on an actual tutorial, incorporate expanded portfolio and QA |
| 8. QA | Partial | Add text overlap, contrast, subtitle collision, asset audit and duration checks; inspect renders |
| 9. Real pilot | Pending | Supply original audio/SRT, source documents and approved storyboard |
| 10. Refinement | Pending | Incremental renders, WebM export, reproducibility manifest, cross-platform setup, regression suite |

## Milestones executed
- v0.1: initial engine, preview, guides, skill, portfolio and tests published.
- Integration baseline: 60-frame, six-second SVG-only encode verified; Chromium blocked by environment policy.
- Import: automatic audio probe, SRT validation, SHA-256 preservation, private input storage, project manifest and placeholder, four passing import regression tests. No real user media imported.

## Next milestone
Implement a read-only subtitle cue track and editable scene/event timeline with a local persistence/export mechanism, preserving original audio/SRT. Add tests for seeking, cue grouping, valid boundary edits and serialization. Full browser smoke test remains open: run `python smoke_test.py` on a normal local installation and fix defects before real production. The separate `python smoke_test.py --svg-only` check has passed. Do not mark the pilot complete before using actual narration/subtitles.
