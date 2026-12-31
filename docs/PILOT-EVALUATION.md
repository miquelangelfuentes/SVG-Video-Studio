# Turn 19 — evaluation and refinement protocol

Preparation only. An actual pilot and Windows acceptance have not passed. No independent Codex-agent evaluation, viewer evaluation or production release is claimed.

## Collect consistent evidence

Run the current Windows acceptance suite. Its report includes a toolkit snapshot of runtime files, fixtures and tests; subsequent changes require another acceptance run. Review the real pilot at its final resolution and render it at 1920×1080 with the manifest FPS. The visual QA report records source and screenshot hashes. The render manifest records source and output hashes. Preserve the final files, original audio/SRT, source documents and review evidence locally.

After watching the actual encoded video with sound and captions and completing review.md, run:

```powershell
.\.venv\Scripts\python.exe evaluate_pilot.py pilot-M2A --acceptance "output/local-acceptance/qa-.../report.json" --format webm
```

Replace the example ID and report path. MP4 is also supported. The command checks all required Windows stages, current toolkit hashes, unchanged imported inputs, current final render and decoded stream metadata, source/output hashes, measured sampled visual review, screenshot hashes, and the separate human assessment. It exits nonzero when evidence is incomplete. Initial execution before the human assessment returns the evidence_sha256 mapping if the prerequisite checks pass. Copy the blank projects/template/pilot-assessment.json to the private project's review/pilot-assessment.json and populate that mapping exactly. Do not edit the acceptance or render reports to force a pass.

The human reviewer must record their name and review date, actual observations and scene/time references for six acceptance gates and five separate qualitative dimensions. Scores: 0 unacceptable; 1 needs revision; 2 adequate. The checker requires adequacy for all five dimensions, but does not calculate an effectiveness score. Resolve or explicitly justify every remaining visual warning and preflight warning in review.md; the no_unresolved_issues gate requires human judgment. Only review.md may change after the render without invalidating the source comparison; the assessment itself lives in the excluded review directory. Any other recorded project source change requires re-review and re-render. Update evidence hashes after changing review notes. The script does not authenticate a report's author or independently determine truth, rights, accessibility, semantic alignment or the presence of speech.

## Refinement loop

For each observed defect, record its scene, timestamp, severity, expected and actual state, correction and retest evidence. Prioritize input integrity, source fidelity, synchronization and legibility before aesthetics. Apply corrections to editable source, not original audio/SRT. Re-run the affected checks; repeat the full local acceptance suite for toolkit changes. Keep earlier private pilot revisions and their outputs separately if comparing them; normal render commands overwrite the selected output profile. Recheck the final encoded video with sound and subtitles.

Use the eight cases in SKILL-EVALUATION.md in independent local Codex sessions, record the actual results and revise the skill if needed. The automated evidence checker is not a substitute for these cases or teacher/viewer feedback. Do not make a learning-effectiveness claim without an appropriate study. Obtain explicit publication permission separately; evidence_consistent does not authorize publication or certify v1.0.

## Current evidence

63 combined regression tests pass. Four new tests cover incomplete/stale Windows evidence, missing or changed review screenshots, source revision checks and incomplete human assessment. The Linux acceptance rerun recorded six passing and seven blocked stages; the toolkit fingerprint was unchanged across that run. The missing-pilot command returned incomplete and exit code 1. No successful Windows or real pilot evidence was supplied; turn 19 remains open.

For the subsequent manual release decision, follow RELEASE.md and release_check.py; current acceptance evidence must include the updated toolkit fingerprint. A pilot assessment alone does not close the release gates.
