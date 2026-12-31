# Research and rationale

- Brame, C. J. (2016), [Effective Educational Videos](https://pmc.ncbi.nlm.nih.gov/articles/PMC5132380/): use signaling, segmenting, complementary audio and visuals, and remove irrelevant information. Apply by grouping cues conceptually, emphasizing meaningful elements and reserving reading time. This research supports educational design, not a prescribed animation duration.
- OpenAI, [Codex prompting guide](https://developers.openai.com/cookbook/examples/codex/prompting/readme) and [Using skills to accelerate OSS maintenance](https://developers.openai.com/blog/skills-agents-sdk): keep stable repository instructions in AGENTS.md and recurring workflows in repo-local skills. Use short scoped guidance and executable checks.
- MDN, [Animation.currentTime](https://developer.mozilla.org/en-US/docs/Web/API/Animation/currentTime): seekable timelines support reproducible evaluation; this engine instead implements pure JS time-based functions to avoid another animation dependency.
- [FFmpeg image sequence documentation](https://ffmpeg.org/ffmpeg-formats.html#image2): supply explicit frame rate and ordered frames. Probe final stream metadata; don't infer success from a command alone.
- [Playwright Python](https://playwright.dev/python/docs/intro): browser-based automation; render frames locally with a fixed viewport and block non-local requests. Browser operation must be verified on the target machine.

Further research: review open-source educational animation projects' actual code and licence trees, accessibility and motion-design references, benchmark realistic multi-minute projects, then extend the component catalogue. No third-party component code was copied in this initial version.
