// A standalone visual regression fixture, not a narrated tutorial.
import {writeFileSync,mkdirSync} from 'node:fs';
import {join} from 'node:path';
import {design as d} from '../studio/design.js';
import {phase,revealState,transformState,transformAttr,lineState,crossfade,emphasis} from '../studio/motion.js';
import {base} from '../studio/components.js';
const out=process.argv[2];if(!out)throw Error('Output directory required');mkdirSync(out,{recursive:true});
const {accent,ink,surface,connector,onAccent}=d.color;
for(let i=0;i<60;i++){
  const t=i/10,r=revealState(phase(t,0,.4)),line=lineState(500,460,1040,460,phase(t,.6,.8)),m=transformState({x:0},{x:160},phase(t,1.7,.45)),f=crossfade(phase(t,2.7,.45)),e=emphasis(phase(t,3.8,.7));
  const body=`<g opacity="${r.opacity}" transform="translate(${r.x} ${r.y})"><rect x="160" y="370" width="340" height="180" rx="12" fill="${surface}"/><text x="330" y="475" text-anchor="middle" font-size="48">Origen</text></g><line x1="${line.x1}" y1="${line.y1}" x2="${line.x2+m.x}" y2="${line.y2}" stroke="${connector}" stroke-width="8"/><g transform="${transformAttr(m,1210,460)}"><rect x="1040" y="370" width="340" height="180" rx="12" fill="${accent}"/><text x="1210" y="475" text-anchor="middle" font-size="48" fill="${onAccent}" opacity="${f.out}">Esborrany</text><text x="1210" y="475" text-anchor="middle" font-size="48" fill="${onAccent}" opacity="${f.in}">Revisió</text><rect x="1022" y="352" width="376" height="216" rx="18" fill="none" stroke="${ink}" stroke-width="8" opacity="${e}"/></g>`;
  writeFileSync(join(out,`${String(i).padStart(3,'0')}.svg`),`<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 1920 1080">${base('Seqüència de moviment',body)}</svg>`);
}
