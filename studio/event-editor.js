import {eventTime,setEvent,removeEvent} from './events.js';

export function mountEvents(container,track,project,cues,targets,{onChange,onSeek,onError}){
  const el=(tag,text)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;return e};
  const select=(options)=>{const s=el('select');for(const [v,t] of options){const o=el('option',t);o.value=v;s.append(o)}return s};
  const number=(value)=>{const n=el('input');n.type='number';n.step='any';n.value=value;return n};
  const label=(title,node)=>{const l=el('label',title+' ');l.append(node);return l};
  const button=(title,fn)=>{const b=el('button',title);b.type='button';b.onclick=fn;return b};
  const row=el('div');row.className='row';
  const scene=select(project.scenes.map(s=>[s.id,s.title||s.id])),target=select([]),mode=select([['time','Absolute time'],['start','Subtitle start'],['end','Subtitle end']]);
  const cue=select(cues.map((c,i)=>[i,`${i+1}: ${c.text.slice(0,80)}`])),time=number(0),duration=number(.35);
  const timeLabel=label('Time / offset (s)',time),cueLabel=label('Subtitle',cue);
  function updateTargets(){target.replaceChildren();for(const t of targets[scene.value]??[]){const o=el('option',t);o.value=t;target.append(o)}time.value=project.scenes.find(s=>s.id===scene.value).start;load()}
  function load(){const e=(project.events??[]).find(e=>e.sceneId===scene.value&&e.target===target.value);if(e){mode.value=e.anchor?.edge??'time';if(e.anchor)cue.value=e.anchor.cue;time.value=e.anchor?.offset??e.time;duration.value=e.duration}else{mode.value='time';time.value=project.scenes.find(s=>s.id===scene.value).start;duration.value=.35}cueLabel.hidden=mode.value==='time'}
  scene.onchange=updateTargets;target.onchange=load;mode.onchange=()=>{cueLabel.hidden=mode.value==='time';time.value=mode.value==='time'?project.scenes.find(s=>s.id===scene.value).start:0};
  row.append(label('Scene',scene),label('Target',target),label('Anchor',mode),cueLabel,timeLabel,label('Duration (s)',duration));
  row.append(button('Apply event',()=>{try{const e={sceneId:scene.value,target:target.value,duration:duration.valueAsNumber};if(mode.value==='time')e.time=time.valueAsNumber;else{if(cue.value==='')throw Error('Select a subtitle');e.anchor={cue:Number(cue.value),edge:mode.value,offset:time.valueAsNumber}}onChange(setEvent(project,cues,targets,e))}catch(e){onError(e.message)}}),button('Remove event',()=>onChange(removeEvent(project,scene.value,target.value))));
  container.append(el('h3','Animation events'),el('p','Choose a target declared by the scene author. Subtitle anchors use the original cue timestamps.'),row);
  track.replaceChildren();const ends=[];
  for(const e of [...(project.events??[])].sort((a,b)=>eventTime(a,cues)-eventTime(b,cues))){const start=eventTime(e,cues);let lane=ends.findIndex(t=>t<=start);if(lane<0)lane=ends.length;ends[lane]=start+e.duration;const b=button(e.target,()=>onSeek(start));b.className='timeline-block event-block';b.style.left=100*start/project.duration+'%';b.style.width=100*e.duration/project.duration+'%';b.style.top=lane*30+'px';b.title=`${e.sceneId}: ${e.target} at ${start.toFixed(3)} s`;b.setAttribute('aria-label',b.title);track.append(b)}
  track.style.height=Math.max(1,ends.length)*30+'px';updateTargets();
}
