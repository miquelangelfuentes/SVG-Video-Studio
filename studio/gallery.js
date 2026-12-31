import {buildRegistry} from './registry.js';
const $=id=>document.getElementById(id);
try{
 const response=await fetch('generated/gallery-sample.png');if(!response.ok)throw Error('Executa node tests/prepare-gallery.js des de l’arrel del repositori.');
 const entries=await buildRegistry(new Uint8Array(await response.arrayBuffer()));
 let active,time=0,playing=false,previous=null,frameId=0;
 function paint(){ $('preview').innerHTML=active.draw(time);$('seek').value=time;$('time').textContent=time.toFixed(2)+' / '+active.duration+' s';$('play').textContent=playing?'Pausa':'Reprodueix' }
 function stop(){playing=false;previous=null;cancelAnimationFrame(frameId);frameId=0}
 function select(e){stop();active=e;time=e.duration;$('name').textContent=e.name;$('seek').max=e.duration;$('details').replaceChildren();for(const [k,v] of [['Ús didàctic',e.usage],['Limitacions',e.limits],['Mòdul / funció',e.module+' / '+e.fn],['Paràmetres',e.params.join(' · ')],['Ancoratges de la mostra',e.targets.join(', ')||'Sense ancoratges editables']]){const dt=document.createElement('dt'),dd=document.createElement('dd');dt.textContent=k;dd.textContent=v;$('details').append(dt,dd)}for(const b of $('entries').querySelectorAll('button'))b.setAttribute('aria-pressed',String(b.dataset.id===e.id));paint()}
 function list(){const visible=entries.filter(e=>!$('filter').value||e.category===$('filter').value);$('entries').replaceChildren();for(const e of visible){const b=document.createElement('button');b.type='button';b.dataset.id=e.id;b.textContent=e.name;b.onclick=()=>select(e);$('entries').append(b)}select(visible.find(e=>e===active)||visible[0])}
 for(const c of new Set(entries.map(e=>e.category))){const o=document.createElement('option');o.value=o.textContent=c;$('filter').append(o)}
 $('filter').onchange=list;$('seek').oninput=()=>{stop();time=Number($('seek').value);paint()};$('restart').onclick=()=>{stop();time=0;paint()};$('play').onclick=()=>{if(playing)stop();else{if(time>=active.duration)time=0;playing=true;previous=null;frameId=requestAnimationFrame(tick)}paint()};
 function tick(now){if(!playing)return;if(previous!==null)time=Math.min(active.duration,time+(now-previous)/1000);previous=now;if(time>=active.duration)stop();paint();if(playing)frameId=requestAnimationFrame(tick)}
 list();$('status').textContent=entries.length+' components disponibles';
}catch(e){$('status').textContent=e.message;for(const id of ['play','restart','seek','filter'])$(id).disabled=true}
