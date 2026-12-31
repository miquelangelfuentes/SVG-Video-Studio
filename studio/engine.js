export const clamp=(n,a=0,b=1)=>Math.max(a,Math.min(b,n));
export const progress=(t,start,duration)=>clamp((t-start)/duration);
export const ease=p=>p*p*(3-2*p);
export const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&apos;'}[c]));
export function sceneAt(scenes,t){return scenes.find(s=>t>=s.start&&t<s.end)||scenes.at(-1)}
export function parseSrt(text){
 const time=s=>{const m=s.match(/^(\d+):(\d{2}):(\d{2})[,.](\d{3})$/);if(!m)throw Error('Invalid cue timestamp: '+s);return +m[1]*3600+ +m[2]*60+ +m[3]+ +m[4]/1000};
 return text.replace(/^\uFEFF/,'').trim().split(/\r?\n\s*\r?\n/).filter(Boolean).map(block=>{const l=block.split(/\r?\n/);const i=l.findIndex(x=>x.includes('-->'));if(i<0)throw Error('Missing cue timing');const [a,b]=l[i].split('-->').map(x=>x.trim().split(/\s/)[0]);const start=time(a),end=time(b);if(end<=start)throw Error('Invalid cue interval');return {start,end,text:l.slice(i+1).join('\n')}});
}
export function validate(p){if(!Number.isFinite(p.duration)||p.duration<=0||!Number.isInteger(p.fps)||p.fps<=0||!p.scenes?.length)throw Error('Invalid project duration, fps or scenes');let end=0;const ids=new Set();for(const s of p.scenes){if(!Number.isFinite(s.start)||!Number.isFinite(s.end)||Math.abs(s.start-end)>1e-6||s.end<=s.start||!s.id||ids.has(s.id))throw Error('Scenes must have unique IDs and contiguous intervals');ids.add(s.id);end=s.end}if(Math.abs(end-p.duration)>1e-6)throw Error('Scenes must cover duration');return p}
