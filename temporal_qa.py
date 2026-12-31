"""Local preflight and critical-frame selection; no browser required."""
import hashlib
import json
import math
import re
from pathlib import Path


def timing(project, cues):
    duration, fps = project['duration'], project['fps']
    if not isinstance(fps, int) or isinstance(fps, bool) or fps <= 0 or not math.isfinite(duration) or duration <= 0:
        raise ValueError('Invalid duration or fps')
    frames = math.ceil(duration * fps)
    selected, issues = set(), []
    def issue(severity, code, detail):
        issues.append(dict(severity=severity, code=code, detail=detail))
    def sample(t):
        if math.isfinite(t): selected.add(max(0, min(frames-1, math.floor(t*fps+1e-9))))
    def edge(t):
        n = math.ceil(t*fps-1e-9)
        for k in (n-1,n,n+1): selected.add(max(0,min(frames-1,k)))
    def span(a,b):
        edge(a); edge(b)
        for q in (.05,.5,.95): sample(a+(b-a)*q)
    edge(0);edge(duration)
    scenes={};end=0
    for s in project['scenes']:
        a,b=s['start'],s['end']
        if not math.isfinite(a) or not math.isfinite(b) or abs(a-end)>1e-6 or b<=a or not s['id'] or s['id'] in scenes:
            raise ValueError('Invalid scene coverage or ID')
        if b-a<1/fps-1e-9: issue('warning','short-scene',s['id'])
        scenes[s['id']]=(a,b);end=b;span(a,b)
    if abs(end-duration)>1e-6: raise ValueError('Scenes do not cover audio duration')
    for i,c in enumerate(cues):
        span(c['start'],c['end'])
        if c['end']-c['start']<1/fps: issue('warning','short-cue',str(i))
    used=set()
    for e in project.get('events',[]):
        key=(e['sceneId'],e['target'])
        if key in used or key[0] not in scenes: raise ValueError('Duplicate event or missing scene')
        used.add(key)
        if (e.get('anchor') is None)==(e.get('time') is None): raise ValueError('Expected exactly one event time or anchor')
        if e.get('anchor') is not None:
            a=e['anchor'];i=a['cue']
            if not isinstance(i,int) or isinstance(i,bool) or not 0<=i<len(cues) or a['edge'] not in ('start','end'): raise ValueError('Invalid cue anchor')
            t=cues[i][a['edge']]+a['offset']
        else: t=e['time']
        d=e['duration'];start,stop=scenes[key[0]]
        if not math.isfinite(t) or not math.isfinite(d) or d<=0 or t<start-1e-9 or t+d>stop+1e-9: raise ValueError('Event outside scene or invalid duration')
        if d<1/fps: issue('warning','subframe-event','/'.join(key))
        span(t,t+d)
    return {'frame_count':frames,'sample_indices':sorted(selected),'issues':issues,'events':len(used),'cues':len(cues)}


def audit_assets(project_dir):
    """Check declared local PNG derivatives, not truth of attestations or actual usage."""
    root=Path(project_dir).resolve(); records=root/'input/assets.json'; directory=root/'input/assets'
    entries=json.loads(records.read_text(encoding='utf-8')) if records.exists() else []
    if not isinstance(entries,list): raise ValueError('assets.json must be an array')
    seen=set()
    for r in entries:
        rel=r['path']
        if not re.fullmatch(r'input/assets/[A-Za-z0-9][A-Za-z0-9_-]*\.png',rel) or rel in seen: raise ValueError('Invalid or duplicate asset path')
        seen.add(rel);p=root/rel
        if p.resolve()!=p or not p.is_file(): raise ValueError('Missing asset or symlink: '+rel)
        if not all(isinstance(r.get(k),str) and r[k].strip() for k in ('source','permission')) or r.get('redactionReviewed') is not True or r.get('useApproved') is not True: raise ValueError('Asset needs documented human review: '+rel)
        if p.stat().st_size>12*1024*1024: raise ValueError('Asset too large: '+rel)
        data=p.read_bytes()
        if len(data)<33 or data[:8]!=b'\x89PNG\r\n\x1a\n' or data[12:16]!=b'IHDR': raise ValueError('Invalid PNG header: '+rel)
        if hashlib.sha256(data).hexdigest()!=r.get('sha256'): raise ValueError('Asset hash mismatch: '+rel)
    if directory.exists():
        if directory.resolve()!=directory: raise ValueError('Asset directory symlink')
        if any(p.relative_to(root).as_posix() not in seen for p in directory.iterdir()): raise ValueError('Unregistered asset in input/assets')
    return {'registered':len(seen),'status':'registered_hashes_verified' if seen else 'no_registered_assets','scope':'Declared PNG inventory only; human provenance/redaction and actual usage not verified'}


def preflight(p,m):
    from import_project import inspect_srt
    sub=(p/m['subtitles']).resolve()
    if not sub.is_relative_to(p.resolve()): raise ValueError('Subtitle outside project')
    cues,warnings=inspect_srt(sub,m['duration'])
    result=timing(m,cues)
    result['issues'] += [dict(severity='warning',code='cue-overlap',detail=w) for w in warnings]
    result['assets']=audit_assets(p)
    return result
