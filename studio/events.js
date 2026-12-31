import {validate,clamp} from './engine.js';

// Cue references are zero-based positions in the immutable SRT, not SRT sequence numbers.
export function eventTime(event,cues){
  if(!event.anchor)return event.time;
  const {cue,edge,offset}=event.anchor;
  if(!Number.isInteger(cue)||!cues[cue]||!['start','end'].includes(edge)||!Number.isFinite(offset))throw Error('Invalid subtitle anchor');
  return cues[cue][edge]+offset;
}
export function validateEvents(project,cues,targets){
  validate(project);
  const events=project.events??[];
  if(!Array.isArray(events))throw Error('Events must be an array');
  const used=new Set();
  for(const e of events){
    const s=project.scenes.find(s=>s.id===e.sceneId),key=e.sceneId+'/'+e.target;
    if(!s||typeof e.target!=='string'||!targets[e.sceneId]?.includes(e.target)||used.has(key))throw Error('Unknown or duplicate animation target: '+key);
    used.add(key);
    if((e.anchor!=null)===(e.time!=null))throw Error('Specify exactly one time or anchor');
    const t=eventTime(e,cues);
    if(!Number.isFinite(t)||!Number.isFinite(e.duration)||e.duration<=0||t<s.start-1e-9||t+e.duration>s.end+1e-9)throw Error('Event must fit inside scene: '+key);
  }
  return project;
}
export function animationContext(project,cues,scene,time){
  const byTarget=new Map((project.events??[]).filter(e=>e.sceneId===scene.id).map(e=>[e.target,e]));
  return {progress(target,start,duration){const e=byTarget.get(target);return e?clamp((time-eventTime(e,cues))/e.duration):clamp((time-scene.start-start)/duration)}};
}
export function setEvent(project,cues,targets,event){
  const events=(project.events??[]).filter(e=>e.sceneId!==event.sceneId||e.target!==event.target);
  return validateEvents({...project,events:[...events,event]},cues,targets);
}
export function removeEvent(project,sceneId,target){return {...project,events:(project.events??[]).filter(e=>e.sceneId!==sceneId||e.target!==target)}}
export function exportEdits(base,draft){return JSON.stringify({version:1,base,draft},null,2)+'\n'}
