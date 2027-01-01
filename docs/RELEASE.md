# Turn 20 — stable release preparation

Version 1.0.0 is a source-only build. Keep the Git commit, tree, archive checksum and review record together. The version in the source files does not establish that the package has been published.

Use the reviewed release branch. Compare its merge base to the live remote immediately before any authorized push. Check the author and committer fields and the contents of every outgoing commit. Never substitute a different development branch or force a non-fast-forward update. A source ZIP omits the Git history but retains the commit identifier in its comment.

Changing package.json also changes the toolkit and render fingerprints. Even a version-only change requires fresh Windows acceptance and private pilot evidence. Keep earlier reports and outputs separate, and check the new version before any release decision.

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

The Windows development evidence covers nine diagnostics, 13 stages, 73 regression tests and both smoke tests. The narrated pilot and eight independent cases have run. The [distribution audit](DEPENDENCIES.md) applies to source only. The local evidence includes a separate review of reachable history. Git authorship can expose contact details even if source files are clean. Confirm that disclosure before any push. Keep private assessments and inventories outside the public tree.

From a clean checkout, compare the proposed archive with the reviewed commit using `git archive --format=zip -o output/source.zip HEAD` and `git ls-tree -r HEAD`. Check every member against its Git blob, review the file list and both licence files, and retain SHA-256 digests. Never package the working directory. Recheck [validation](VALIDATION.md), pilot sign-off, rights, final versioned commit and manual approval before any stable release.
