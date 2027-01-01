import {design,contrast} from './design.js';

const EPS=1;
const finiteBox=b=>b&&[b.x,b.y,b.width,b.height].every(Number.isFinite)&&b.width>=0&&b.height>=0;
const right=b=>b.x+b.width, bottom=b=>b.y+b.height;
const within=(b,s)=>b.x>=s.left-EPS&&b.y>=s.top-EPS&&right(b)<=s.right+EPS&&bottom(b)<=s.bottom+EPS;
const intersection=(a,b)=>Math.max(0,Math.min(right(a),right(b))-Math.max(a.x,b.x))*Math.max(0,Math.min(bottom(a),bottom(b))-Math.max(a.y,b.y));
function hex(color){if(/^#[0-9a-f]{6}$/i.test(color))return color;const m=/^rgb\(\s*(\d+),\s*(\d+),\s*(\d+)\s*\)$/.exec(color);return m&&m.slice(1).every(v=>+v<=255)?'#'+m.slice(1).map(v=>(+v).toString(16).padStart(2,'0')).join(''):null}

// Snapshot geometry is in canvas coordinates. Alignment and backgrounds must be declared by authors.
export function inspectVisual(items){
  const issues=[],counts={visible:0,contrastChecked:0,contrastUnverified:0,alignmentGroups:0};
  const issue=(severity,code,ids,detail)=>issues.push({severity,code,ids,detail});
  const visible=items.filter(x=>x.visible!==false&&x.opacity>0.01);
  counts.visible=visible.length;
  const valid=[];
  for(const a of visible){
    if(!finiteBox(a.box)){issue('error','invalid-geometry',[a.id],'Non-finite or invalid bounding box');continue}valid.push(a);
    if(!within(a.box,{left:0,top:0,right:design.canvas.width,bottom:design.canvas.height}))issue('error','canvas-overflow',[a.id],'Bounding box exceeds canvas');
    else if(!within(a.box,design.safe)&&!a.allowSafe)issue('warning','safe-area',[a.id],'Outside planned content safe area');
    if(a.kind==='text'){
      const fg=hex(a.fill||''),bg=hex(a.background||'');
      if(fg&&bg&&a.opacity>=.999&&a.backgroundCertain){counts.contrastChecked++;const ratio=contrast(fg,bg);if(ratio<4.5)issue('error','static-contrast',[a.id],`Declared opaque pair ${ratio.toFixed(2)}:1 < 4.5:1`)}
      else counts.contrastUnverified++;
    }
  }
  const texts=valid.filter(a=>a.kind==='text'&&a.box.width>0&&a.box.height>0);
  for(let i=0;i<texts.length;i++)for(let j=i+1;j<texts.length;j++){
    const a=texts[i],b=texts[j];if(a.overlapGroup&&a.overlapGroup===b.overlapGroup)continue;
    const area=intersection(a.box,b.box),smaller=Math.min(a.box.width*a.box.height,b.box.width*b.box.height);
    if(area>16&&area/smaller>.08)issue('warning','text-overlap',[a.id,b.id],'Bounding boxes intersect; inspect glyphs and intentional layering');
  }
  const groups=new Map();for(const a of valid){if(!a.alignGroup||!['left','center','right','top','middle','bottom'].includes(a.alignEdge))continue;const key=a.alignGroup+'|'+a.alignEdge;if(!groups.has(key))groups.set(key,[]);groups.get(key).push(a)}
  for(const group of groups.values()){if(group.length<2)continue;counts.alignmentGroups++;const edge=a=>({left:a.box.x,center:a.box.x+a.box.width/2,right:right(a.box),top:a.box.y,middle:a.box.y+a.box.height/2,bottom:bottom(a.box)})[a.alignEdge];const values=group.map(edge);if(Math.max(...values)-Math.min(...values)>4)issue('warning','alignment',group.map(a=>a.id),'Declared alignment differs by more than 4 SVG px')}
  return {issues,counts};
}

// Browser only: measured DOM rectangles, including transforms. Bounding boxes are not pixel masks.
export function collectVisual(canvas){
  const root=canvas.getBoundingClientRect(),sx=1920/root.width,sy=1080/root.height;
  const nodes=[...canvas.querySelectorAll('text,[data-qa-check]')].filter(e=>!e.closest('defs,clipPath,mask,pattern,marker,symbol'));
  return nodes.map((e,i)=>{
    const r=e.getBoundingClientRect(),style=getComputedStyle(e);let opacity=1,visible=true;
    for(let n=e;n&&n!==canvas.parentElement;n=n.parentElement){const s=getComputedStyle(n);opacity*=Number(s.opacity);if(s.display==='none'||s.visibility==='hidden'||s.visibility==='collapse')visible=false}
    opacity*=Number(style.fillOpacity||1);
    const bg=e.closest('[data-qa-bg]'),align=e.getAttribute('data-qa-align')?.split(':')??[];
    return {id:e.id||`item-${i+1}`,kind:e.localName==='text'?'text':'shape',box:{x:(r.left-root.left)*sx,y:(r.top-root.top)*sy,width:r.width*sx,height:r.height*sy},opacity,visible,fill:style.fill,background:bg?.getAttribute('data-qa-bg'),backgroundCertain:!!bg,allowSafe:!!e.closest('[data-qa-allow-safe]'),overlapGroup:e.getAttribute('data-qa-overlap'),alignGroup:align[0],alignEdge:align[1]};
  });
}
export function reviewVisual(canvas){return inspectVisual(collectVisual(canvas))}

export function inspectCaption(items,box,placement='overlay'){
  if(!box)return {status:'no_active_caption',issues:[]};
  if(!finiteBox(box)||box.width===0||box.height===0)return {status:'unverified',issues:[]};
  const issues=[];
  const below=placement==='below';
  if(!within(box,{left:0,top:below?1080:0,right:1920,bottom:below?Infinity:1080}))issues.push({severity:'error',code:'caption-overflow',ids:[],detail:below?'External caption must be below the image and within its width':'Caption exceeds canvas'});
  for(const a of items){if(a.visible!==false&&a.opacity>.01&&finiteBox(a.box)&&intersection(a.box,box)>16)issues.push({severity:'warning',code:'caption-collision',ids:[a.id],detail:'Caption intersects measured content; inspect rendered frame'})}
  return {status:'measured',issues};
}
export function reviewCaption(canvas,caption){
  if(caption.hidden||!caption.textContent.trim())return inspectCaption([],null);
  const root=canvas.getBoundingClientRect(),r=caption.getBoundingClientRect(),sx=1920/root.width,sy=1080/root.height;
  const result=inspectCaption(collectVisual(canvas),{x:(r.left-root.left)*sx,y:(r.top-root.top)*sy,width:r.width*sx,height:r.height*sy},caption.dataset.placement);
  if(caption.dataset.placement==='below'&&(caption.scrollHeight>caption.clientHeight+1||caption.scrollWidth>caption.clientWidth+1))
    result.issues.push({severity:'error',code:'caption-clipping',ids:[],detail:'External caption text exceeds its box'});
  return result;
}
