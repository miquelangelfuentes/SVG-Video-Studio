# Development roadmap

Progress is tracked by acceptance criteria, not an estimated percentage of total effort. All twenty planned turns have been addressed to the extent possible in the managed environment. Turns 17–20 remain open as acceptance milestones: actual Windows integration, real pilot production, pilot evaluation and the stable release. The release tooling is prepared; v1.0 is not released.

| Phase | Status | Acceptance / remaining work |
| --- | --- | --- |
| 1. Research baseline | Targeted review extended | Real pilot and viewer feedback; not a systematic review |
| 2. Architecture/licensing | Installed Python chain and FFmpeg build inventoried; WebM export added | Complete binary/shared-library/font audit and Windows distribution checks |
| 3. Core engine and import | Partial; SVG-only integration and import tests pass | Run integrated Chromium render and playback on normal local installation; validate other audio codecs |
| 4. Preview and timeline | Partial; scene/cue tracks, boundary edits, cue-anchored events and local draft persistence implemented | Verify actual browser interactions and Windows persistence; consider waveform and direct save |
| 5. Design and motion guides | Shared visual and motion tokens implemented; provisional | Approve series identity and test actual browser text/captions; extend primitives if needed |
| 6. Portfolio | Thirteen patterns and local animated gallery implemented | Verify gallery interactions, browser and real media |
| 7. Codex skill | Consolidated repo-local workflow and evaluation protocol | Execute agent evaluation cases and test on actual tutorial |
| 8. QA | Visual and temporal preflight, asset inventory and caption geometry hooks implemented | Verify actual browser measurements, semantic synchronization and complete renders |
| 9. Real pilot | Private preparation tooling and handoff implemented; actual pilot pending | Supply original audio/SRT, source documents, approved storyboard and Windows acceptance; render and inspect real tutorial |
| 10. Refinement | Streaming, cache, exports, provenance, Windows setup and release evidence tooling implemented | Execute Windows acceptance, complete real pilot and review, skill cases, remaining licence audit and manual release decision |

## Milestones executed
- v0.1: initial engine, preview, guides, skill, portfolio and tests published.
- Integration baseline: 60-frame, six-second SVG-only encode verified; Chromium blocked by environment policy.
- Import: automatic audio probe, SRT validation, SHA-256 preservation, private input storage, project manifest and placeholder, four passing import regression tests. No real user media imported.

- Turn 4: visual scene and locked subtitle tracks, overlap lanes, fixed audio duration, zoom, seeking, boundary edits and manifest export; five additional JS tests pass (12 combined JS/Python tests). Browser integration remains open.

- Turn 5: animation event track and editor, absolute/subtitle-relative anchors, deterministic component progress, validated atomic local manifest persistence, stale-draft and locked-metadata rejection. 17 combined JS/Python tests pass. Browser integration remains open.

- Turn 6: shared design tokens, safe layout helpers, static contrast targets, explicit multiline labels, revised starter components and visual guide; 20 combined JS/Python tests pass. Four SVG-only sample compositions inspected. Series identity remains provisional.

- Turn 7: deterministic motion primitives and timing/easing tokens, event-aware progress, integration into starter components, SVG-only motion fixture and four new JS tests. 24 combined JS/Python tests pass; 60-frame demo and 60-frame motion fixture encoded. Six representative motion frames inspected.

- Turn 8: sequence, criterion comparison matrix and input-operation-output transformation; six total reusable components, four new JS tests, 28 combined JS/Python tests pass. 180-frame sample encoded and six representative frames inspected.

- Turn 9: hierarchy, binary decision tree, labelled relationships and fixed-scale bar chart; ten total reusable components, five additional JS tests, 33 combined JS/Python tests pass. 240-frame sample encoded and eight representative frames inspected.

- Turn 10: raster context/detail, guided screenshot annotation and document excerpt focus; thirteen reusable components. Local PNG provenance/review assertions, SHA-256 and crop bounds checks. 37 combined JS/Python tests pass; 180-frame sample encoded and six representative frames inspected. No real external application screenshot or automatic redaction tested.

- Turn 11: central registry of all thirteen patterns, Catalan local animated gallery with filters and playback controls, generated metadata and raster sample, 40 combined JS/Python tests pass. All 780 gallery frames encoded and thirteen final-state frames inspected.

- Turn 12: targeted source review, comparative workflow/licence notes, consolidated educational-video skill, claim/review templates and manual agent evaluation protocol. No new runtime dependencies. Agent evaluations and real tutorial pilot not yet executed.

- Turn 13: sampled visual QA evaluator, browser collector integration, error/warning classification, declared contrast and alignment, opt-in exceptions, JSON reports. 45 combined JS/Python tests pass. Browser review re-run and blocked; failure report verified.

- Turn 14: browser-independent temporal preflight, critical-frame sampling, declared PNG inventory checks and caption geometry evaluator integrated with review JSON. 51 combined JS/Python tests pass; demo preflight and SVG-only smoke test pass. Chromium still blocked; actual caption geometry remains unverified.

- Turn 15: streaming MP4 encoder, optional size-limited content-addressed PNG cache, source/resource fingerprinting, frame progress and output stats. 55 combined JS/Python tests pass; SVG-only demo repeated with 35/60 and 60/60 cache hits and identical decoded frame hashes. Actual Chromium capture and Windows remain unverified.

- Turn 16: VP9/Opus WebM profile, decoded-frame validation, render provenance and local installed dependency inventory. 56 combined JS/Python tests pass; actual SVG-only demo encoded in both formats with unchanged inputs. Licence audit is partial; integrated browser render remains open.

- Turn 17: Windows setup script, diagnostic and acceptance runner, explicit JS/WAV MIME mappings. Linux diagnostics 9/9; 6/13 acceptance stages pass, seven blocked by Chromium navigation or prerequisites; 56 regression tests pass. PowerShell and Windows execution remain pending.

- Turn 18 preparation: private pilot initializer and verification, source hashes, zero-based cue index, brief and review templates, explicit handoff and Git ignore protection. 59 combined JS/Python regression tests pass. No real media supplied or pilot rendered; turn 18 remains open.

- Turn 19 preparation: evidence consistency checker, current toolkit hashes in acceptance reports, source/screenshot hashes in visual review, blank human assessment and refinement protocol. 63 combined regression tests pass. Linux acceptance still 6/13; no real pilot or Windows acceptance. Turn 19 remains open.

- Turn 20 preparation: source-tree allowlist and clean Git check, evidence-bound release checker, blank release assessment, changelog and local handoff. 67 combined regression tests pass; SVG-only smoke passes. Missing evidence correctly returns not_ready. No stable release created.

## Next milestone — local handoff
Follow docs/RELEASE.md. Run the Windows acceptance suite and resolve failures before turn 18 real tutorial production. Turn 18 requires an original audio file, matching SRT, source materials and approved storyboard. If those are missing, prepare the pilot plan but do not claim a finished video. Turn 19 evaluates and refines the real pilot; turn 20 is a stable release only if all mandatory gates are met. Add a real waveform in a later milestone if useful. Full browser smoke test remains open: run `python smoke_test.py` on a normal local installation and fix defects before real production. The separate `python smoke_test.py --svg-only` check has passed. Do not mark the pilot complete before using actual narration/subtitles.
