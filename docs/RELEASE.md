# Turn 20 — stable release preparation

Status: not ready for a stable v1.0 release. Development work on all twenty planned milestones has been addressed to the extent possible in the managed environment, but turns 17–20 have unresolved acceptance gates. Do not create a stable tag or claim production readiness until they are resolved. No stable release has been created.

## Finish locally, in this order

1. Update a clean clone on the intended Windows computer. Read AGENTS.md, WINDOWS.md and the current validation record. Review installed binary, library and font provenance and licences against DEPENDENCIES.md; retain evidence locally. Resolve actual compatibility failures, without overriding administrator restrictions or introducing paid/proprietary rendering dependencies.
2. Run the full local acceptance suite. All thirteen integration stages and required diagnostics must pass; inspect actual encoded fixture playback. Fix defects, commit only generic toolkit changes and rerun acceptance against the final source. A Linux or SVG-only pass is not equivalent to Windows acceptance.
3. Use the actual audio, matching SRT and source documents in a private pilot project. Follow PILOT.md and the educational-video skill. Obtain storyboard approval, then render, inspect, correct and re-render the complete narrated tutorial. Preserve original bytes. Follow PILOT-EVALUATION.md and obtain a real human assessment. Run evaluate_pilot.py on current evidence.
4. Execute the eight independent agent cases in SKILL-EVALUATION.md and record actual results. Review the dependency and binary/font licences, privacy, rights, documentation, unresolved issues and pilot refinement. Do not claim educational effectiveness from the technical tests.
5. Review the exact public source tree and its history for private material, secrets, rights and third-party notices. Commit any generic corrections and repeat affected checks. Prepare the final changelog and documented limitations; version the intended candidate in a clean commit before checking the release. Never add private pilots, raw audio, rendered media, generated files or local assessment reports.

## Evidence checker

Use a normal Git checkout and the local Python environment. The checker requires a clean working tree, an allowlist of public source paths and ordinary tracked file modes, the current Windows/pilot evidence, and a separate human release assessment. The allowlist is a limited safeguard, not a content or history scanner: review actual source contents and history manually, and revise the allowlist with a justified change if new public source paths are needed.

Copy docs/release-assessment.template.json to an ignored location such as output/release-assessment.json. Run:

```powershell
.\.venv\Scripts\python.exe release_check.py pilot-M2A --acceptance "output/local-acceptance/qa-.../report.json" --assessment "output/release-assessment.json" --format webm
```

Replace the example ID and report path. Use the actual selected output format. After prerequisite checks pass, the JSON output includes an evidence mapping bound to the exact Git commit/tree and current pilot evidence and assessment hashes. Copy this mapping to the private release assessment; record the actual reviewer/date, evidence for six release gates and evidence of all eight independent skill case results. Leave fields pending when evidence is unavailable. Re-run the checker. The acceptance toolkit fingerprint now includes the skill and release checker; older acceptance reports must be refreshed.

The checker returns not_ready (exit 1) until the evidence is consistent. A successful result is ready_for_manual_release_decision (exit 0), not independent authentication, a complete licence audit, proof of educational quality or automatic release approval. Human attestations and supporting records must be accurate and reviewed. Do not fabricate them.

## Publication

Only after a successful check and explicit maintainer approval, manually create the stable v1.0 tag/release on the exact reviewed commit. Include the verified changelog, installation requirements, licence notices and known limitations; publish source only by default. Keep pilot and acceptance artifacts private. If any source changes after the check, repeat the relevant validation and bind a new review to the new commit. No automatic tagging, pushing, packaging or uploading occurs in release_check.py. The release checker intentionally has no publication action.

## Current evidence

67 regression tests pass (43 JavaScript and 24 Python), including four new release-evidence tests. The SVG-only smoke test passes with 60 frames and preserved input bytes. The missing-evidence CLI correctly reports not_ready and exits 1. The managed local working copy is not a clean synced checkout; the clean-tree test uses a disposable Git fixture. The last browser acceptance run remains incomplete; Windows and the actual pilot are not verified. No complete licence audit or independent skill case execution is claimed. No new runtime dependency or stable release tag is introduced.
