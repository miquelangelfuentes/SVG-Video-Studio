# Validation record — v0.1

Authoring environment: Linux, Node 22.16.0, Python 3.13, Playwright 1.57.0, system Chromium, FFmpeg. `npm test`: three tests pass (scene boundaries, SRT timing preservation, deterministic SVG generation). Python compilation passed. FFmpeg independent smoke test: six-second 640×360 H.264 video plus AAC audio, verified with ffprobe. This was a black test frame, not an SVG tutorial render.

Blocked: Playwright navigation to localhost returned `net::ERR_BLOCKED_BY_ADMINISTRATOR`. Integrated review and rendering could not run. Preview behavior, browser layout, synchronization with real speech, and cross-platform behavior are unverified. No actual user audio or subtitles were provided. QA currently samples text bounds and repeated frames, not all-frame collisions or contrast. A normal local browser test is required before production.
