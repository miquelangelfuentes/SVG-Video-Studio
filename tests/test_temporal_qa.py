import hashlib,json,tempfile,unittest,base64
from pathlib import Path
from temporal_qa import timing,audit_assets

class TemporalTests(unittest.TestCase):
    def setUp(self):
        self.p={'duration':6,'fps':10,'scenes':[{'id':'a','start':0,'end':3},{'id':'b','start':3,'end':6}],'events':[{'sceneId':'a','target':'x','anchor':{'cue':0,'edge':'start','offset':.2},'duration':.4}]}
        self.c=[{'start':1,'end':2}]
    def test_edges_and_duration(self):
        r=timing(self.p,self.c);self.assertEqual(r['frame_count'],60);self.assertTrue({0,9,10,11,12,16,29,30,31,59}.issubset(r['sample_indices']));self.assertEqual(r['sample_indices'],sorted(set(r['sample_indices'])))
    def test_event_outside_and_duplicate(self):
        e=self.p['events'][0];e['duration']=3
        with self.assertRaises(ValueError): timing(self.p,self.c)
        e['duration']=.4;self.p['events'].append(dict(e))
        with self.assertRaises(ValueError): timing(self.p,self.c)
    def test_short_event_warning(self):
        self.p['events'][0]['duration']=.01
        self.assertIn('subframe-event',[x['code'] for x in timing(self.p,self.c)['issues']])
    def test_asset_integrity(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp);self.assertEqual(audit_assets(p)['status'],'no_registered_assets');d=p/'input/assets';d.mkdir(parents=True);f=d/'demo.png';data=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aZ1sAAAAASUVORK5CYII=');f.write_bytes(data)
            with self.assertRaises(ValueError): audit_assets(p)
            rec=[{'path':'input/assets/demo.png','source':'fixture','permission':'test','redactionReviewed':True,'useApproved':True,'sha256':hashlib.sha256(data).hexdigest()}];(p/'input/assets.json').write_text(json.dumps(rec));self.assertEqual(audit_assets(p)['registered'],1);f.write_bytes(data+b'x')
            with self.assertRaisesRegex(ValueError,'hash mismatch'): audit_assets(p)
