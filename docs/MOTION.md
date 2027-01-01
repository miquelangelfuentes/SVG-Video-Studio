# Motion design system v0.2

Motion explains causality, sequence, comparison, hierarchy, changes of state and focus. Reveal objects when referenced; keep relevant context stable. Group narration by concepts, not subtitle count. Avoid decorative movement, flashing, compulsory camera movement and transitions unrelated to meaning. Allow adequate reading time before and after each change. The provisional motion system complements DESIGN.md.

## Shared timing and curves

`studio/motion.js` defines quick (0.20 s), reveal (0.35 s), transition (0.45 s) and reveal offset (20 SVG px). These are starting points, not required durations; longer holds and slower tracing depend on narration and complexity. Curves: linear for constant-rate tracing, smooth for balanced reveal, out for settling, inOut for movement between states. All clamp progress to [0,1] and reject non-finite progress.

## Primitives

| Function | Purpose |
| --- | --- |
| phase(t,start,duration,{ctx,target,curve}) | Eased progress, with optional subtitle-anchored event override |
| mix(a,b,p) | Interpolate scalar values |
| revealState(p,{dx,dy}) | Opacity and small translation for a controlled reveal |
| transformState(from,to,p), transformAttr(state,cx,cy) | Translate and scale an object around a stated pivot |
| lineState(x1,y1,x2,y2,p) | Grow a straight connector from its origin |
| crossfade(p) | Complementary outgoing/incoming opacity for a local state change |
| emphasis(p) | Single bounded pulse for a temporary outline or emphasis |

Use straight-line tracing for relationships and sequences, not as visual decoration; arbitrary curved path tracing and path morphing are future extensions. When moving a node, keep its connector attached by evaluating the endpoint from the same state. Use transforms only if position or size has meaning. A local crossfade can temporarily overlap text: avoid long or dense overlapping labels and use a cut if clearer. This is not a global scene-transition scheduler. For emphasis, prefer a persistent marker when the narration requires sustained attention; never loop or flash. Review readability at intermediate opacity. Provide static summaries and transcripts where appropriate.

## Deterministic timing and subtitles

Declare target IDs in the scene module's eventTargets. Use phase with the third renderer argument (ctx) and the target. Without an explicit event, the scene-local start/duration applies; with an event, its absolute or original subtitle-anchored time and duration override the fallback. Preserve the narration and SRT, and adjust visuals only. Evaluate the same scene state for any requested time, regardless of earlier playback or seek direction. Do not use wall-clock time, CSS autoplay or randomness. Ensure each animation fits in its scene and holds the relevant final state. The browser audio clock drives preview; rendering evaluates frame n at n/fps.

The process and comparison starter patterns consume the shared phase and timing values. Test endpoints, backwards seeks, intermediate states and original input integrity. Review actual rendered frames and full playback, including subtitles.

## Reproducible sample

From the repository root:

```sh
node tests/export-motion-frames.js output/motion-frames
ffmpeg -framerate 10 -i output/motion-frames/%03d.svg -c:v libx264 -pix_fmt yuv420p output/motion-demo.mp4
```

The six-second silent SVG-only fixture demonstrates reveal, line growth, movement, local crossfade and emphasis. It requires the existing optional FFmpeg librsvg decoder. This tests static SVG frame generation and encoding, not browser playback, full-scene transitions or actual subtitle sync. The Windows integration run separately tested the silent demo in Chromium.
