# Windows setup and local acceptance (turn 17)

Use a normal, authorized Windows installation. The setup and test code do not disable administrator restrictions, change execution policy, require a cloud service or install paid software. Windows itself is not part of this open-source toolkit. The PowerShell setup and all thirteen acceptance stages passed on one Windows 11 x64 installation.

## Prerequisites

- Python 3.10 or later (3.13 tested for Linux regression checks): https://www.python.org/downloads/windows/
- Node.js 22 or later, from a supported LTS line: https://nodejs.org/en/download/
- Git on PATH for the temporary repository used by the Python tests and for the release check. Verify with `git --version`. The latter also requires a real checkout.
- FFmpeg and ffprobe on PATH, from a suitable open-source build: https://ffmpeg.org/download.html. Both profiles require libx264, AAC, libvpx-vp9 and libopus encoders. The gallery and SVG-only fixtures require the optional librsvg decoder, which not all Windows builds include.
- Playwright's matching open-source Chromium build, installed by the setup script, or an approved existing Chromium executable specified via CHROMIUM_PATH. See https://playwright.dev/python/docs/browsers.
- The demo uses DejaVu Sans regular and bold. Install both locally or place `DejaVuSans.ttf`, `DejaVuSans-Bold.ttf` and their licence in the Git-ignored `studio/fonts/` directory. The stylesheet checks installed faces first. The acceptance test checks the actual glyph fonts in Chromium. A different approved design needs its corresponding font check. The independent librsvg path uses its own font discovery.

Install prerequisites using their official instructions, check publisher and integrity, and review installed binary and font licences. Do not select a proprietary codec build or assume a binary distribution is entirely open-source from its name. No administrator access is required by the repository scripts themselves.

## Reproduce the cached Windows test

This alternative to online setup uses CPython 3.12 x64 on Windows. The source archive includes no installation cache. Use an approved interpreter with venv and ensurepip. Provide Git, Node with npm.cmd, FFmpeg and ffprobe on PATH and the two DejaVu files with their licence as above. In a connected preparation environment, save these lines as `windows.lock` outside the source tree.

```text
greenlet==3.5.6 --hash=sha256:7ac4abb3877c43af320392c664774eef6fa2cc063c79a55fc02d844a3cbe7395
playwright==1.57.0 --hash=sha256:6caefb08ed2c6f29d33b8088d05d09376946e49a73be19271c8cd5384b82b14c
pyee==13.0.1 --hash=sha256:af2f8fede4171ef667dfded53f96e2ed0d6e6bd7ee3bb46437f77e3b57689228
typing_extensions==4.16.0 --hash=sha256:481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8
```

In that directory run `python -m pip download --only-binary=:all: --require-hashes -r windows.lock -d wheels` with a matching interpreter. With Playwright 1.57.0 installed, set `$env:PLAYWRIGHT_BROWSERS_PATH = "$PWD\browsers"` and run `python -m playwright install chromium`. Check the hashes of these private inputs against your reviewed manifest before reuse. Keep the approved cache in a sibling folder named `verified`. From the fresh source root in a new PowerShell session, with CHROMIUM_PATH unset, run each step and stop on error.

```powershell
$cache = (Resolve-Path ..\verified).Path
$env:PLAYWRIGHT_BROWSERS_PATH = "$cache\browsers"
$env:PIP_NO_INDEX = "1"
$env:npm_config_offline = "true"
python -m venv .venv
$py = ".\.venv\Scripts\python.exe"
& $py -m pip install --no-index --no-cache-dir --require-hashes --only-binary=:all: --find-links "$cache\wheels" -r "$cache\windows.lock"
& $py -m pip check
npm.cmd test
& $py local_integration.py
& $py smoke_test.py --svg-only
& $py smoke_test.py
```

The test used fresh user directories on the same host, with package indexes disabled and local loopback available. Network isolation at the OS level and installation on an empty machine remain untested. Refresh hashes and licences for any new version, platform or architecture. See [pip secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/).

## Install from PowerShell

Clone the repository or update an existing clean checkout. Use a Node distribution with `npm.cmd` for the smoke tests. For portable tools, prepend the Node and FFmpeg binary directories to the current session PATH. To store Chromium inside the checkout, set `$env:PLAYWRIGHT_BROWSERS_PATH = "$PWD\.venv\browsers"` in the repository root before setup and in each subsequent session. Run these commands from that root.

```powershell
.\setup-windows.ps1
.\.venv\Scripts\python.exe local_integration.py
```

The first command creates/reuses an isolated .venv, installs the pinned Python requirement and checks its dependencies, downloads Chromium unless a custom path is configured, then runs diagnostics. Internet is required for initial downloads; subsequent test runs are local. It does not install system prerequisites or modify PATH or system policy. Use -Python with an actual Python executable path if needed; -SkipBrowserDownload requires a previously installed browser. If organizational PowerShell policy prevents script execution, use these equivalent individual commands where permitted (do not override policy):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe local_integration.py
```

For a custom Chromium executable set $env:CHROMIUM_PATH to its full path before running the commands. Do not set it to a proprietary browser distribution for this project. The tool selects the bundled Chromium when no system executable is found. To run diagnostics alone:

```powershell
.\.venv\Scripts\python.exe local_integration.py --diagnostics-only
```

## Acceptance and evidence

The acceptance runner creates a uniquely named disposable project copied from the committed demo and generates its own six-second silent WAV. It does not use real training media. It runs JavaScript and Python regression tests, verifies loopback HTTP MIME types and preflight, prepares the gallery, attempts actual interactive browser checks (audio, scene navigation, captions, boundary/event editing, download), applies the exported draft and rejects stale edits, checks gallery filtering/playback, runs sampled visual review, renders MP4 and WebM, and checks reuse of all 60 frames on the second incremental render. A disposable edit changes one frame, then restoring the original should reuse all 60 again. Run on a machine that permits local browser navigation. Failure or blocked prerequisites produce an incomplete result and nonzero exit; the browser-launch diagnostic alone is not browser integration.

Each run writes output/local-acceptance/qa-<id>/report.json with stage results and failure details, plus any available screenshots, draft and review report; encoded fixture outputs, if produced, are under output/qa-<id>/. The temporary project is removed. The report is local and ignored by Git. Inspect the actual encoded video and review frames manually even when checks pass. The gallery preparation is required for full acceptance; if librsvg is missing, record that failure rather than treating the gallery as passed. Check for skipped unit tests. The resource test reads Windows font directories on Windows and uses Fontconfig on Linux. If the directories are inaccessible, cache validation requires a session authorized to read them. Do not disable the fingerprint check.

## Current evidence

The 2027-01-01 Windows run passed all 9 diagnostics and 13 stages. See [VALIDATION.md](VALIDATION.md) for the tested versions, fixed issues and known limits. Keep reports, font files, generated assets, browser installations and all pilot material private. Rerun acceptance on the exact candidate before release.
