import {esc} from './engine.js';
import {base} from './components.js';
import {design as d} from './design.js';
import {phase,lineState} from './motion.js';
const c=d.color;
function text(s,x,y,size=44,fill=c.ink,anchor='start'){
  if(typeof s!=='string'||!s.trim()||s.includes('\n'))throw Error('Use a short single-line label');
  return `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${anchor}">${esc(s)}</text>`;
}
function stage(t,duration,ctx,target,i,n){
  if(!Number.isFinite(duration)||duration<=0)throw Error('Positive duration required');
  const step=duration/n;
  return phase(t,i*step,Math.min(.4,step*.65),{ctx,target});
}
function line(x1,y1,x2,y2,p){const a=lineState(x1,y1,x2,y2,p);return `<line x1="${a.x1}" y1="${a.y1}" x2="${a.x2}" y2="${a.y2}" stroke="${c.connector}" stroke-width="8" stroke-linecap="round"/>`}
export function sequenceTargets(n){return Array.from({length:n},(_,i)=>`step-${i}`)}
export function sequence(title,steps,t,duration,ctx){
  if(!Array.isArray(steps)||steps.length<2||steps.length>4)throw Error('Sequence requires two to four steps');
  return base(title,steps.map((s,i)=>{const y=270+i*150,p=stage(t,duration,ctx,`step-${i}`,i,steps.length);return `<g opacity="${p}">${i?line(190,y-108,190,y-42,1):''}<circle cx="190" cy="${y}" r="42" fill="${c.accent}"/>${text(String(i+1),190,y+15,42,c.onAccent,'middle')}${text(s.label,280,y-5,52)}${text(s.detail,280,y+53,38,c.muted)}</g>`}).join(''));
}
export function matrixTargets(n){return Array.from({length:n},(_,i)=>`row-${i}`)}
export function comparisonMatrix(title,headers,rows,t,duration,ctx){
  if(headers.length!==2||rows.length<1||rows.length>3)throw Error('Matrix requires two headings and one to three rows');
  const heads=text(headers[0],850,260,46,c.ink,'middle')+text(headers[1],1490,260,46,c.accent,'middle');
  return base(title,heads+rows.map((r,i)=>{const y=310+i*170,p=stage(t,duration,ctx,`row-${i}`,i,rows.length);return `<g opacity="${p}"><line x1="120" y1="${y}" x2="1800" y2="${y}" stroke="${c.connector}" stroke-width="3"/>${text(r.criterion,145,y+76,40)}${text(r.left,850,y+76,44,c.ink,'middle')}${text(r.right,1490,y+76,44,c.accent,'middle')}</g>`}).join(''));
}
export const transformationTargets=Object.freeze(['input','change','output']);
export function transformation(title,{before,action,after},t,duration,ctx){
  const a=stage(t,duration,ctx,'input',0,3),b=stage(t,duration,ctx,'change',1,3),z=stage(t,duration,ctx,'output',2,3);
  return base(title,`<g opacity="${a}"><rect x="120" y="350" width="560" height="250" rx="12" fill="${c.surface}"/>${text(before,400,490,48,c.ink,'middle')}</g><g opacity="${b}">${text(action,960,388,40,c.muted,'middle')}${line(720,475,1200,475,b)}<path d="M1160 445L1200 475L1160 505" fill="none" stroke="${c.connector}" stroke-width="8" opacity="${b===1?1:0}"/></g><g opacity="${z}"><rect x="1240" y="350" width="560" height="250" rx="12" fill="${c.accent}"/>${text(after,1520,490,48,c.onAccent,'middle')}</g>`);
}
