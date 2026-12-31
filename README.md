# SVG Video Studio

An independent, local-first toolkit for producing narrated educational videos from editable SVG scenes, existing audio and SRT subtitles. No paid rendering service, AI API, Remotion or GSAP. Code: GPL-3.0-only. Original educational content can use CC BY 4.0; check each asset's rights before publishing.

## Quick start

Install Python 3.10+ (3.13 tested for non-browser checks), Node.js 22+ for tests, FFmpeg/ffprobe with libx264, and an open-source Chromium build. Use a virtual environment and install the pinned Playwright package. If no system Chromium is available, `python -m playwright install chromium` downloads a compatible browser. `CHROMIUM_PATH` can point to an existing Chromium executable. On Windows, use PowerShell and set `$env:CHROMIUM_PATH` if needed. Install DejaVu Sans or choose an approved open font; pin its version for production. Installation needs internet; rendering is local.

```sh
python -m pip install -r requirements.txt
npm test
python studio_tool.py demo
python studio_tool.py preview
```

Open the printed localhost address. The demo has six seconds of **silent test audio**, not a teaching narration. The player has audio controls, a timeline, scene selection, speed, frame stepping and an optional subtitle overlay. Stop the server with Ctrl+C. Only run trusted local project code.

```sh
python studio_tool.py review demo --width 640 --height 360
python studio_tool.py render demo --width 640 --height 360 --fps 10
```

The production default is 1920×1080 at the project's frame rate (30 fps in the template). The review writes PNGs into `projects/demo/review/`. The render produces MP4 and an unchanged SRT sidecar in `output/demo/`. Audio is encoded as AAC in the output, not changed in the source. The encoded frame duration is rounded up to a frame boundary. No hosted services are called by the renderer. The current review is sampled, not a proof of layout correctness.

## Your first tutorial

Copy `projects/template` to `projects/<id>`. Add your existing audio to `input/`, copy your original SRT, and edit `project.json` with the actual audio filename, duration (from ffprobe), frame rate and scene boundaries. Use the storyboard process before authoring `scenes.js`. The preview URL accepts `?project=<id>`. Keep audio and private inputs out of Git by default; the sample SRT is fictional. Real subtitles may be private too: review before committing, or store them in `input/` and update the manifest path.

Read [AGENTS.md](AGENTS.md), [workflow](docs/WORKFLOW.md), [design](docs/DESIGN.md), [motion](docs/MOTION.md), [portfolio](docs/PORTFOLIO.md), [research](docs/RESEARCH.md), [licences](docs/DEPENDENCIES.md) and [roadmap](docs/ROADMAP.md).

## Status

v0.1 scaffold. Unit tests and an independent FFmpeg encoding smoke test passed. The managed browser in the authoring environment blocked local navigation; browser preview, sampled screenshots, and integrated rendering require verification on a normal local installation. No real training audio or subtitles were supplied. See [validation](docs/VALIDATION.md).

## Local integration smoke test

Run `python smoke_test.py` to test the six-second demo with Chromium, encoding, decoded frame checks and input/subtitle hashes. For a separate SVG-only check, run `python smoke_test.py --svg-only` (requires an FFmpeg build with the `librsvg` decoder; see `ffmpeg -decoders`). This produces `output/demo/svg-smoke.mp4`, not a production browser render. Neither command uses hosted services. The SVG-only test has passed; the browser test remains blocked in the managed environment.

## Import your existing audio and SRT

```sh
python import_project.py create M2A path/to/narration.wav path/to/subtitles.srt
python import_project.py verify M2A
python -m unittest discover -s tests -p 'test_*.py'
```

The importer probes the original audio, validates UTF-8 SRT timing (up to 1 ms end tolerance), reports overlapping cues, copies bytes unchanged to ignored `projects/M2A/input/`, records SHA-256 hashes, and creates a project manifest and placeholder scene. Existing projects are never overwritten. Start the preview server and open `/studio/index.html?project=M2A`. Replace the placeholder after storyboarding; rendering rejects it. Review/render recheck recorded input integrity. WAV, MP3, M4A, AAC, OGG, Opus, FLAC and WebM extensions are accepted for probing; browser playback support varies by codec and build and must be tested. Non-UTF-8 and non-SRT subtitle files are not supported yet. Review all project metadata before committing to this public repository; no narration or SRT is published by the importer.

