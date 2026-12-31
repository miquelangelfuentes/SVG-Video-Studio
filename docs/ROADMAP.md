# Development roadmap

Progress is tracked by acceptance criteria, not an estimated percentage of total effort. Six of the proposed 20 development turns have been executed; 14 remain provisionally.

| Phase | Status | Acceptance / remaining work |
| --- | --- | --- |
| 1. Research baseline | Initial complete | Extend comparative research into visual storytelling and animation patterns |
| 2. Architecture/licensing | Partial | Audit exact dependency tree, codecs and installed binaries |
| 3. Core engine and import | Partial; SVG-only integration and import tests pass | Run integrated Chromium render and playback on normal local installation; validate other audio codecs |
| 4. Preview and timeline | Partial; scene/cue tracks, boundary edits, cue-anchored events and local draft persistence implemented | Verify actual browser interactions and Windows persistence; consider waveform and direct save |
| 5. Design and motion guides | Visual tokens and guide implemented; provisional | Turn 7 motion primitives; approve series identity and test actual browser text/captions |
| 6. Portfolio | Starter | Validate three initial patterns; extend with animated examples |
| 7. Codex skill | Draft | Test on an actual tutorial, incorporate expanded portfolio and QA |
| 8. QA | Partial | Add text overlap, contrast, subtitle collision, asset audit and duration checks; inspect renders |
| 9. Real pilot | Pending | Supply original audio/SRT, source documents and approved storyboard |
| 10. Refinement | Pending | Incremental renders, WebM export, reproducibility manifest, cross-platform setup, regression suite |

## Milestones executed
- v0.1: initial engine, preview, guides, skill, portfolio and tests published.
- Integration baseline: 60-frame, six-second SVG-only encode verified; Chromium blocked by environment policy.
- Import: automatic audio probe, SRT validation, SHA-256 preservation, private input storage, project manifest and placeholder, four passing import regression tests. No real user media imported.

- Turn 4: visual scene and locked subtitle tracks, overlap lanes, fixed audio duration, zoom, seeking, boundary edits and manifest export; five additional JS tests pass (12 combined JS/Python tests). Browser integration remains open.

- Turn 5: animation event track and editor, absolute/subtitle-relative anchors, deterministic component progress, validated atomic local manifest persistence, stale-draft and locked-metadata rejection. 17 combined JS/Python tests pass. Browser integration remains open.

- Turn 6: shared design tokens, safe layout helpers, static contrast targets, explicit multiline labels, revised starter components and visual guide; 20 combined JS/Python tests pass. Four SVG-only sample compositions inspected. Series identity remains provisional.

## Next milestone
Turn 7: implement reusable deterministic motion primitives, timing/easing tokens, meaningful transitions and event-context integration. Add regression tests and SVG-only examples; avoid decorative animation. Add a real waveform in a later milestone if useful. Full browser smoke test remains open: run `python smoke_test.py` on a normal local installation and fix defects before real production. The separate `python smoke_test.py --svg-only` check has passed. Do not mark the pilot complete before using actual narration/subtitles.
