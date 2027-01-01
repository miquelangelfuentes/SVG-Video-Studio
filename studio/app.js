import {reviewVisual,reviewCaption} from './visual-qa.js';
import {validateEvents,animationContext} from './events.js';
import {validate,parseSrt,sceneAt,clamp} from './engine.js';
import {mountTimeline} from './timeline.js';
const $=id=>document.getElementById(id);const params=new URLSearchParams(location.search),id=params.get('project')||'demo';
if(!/^[a-zA-Z0-9_-]+$/.test(id))throw Error('Invalid project ID');
if(params.has('render'))document.body.classList.add('render');
const root=new URL(`../projects/${id}/`,import.meta.url);const read=async path=>{const r=await fetch(new URL(path,root));if(!r.ok)throw Error(`Missing ${path}: ${r.status}`);return r.text()};
try{
 let p=validate(JSON.parse(await read('project.json')));const cues=parseSrt(await read(p.subtitles));const renderers=await import(new URL('scenes.js',root));
 const targets=renderers.eventTargets??{};validateEvents(p,cues,targets);
 if(cues.some(c=>c.start<0||c.end>p.duration+.05))throw Error('Subtitle outside project duration');
 if(p.captionPlacement==='below'){
  $('caption').dataset.placement='below';
  $('stage').after($('caption'));
 }
 const audio=$('audio');
 // During frame capture FFmpeg reads the original track, not the browser.
 if(params.has('render'))audio.preload='none';
 audio.src=new URL(p.audio,root).href;const seek=$('seek');seek.max=p.duration;const sel=$('scenes');
 for(const s of p.scenes){const option=document.createElement('option');option.value=s.id;option.textContent=s.title;sel.append(option)}
 let timeline;let current=0;function renderAt(t){current=clamp(Number(t),0,p.duration);const s=sceneAt(p.scenes,current);const fn=renderers.scenes[s.id];if(!fn)throw Error('Missing renderer '+s.id);$('canvas').innerHTML=fn(clamp(current-s.start,0,s.end-s.start),s,animationContext(p,cues,s,current));const active=cues.filter(c=>c.start<=current&&current<c.end).map(c=>c.text).join('\n');$('caption').textContent=active;$('caption').hidden=!$('subs').checked||!active;$('cue').textContent=active;seek.value=current;sel.value=s.id;$('time').textContent=`${current.toFixed(2)} / ${p.duration.toFixed(2)} s`;timeline?.update(current);return s.id}
 function jump(t){audio.pause();audio.currentTime=clamp(t,0,p.duration);renderAt(t)}
 seek.oninput=()=>jump(+seek.value);sel.onchange=()=>jump(p.scenes.find(s=>s.id===sel.value).start);$('speed').onchange=e=>audio.playbackRate=+e.target.value;$('back').onclick=()=>jump(current-1/p.fps);$('next').onclick=()=>jump(current+1/p.fps);$('subs').onchange=()=>renderAt(current);
 audio.addEventListener('loadedmetadata',()=>{if(Math.abs(audio.duration-p.duration)>.05)$('status').textContent='Audio duration mismatch: update project metadata'});audio.addEventListener('error',()=>{$('status').textContent='Audio could not be loaded'});audio.addEventListener('seeked',()=>renderAt(audio.currentTime));
 function tick(){if(!audio.paused)renderAt(audio.currentTime);requestAnimationFrame(tick)}
 if(!params.has('render')){timeline=mountTimeline($('controls'),p,cues,{onSeek:jump,onChange:next=>{audio.pause();p=next;window.studio.project=p;renderAt(current)},getTime:()=>current,targets});requestAnimationFrame(tick);}
 renderAt(0);
 const fonts=await Promise.allSettled([400,700].map(weight=>document.fonts.load(weight+' 16px "DejaVu Sans"')));
 await document.fonts.ready;
 window.studio={renderAt,project:p,cues,reviewVisual:()=>reviewVisual($('canvas')),reviewCaption:()=>reviewCaption($('canvas'),$('caption'))};
 $('status').textContent=p.title+(fonts.some(f=>f.status==='rejected')?' — DejaVu Sans unavailable. Check font substitution.':'');
}catch(e){$('status').textContent=e.message;throw e}
