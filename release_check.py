"""Check release evidence locally. Never create tags, publish, or approve a release."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import studio_tool as studio
from evaluate_pilot import evaluate, require, read
from prepare_pilot import pilot_id
from render_pipeline import file_digest

ROOT_FILES = frozenset('AGENTS.md CONTENT-LICENSE.md LICENSE README.md CHANGELOG.md .gitignore package.json requirements.txt apply-timeline.js evaluate_pilot.py import_project.py local_integration.py prepare_pilot.py render_pipeline.py reproducibility.py release_check.py setup-windows.ps1 smoke_test.py studio_tool.py temporal_qa.py'.split())
DEMO_FILES = frozenset(('project.json','scenes.js','subtitles.srt'))
TEMPLATE_FILES = frozenset(('README.md','asset-register.md','pilot-assessment.json','pilot-brief.md','project.json','review.md','scenes.js','source-register.md','storyboard.md','subtitles.srt'))
SKILL_CASES = ('trigger_positive','source_fidelity','missing_inputs','inconsistent_timing','guided_demonstration','revision','blocked_renderer','trigger_negative')
RELEASE_GATES = ('dependency_licences','binary_and_font_provenance','source_privacy_and_rights','documentation_and_known_limits','pilot_refinement_reviewed','release_authorization')


def allowed(path):
    if path in ROOT_FILES or path == '.agents/skills/educational-video/SKILL.md': return True
    if path == 'docs/release-assessment.template.json': return True
    if re.fullmatch(r'docs/[A-Z][A-Z-]*\.md',path): return True
    if re.fullmatch(r'studio/[a-z][a-z0-9-]*\.(js|html|css)',path): return True
    if re.fullmatch(r'tests/[a-z][a-z0-9_.-]*\.(js|py)',path): return True
    if path.startswith('projects/demo/'): return path[len('projects/demo/'):] in DEMO_FILES
    if path.startswith('projects/template/'): return path[len('projects/template/'):] in TEMPLATE_FILES
    return False


def inspect_index(entries):
    for mode,path in entries:
        require(mode in ('100644','100755') and allowed(path), 'Unexpected tracked file or mode: '+path)


def git(root,*args):
    return subprocess.check_output(['git',*args],cwd=root,stderr=subprocess.STDOUT).decode('utf-8','strict')


def source_tree(root):
    require(not git(root,'status','--porcelain','--untracked-files=all').strip(), 'Commit or remove non-ignored working tree changes before checking release')
    entries=[]
    for row in git(root,'ls-files','--stage','-z').split('\0'):
        if not row:continue
        meta,path=row.split('\t',1);mode,_,stage=meta.split()
        require(stage=='0','Unmerged index');entries.append((mode,path))
    inspect_index(entries)
    return {'commit':git(root,'rev-parse','HEAD').strip(),'tree':git(root,'rev-parse','HEAD^{tree}').strip(),'tracked_files':len(entries)}


def check_release_review(record, evidence):
    require(record.get('evidence')==evidence,'Release review is missing or tied to different evidence')
    require(all(isinstance(record.get(k),str) and record[k].strip() for k in ('reviewer','reviewed_at')), 'Reviewer and date required')
    for name in RELEASE_GATES:
        v=record.get('gates',{}).get(name,{})
        require(v.get('accepted') is True and isinstance(v.get('evidence'),str) and v['evidence'].strip(),'Unaccepted release gate: '+name)
    for name in SKILL_CASES:
        v=record.get('skill_cases',{}).get(name,{})
        require(v.get('status')=='pass' and isinstance(v.get('evidence'),str) and v['evidence'].strip(),'Independent skill case incomplete: '+name)
    return 'Recorded human release review is consistent; not independently authenticated'


def check(root,id,acceptance,format,assessment):
    id=pilot_id(id)
    r={'status':'not_ready','scope':'Local evidence consistency; no release or tag is created','checks':{},'evidence':{}}
    def run(name,fn):
        try:r['checks'][name]={'status':'pass','detail':fn()}
        except Exception as exc:r['checks'][name]={'status':'fail','detail':str(exc)}
    def tree():
        x=source_tree(root);r['evidence'].update(commit=x['commit'],tree=x['tree']);return x
    run('source_tree',tree)
    def pilot():
        x=evaluate(root,id,acceptance,format);r['pilot_checks']=x['checks']
        require(x['status']=='evidence_consistent','Windows or real pilot evidence incomplete')
        r['evidence']['pilot']=x['evidence_sha256']
        r['evidence']['pilot_assessment']=file_digest(root/'projects'/id/'review'/'pilot-assessment.json')
        return 'Pilot evidence consistent'
    run('pilot',pilot)
    def human():
        require(all(r['checks'][k]['status']=='pass' for k in ('source_tree','pilot')),'Prerequisite evidence incomplete')
        return check_release_review(read(assessment),r['evidence'])
    run('release_review',human)
    if all(x['status']=='pass' for x in r['checks'].values()):r['status']='ready_for_manual_release_decision'
    return r


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('id');p.add_argument('--acceptance',type=Path,required=True);p.add_argument('--assessment',type=Path,required=True);p.add_argument('--format',choices=('mp4','webm'),default='webm');a=p.parse_args()
    r=check(studio.ROOT,a.id,a.acceptance,a.format,a.assessment);print(json.dumps(r,indent=2));sys.exit(0 if r['status']=='ready_for_manual_release_decision' else 1)
