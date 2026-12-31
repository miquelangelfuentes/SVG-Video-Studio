import {readFileSync,writeFileSync,renameSync,mkdirSync,rmdirSync,unlinkSync,realpathSync,existsSync} from 'node:fs';
import {resolve,dirname,join} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {isDeepStrictEqual} from 'node:util';
import {createHash,randomUUID} from 'node:crypto';
import {validate,parseSrt} from './studio/engine.js';
import {validateEvents} from './studio/events.js';
const root=dirname(fileURLToPath(import.meta.url));
const json=p=>JSON.parse(readFileSync(p,'utf8'));
const hash=p=>createHash('sha256').update(readFileSync(p)).digest('hex');
export function applyEdits(current,envelope,cues,targets){
  if(envelope.version!==1||!isDeepStrictEqual(current,envelope.base))throw Error('Stale or invalid draft; reopen the project and export again');
  const next=validateEvents(envelope.draft,cues,targets);validate(current);
  if(next.scenes.length!==current.scenes.length)throw Error('Scene count cannot change in a timeline draft');
  const immutable=p=>{const {events,scenes,...rest}=p;return {...rest,scenes:scenes.map(({start,end,...s})=>s)}};
  if(!isDeepStrictEqual(immutable(next),immutable(current)))throw Error('Draft changes locked project metadata');
  if(next.scenes.some(s=>s.end-s.start<1/next.fps-1e-9))throw Error('Each scene needs at least one frame');
  return next;
}
export async function persist(root,id,draftFile){
  if(!/^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$/.test(id))throw Error('Invalid project ID');
  const p=join(root,'projects',id);if(realpathSync(p)!==p)throw Error('Project symlink not supported');
  const lock=join(p,'.timeline-lock');mkdirSync(lock);
  const path=join(p,'project.json'),tmp=join(p,'.timeline-'+randomUUID()+'.tmp');
  try{
    const local=rel=>{const r=realpathSync(resolve(p,rel));if(!r.startsWith(p+ (process.platform==='win32'?'\\':'/')))throw Error('Input outside project');return r};
    if(realpathSync(path)!==path)throw Error('Manifest symlink not supported');
    const current=json(path),audio=local(current.audio),subs=local(current.subtitles),before=[hash(audio),hash(subs)];
    const record=join(p,'input','integrity.json');if(existsSync(record)){const h=json(record).sha256;if(h.audio!==before[0]||h.subtitles!==before[1])throw Error('Original input integrity mismatch')}
    const cues=parseSrt(readFileSync(subs,'utf8'));
    const {eventTargets={}}=await import(pathToFileURL(local('scenes.js')).href);
    const next=applyEdits(current,json(draftFile),cues,eventTargets);
    writeFileSync(tmp,JSON.stringify(next,null,2)+'\n',{flag:'wx'});
    if(!isDeepStrictEqual(json(path),current)||hash(audio)!==before[0]||hash(subs)!==before[1])throw Error('Project or inputs changed during save');
    renameSync(tmp,path);return next;
  }finally{if(existsSync(tmp))unlinkSync(tmp);rmdirSync(lock)}
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  try{if(process.argv.length!==4)throw Error('Usage: node apply-timeline.js <project-id> <draft.json>');await persist(root,process.argv[2],process.argv[3]);console.log('Saved validated project manifest; audio and SRT unchanged.')}
  catch(e){console.error(e.message);process.exitCode=1}
}
