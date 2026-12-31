import unittest,tempfile,subprocess
from pathlib import Path
from release_check import allowed,inspect_index,source_tree,check_release_review,check,RELEASE_GATES,SKILL_CASES

class ReleaseTests(unittest.TestCase):
    def test_source_allowlist(self):
        for path in ('LICENSE','studio/app.js','docs/RELEASE.md','projects/demo/subtitles.srt','projects/template/pilot-assessment.json','tests/test_release_check.py'):
            self.assertTrue(allowed(path),path)
        for path in ('projects/pilot-M2A/scenes.js','projects/demo/input/narration.wav','projects/template/input/secret.txt','output/video.mp4','studio/generated/gallery-sample.png','.env','studio/../secret.js','docs/private.pdf'):
            self.assertFalse(allowed(path),path)
        with self.assertRaises(ValueError):inspect_index([('120000','studio/app.js')])
    def test_clean_git_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            def git(*args):return subprocess.check_output(['git',*args],cwd=p,stderr=subprocess.STDOUT)
            git('init','-q');(p/'README.md').write_text('Example');git('add','README.md');git('-c','user.name=Test','-c','user.email=test@example.invalid','commit','-qm','Fixture')
            self.assertEqual(source_tree(p)['tracked_files'],1)
            (p/'README.md').write_text('Changed')
            with self.assertRaisesRegex(ValueError,'working tree'):source_tree(p)
    def test_release_review_requires_all_cases_and_current_evidence(self):
        e={'tree':'fixture'};r={'reviewer':'Fixture','reviewed_at':'fixture','evidence':e,'gates':{k:{'accepted':True,'evidence':'fixture'} for k in RELEASE_GATES},'skill_cases':{k:{'status':'pass','evidence':'fixture'} for k in SKILL_CASES}}
        check_release_review(r,e)
        with self.assertRaisesRegex(ValueError,'different evidence'):check_release_review(r,{'tree':'changed'})
        r['skill_cases']['blocked_renderer']['status']='blocked'
        with self.assertRaisesRegex(ValueError,'blocked_renderer'):check_release_review(r,e)
        r['skill_cases']['blocked_renderer']['status']='pass';r['gates']['dependency_licences']['accepted']=False
        with self.assertRaisesRegex(ValueError,'dependency_licences'):check_release_review(r,e)
    def test_missing_evidence_cannot_be_ready(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp);r=check(p,'pilot-missing',p/'missing.json','webm',p/'assessment.json');self.assertEqual(r['status'],'not_ready');self.assertEqual(r['checks']['release_review']['status'],'fail')
