# Changelog

## 1.0.0-rc.1 — 2027-01-01

First local candidate for testing. The private narrated tutorial and review records are excluded.

- Local, editable, deterministic SVG rendering with original audio and SRT preservation.
- Private project import, cue index and source integrity checks.
- Interactive timeline, cue-anchored events and local draft persistence.
- Shared design/motion system, 13 reusable patterns and a Catalan gallery.
- Repo-local educational-video skill and evaluation protocol.
- Temporal and visual QA, asset inventory and caption geometry hooks.
- Streaming MP4/WebM output, bounded optional frame cache and render manifests.
- Windows setup/acceptance tooling and private pilot preparation and evaluation.
- Evidence-bound release checker, explicit manual release decision and handoff.

### Known limits

- The archive requires separately supplied tools and fonts. The cached installation used an existing Windows host. It did not simulate a disconnected bare machine.
- Geometry and caption checks sample selected frames. Text transitions, speech alignment, image contrast and viewing conditions still need human review.
- Export a timeline draft and apply it explicitly to persist edits. Use trusted scene code only.
- An archive cannot supply the private acceptance records or Git history required for a release decision. A stable release requires separate authorization.

### 2027-01-01 — Source distribution audit

- Documented licence boundaries, example attribution, tool provenance, exceptions and exclusions for a source-only archive.
- Recorded Git as a test prerequisite and added hash-pinned installation instructions for CPython 3.12 on Windows x64. No runtime, browser, fonts or pilot files are bundled.

### 2027-01-01 — Windows acceptance

- Fixed Chromium audio seeking with HTTP byte ranges and preserved Unicode filenames in ffprobe JSON.
- Added local DejaVu Sans support and measured rendered fonts. Isolated gallery navigation from preview audio.
- Verified selective cache invalidation and restoration. All 43 JavaScript and 28 Python tests, both smoke tests and all 13 integration stages passed on Windows 11.

See docs/ROADMAP.md, docs/VALIDATION.md and docs/RELEASE.md for remaining gates.
