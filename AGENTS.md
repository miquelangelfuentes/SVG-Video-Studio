# Repository instructions

- Preserve supplied narration and SRT bytes. Read actual audio duration using ffprobe; flag timing mismatches, never silently stretch or rewrite input.
- Use the repo-local `$educational-video` skill (`.agents/skills/educational-video/SKILL.md`) when producing or revising a tutorial; do not force it for engine-only maintenance. Keep scenes organized by meaning, not by subtitle count. Respect approved sources and terminology; do not invent facts, screenshots, or citations.
- Use native editable SVG/JS and local assets. No generated illustrations unless requested; no remote dependencies at runtime, proprietary framework, paid API, telemetry, or cloud render. Audit licences before introducing any dependency.
- Each scene is a deterministic function of scene-local seconds, with a fixed 1920×1080 coordinate system. Never use wall-clock time, unseeded randomness, CSS autoplay or network-dependent content. Escape data interpolated into SVG. Restrict source to trusted local code.
- Do not commit raw recordings, private assets, rendered output or secrets. Check actual publication rights; keep an asset register. Never silently publish user media.
- For runtime changes run `npm test`, Python import regressions and compilation; for video production also run `python studio_tool.py review <id>` and a draft render before the full render. Docs-only changes need appropriate document/link checks. Inspect the video, not only code or screenshots. Document skipped checks and reasons in the review log. Do not claim a browser or render check passed without running it.
- Keep changes small, reproducible and documented. Update docs/ROADMAP.md and project review after each milestone.

- Prefer `python import_project.py create <id> <audio> <srt>` and `python import_project.py verify <id>` for new projects. Keep the integrity record and original inputs private; replace the placeholder only after storyboarding. Run `python -m unittest discover -s tests -p 'test_*.py'` for import regression tests.

- Declare animation targets in `eventTargets` and use the third renderer argument's `progress` method; keep cue references zero-based and respect original subtitle timing. Apply exported timeline drafts with `node apply-timeline.js <id> <draft-file>`; never overwrite audio or subtitles. Test event timing and stale-draft rejection.

- Use the shared visual tokens in `studio/design.js` and follow `docs/DESIGN.md`. Check planned geometry and opaque colour-pair contrast, and inspect actual text bounds, animation states and subtitles; do not claim those are validated from token tests alone. Use explicit line breaks for long labels or redesign the layout. Keep series-specific identity provisional until approved.

- Prefer shared deterministic primitives in `studio/motion.js` and follow `docs/MOTION.md`. Use cue-aware progress for declared targets, keep connectors attached to moving objects, avoid decorative loops and check intermediate states as well as endpoints.

- For captures, use authentic approved local PNG derivatives, record source/version and rights, permanently redact private pixels and metadata before embedding, and verify hashes. A crop or overlay is not redaction. Do not set human approval flags without review. Keep user images and metadata private unless explicitly approved for publication. Quote excerpts faithfully and identify their source.

- Consult `studio/registry.js` and `docs/PORTFOLIO.md` when selecting a visual pattern; keep detailed production steps in the skill and workflow references. Treat example parameters and targets as sample-specific, not an exhaustive schema. Do not copy fictional data or fallback timings into a real tutorial. Regenerate the local gallery with `node tests/prepare-gallery.js`; keep generated files ignored.

- Follow `docs/VISUAL-QA.md`: inspect the JSON report and rendered samples. Declare backgrounds and alignment only when justified; document any intentional overlap or safe-area exception. Never treat unverified contrast, warnings, or a blocked browser as a pass.

- Run `python studio_tool.py preflight <id>` before visual review; resolve invalid timing and changed/unregistered assets. Keep `input/assets.json` private by default, with human-reviewed records. Use the sampled caption report as evidence only for measured content, and inspect semantic speech alignment and real overlays manually.

- Follow `docs/RENDERING.md`. Use incremental rendering only for pure SVG scenes, not external style changes or mutable browser state. Never treat frame cache hits as visual QA. Preserve input hashes, inspect encoded output, and report browser/cache testing scope accurately.

- Prefer WebM when an open-format output is suitable; retain MP4 compatibility. Check actual encoded streams and input/output hashes, keep render manifests private by default, and distinguish installed licence metadata from a complete dependency audit.

- Follow `docs/WINDOWS.md` for local setup and acceptance. Run `local_integration.py` on a permitted target installation; preserve its per-stage results and inspect the actual encoded fixture. Do not bypass browser policy, misrepresent a Linux run as Windows validation, or proceed to a stable release without resolving the browser and real-pilot gates.

- For a real private pilot follow `docs/PILOT.md` and `prepare_pilot.py`; keep `projects/pilot-*/` ignored, including editable scene content, and never force-add it. Verify source hashes and cue index before and after production. Record actual Windows acceptance and storyboard approval before claiming pilot completion. No silent fixture counts as a narrated pilot.

- Follow `docs/PILOT-EVALUATION.md` when evaluating a real pilot. Require current acceptance/render/review evidence and a human-authored assessment; do not fabricate approvals or substitute synthetic fixtures for actual pilot playback. Keep assessment files private and distinguish consistent evidence from a stable release decision.

- Follow `docs/RELEASE.md` for the stable release. Do not create v1.0 until the current `release_check.py` result and real supporting evidence have been reviewed and the maintainer explicitly authorizes publication. The path allowlist is not a content/privacy scan. No automatic release action; keep all assessment reports private.
