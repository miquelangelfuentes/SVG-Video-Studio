# Licence policy and source distribution audit

| Tool | Upstream licence (verify installed distribution) | Role |
| --- | --- | --- |
| Python | PSF | server, CLI |
| Node.js | MIT + third-party notices | built-in unit test runner, no npm dependencies |
| Playwright Python 1.57.0 | Apache-2.0 | browser capture |
| Chromium | BSD-style + numerous third-party notices | local browser |
| FFmpeg | LGPL-2.1-or-later / GPL depending on build | encoding/probing |
| x264 | GPL or commercial; use GPL build | H.264 |
| DejaVu Sans | font-specific permissive licences | optional installed font |

The application uses plain browser JS and Python's standard-library HTTP server. No npm application dependencies, fonts or third-party binaries are shipped. No paid service is required for rendering. Hardware, electricity and Codex access are separate.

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

## Turn 20 — source-only distribution decision on Windows

Distribute only reviewed repository source, documentation, tests, original examples and templates, subject to the [release review](RELEASE.md). Keep [GPL-3.0-only](../LICENSE) for software and [CC BY 4.0](../CONTENT-LICENSE.md) for original example content. Include both files. The npm package is private. No vendored runtime or third-party media belongs in this archive. Exclude Git metadata, virtual environments, caches, installed fonts, browser profiles, pilot projects, assessments, render outputs and the separate private editable archive.

The following checks apply to one development machine. The private evidence includes file hashes, a notice index, provenance references, a loaded-module sample and the archive manifest. Counts below describe observations rather than distinct licences. A notice can cover multiple platforms or several alternatives.

| External prerequisite | Actual check and decision |
| --- | --- |
| Python 3.12.16 and pip 26.3 | Inspected the local [PSF terms](https://www.python.org/psf/license/) and package notices. The Windows interpreter comes from the host environment. Its provenance as a PSF binary is unverified. Installed pip matches the local bootstrap. Compared with PyPI, the bootstrap changes the certificate trust context in index_command.py and regenerates RECORD. Retain the host policy. Exclude both from distribution. |
| Playwright 1.57.0, pyee 13.0.1, greenlet 3.5.6 and typing_extensions 4.16.0 | Apache-2.0, MIT, MIT AND PSF-2.0 and PSF-2.0 respectively. PyPI SHA-256 matched all four wheels and 521 payloads matched the installation, excluding regenerated RECORD files. Indexed 45 driver notices and 43 embedded Node sections. See [Windows pins](WINDOWS.md). |
| Chromium 143.0.7499.4 and headless shell 1200 | A second Playwright download matched 609 files including auxiliary FFmpeg 1011 and winldd 1007. Excluded generated links and a debug log. Reviewed 560 credit entries and 245 shell sections. The empty ONNX entry was traced through [Chromium](https://github.com/chromium/chromium/blob/143.0.7499.4/third_party/onnxruntime_headers/README.chromium) to the [MIT notice](https://github.com/microsoft/onnxruntime/blob/be835efc56aca19b8e810538ec93c8e150e0fc61/LICENSE). Platform-specific terms, custom FFT conditions and bundled libraries prevent a blanket redistribution finding. |
| Node 24.24.0, npm 11.21.3, Git for Windows 2.55.0.windows.3 | Node archive matched [upstream SHA-256](https://nodejs.org/dist/v24.24.0/SHASUMS256.txt) and 1,995 installed files. Reviewed MIT and 44 underlying notice sections and indexed 145 npm/Corepack manifests. qrcode-terminal supplies Apache 2.0 text. Four manifests lacked a standalone notice, with declarations checked against registry packages. Git is an external test and release tool. |
| FFmpeg and ffprobe n8.1.4-54-gc9f829d653-20261231 | Matched [asset 978335119](https://api.github.com/repositories/292087234/releases/assets/978335119) and 44 installed files. GPL-3.0-or-later per executable. Tested libx264/AAC and libvpx-vp9/libopus. The SVG fixture uses librsvg. No binary, corresponding-source bundle or patent clearance is offered. Review [FFmpeg terms](https://ffmpeg.org/legal.html) before changing scope. |
| Fonts | DejaVu Sans regular, bold and the accompanying licence matched [2.37](https://github.com/dejavu-fonts/dejavu-fonts/releases/tag/version_2_37). The private Inter variable font and OFL 1.1 notice matched [Google Fonts](https://github.com/google/fonts/tree/main/ofl/inter) blobs. Neither font is shipped. |
| Native modules | A sample of six local processes yielded 128 distinct module paths, including 104 under Windows and one external graphics hook. Location and SHA-256 describe observations only. Windows, drivers, injected modules and statically linked components are outside the archive. |

The strongest reproducibility result is a fresh extraction using checked local inputs and no package index. See [procedure and limits](WINDOWS.md). Binary repackaging remains out of scope. It would require a new component-level audit of the actual bundle, licence texts and notices, applicable corresponding sources and build material, font conditions and codec rights. A clean file scan cannot establish authorship, permissions or consent to publish Git contact metadata.
