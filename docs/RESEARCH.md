# Research and rationale

Reviewed 2026-12-31. This is a targeted review of research and implementation guidance, not a systematic literature review or evidence that this toolkit improves learning. The engine is independent; no external framework, third-party skill or example code is imported.

## Educational and accessibility evidence

| Source | Evidence and limits | Application |
| --- | --- | --- |
| [Brame (2016), Effective Educational Videos](https://pubmed.ncbi.nlm.nih.gov/27789532/), doi:10.1187/cbe.16-03-0125 | Literature review addressing cognitive load, engagement and active learning, primarily higher education. Indexed full-text excerpts and PubMed record consulted; direct PMC retrieval was blocked. | Group cues by meaning, remove distracting visual material, use meaningful visual emphasis, complement the spoken explanation and provide an opportunity to apply learning. |
| [Guo, Kim and Rubin (2014), How Video Production Affects Student Engagement](https://doi.org/10.1145/2556325.2566239) | Observational MOOC study of 6.9 million viewing sessions; abstract indexed and Brame's discussion consulted. Engagement measures are not evidence of mastery; findings do not establish a universal duration limit or a causal advantage for SVG. | Keep individual explanations focused and consider chapters for longer material. Do not cut approved narration or impose six-minute durations automatically. |
| [W3C WAI, Making Audio and Video Media Accessible](https://www.w3.org/WAI/media/av/) | Authoritative accessibility guidance, not an experimental comparison of video styles. | Preserve original SRT, check that captions convey relevant audio, and supply descriptive transcript or other appropriate description of visual information that narration does not communicate. Review playback controls and caption collisions; do not claim WCAG conformity from palette tests alone. |

## Agent-assisted production

| Source | Status and application |
| --- | --- |
| [OpenAI Codex prompting guide](https://developers.openai.com/cookbook/examples/codex/prompting/readme) | Official developer guidance: persistent project rules in AGENTS.md; task-specific requirements in the task prompt. |
| [Using skills to accelerate OSS maintenance](https://developers.openai.com/blog/skills-agents-sdk), 2026-03-09 | Official implementation account: narrowly scoped repo-local skills and supporting executable checks. Apply progressive loading of references, not repetitive monolithic instructions. |
| [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills), 2026-01-22 | Official method: representative tasks, captured runs, artifact-level checks and qualitative evaluation. Adopt a manual test protocol and objective criteria before adding any automation; this project does not require an API-based evaluator. |
| [Rethinking skills and prompts](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra), 2026-09-11 | Official guidance to avoid context bloat. Keep the trigger and core workflow concise, with detailed references opened only when relevant. |

These sources document engineering practice, not independent evidence that a specific model or skill creates better educational videos. Test the skill on actual tasks and compare outputs against the same criteria.

## Comparative implementation review

| Project | Observed method | Decision |
| --- | --- | --- |
| [Motion Canvas documentation](https://motioncanvas.io/docs/) and [time events](https://motioncanvas.io/docs/time-events/) | Vector animations with editable time events linked to narration; project describes itself as free/open source, reviewed upstream package metadata identifies MIT for core packages. | Use the conceptual pattern of named timing anchors; already implemented with immutable subtitle cues and absolute time. No Motion Canvas code or dependency adopted. No full dependency licence audit performed. |
| [HyperFrames repository](https://github.com/heygen-com/hyperframes) and [third-party credits](https://github.com/heygen-com/hyperframes/blob/main/CREDITS.md) | Documents HTML-native rendering, reusable components and agent workflows. Apache 2.0 project code; credits explicitly identify GSAP under a non-OSI licence in some catalogue assets, some remote fonts/CDNs and assets of unconfirmed origin. | Use as an architectural reference only. Retain the native SVG/JS engine and local-only policy. Do not install its skills or copy its templates. No full dependency licence audit performed. |

## Technical references retained

- [MDN Animation.currentTime](https://developer.mozilla.org/en-US/docs/Web/API/Animation/currentTime): seekable timelines. The implementation uses pure time functions, not the Web Animations API.
- [FFmpeg image sequence documentation](https://ffmpeg.org/ffmpeg-formats.html#image2): frame order and explicit frame rate; verify encoded output with ffprobe.
- [Playwright Python](https://playwright.dev/python/docs/intro): browser automation for local capture. Fix viewport, wait for assets and verify repeated renders.

These are retained technical references from the baseline, not a fresh audit of their entire documentation.

## Derived production decisions

Preserve the audio/SRT master; plan around conceptual units; choose diagrams because of their explanatory function rather than appearance; synchronize visual events to meaningful phrases; validate actual rendered states and accessibility; protect input data and licence provenance; keep instructions modular and evaluate the skill against real tasks. The defaults for canvas, type, motion and spacing are project conventions, not claims directly established by research. See WORKFLOW.md, DESIGN.md, MOTION.md, PORTFOLIO.md and SKILL-EVALUATION.md for implementation.

Remaining evidence gaps: actual teacher-training pilot and viewer feedback; local browser interaction and caption tests; performance at realistic duration; complete dependency and asset licence audit. No source was copied verbatim into the skill.
