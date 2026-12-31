import {validateEvents,exportEdits} from './events.js';
import {mountEvents} from './event-editor.js';
import {validate,clamp} from './engine.js';

// Move a shared edge, never change the audio clock or cue data.
export function moveBoundary(project,index,time){
  validate(project);
  if(!Number.isInteger(index)||index<0||index>=project.scenes.length-1||!Number.isFinite(time))throw Error('Select an interior boundary and a finite time');
  const scenes=project.scenes.map(s=>({...s})),a=scenes[index],b=scenes[index+1];
  const min=1/project.fps;
  if(time<a.start+min-1e-9||time>b.end-min+1e-9)throw Error('Each adjacent scene needs at least one frame');
  a.end=time;b.start=time;
  return validate({...project,scenes});
}
export function seekPosition(fraction,duration){
  if(!Number.isFinite(fraction)||!Number.isFinite(duration)||duration<=0)throw Error('Invalid timeline position');
  return clamp(fraction)*duration;
}
export function cueLanes(cues){
  const ends=[];
  return cues.map((cue,index)=>({cue,index})).sort((a,b)=>a.cue.start-b.cue.start||a.index-b.index).map(({cue,index})=>{
    let lane=ends.findIndex(end=>end<=cue.start);if(lane<0)lane=ends.length;ends[lane]=cue.end;
    return {...cue,index,lane};
  });
}
export function exportProject(project){return JSON.stringify(validate(project),null,2)+'\n'}

export function mountTimeline(container,project,cues,{onSeek,onChange,getTime,targets={}}){
  const make=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e};
  let draft=project;const original=project;
  const panel=make('section','timeline-panel');panel.setAttribute('aria-label','Scene and subtitle timeline');
  panel.append(make('h2','', 'Scene and subtitle timeline'),make('p','timeline-note','Audio and subtitle timings are read-only. Edits are preview-only until you export a draft and apply it locally.'));
  const zoomLabel=make('label','timeline-zoom','Zoom '),zoom=make('select');for(const z of [1,2,4,8]){const opt=make('option','',z+'×');opt.value=z;zoom.append(opt)}zoomLabel.append(zoom);panel.append(zoomLabel);
  const scroll=make('div','timeline-scroll'),rail=make('div','timeline-rail');scroll.append(rail);panel.append(scroll);
  const ruler=make('div','timeline-ruler');rail.append(ruler);
  for(let i=0;i<=4;i++){const tick=make('span','timeline-tick', (i*project.duration/4).toFixed(2)+' s');tick.style.left=i*25+'%';if(i===0)tick.classList.add('first');if(i===4)tick.classList.add('last');ruler.append(tick)}
  const scenes=make('div','timeline-track scene-track'),subtitles=make('div','timeline-track subtitle-track'),audio=make('div','timeline-track audio-track','Audio · fixed duration'),events=make('div','timeline-track event-track');
  for(const [name,track] of [['Scenes',scenes],['Subtitles (locked)',subtitles],['Audio (locked)',audio],['Animation events',events]]){rail.append(make('div','track-label',name),track)}
  const playhead=make('div','timeline-playhead');playhead.setAttribute('aria-hidden','true');rail.append(playhead);
  const editor=make('div','timeline-editor'),message=make('p','timeline-message');message.setAttribute('role','status');
  const reset=make('button','','Reset edits'),save=make('button','','Export timeline draft');reset.type=save.type='button';panel.append(editor,reset,save,message);container.append(panel);
  const position=(node,start,end)=>{node.style.left=100*start/draft.duration+'%';node.style.width=100*(end-start)/draft.duration+'%'};
  function block(track,start,end,text,description,cls){const b=make('button','timeline-block '+cls,text);b.type='button';b.title=description;b.setAttribute('aria-label',description);position(b,start,end);b.onclick=()=>onSeek(start);track.append(b);return b}
  const lanes=cueLanes(cues);subtitles.style.height=Math.max(1,...lanes.map(c=>c.lane+1))*30+'px';
  for(const c of lanes){const b=block(subtitles,c.start,c.end,String(c.index+1),`Subtitle ${c.index+1}, ${c.start.toFixed(3)}–${c.end.toFixed(3)} s: ${c.text}`,'cue-block');b.style.top=c.lane*30+'px'}
  for(const track of [scenes,subtitles,audio,events,ruler])track.addEventListener('click',e=>{if(e.target.closest('button'))return;const r=track.getBoundingClientRect();onSeek(seekPosition((e.clientX-r.left)/r.width,draft.duration))});
  function redraw(){
    scenes.replaceChildren();editor.replaceChildren();
    draft.scenes.forEach((s,i)=>{block(scenes,s.start,s.end,s.title||s.id,`${s.title||s.id}: ${s.start.toFixed(3)}–${s.end.toFixed(3)} s`,'scene-block');if(i===draft.scenes.length-1)return;
      const label=make('label','boundary-label',`${s.title||s.id} → ${draft.scenes[i+1].title||draft.scenes[i+1].id} (s) `),input=make('input');input.type='number';input.step='any';input.min=s.start+1/draft.fps;input.max=draft.scenes[i+1].end-1/draft.fps;input.value=s.end;label.append(input);const apply=make('button','','Apply');apply.type='button';
      apply.onclick=()=>{try{if(input.value.trim()==='')throw Error('Enter a boundary time');draft=validateEvents(moveBoundary(draft,i,input.valueAsNumber),cues,targets);onChange(draft);redraw();message.textContent='Boundary updated in preview. Export to keep changes.'}catch(e){message.textContent=e.message;input.focus()}};
      const row=make('div','boundary-row');row.append(label,apply);editor.append(row);
    });
    if(draft.scenes.length===1)editor.append(make('p','','No interior boundaries. Create more scenes in the storyboard first.'));
    mountEvents(editor,events,draft,cues,targets,{onSeek,onChange:next=>{draft=next;onChange(draft);redraw();message.textContent='Event updated in preview.'},onError:text=>{message.textContent=text}});
    reset.disabled=draft===original;save.disabled=draft===original;
  }
  zoom.onchange=()=>{rail.style.width=Number(zoom.value)*100+'%'};
  reset.onclick=()=>{draft=original;onChange(draft);redraw();message.textContent='Scene edits reset.'};
  save.onclick=()=>{const url=URL.createObjectURL(new Blob([exportEdits(original,draft)],{type:'application/json'}));const a=make('a');a.href=url;a.download='timeline-draft.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);message.textContent='Exported draft. Apply with node apply-timeline.js <project> <draft-file>.'};
  function update(time){playhead.style.left=100*clamp(time,0,draft.duration)/draft.duration+'%'}
  redraw();update(getTime());return {update};
}
