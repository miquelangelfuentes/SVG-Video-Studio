import {esc} from './engine.js';
import {base} from './components.js';
import {design as d,columns} from './design.js';
import {phase,lineState} from './motion.js';
const c=d.color;
function text(s,x,y,size=44,fill=c.ink,anchor='middle'){
  if(typeof s!=='string'||!s.trim()||s.includes('\n'))throw Error('Use a short single-line label');
  return `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${anchor}">${esc(s)}</text>`;
}
function part(t,duration,ctx,target,i,n){
  if(!Number.isFinite(duration)||duration<=0)throw Error('Positive duration required');
  const step=duration/n;return phase(t,i*step,Math.min(.4,step*.65),{ctx,target});
}
function node(label,x,y,w,h,accent=false){return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${accent?c.accent:c.surface}"/>${text(label,x+w/2,y+h/2+15,46,accent?c.onAccent:c.ink)}`}
function link(x1,y1,x2,y2,p){const a=lineState(x1,y1,x2,y2,p);return `<line x1="${a.x1}" y1="${a.y1}" x2="${a.x2}" y2="${a.y2}" stroke="${c.connector}" stroke-width="6" stroke-linecap="round"/>`}
export function hierarchyTargets(n){return ['parent',...Array.from({length:n},(_,i)=>`child-${i}`)]}
export function hierarchy(title,{parent,children},t,duration,ctx){
  if(!Array.isArray(children)||children.length<2||children.length>3)throw Error('Hierarchy requires two or three children');
  const p=part(t,duration,ctx,'parent',0,children.length+1);
  return base(title,`<g opacity="${p}">${node(parent,610,240,700,140,true)}</g>`+columns(children.length,60).map(({x,width},i)=>{const a=Math.min(p,part(t,duration,ctx,`child-${i}`,i+1,children.length+1)),cx=x+width/2;return `<g opacity="${a}">${link(960,380,cx,550,a)}${node(children[i],x,550,width,140)}</g>`}).join(''));
}
export const decisionTargets=Object.freeze(['question','branch-0','branch-1']);
export function decisionTree(title,{question,branches},t,duration,ctx){
  if(!Array.isArray(branches)||branches.length!==2||branches[0].condition===branches[1].condition)throw Error('Decision requires two distinct conditions');
  const q=part(t,duration,ctx,'question',0,3);
  return base(title,`<g opacity="${q}"><path d="M960 205L1450 345L960 485L470 345Z" fill="${c.accent}"/>${text(question,960,360,46,c.onAccent)}</g>`+branches.map((b,i)=>{const a=Math.min(q,part(t,duration,ctx,`branch-${i}`,i+1,3)),x=i?1120:120,cx=x+340;return `<g opacity="${a}">${link(i?1205:715,415,cx,590,a)}${text(b.condition,cx+(i?85:-85),530,38,c.muted)}${node(b.outcome,x,590,680,130)}</g>`}).join(''));
}
export function relationshipTargets(n){return ['center',...Array.from({length:n},(_,i)=>`relation-${i}`)]}
export function relationships(title,{center,links},t,duration,ctx){
  if(!Array.isArray(links)||links.length<2||links.length>3)throw Error('Use two or three relationships');
  const p=part(t,duration,ctx,'center',0,links.length+1);
  return base(title,`<g opacity="${p}">${node(center,120,400,560,150,true)}</g>`+links.map((r,i)=>{const y=245+i*210,a=Math.min(p,part(t,duration,ctx,`relation-${i}`,i+1,links.length+1));return `<g opacity="${a}">${link(680,475,1240,y+65,a)}<rect x="765" y="${(475+y+65)/2-36}" width="390" height="58" fill="${c.paper}"/>${text(r.relation,960,(475+y+65)/2+7,36,c.muted)}${node(r.label,1240,y,560,130)}</g>`}).join(''));
}
export function barTargets(n){return Array.from({length:n},(_,i)=>`bar-${i}`)}
export function barChart(title,{items,max,unit,source},t,duration,ctx){
  if(!Array.isArray(items)||items.length<2||items.length>4||!Number.isFinite(max)||max<=0||items.some(r=>!Number.isFinite(r.value)||r.value<0||r.value>max))throw Error('Use two to four nonnegative values within an explicit positive maximum');
  const format=n=>String(Number(n.toPrecision(10))).replace('.',',');
  const left=600,w=1040,top=285,bottom=745;
  const grid=Array.from({length:5},(_,i)=>{const x=left+w*i/4;return `<line x1="${x}" y1="${top}" x2="${x}" y2="${bottom}" stroke="${c.connector}" stroke-width="${i===0?4:2}" opacity="${i===0?1:.4}"/>${text(format(max*i/4),x,top-18,36,c.muted)}`}).join('');
  return base(title,text(unit,120,235,38,c.muted,'start')+grid+items.map((r,i)=>{const y=top+20+i*(440/items.length),p=part(t,duration,ctx,`bar-${i}`,i,items.length);return `${text(r.label,left-28,y+43,42,c.ink,'end')}<rect x="${left}" y="${y}" width="${w*r.value/max*p}" height="60" fill="${c.accent}"/><g opacity="${p===1?1:0}">${text(format(r.value),left+w*r.value/max+20,y+43,38,c.ink,'start')}</g>`}).join('')+text(source,120,820,36,c.muted,'start'));
}
