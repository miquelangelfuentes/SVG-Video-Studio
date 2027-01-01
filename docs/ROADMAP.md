# Development roadmap

Turn 17 passed on Windows 11 on 2027-01-01. The complete turn 18 pilot was revised after author feedback. Turn 19 playback and workflow checks have run. Human assessment and release remain open. See [validation](VALIDATION.md) for the separate fixture and pilot checks.

| Phase | Status | Acceptance / remaining work |
| --- | --- | --- |
| 1. Research baseline | Targeted review extended | Real pilot and viewer feedback; not a systematic review |
| 2. Architecture/licensing | Windows source distribution audited, including tool and font provenance | Exclude binaries and fonts. Reaudit if the contents or builds change |
| 3. Core engine and import | Eight synthetic audio formats passed import and Chromium playback on Windows | Check additional real recordings as they arrive |
| 4. Preview and timeline | Seeking, edits, persistence, stale draft rejection and export verified on Windows | Retest timing after timeline changes |
| 5. Design and motion guides | Pilot style approved and applied to the full timeline | Check reading distance and fade contrast |
| 6. Portfolio | Thirteen patterns, local gallery and pilot assets reviewed | Recheck the register as new tutorials arrive |
| 7. Codex skill | Used for the narrated pilot and evaluated in eight independent sessions | Compare future revisions against the recorded cases |
| 8. QA | Revised export and synchronized captions checked in Chromium | Verify physical phone and projection use |
| 9. Real pilot | Author feedback recorded and corrections retested privately | Obtain dated assessment and rights decisions |
| 10. Refinement | Standalone player optimized and tested in four full runs | Complete pilot assessment and manual release decision |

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

- 2027-01-01 — Turn 17 accepted on Windows 11 x64. All 9 diagnostics and 13 stages passed with 71 regression tests, both smoke tests, verified DejaVu Sans glyphs, selective cache invalidation and inspection of both encoded formats. Recheck the toolkit hashes before reusing local evidence. Repeat acceptance after toolkit changes and on the final release candidate.

- Turn 18 preparation on Windows: verified seeking and playback across seven consecutive subtitle blocks in a long recording. The range handler now stops writing on client disconnect. Repeated acceptance passed 13/13 with 72 regression tests. The narrated sample and complete pilot still need visual and human review.

- Turn 18 sample: prepared two private layouts with synchronized motion, a configurable local preview and verified Full HD exports. The full pilot remains open.

- Turn 18 full production: the sample was approved. The complete private pilot was rendered, revised following author feedback and reviewed again. Windows acceptance passed all 13 stages on the current toolkit.

- Turn 19: recorded the author's observations and retested the corrections. The standalone player now updates controls on media events. Four full Windows Chromium runs reported zero dropped frames. All eight [independent cases](SKILL-EVALUATION.md) ran in disposable copies. The pilot checker passed Windows, inputs, render and visual checks. Formal human assessment remains incomplete.

- Turn 19 follow-up: corrected a diagram's arrow origins, synchronized a new emphasis, replaced a photograph and animated a controlled example. The standalone player supports volume, mute and queued keyboard seeks. Reviewed the revised Full HD export and checked nine browser layouts. Physical device and human review remain open.

- Turn 20 preparation: recorded package, browser, font and binary inventories and checked local archives. Reviewed the development tree and scanned reachable history for selected privacy indicators. See [DEPENDENCIES.md](DEPENDENCIES.md) for scope and exclusions.

- Turn 20: audited source-only distribution and reachable history, tested a fresh archive with cached inputs and documented exceptions. A runtime bundle is outside the reviewed scope. Keep the Git contact metadata decision separate from the archive review.

## Next milestone — finish the private assessment

1. Check fades, reading distance and subtitle legibility on a physical phone and in projection. Record any corrections and repeat affected checks under [PILOT.md](PILOT.md).
2. Resolve rights and obtain the authorized reviewer's dated decisions and individual ratings against the current files. Repeat [PILOT-EVALUATION.md](PILOT-EVALUATION.md) with the actual Windows report.
3. Before publishing Git history, review author and committer contact details. Repeat the archive checks for any changed tree, refresh the evidence on the final versioned commit, and obtain the six decisions and explicit authorization under [RELEASE.md](RELEASE.md).
