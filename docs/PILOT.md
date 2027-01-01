# Turn 18 — real tutorial pilot handoff

The actual pilot remains pending. Turn 17 passed on the Windows fixture. The original narration, matching subtitles and source material are still needed. Recheck the local acceptance report against the current toolkit before production. Do not generate substitute speech, invent source content, infer approvals or count a silent fixture as a narrated tutorial.

## Prepare a private pilot

Select one existing tutorial with its complete audio and matching UTF-8 SRT. Obtain the actual source material used to write the narration (guide, presentation, or relevant extract). M2A is an example identifier only; choose whichever module has complete inputs. The pilot ID must begin with `pilot-`. The whole pilot directory is ignored by Git, including scenes and planning files, to prevent accidental publication; do not force-add it. Maintain a separate local backup. Git ignore is not an access-control boundary.

In the local repository, using the configured Python environment:

```powershell
.\.venv\Scripts\python.exe prepare_pilot.py create pilot-M2A "C:\path\narration.wav" "C:\path\subtitles.srt" --source "C:\path\guide.pdf"
.\.venv\Scripts\python.exe prepare_pilot.py verify pilot-M2A
```

Repeat --source for additional documents. The importer supports existing audio formats documented in README.md; source files may be PDF, TXT, Markdown, DOCX, PPTX, ODT, ODP or HTML. They are copied, not parsed or executed by the initializer. This preserves bytes and records SHA-256 hashes, builds a derived subtitle cue index, and creates blank brief, storyboard, source register, asset register and review documents. Original SRT numbering is recorded separately from zero-based cue positions used in animation anchors. The placeholder scene remains unrenderable as a final tutorial. Successful verification means inputs verified only, not production approval, source accuracy, rights clearance or a Windows pass.

## Acceptance sequence

1. Run local_integration.py on the Windows computer and record the actual successful acceptance report; resolve failures or record a blocker. Do not bypass policies. Initial input preparation can happen before this gate, but real production acceptance cannot.
2. Open the private pilot directory in the repository context. Read the actual source documents and all cues. Complete pilot-brief.md (learning outcome, audience, language, sources, series identity, output preferences) and source-register.md. Record any mismatch or unsupported claim.
3. Build the storyboard by meaning, not by subtitle count. Map each scene to cues, source locations, visual purpose, initial/intermediate/final states and explicit event times. Obtain the user's approval of this pilot storyboard and style before detailed production.
4. Use $educational-video and the component registry. Build one representative synchronized scene first and inspect it with actual audio/subtitles. Then implement the complete editable scene sequence. Do not generate illustrations unless explicitly requested or substitute a fictional UI for actual screenshots. Use local reviewed raster derivatives only.
5. Verify the pilot inputs before and after production. Run preflight, sampled visual review, a low-resolution draft and then full-resolution output. Inspect playback with sound and captions. Log source fidelity, timing, layout, accessibility and rights; use the turn 12 evaluation protocol. Use WebM or MP4 as appropriate and preserve the original SRT sidecar.
6. Deliver locally: source files, storyboard, register, review, final video, original SRT copy, render manifest and any necessary descriptive transcript. Do not publish pilot inputs, project metadata or the final video without explicit approval. Publish only generic toolkit improvements and non-sensitive validation summaries.

Example local review and render commands (after replacing the placeholder and obtaining approval):

```powershell
.\.venv\Scripts\python.exe studio_tool.py preflight pilot-M2A
.\.venv\Scripts\python.exe studio_tool.py review pilot-M2A --width 640 --height 360
.\.venv\Scripts\python.exe studio_tool.py render pilot-M2A --width 640 --height 360 --fps 30
.\.venv\Scripts\python.exe studio_tool.py review pilot-M2A --width 1920 --height 1080
.\.venv\Scripts\python.exe studio_tool.py render pilot-M2A --format webm --width 1920 --height 1080
.\.venv\Scripts\python.exe prepare_pilot.py verify pilot-M2A
```

Inspect the draft before replacing it or starting final output. Review uses the manifest frame rate, so adapt the draft command to the manifest if it differs from 30 fps. A successful encoder or QA report alone does not establish semantic synchronization or educational effectiveness. Turn 19 evaluates and refines the actual narrated pilot; turn 20 is conditional on the release gates. Neither can be marked complete using this scaffold.

For turn 19 use `docs/PILOT-EVALUATION.md` and `evaluate_pilot.py` after actual pilot production. The human assessment is tied to current artifacts and does not authorize publication.
