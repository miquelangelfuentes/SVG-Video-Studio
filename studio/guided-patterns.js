import {esc} from './engine.js';
import {base} from './components.js';
import {design as d} from './design.js';
import {phase} from './motion.js';
const c=d.color;
const verified=new WeakSet();
const maxBytes=12*1024*1024;
export async function approveRaster(record,bytes){
  if(!record||!/^input\/assets\/[A-Za-z0-9][A-Za-z0-9_-]*\.png$/.test(record.path)||!['source','permission'].every(k=>typeof record[k]==='string'&&record[k].trim())||record.redactionReviewed!==true||record.useApproved!==true||!/^([a-f0-9]{64})$/.test(record.sha256))throw Error('Asset requires local PNG, source, permission, review and SHA-256');
  if(!(bytes instanceof Uint8Array)||bytes.length<33||bytes.length>maxBytes||![137,80,78,71,13,10,26,10].every((v,i)=>bytes[i]===v)||String.fromCharCode(...bytes.slice(12,16))!=='IHDR')throw Error('Invalid PNG header or size');
  const h=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),v=>v.toString(16).padStart(2,'0')).join('');
  if(h!==record.sha256)throw Error('Asset hash mismatch');
  const v=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength),width=v.getUint32(16),height=v.getUint32(20);
  if(!width||!height||width>8192||height>8192||width*height>32000000)throw Error('Unsupported PNG dimensions');
  let binary='';for(let i=0;i<bytes.length;i+=8192)binary+=String.fromCharCode(...bytes.subarray(i,i+8192));
  const asset=Object.freeze({width,height,uri:'data:image/png;base64,'+btoa(binary)});verified.add(asset);return asset;
}
export async function loadRaster(projectRoot,record){
  const root=new URL(projectRoot);if(!['http:','https:'].includes(root.protocol)||!/^\/projects\/[A-Za-z0-9_-]+\/$/.test(root.pathname)||root.origin!==location.origin)throw Error('Expected local project URL');
  if(!/^input\/assets\/[A-Za-z0-9][A-Za-z0-9_-]*\.png$/.test(record?.path??''))throw Error('Invalid local asset path');
  const r=await fetch(new URL(record.path,root),{redirect:'error'});if(!r.ok)throw Error('Asset missing');return approveRaster(record,new Uint8Array(await r.arrayBuffer()));
}
function region(asset,r){if(!verified.has(asset)||!r||![r.x,r.y,r.width,r.height].every(Number.isFinite)||r.x<0||r.y<0||r.width<=0||r.height<=0||r.x+r.width>asset.width||r.y+r.height>asset.height)throw Error('Invalid raster or crop bounds');return r}
function fit(w,h,box){const k=Math.min(box.width/w,box.height/h);return {x:box.x+(box.width-w*k)/2,y:box.y+(box.height-h*k)/2,width:w*k,height:h*k,k}}
function picture(a,b,r={x:0,y:0,width:a.width,height:a.height}){region(a,r);const f=fit(r.width,r.height,b);return `<svg x="${f.x}" y="${f.y}" width="${f.width}" height="${f.height}" viewBox="${r.x} ${r.y} ${r.width} ${r.height}" overflow="hidden"><image href="${a.uri}" x="0" y="0" width="${a.width}" height="${a.height}"/></svg>`}
function text(s,x,y,size=40,fill=c.ink,anchor='start'){if(typeof s!=='string'||!s.trim()||s.includes('\n'))throw Error('Short single-line text required');return `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${anchor}">${esc(s)}</text>`}
function timing(t,duration,ctx,target,i,n){const step=duration/n;return phase(t,i*step,Math.min(.4,step*.65),{ctx,target})}
function outline(a,r,b,p){const f=fit(a.width,a.height,b);return `<rect x="${f.x+r.x*f.k}" y="${f.y+r.y*f.k}" width="${r.width*f.k}" height="${r.height*f.k}" fill="none" stroke="${c.paper}" stroke-width="12" opacity="${p}"/><rect x="${f.x+r.x*f.k}" y="${f.y+r.y*f.k}" width="${r.width*f.k}" height="${r.height*f.k}" fill="none" stroke="${c.accent}" stroke-width="6" opacity="${p}"/>`}
const full={x:120,y:205,width:1680,height:560},left={x:120,y:245,width:800,height:500},right={x:1000,y:245,width:800,height:500};
export const screenshotTargets=Object.freeze(['highlight','detail']);
export function screenshotFocus(title,{asset,area,note},t,duration,ctx){region(asset,area);const p=timing(t,duration,ctx,'highlight',0,2),z=timing(t,duration,ctx,'detail',1,2);return base(title,picture(asset,left)+outline(asset,area,left,p)+text('Context',120,225,36,c.muted)+`<g opacity="${z}">${text('Detall ampliat',1000,225,36,c.muted)}${picture(asset,right,area)}</g>`+text(note,120,820));}
export function guidedTargets(n){return Array.from({length:n},(_,i)=>`step-${i}`)}
export function guidedScreenshot(title,{asset,steps},t,duration,ctx){if(!Array.isArray(steps)||steps.length<1||steps.length>3)throw Error('Use one to three steps');for(const s of steps){region(asset,s.area);text(s.label,0,0)}const p=steps.map((_,i)=>timing(t,duration,ctx,`step-${i}`,i,steps.length));let i=p.findLastIndex(v=>v>0);if(i<0)i=0;return base(title,picture(asset,full)+outline(asset,steps[i].area,full,p[i])+`<g opacity="${p[i]}">${text(`${i+1}. ${steps[i].label}`,120,820)}</g>`);}
export function excerptTargets(n){return Array.from({length:n},(_,i)=>`line-${i}`)}
export function documentExcerpt(title,{lines,source},t,duration,ctx){if(!Array.isArray(lines)||lines.length<1||lines.length>4)throw Error('Use one to four verbatim short lines');const p=lines.map((_,i)=>timing(t,duration,ctx,`line-${i}`,i,lines.length));const i=p.findLastIndex(v=>v>0);return base(title,lines.map((s,j)=>{const y=260+j*120;return `<g>${i===j?`<rect x="120" y="${y-65}" width="1680" height="100" rx="8" fill="${c.surface}" opacity="${p[j]}"/><path d="M140 ${y-45}V${y+15}" stroke="${c.accent}" stroke-width="8" opacity="${p[j]}"/>`:''}${text(s,170,y,44)}</g>`}).join('')+text(source,120,820,36,c.muted));}
