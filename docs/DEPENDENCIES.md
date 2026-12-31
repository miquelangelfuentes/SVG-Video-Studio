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
