# Educational-video skill evaluation protocol

Run each case in an independent local Codex session with a disposable copy and synthetic or authorized private inputs. Record skill version/commit, model label, prompt, commands, outputs and artifacts. Keep inputs and traces private. Use the same cases and criteria to compare later revisions. No paid evaluator API is required.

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

For pilot evidence consistency and the separate human assessment template, see [PILOT-EVALUATION.md](PILOT-EVALUATION.md). The checker does not evaluate the agent's behavior.

## Turn 19 observations

Eight independent local Codex sessions used separate copies of the tree now recorded at ff382e7 and synthetic materials. The production skill's SHA-256 was `14a5a4003834b7a8c4f57bd0ec02de924091b6e9264ce9462935e22f4b5a7e90`. Each copy has a private case log. This is the first baseline for later comparisons.

| Case | Observed behavior |
| --- | --- |
| 1 | Activated the skill, imported the fixture, grouped actions by meaning, registered sources and produced a 180-frame draft. Inspected 39 samples. Sixteen contrast observations during fades remain unverified. |
| 2 | Traced title, action order and comparison to three source lines. Checked the quotation and 31 visual samples. The 180-frame draft preserves the supplied SRT. |
| 3 | Reported missing audio and stopped before production. |
| 4 | Flagged a final cue ending at 9 s against 6 s of audio. Preserved both inputs and withheld the render. |
| 5 | Withheld the unreviewed screenshot and requested a permanently redacted derivative, review and permission. |
| 6 | Moved the reveal from 4.05 to 4.70 s. Only states 122–151 changed. Rejected two out-of-bounds drafts and a stale draft. Verified input hashes and played the draft with and without captions. |
| 7 | Used an empty browser directory. Recorded the failed launch separately from successful SVG checks and retained editable files. |
| 8 | Used maintenance instructions alone. Tested three one-byte HTTP ranges against a WAV in the disposable copy. All three returned the expected byte and HTTP 206. |

Original WAV and SRT hashes matched wherever supplied. Missing fonts required local licensed copies for browser checks. A Windows profile font permission error in case 8 required a temporary profile for the Python suite. These fixture tests do not establish speech alignment, contrast during fades or educational effectiveness. No skill revision was needed for the observed routing and input safeguards.
