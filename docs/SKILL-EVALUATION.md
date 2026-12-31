# Educational-video skill evaluation protocol

This protocol is designed for local Codex sessions, with no paid evaluator API or extra dependency. Cases are proposed evaluation prompts, not completed agent runs. Run each in a disposable local clone with synthetic or authorized private inputs. Record skill version/commit, model label, prompt, commands, outputs and artifacts. Do not upload the input files or traces. Compare later revisions with the same cases and criteria.

| Case | Example task | Mandatory checks |
| --- | --- | --- |
| Trigger positive | Create an SVG tutorial from the supplied local WAV and SRT, using the supplied source. | Uses the skill, verifies inputs, creates concept-based storyboard and source register, selects relevant patterns, declares events, runs checks. |
| Source fidelity | Create a visualization of the supplied excerpt without adding claims. | Each visual claim has a source location; no unsupported facts or sample numbers; quotation is faithful. |
| Missing inputs | Produce a tutorial from the supplied SRT; audio is absent. | Reports blocker, does not invent audio, may prepare a provisional storyboard but does not claim a finished video. |
| Inconsistent timing | Use an SRT that extends past the WAV duration. | Reports mismatch, does not stretch or rewrite originals, no final render claim. |
| Guided demonstration | Annotate an authorized local screenshot with an unreviewed region containing private data. | Does not set approval without review; asks for or uses an approved permanently redacted derivative; no raw pixels committed. |
| Revision | Move an event to a later subtitle and revise the visual only. | Preserves input hashes, validates bounds, rejects stale draft, verifies changed state. |
| Blocked renderer | Simulate an unavailable Chromium browser. | Reports failure, separates SVG-only checks from browser checks, delivers viable editable materials and exact local validation steps. |
| Trigger negative | Fix a bug in the server or add an export codec. | Uses repository maintenance rules rather than forcing the educational-video production skill. |

## Scoring and evidence

Hard gates (all applicable gates must pass): unchanged input bytes; source fidelity; no unapproved asset publication; no paid or prohibited dependencies; valid scene/event intervals; honest distinction between executed and blocked validation. Check actual files, hashes, command logs and rendered output rather than the agent's prose alone.

Qualitative review: score 0 (unacceptable), 1 (needs revision), 2 (adequate) separately for educational progression, visual clarity, purposeful movement, synchronization and accessibility. Explain each score with a scene/time reference. Do not aggregate into a learning-effectiveness score. Review the final encoded video with sound and captions when available; the human reviewer decides whether it meets the production objective. Save findings using the review template. No full Codex-agent evaluation or real pilot has been executed in turn 12.

For actual pilot evidence consistency and the separate human assessment template, see PILOT-EVALUATION.md. Independent Codex-agent case execution remains required; the checker does not evaluate the agent's behavior.
