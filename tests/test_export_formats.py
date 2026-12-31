import json, tempfile, unittest, wave, subprocess, shutil
from pathlib import Path
from render_pipeline import encode_frames, file_digest
from reproducibility import verify_video, manifest

@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),'FFmpeg required')
class ExportTests(unittest.TestCase):
    def test_webm_and_manifest(self):
        enc=subprocess.check_output(['ffmpeg','-hide_banner','-encoders'],stderr=subprocess.STDOUT,text=True)
        if not all(s in enc for s in ('libvpx-vp9','libopus')):self.skipTest('WebM encoders not installed')
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp);a=p/'audio.wav';s=p/'subtitles.srt';v=p/'video.webm'
            with wave.open(str(a),'wb') as w:w.setparams((1,2,48000,0,'NONE','not compressed'));w.writeframes(bytes(48000*2))
            s.write_bytes(b'1\n00:00:00,000 --> 00:00:01,000\nTest\n');before={x.name:file_digest(x) for x in (a,s)}
            png=subprocess.check_output(['ffmpeg','-v','error','-f','lavfi','-i','color=blue:s=64x36','-frames:v','1','-threads','1','-f','image2pipe','-vcodec','png','-'])
            encode_frames((png for _ in range(10)),a,v,10,'webm');verify_video(v,'webm',64,36,10,10,1)
            r=manifest(before,v,s,'webm',64,36,10,10,None);self.assertEqual(r['outputs_sha256']['video.webm'],file_digest(v));self.assertEqual(r['source_sha256'],before);self.assertEqual({x.name:file_digest(x) for x in (a,s)},before)
            with self.assertRaises(RuntimeError):verify_video(v,'webm',64,36,10,9,1)