## Visual timeline (turn 4)

The preview now includes scene blocks, locked subtitle cues with separate overlap lanes, a locked audio-duration track, a playhead and zoom from 1× to 8×. Click a block to seek to its start or click an empty track position. Edit a shared scene boundary numerically and apply; the adjacent scenes remain contiguous and must each retain at least one frame of duration. Reset discards draft edits. Export downloads a timeline draft; apply it locally using the command below. The original audio/SRT are never written. The audio track is a duration bar, not a waveform. Adding/deleting scenes, one-click browser persistence and integrated browser validation are pending.

## Animation events and local persistence (turn 5)

Scene modules may export `eventTargets`, mapping scene IDs to supported animation targets. The process and comparison components support `reveal-0`, `reveal-1` (and `reveal-2` for the process). The optional third renderer argument is an animation context; use `ctx.progress(target, fallbackStart, fallbackDuration)` for deterministic, seekable progress. Targets without an event retain their default timing.

Edit an event in the timeline using an absolute timestamp or the start/end of an original subtitle cue plus an offset. Specify its duration. Only one event per target per scene is supported at present; events must fit within that scene. Subtitle cue references are zero-based positions in the SRT, not its printed sequence numbers.

Export the timeline draft and apply it from the repository root:

```sh
node apply-timeline.js M2A path/to/timeline-draft.json
```

The local CLI rejects stale drafts, changed locked metadata and invalid events, checks source hashes (including the import integrity record if present), and atomically replaces only the project manifest. A lock prevents concurrent CLI saves. It does not expose a server write endpoint. Reload the browser to see persisted changes. Only trusted local scene modules should be used. Actual browser interactions and Windows-specific persistence are still unverified.

## Visual design (turn 6)

The provisional visual system is implemented in `studio/design.js`, with a shared palette, type scale, spacing, safe-area coordinates, grid layout and contrast helper. Starter components now use these tokens, support explicit two-line labels and preserve alignment. Read `docs/DESIGN.md`. The static palette tests and SVG-only rendering pass; actual text metrics, long captions and browser playback still require review. The design has not yet been approved for a particular training series.

## Motion design (turn 7)

`studio/motion.js` provides deterministic, event-aware progress, four easing curves, timing tokens, reveal, translation/scaling, straight-line tracing, local crossfade and emphasis. See `docs/MOTION.md` for usage and the reproducible SVG-only motion fixture. Browser rendering and real narration integration remain open.

## Expanded portfolio (turn 8)

`studio/process-patterns.js` adds a numbered sequence with details, an aligned comparison matrix and an input-operation-output transformation. See `docs/PORTFOLIO.md` for parameter and event target conventions and the reproducible 18-second sample. All six current components remain editable SVG.

## Concept and data portfolio (turn 9)

`studio/concept-patterns.js` adds hierarchy, binary decision, labelled relationships and a fixed zero-based bar chart with explicit units and source. Ten reusable SVG patterns are now available. See `docs/PORTFOLIO.md` for parameters, event targets, limitations and the reproducible 24-second example.

## Guided demonstrations (turn 10)

`studio/guided-patterns.js` adds screenshot context/detail, guided highlights and document excerpt emphasis. Images are local reviewed PNG derivatives with SHA-256, source and permission records. Cropping is not redaction: the complete PNG is embedded, so remove private pixels and metadata before import. See `docs/PORTFOLIO.md` for the parameter conventions, reproduction commands and remaining limitations. The portfolio now contains thirteen patterns.

## Animated component gallery (turn 11)

Prepare the gallery's project-owned raster sample and machine-readable registry (requires the optional FFmpeg librsvg decoder):

```sh
node tests/prepare-gallery.js
python studio_tool.py preview
```

Open `http://127.0.0.1:8000/studio/gallery.html` or follow the gallery link in the studio. The Catalan gallery offers category filtering, selection, play/pause, restart and seeking for thirteen six-second examples, with educational uses, parameters, module/function names, limitations and sample target IDs. No autoplay, no network services. The generated registry JSON and PNG are local ignored files; regenerate after changes. The registry source is `studio/registry.js`. For an independent video of all examples:

```sh
node tests/prepare-gallery.js output/gallery-frames
ffmpeg -framerate 10 -i output/gallery-frames/%03d.svg -c:v libx264 -pix_fmt yuv420p output/gallery-demo.mp4
```

