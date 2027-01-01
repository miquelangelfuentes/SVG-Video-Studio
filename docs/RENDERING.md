# Streaming and incremental rendering (turn 15)

The default local renderer streams each PNG screenshot directly into FFmpeg. It no longer stores a full directory of temporary frame images. The encoded MP4, subtitle copy, probe metadata and render statistics are staged in a temporary directory on the output filesystem, then replaced individually after successful encoding, stream/duration checks and source hash verification. The original audio and SRT are not edited. Individual replacements are atomic, not a transactional multi-file publication.

## Commands

```sh
python studio_tool.py render M2A --width 1920 --height 1080
python studio_tool.py render M2A --width 1920 --height 1080 --incremental --cache-mib 512
```

The optional incremental mode keys cached PNG frames by exact serialized SVG markup and a scope fingerprint of the viewport, operating system, browser version, shared studio files, local project resources and discovered font files. Project manifest and scenes.js are evaluated via their resulting SVG rather than globally invalidating every frame. This assumes trusted pure scene renderers: all visible state must be in the SVG, no mutable external styles or runtime side effects, no wall-clock animations, no external resources. If that contract is not met, use the default uncached mode. Changes to other project source files/assets, fonts or the viewport invalidate the cache broadly. Fontconfig is used on Linux; Windows uses system and per-user font directories. Local studio font files also enter the scope. If fingerprinting fails, caching is disabled. Browser upgrades and platform changes invalidate the scope. Browser flags, drivers and unusual font configuration may affect rendering; clear the cache if uncertain. No claim of universal pixel equivalence across machines.

Frames are still evaluated at every output time and the complete MP4 is re-encoded. Reuse avoids expensive screenshot capture, not all computation. Different scene markup triggers capture of the changed frames while identical frames can be reused even within a first run. Cache entries are SHA-256 checked, dimension checked, and evicted in least-recently-used order under the requested limit for recognized PNG entries. New entries from failed capture/encode runs are discarded. The cache is private in ignored output/<id>/frame-cache; deleting it when no render is running forces recapture. If a render is forcibly terminated, inspect the cache and remove its .lock only after confirming no process is active. The cache cap excludes final video, temporary encoded files and unrecognized leftovers; it is not a bound on total disk or RAM. Avoid concurrent renders to the same output project.

Frame progress reports total frames, percentage, reused frames and captured frames, at one-second-of-video intervals. Rendering and encoding happen concurrently; the progress is capture/stream submission progress, not the percentage of final muxing completed. render-stats.json records successful run counts and resolution/FPS. The original audio is encoded into AAC for the MP4; original input bytes and SRT sidecar are verified.

## Validation scope

A browser-independent test streamed actual PNG rasterizations of the existing six-second SVG demo through the new encoder/cache. First run: 25 captures, 35 reused frames. Second run: zero captures, 60 reused. Both encoded 60 frames at 640×360 and 10 fps; decoded video frame hashes were identical and original audio/SRT hashes unchanged. This establishes reuse for the SVG-only fixture, not a measured browser performance speedup. Synthetic regression cases check selective invalidation, resource fingerprinting, cache size, corruption, failed-run cleanup and real FFmpeg encoding. The Windows Chromium run captured 25 and reused 35 frames, then reused 60. A one-frame edit caused one new capture and restoring the scene reused all 60.

## Turn 16: output formats and reproducibility

```sh
python studio_tool.py render M2A --format webm --width 1920 --height 1080
python reproducibility.py
```

MP4 remains the default (H.264/AAC). WebM uses VP9, CRF 30, and Opus at 96 kb/s; outputs and cache are stored under output/<id>/webm/ so they do not overwrite existing MP4 outputs. Both formats retain a byte-identical SRT sidecar; no embedded captions are added. ffprobe counts decoded frames and verifies codec, resolution, rate and duration (WebM can include small audio padding). Render manifests record format, resolution, rate, count, actual browser version, source and output SHA-256 hashes, and tool/dependency metadata. Source trees are fingerprinted before and after the render; a detected change aborts output publication. Reports remain private in ignored output directories. This is provenance evidence, not a guarantee of byte-identical outputs across platforms; font and OS configuration, external trusted code, and all transitive binary versions are not completely captured.

Both export profiles were tested through the same streaming encoder using the six-second SVG-only demo: MP4 60 decoded frames, 6.000 s; WebM 60 decoded frames, 6.008 s. Original project inputs unchanged. Windows browser exports and manifest checks passed with the silent fixture. See [VALIDATION.md](VALIDATION.md).
