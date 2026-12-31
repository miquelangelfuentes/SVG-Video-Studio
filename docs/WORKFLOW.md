# Production workflow

1. Inventory source documents, original audio, SRT, asset rights and target audience. Hash originals; measure duration. Read subtitles as a whole; map meaningful explanations rather than one scene per cue. Flag ambiguous wording or mismatches for review, not automatic changes.
2. Define what the viewer should understand or do. Create `storyboard.md` with source references, time range, cue IDs, initial/final visual states, animation events, purpose and necessary holds. Do not add unsupported factual claims. Keep captions separate from labels.
3. Review storyboard, then create a few representative compositions and a short synchronized sample. Use real screenshots with redacted data when a real UI is necessary. No decorative images, generated screenshots or unnecessary kinetic text.
4. Implement deterministic scenes and use the audio clock during preview; events should be aligned to meaningful phrases. Preserve audio and SRT exactly. Use the timeline to inspect transitions, pauses, and cue boundaries; correct the visual timeline rather than altering the narration.
5. Run tests and inspect review PNGs at full size and small playback size. Watch draft with sound and subtitles on/off, then review final encoded output. Check comprehension, source fidelity, accessibility, timing, and technical details. Log each issue and resolution, including failures and blocked tests.
6. Export final video plus original subtitles and editable source. Confirm rights and permissions before publication. Keep private inputs local. Archive a manifest of tool versions, source hashes and render parameters; use incremental rendering only after cache invalidation is verified (future feature).

Storyboard columns: scene ID | start/end seconds | subtitle cue IDs | intended learning | visual states and motion | source/asset | review status.

## Importing existing narration

Use `python import_project.py create <id> <audio> <srt>` to copy inputs byte-for-byte, detect duration, validate cue intervals, warn on overlaps and initialize the storyboard. Use `verify <id>` before modifying scenes or rendering. Review warnings, supported browser codecs and private metadata. The importer deliberately creates a single placeholder scene rather than automatically turning every subtitle into a scene; final rendering refuses this placeholder.

## Cue-anchored animation events

Declare supported scene targets, then assign absolute or subtitle-relative event timing. Check each event fits inside its scene. Review actual visual changes before exporting. Use the local draft-application CLI to validate and persist only the manifest; reload the preview and verify original input integrity. One event per target is supported; custom scenes must consume the animation context explicitly.

## Guided demonstrations and privacy

Capture actual software states from the relevant version, not generated substitutes. Inspect the entire image, remove private pixels and metadata permanently in a separate derivative, verify source and permission, record its SHA-256, and confirm review before creating an approved raster. Use original pixel coordinates for highlights and crops; the embedded PNG still contains the entire approved derivative. For document excerpts, preserve wording and record source/rights. Check screenshots and labels at playback size, inspect actual animation timing, and obtain separate publication permission where needed.

## Acceptance and evidence (turn 12)

Use the source-register.md and review.md templates from projects/template (copy into imported projects if absent). Map each material visual claim to its source, keep unsupported claims out of the storyboard, and distinguish illustrative data from factual data. Identify visual information not conveyed by narration and provide a descriptive transcript or equivalent appropriate to the audience. Existing SRT is immutable: flag missing relevant audio information and provide an approved separate accessible derivative if needed. No fixed video-length rule overrides approved narration. Follow the skill's definition of done; evaluate skill behavior with docs/SKILL-EVALUATION.md before claiming it reliably produces finished tutorials. A real user pilot and local browser verification remain required.

## Real pilot preparation (turn 18)

Use `prepare_pilot.py` and `docs/PILOT.md` for a private pilot with actual audio, matching SRT and supplied source documents. It creates a derived cue index and copies the brief, storyboard, source/asset registers and review templates; all pilot files are ignored by Git. Inputs verified only is not production approval. The Windows acceptance report and approved storyboard remain required before full pilot production; inspect the actual narrated video and obtain separate publication permission.
