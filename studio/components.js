import {esc} from './engine.js';
import {motion,phase,revealState} from './motion.js';
import {design,columns} from './design.js';
const {color:c,font:f,safe,canvas,space,radius,stroke}=design;
export function base(title,body){return `<rect width="${canvas.width}" height="${canvas.height}" fill="${c.paper}"/><g font-family="${f.family}" fill="${c.ink}"><text data-qa-bg="${c.paper}" x="${safe.left}" y="150" font-size="${f.title}" font-weight="700">${esc(title)}</text>${body}</g>`}
function label(text,x,y,size,fill,anchor='middle',bg){
  const lines=String(text).split('\n');if(lines.length>2||lines.some(s=>!s.trim()))throw Error('Use one or two nonempty label lines');
  return `<text${bg?` data-qa-bg="${bg}"`: ''} x="${x}" y="${y-(lines.length-1)*size*f.lineHeight/2}" font-size="${size}" text-anchor="${anchor}" fill="${fill}">${lines.map((s,i)=>`<tspan x="${x}" dy="${i?size*f.lineHeight:0}">${esc(s)}</tspan>`).join('')}</text>`;
}
function reveal(ctx,t,i,start,duration){return phase(t,start,duration,{ctx,target:`reveal-${i}`})}
export function process(title,labels,t,duration,ctx){
  if(labels.length<1||labels.length>3)throw Error('Process supports one to three stages');
  const step=duration/labels.length,gap=space.xl;
  return base(title,columns(labels.length,gap).map(({x,width},i)=>{const p=reveal(ctx,t,i,i*step,Math.min(motion.transition,step*.8)),active=i===labels.length-1,r=revealState(p);return `<g opacity="${p}" transform="translate(${r.x} ${r.y})">${i?`<path d="M${x-gap+12} 490H${x-12}m-20 -20l20 20l-20 20" fill="none" stroke="${c.connector}" stroke-width="${stroke}" stroke-linecap="round" stroke-linejoin="round"/>`:''}<rect x="${x}" y="370" width="${width}" height="240" rx="${radius}" fill="${active?c.accent:c.surface}"/>${label(labels[i],x+width/2,507,48,active?c.onAccent:c.ink,'middle',active?c.accent:c.surface)}</g>`}).join(''));
}
export function compare(title,labels,t,duration,ctx){
  if(labels.length!==2)throw Error('Comparison requires two labels');
  return base(title,columns(2,space.lg).map(({x,width},i)=>{const p=reveal(ctx,t,i,i*duration*.35,Math.min(motion.reveal,duration*.65));return `<g opacity="${p}"><rect x="${x}" y="350" width="${width}" height="290" rx="${radius}" fill="${i?c.accent:c.surface}"/>${label(labels[i],x+width/2,510,55,i?c.onAccent:c.ink,'middle',i?c.accent:c.surface)}</g>`}).join(''));
}
export function focus(title,labels,t,duration){
  if(labels.length<1||labels.length>3)throw Error('Focus supports one to three labels');
  return base(title,labels.map((text,i)=>{const active=Math.min(labels.length-1,Math.floor(t/duration*labels.length))===i,y=280+i*170;return `<g><rect x="${safe.left}" y="${y}" width="${safe.right-safe.left}" height="150" rx="${radius}" fill="${active?c.accent:c.surfaceAlt}"/>${active?`<path d="M145 ${y+55}l18 20-18 20" fill="none" stroke="${c.onAccent}" stroke-width="${stroke}"/>`:''}${label(text,190,y+92,f.label,active?c.onAccent:c.ink,'start',active?c.accent:c.surfaceAlt)}</g>`}).join(''));
}
