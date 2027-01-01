# Licence policy and preliminary inventory

| Tool | Upstream licence (verify installed distribution) | Role |
| --- | --- | --- |
| Python | PSF | server, CLI |
| Node.js | MIT + third-party notices | built-in unit test runner, no npm dependencies |
| Playwright Python 1.57.0 | Apache-2.0 | browser capture |
| Chromium | BSD-style + numerous third-party notices | local browser |
| FFmpeg | LGPL-2.1-or-later / GPL depending on build | encoding/probing |
| x264 | GPL or commercial; use GPL build | H.264 |
| DejaVu Sans | font-specific permissive licences | optional installed font |

No dependency on Anime.js, Vite, Remotion, GSAP or HyperFrames in this initial scaffold. Plain browser JS and Python's standard-library HTTP server replace the first two to reduce setup and dependencies. No fonts or third-party binaries are redistributed. Code licensed GPL-3.0-only; original sample text/graphics CC BY 4.0 (see CONTENT-LICENSE.md). Do not assume open source software implies every codec, binary distribution, bundled component, model or asset is unencumbered. H.264/AAC compatibility does not eliminate potential patent considerations in all jurisdictions. Consider WebM/VP9/Opus export for open-format preference. Full transitive/binary licence inventory, SBOM, version locks and offline install cache remain pending. Verify licences and integrity before production/distribution. No paid service or additional software fee is planned; hardware, electricity and Codex access are separate.

Optional independent test: FFmpeg with `librsvg` decoder (librsvg is LGPL-2.1-or-later; verify the installed build). No additional package is installed by the test. This is not a required production dependency and does not replace the browser pipeline.

## Turn 16: installed dependency inventory

Run `python reproducibility.py` locally for a JSON record of Python dependency metadata and versions, Node, Chromium CLI, and FFmpeg/ffprobe build information. The installed Python dependency chain was inspected on the Linux development environment:

| Distribution | Observed version | Declared licence |
| --- | --- | --- |
| playwright | 1.57.0 | Apache-2.0 |
| pyee | 13.0.1 | MIT |
| greenlet | 3.5.1 | MIT AND PSF-2.0 |
| typing-extensions | 4.16.0 | PSF-2.0 |

Playwright declares pyee and greenlet; pyee requires typing-extensions. Optional development extras are not required by the toolkit. These are observed installed versions, not a fully locked or independently verified package distribution. No new Python or npm packages were added. The installed FFmpeg 7.1.5 Debian build reports GPL-2.0-or-later and includes libx264, libvpx-vp9, libopus and librsvg. Chromium CLI reports 144.0.7559.96. Node 22.16.0 is used for testing. DejaVu Sans is present.

WebM export uses VP9 (libvpx, BSD-style) and Opus (libopus, BSD-3-Clause). See https://www.webmproject.org/about/faq/ and https://opus-codec.org/license/ for licence/patent grant scope. FFmpeg licensing depends on the actual build: https://www.ffmpeg.org/legal.html. MP4 remains available for compatibility; neither selecting WebM nor inspecting package metadata certifies freedom from all patent or redistribution obligations.

Still open: complete Chromium bundled notices, operating-system shared-library and font inventory, wheel/binary integrity and licences on Windows, dependency lock/hashes and offline installation bundle. No binary or font redistribution is introduced. This is a partial audit of the actual local environment, not a complete SBOM or certification that every installed component is open source. Do not redistribute proprietary or nonfree builds. Codex access is separate from the free local runtime.

## Turn 20 preparation on Windows

The proposed distribution contains source and documentation. Keep the environment, browser profiles, binaries, fonts, private pilots and generated evidence outside Git. The local diagnostic inventory and a separate private file inventory cover the following installation.

| Component | Evidence checked locally | Remaining review |
| --- | --- | --- |
| Python 3.12.16 and pip 26.3 | Runtime, launcher, local licence file, selected DLLs, package metadata and RECORD digests | Interpreter provenance, system libraries and upstream package hashes |
| Playwright 1.57.0, pyee 13.0.1, greenlet 3.5.6, typing_extensions 4.16.0 | Dependency consistency, licence files, driver and third-party notices. 527 hashed entries matched for the four packages | Verify original wheels and bundled driver dependencies independently |
| Chromium and headless shell 143.0.7499.4, revision 1200 | Hashed browser files, found LICENSE.headless_shell and the separate browser tool FFmpeg notice | Review browser credits, bundled components and platform libraries individually |
| Node 24.24.0 and npm 11.21.3 | 1,995 archive members match installed files. Inspected 145 package manifests with name and version. The qrcode-terminal manifest lacks a licence field and its directory includes Apache 2.0 text | Check bundled and vendored components against upstream notices |
| FFmpeg and ffprobe n8.1.4-54-gc9f829d653-20261231 | 44 archive members match installed files. The executable reports GPL version 3 or later and enables GPL, libx264, libvpx, libopus and librsvg | Review the build, codec obligations, sources and notices before considering any binary bundle |
| DejaVu Sans 2.37 and private pilot Inter | Both DejaVu faces and licence match the archive. Inter has a local OFL 1.1 notice | Verify font origin and permitted uses for each deliverable |

Archive comparisons and RECORD checks establish consistency with local reference data. They cannot authenticate the original downloads. Before an offline installation claim, pin and verify the external inputs, retain notices, test installation on a clean Windows profile without network access and repeat acceptance. Keep the separate release assessment private.
