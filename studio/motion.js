import {clamp} from './engine.js';

export const motion=Object.freeze({quick:.2,reveal:.35,transition:.45,offset:20});
const curves=Object.freeze({linear:p=>p,smooth:p=>p*p*(3-2*p),out:p=>1-(1-p)**3,inOut:p=>p<.5?4*p**3:1-(-2*p+2)**3/2});
function finite(...values){if(!values.every(Number.isFinite))throw Error('Motion values must be finite')}
export function easing(p,curve='smooth'){
  finite(p);if(!Object.hasOwn(curves,curve))throw Error('Unknown easing: '+curve);
  return curves[curve](clamp(p));
}
export function phase(t,start,duration,{ctx,target,curve='smooth'}={}){
  finite(t,start,duration);if(duration<=0)throw Error('Motion duration must be positive');
  return easing(ctx&&target?ctx.progress(target,start,duration):(t-start)/duration,curve);
}
export function mix(a,b,p){finite(a,b,p);return a+(b-a)*clamp(p)}
export function revealState(p,{dx=0,dy=motion.offset}={}){finite(p,dx,dy);p=clamp(p);return {opacity:p,x:mix(dx,0,p),y:mix(dy,0,p)}}
export function transformState(from,to,p){
  const a={x:0,y:0,scale:1,...from},b={x:0,y:0,scale:1,...to};
  if(a.scale<=0||b.scale<=0)throw Error('Scale must be positive');
  return {x:mix(a.x,b.x,p),y:mix(a.y,b.y,p),scale:mix(a.scale,b.scale,p)};
}
export function transformAttr({x,y,scale=1},cx=0,cy=0){finite(x,y,scale,cx,cy);if(scale<=0)throw Error('Scale must be positive');return `translate(${x} ${y}) translate(${cx} ${cy}) scale(${scale}) translate(${-cx} ${-cy})`}
export function lineState(x1,y1,x2,y2,p){return {x1,y1,x2:mix(x1,x2,p),y2:mix(y1,y2,p)}}
export function crossfade(p){finite(p);p=clamp(p);return {out:1-p,in:p}}
// A single emphasis pulse; no perpetual motion and no flashing.
export function emphasis(p){finite(p);p=clamp(p);return 4*p*(1-p)}
