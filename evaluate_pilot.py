"""Check local pilot evidence; never infer human approval or certify a release."""
import argparse
import json
import math
import sys
from pathlib import Path

import studio_tool as studio
from prepare_pilot import pilot_id, verify
from render_pipeline import file_digest
from reproducibility import snapshot, verify_video

STAGES = ('fixture','http','javascript_tests','python_tests','preflight','gallery_prepare','browser_preview','timeline_persistence','browser_gallery','browser_review','mp4','webm','incremental')
CHECKS = ('python','node','playwright','ffmpeg','ffprobe','codecs','svg_decoder','chromium_launch','javascript_mime')
DIMENSIONS = ('educational_progression','visual_clarity','purposeful_motion','synchronization','accessibility')
GATES = ('real_narration','storyboard_approved','source_fidelity','rights_and_privacy','encoded_playback_reviewed','no_unresolved_issues')


def require(condition, detail):
    if not condition: raise ValueError(detail)


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def toolkit_snapshot(root):
    result = {k:v for k,v in snapshot(root,root/'projects'/'demo').items() if not k.startswith('project/')}
    for name in ('project.json','scenes.js','subtitles.srt'):
        path=root/'projects'/'demo'/name;result[path.relative_to(root).as_posix()]=file_digest(path)
    for path in sorted((root/'tests').glob('*')):
        if path.is_file(): result[path.relative_to(root).as_posix()]=file_digest(path)
    for name in ('local_integration.py','apply-timeline.js','setup-windows.ps1','prepare_pilot.py','evaluate_pilot.py','smoke_test.py','release_check.py','.agents/skills/educational-video/SKILL.md'):
        result[name]=file_digest(root/name)
    return result


def check_acceptance(report, expected):
    require(report.get('status')=='pass' and str(report.get('platform','')).startswith('Windows'), 'Successful Windows acceptance required')
    require(report.get('toolkit_unchanged') is True and report.get('toolkit_sha256')==expected, 'Acceptance report missing current toolkit hashes or stale')
    require(all(report.get('checks',{}).get(k,{}).get('status')=='pass' for k in CHECKS), 'Incomplete diagnostics')
    require(all(report.get('stages',{}).get(k,{}).get('status')=='pass' for k in STAGES), 'Incomplete integration stages')
    return 'All required recorded Windows stages passed; report is not independently authenticated'


def render_sources(files):
    # The human review is expected to change after viewing the encoded video.
    return {k:v for k,v in files.items() if k!='project/review.md'}


def check_visual(report, project_id, files, resolution, directory):
    require(report.get('project')==project_id and report.get('status')=='review_required', 'Successful sampled visual review required')
    require(report.get('viewport')==resolution and render_sources(report.get('source_sha256',{}))==render_sources(files), 'Visual review is stale or at a different resolution')
    frames=report.get('frames',[])
    require(frames and not report.get('runtime_errors') and [f.get('frame') for f in frames]==report.get('preflight',{}).get('sample_indices'), 'Missing sampled browser measurements')
    warnings=0
    for f in frames:
        require(f.get('caption_status') in ('measured','no_active_caption'), 'Caption layout unverified')
        require(not any(i.get('severity')=='error' for i in f['issues']), 'Visual QA errors remain')
        warnings+=sum(i.get('severity')=='warning' for i in f['issues'])
        name=f['image']; require(Path(name).name==name and name.endswith('.png'), 'Invalid review image path')
        require(file_digest(directory/name)==f.get('sha256'), 'Missing or changed review screenshot')
    return {'samples':len(frames),'warnings_requiring_human_review':warnings}


def check_human(record, hashes):
    require(record.get('evidence_sha256')==hashes, 'Human assessment not tied to current artifacts')
    require(isinstance(record.get('reviewer'),str) and record['reviewer'].strip() and isinstance(record.get('reviewed_at'),str) and record['reviewed_at'].strip(), 'Reviewer and date required')
    for gate in GATES:
        v=record.get('gates',{}).get(gate,{})
        require(v.get('accepted') is True and isinstance(v.get('evidence'),str) and v['evidence'].strip(), 'Human gate not accepted: '+gate)
    for key in DIMENSIONS:
        v=record.get('dimensions',{}).get(key,{})
        require(v.get('score')==2 and isinstance(v.get('evidence'),str) and v['evidence'].strip(), 'Adequacy not recorded: '+key)
    return 'Human acceptance recorded; accuracy of attestations requires independent review'


def evaluate(root, id, acceptance, format):
    id=pilot_id(id);p=root/'projects'/id;out=root/'output'/id
    if format=='webm':out=out/'webm'
    result={'project':id,'status':'incomplete','checks':{},'scope':'Evidence consistency only; not a learning-effectiveness test or release approval'}
    def check(name,fn):
        try: result['checks'][name]={'status':'pass','detail':fn()}
        except Exception as exc:result['checks'][name]={'status':'fail','detail':str(exc)}
    check('windows',lambda:check_acceptance(read(acceptance),toolkit_snapshot(root)))
    check('inputs',lambda:verify(p))
    files={};hashes={}
    def video():
        m=read(p/'project.json');require(not any(s['id']=='placeholder' for s in m['scenes']),'Placeholder scene remains')
        files.update(snapshot(root,p)); r=read(out/'render-manifest.json'); target=out/('video.'+format);subs=out/'subtitles.srt'
        require(r.get('format')==format and r.get('browser_version'), 'Browser render evidence required')
        require(render_sources(r['source_sha256'])==render_sources(files),'Render source hashes stale')
        width,height=r['resolution'];fps=r['fps'];count=math.ceil(m['duration']*fps)
        require((width,height)==(1920,1080) and fps==m['fps'] and r['frames']==count,'Final render must use 1920x1080 and project FPS')
        require(r['outputs_sha256']=={target.name:file_digest(target),subs.name:file_digest(subs)},'Output hashes mismatch')
        require(file_digest(subs)==file_digest(p/m['subtitles']),'Subtitle sidecar changed')
        verify_video(target,format,width,height,fps,count,m['duration'])
        hashes.update(video=file_digest(target),subtitles=file_digest(subs),manifest=file_digest(out/'render-manifest.json'))
        return {'frames':count,'format':format}
    check('render',video)
    def visual():
        path=p/'review'/'visual-qa.json';r=check_visual(read(path),id,files,[1920,1080],path.parent);hashes['visual_qa']=file_digest(path);return r
    check('visual',visual)
    def human():
        require(all(result['checks'][k]['status']=='pass' for k in ('windows','inputs','render','visual')),'Prerequisite evidence incomplete')
        hashes['windows']=file_digest(acceptance);hashes['review']=file_digest(p/'review.md')
        return check_human(read(p/'review'/'pilot-assessment.json'),hashes)
    check('human',human)
    result['evidence_sha256']=hashes
    if all(c['status']=='pass' for c in result['checks'].values()):result['status']='evidence_consistent'
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('id');parser.add_argument('--acceptance',type=Path,required=True);parser.add_argument('--format',choices=('mp4','webm'),default='webm');a=parser.parse_args()
    r=evaluate(studio.ROOT,a.id,a.acceptance,a.format);print(json.dumps(r,indent=2));sys.exit(0 if r['status']=='evidence_consistent' else 1)
