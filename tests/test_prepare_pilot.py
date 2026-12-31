import json,tempfile,unittest,wave
from pathlib import Path
from prepare_pilot import create,verify,TEMPLATES
from import_project import digest

class PilotTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
        t=self.root/'template';t.mkdir()
        for name in TEMPLATES:(t/name).write_text('Pending')
        self.audio=self.root/'audio.wav';self.subs=self.root/'sub.srt';self.source=self.root/'source.md'
        with wave.open(str(self.audio),'wb') as w:w.setparams((1,2,8000,0,'NONE','not compressed'));w.writeframes(bytes(32000))
        self.subs.write_text('7\n00:00:00,000 --> 00:00:02,000\nText de prova\n',encoding='utf-8');self.source.write_bytes(b'Example source\r\n')
    def make(self,id='pilot-test',sources=None):return create(self.root,id,self.audio,self.subs,[self.source] if sources is None else sources)
    def test_import_private_source_and_index(self):
        before=[digest(p) for p in (self.audio,self.subs,self.source)];r=self.make();p=self.root/'pilot-test';self.assertFalse(r['production_approved']);self.assertEqual(r['source_files'],1);self.assertEqual(digest(p/'input/sources/source-001.md'),before[2]);self.assertEqual([digest(x) for x in (self.audio,self.subs,self.source)],before);self.assertEqual(verify(p)['status'],'inputs_verified_only');self.assertEqual(json.loads((p/'input/cue-index.json').read_text())[0]['cue'],0);self.assertEqual(json.loads((p/'input/cue-index.json').read_text())[0]['srt_index'],7)
        with self.assertRaises(FileExistsError):self.make()
        self.assertEqual(verify(p)['integrity'],'verified')
    def test_detect_changed_source_and_index(self):
        self.make();p=self.root/'pilot-test';source=p/'input/sources/source-001.md';source.write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError,'Source integrity'):verify(p)
        source.write_bytes(self.source.read_bytes());(p/'input/cue-index.json').write_text('[]')
        with self.assertRaisesRegex(ValueError,'cue index'):verify(p)
    def test_missing_source_and_invalid_id(self):
        for id,sources in [('test',[self.source]),('pilot-test',[]),('pilot-test',[self.source,self.source]),('pilot-test',[self.root/'missing.pdf'])]:
            with self.assertRaises(ValueError):self.make(id,sources)
        self.assertFalse((self.root/'pilot-test').exists())
