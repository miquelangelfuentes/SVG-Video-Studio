import tempfile,unittest
from pathlib import Path
from evaluate_pilot import check_acceptance,check_visual,check_human,render_sources,STAGES,CHECKS,DIMENSIONS,GATES
from render_pipeline import file_digest

class EvidenceTests(unittest.TestCase):
    def test_windows_gate(self):
        r={'status':'pass','platform':'Windows-11','toolkit_sha256':{'a':'hash'},'toolkit_unchanged':True,'stages':{k:{'status':'pass'} for k in STAGES},'checks':{k:{'status':'pass'} for k in CHECKS}}
        check_acceptance(r,{'a':'hash'})
        with self.assertRaisesRegex(ValueError,'stale'):check_acceptance(r,{'a':'new'})
        r['stages']['browser_preview']['status']='blocked'
        with self.assertRaisesRegex(ValueError,'stages'):check_acceptance(r,{'a':'hash'})
        r['platform']='Linux'
        with self.assertRaisesRegex(ValueError,'Windows'):check_acceptance(r,{'a':'hash'})
    def test_visual_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp);(p/'000.png').write_bytes(b'fixture');files={'project/scenes.js':'a','project/review.md':'new'}
            r={'status':'review_required','project':'pilot-test','viewport':[1920,1080],'source_sha256':{'project/scenes.js':'a','project/review.md':'old'},'preflight':{'sample_indices':[0]},'frames':[{'frame':0,'caption_status':'measured','issues':[],'image':'000.png','sha256':file_digest(p/'000.png')}]}
            self.assertEqual(check_visual(r,'pilot-test',files,[1920,1080],p)['samples'],1)
            (p/'000.png').write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError,'screenshot'):check_visual(r,'pilot-test',files,[1920,1080],p)
            with self.assertRaisesRegex(ValueError,'stale'):check_visual(r,'pilot-test',{'project/scenes.js':'b'},[1920,1080],p)
    def test_human_attestation(self):
        r={'reviewer':'Fixture reviewer','reviewed_at':'fixture','evidence_sha256':{'video':'a'},'gates':{k:{'accepted':True,'evidence':'fixture'} for k in GATES},'dimensions':{k:{'score':2,'evidence':'fixture'} for k in DIMENSIONS}}
        check_human(r,{'video':'a'})
        with self.assertRaisesRegex(ValueError,'artifacts'):check_human(r,{'video':'b'})
        r['dimensions']['synchronization']['score']=1
        with self.assertRaisesRegex(ValueError,'synchronization'):check_human(r,{'video':'a'})
    def test_review_notes_only_excluded(self):
        self.assertEqual(render_sources({'project/review.md':'a','project/storyboard.md':'b'}),{'project/storyboard.md':'b'})
