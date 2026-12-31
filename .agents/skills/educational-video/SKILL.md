---
name: educational-video
description: Produce or revise narrated educational SVG videos from existing audio, subtitles and source material; plan, animate, preview, render and review without altering the inputs.
---

# Educational video production

Use for tutorial production, not general engine maintenance, narration rewriting or unrelated media generation. Read repository AGENTS.md. Follow docs/WORKFLOW.md; consult DESIGN.md, MOTION.md, PORTFOLIO.md and studio/registry.js as needed. For the evidence basis see docs/RESEARCH.md.

1. **Establish the contract.** Identify audience, learning objective, source materials, narration, SRT and output requirements. Import or verify the project with import_project.py. Record duration and cue count. Flag missing sources, mismatches, unsupported codecs and rights issues. Preserve original bytes and keep private inputs local. Never replace missing media with invented content.
2. **Plan before animation.** Read the entire narration via its subtitles. Group cues into conceptual scenes, not one scene per subtitle. Record the purpose, exact source location, cue references, initial/final visual states, motion rationale, event timings and necessary holds in storyboard.md. Identify essential visual information that narration alone misses. Use the source register and review templates in projects/template. Respect requested checkpoints; do not treat provisional decisions as user-approved.
3. **Choose and build visuals.** Consult the registry for the simplest suitable pattern. Reuse shared design/motion tokens, choose authentic approved screenshots when needed, and build new native SVG only if existing patterns cannot explain the content. No decorative animation, fictional factual data, generic UI mockups passed off as real, or full narration text as canvas labels. Declare eventTargets and use cue-aware progress. Preserve a deterministic state at any requested timestamp.
4. **Preview and refine.** Validate continuous scene coverage and all event bounds. Review representative initial, intermediate and final states, cue edges, holds, and subtitles with audio. Correct the source rather than hiding errors in the output. Use the local gallery for pattern reference; it is not evidence that a particular scene has passed review. For imported projects, verify the input hashes before and after production.
5. **Validate and deliver.** Run npm test, Python import tests, compilation and the relevant local review and render commands documented in README.md. Inspect actual rendered frames and watch the encoded draft; check source fidelity, legibility, meaningful motion, sync, rights, captions and descriptive transcript. Use ffprobe and compare original input hashes. Record passes, failures, blocked checks and fixes in review.md. Never label an SVG-only test as a browser-render pass or a silent fixture as a narrated tutorial.

## Definition of done

Provide the editable project, storyboard, source/asset register, review record, and verified video and original SRT sidecar when rendering is possible. Provide descriptive visual information separately when necessary; do not rewrite the original audio/SRT. A blocked render or missing required media means partial delivery only, with the exact next local command. Do not publish private materials or introduce paid services, proprietary frameworks or unreviewed dependencies. Report concrete outputs and validation rather than self-assessments.
