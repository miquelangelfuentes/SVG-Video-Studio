# Changelog

## Unreleased — v1.0 preparation

Development snapshot. The Windows fixture passed and the narrated pilot was rendered and revised. Human assessment and the release decision remain open.

- Local, editable, deterministic SVG rendering with original audio and SRT preservation.
- Private project import, cue index and source integrity checks.
- Interactive timeline, cue-anchored events and local draft persistence.
- Shared design/motion system, 13 reusable patterns and a Catalan gallery.
- Repo-local educational-video skill and evaluation protocol.
- Temporal and visual QA, asset inventory and caption geometry hooks.
- Streaming MP4/WebM output, bounded optional frame cache and render manifests.
- Windows setup/acceptance tooling and private pilot preparation and evaluation.
- Evidence-bound release checker, explicit manual release decision and handoff.

### 2027-01-01 — Source distribution audit

- Documented licence boundaries, example attribution, tool provenance, exceptions and exclusions for a source-only archive.
- Recorded Git as a test prerequisite and added hash-pinned installation instructions for CPython 3.12 on Windows x64. No runtime, browser, fonts or pilot files are bundled.

### 2027-01-01 — Windows acceptance

- Fixed Chromium audio seeking with HTTP byte ranges and preserved Unicode filenames in ffprobe JSON.
- Added local DejaVu Sans support and measured rendered fonts. Isolated gallery navigation from preview audio.
- Verified selective cache invalidation and restoration. All 43 JavaScript and 28 Python tests, both smoke tests and all 13 integration stages passed on Windows 11.

See docs/ROADMAP.md, docs/VALIDATION.md and docs/RELEASE.md for remaining gates.
