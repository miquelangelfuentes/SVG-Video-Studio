# Development roadmap

| Phase | Status | Acceptance |
| --- | --- | --- |
| 1. Research baseline | Initial | Source-grounded workflow; expand comparative research |
| 2. Architecture/licensing | Initial | Audit exact dependency tree and installed binaries |
| 3. Core engine | Implemented; SVG-only integration passed | Pass integrated browser render on target machine |
| 4. Preview | Implemented, unverified | Verify playback, seeking, keyboard and subtitle toggles; add visual cue tracks and editing |
| 5. Design and motion guides | Draft | Approve series identity and reusable tokens |
| 6. Portfolio | Starter | Validate three initial patterns; extend with animated examples |
| 7. Codex skill | Draft | Test on an actual tutorial |
| 8. QA | Partial | Add text overlap, contrast, subtitle collision, asset audit and duration checks; inspect renders |
| 9. Real pilot | Pending | Supply original audio/SRT, source documents and approved storyboard |
| 10. Refinement | Pending | Incremental renders, WebM export, reproducibility manifest, cross-platform setup, regression suite |

Next task: implement project import and input validation, while keeping the full browser smoke test open for a normal local installation. Run `python smoke_test.py` on that machine and fix defects before real production. The separate `python smoke_test.py --svg-only` check has passed. Do not mark the pilot complete before using actual narration/subtitles. Keep this table accurate.
