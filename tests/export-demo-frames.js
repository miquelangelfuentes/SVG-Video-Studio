import {animationContext,validateEvents} from '../studio/events.js';
import {parseSrt} from '../studio/engine.js';
// Independent SVG-only integration fixture; not the production browser renderer.
import {writeFileSync,readFileSync} from 'node:fs';
import {join} from 'node:path';
import {sceneAt,validate} from '../studio/engine.js';
import {scenes,eventTargets} from '../projects/demo/scenes.js';
const p=validate(JSON.parse(readFileSync(new URL('../projects/demo/project.json',import.meta.url))));
const cues=parseSrt(readFileSync(new URL('../projects/demo/subtitles.srt',import.meta.url),'utf8'));validateEvents(p,cues,eventTargets);
const output=process.argv[2];
if(!output)throw Error('Output directory required');
for(let i=0;i<60;i++){
  const t=i/10,s=sceneAt(p.scenes,t);
  writeFileSync(join(output,`${String(i).padStart(3,'0')}.svg`),`<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 1920 1080">${scenes[s.id](t-s.start,s,animationContext(p,cues,s,t))}</svg>`);
}