Browser interactions remain unverified. The gallery is a local reference, not a component editor or a published website.

## Codex educational-video skill (turn 12)

Use the repo-local `$educational-video` skill when producing or revising tutorials. It follows the existing audio/SRT, source register, conceptual storyboard, component registry, cue anchors and evidence-based review. See `docs/RESEARCH.md` and `docs/SKILL-EVALUATION.md`; the latter defines manual local test cases, not completed agent evaluations. The source and review templates are in `projects/template/` (copy them explicitly into an imported project when needed). No API evaluator is required.

## Visual QA (turn 13)

The local review command now produces `projects/<id>/review/visual-qa.json`, with sampled canvas and safe-area bounds, text-box overlap warnings, declared alignment and opaque contrast checks. Read `docs/VISUAL-QA.md` for author annotations, exceptions and coverage limitations. Unknown backgrounds and blocked checks are not passes. Actual browser metrics remain unverified in the managed environment; the SVG-only smoke test does not execute this collector.

## Temporal QA (turn 14)

Run `python studio_tool.py preflight <id>` before reviewing to check scene coverage, subtitle/event timing and declared local asset hashes. Review now samples frame indices around critical boundaries and includes caption-box checks in its JSON report. Register approved PNG derivatives in `input/assets.json`; see `docs/VISUAL-QA.md`. Actual browser caption geometry remains unverified. No new dependencies.

## Streaming and incremental rendering (turn 15)

Rendering now streams PNG frames directly into FFmpeg. Add `--incremental --cache-mib 512` to reuse identical SVG frames from a private bounded cache; progress reports submitted frames and reuse/capture counts. The complete MP4 is still encoded on every run. See `docs/RENDERING.md` for the pure-renderer contract, invalidation, cache cleanup and limitations. The SVG-only fixture and streaming tests pass; the integrated browser path remains unverified.

## Open-format export and render provenance (turn 16)

Use `python studio_tool.py render <id> --format webm` for VP9/Opus; MP4 remains default. WebM outputs use a separate `output/<id>/webm/` folder. Both preserve the original SRT sidecar and validate decoded frame counts. Successful renders write `render-manifest.json` with source/output hashes and environment metadata. Run `python reproducibility.py` for local dependency metadata. See `docs/DEPENDENCIES.md` and `docs/RENDERING.md` for audit scope and limitations; no full binary licence certification or browser integration pass is claimed.

## Windows setup and local acceptance (turn 17)

See [Windows setup](docs/WINDOWS.md). With Python, Node and FFmpeg/ffprobe available, run `setup-windows.ps1` in PowerShell, then `.venv\Scripts\python.exe local_integration.py`. Diagnostics and acceptance are separate; the runner uses a disposable silent demo and writes a local JSON report. Linux regression tests pass, but Chromium navigation is blocked in the managed environment. Windows acceptance and the real tutorial pilot remain pending.

## Private tutorial pilot (turn 18 preparation)

See [pilot handoff](docs/PILOT.md). `python prepare_pilot.py create pilot-M2A <audio> <subtitles> --source <document>` initializes an entirely Git-ignored pilot directory with byte-preserved originals, a private cue index, source hashes and planning/review templates. Run `python prepare_pilot.py verify pilot-M2A` to verify the imported inputs and source copies. This is preparation, not storyboard approval or a finished video. Complete the local Windows acceptance gate, use the actual supplied materials and obtain storyboard approval before full pilot production.

## Pilot evaluation (turn 19 preparation)

Use `evaluate_pilot.py` and [pilot evaluation](docs/PILOT-EVALUATION.md) to check Windows acceptance, current render and visual review hashes, original inputs and a human assessment. The blank assessment template is in `projects/template/pilot-assessment.json`; never populate approval fields without actual review. The evidence checker does not certify educational effectiveness or production readiness. Real pilot and Windows validation remain open.

## Stable release preparation (turn 20)

All planned development areas have been addressed, but actual Windows acceptance, real pilot production/evaluation, independent skill cases and the remaining licence review are outstanding. This is not a stable v1.0 release. See [release procedure](docs/RELEASE.md) and [changelog](CHANGELOG.md). `release_check.py` checks the current source tree, pilot and human release evidence; it never creates tags or publishes files. Complete the remaining gates on the target machine before a manual release decision.
