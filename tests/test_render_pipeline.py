import json, os, tempfile, unittest, wave, subprocess, shutil
from pathlib import Path
from render_pipeline import FrameCache,frame_bytes,digest,encode_frames,render_scope

@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),'FFmpeg required')
class RenderTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)
        self.a=self.png('red');self.b=self.png('blue')
    def png(self,color):
        return subprocess.check_output(['ffmpeg','-v','error','-f','lavfi','-i',f'color={color}:s=64x36','-frames:v','1','-threads','1','-f','image2pipe','-vcodec','png','-'])
    def test_selective_reuse_and_invalidation(self):
        with FrameCache(self.p/'cache',100000,64,36) as c:
            self.assertEqual(frame_bytes('scene A','scope',lambda:self.a,c),(self.a,False));self.assertEqual(frame_bytes('scene B','scope',lambda:self.b,c),(self.b,False))
        with FrameCache(self.p/'cache',100000,64,36) as c:
            self.assertEqual(frame_bytes('scene A','scope',lambda:self.fail('unexpected capture'),c),(self.a,True));self.assertEqual(frame_bytes('changed B','scope',lambda:self.b,c),(self.b,False));self.assertEqual(frame_bytes('scene A','new scope',lambda:self.a,c),(self.a,False))
    def test_capacity_corruption_and_failure(self):
        with FrameCache(self.p/'cache',max(len(self.a),len(self.b)),64,36) as c:
            c.put('a'*64,self.a);c.put('b'*64,self.b);self.assertIsNone(c.get('a'*64));self.assertLessEqual(c.size,c.limit)
            c.entries['b'*64][0].write_bytes(b'corrupt');self.assertIsNone(c.get('b'*64))
        with self.assertRaises(RuntimeError):
            with FrameCache(self.p/'cache',100000,64,36) as c:
                c.put('c'*64,self.a);raise RuntimeError('failed render')
        with FrameCache(self.p/'cache',100000,64,36) as c:self.assertIsNone(c.get('c'*64))
    def test_streamed_video(self):
        audio=self.p/'audio.wav';target=self.p/'video.mp4'
        with wave.open(str(audio),'wb') as w:w.setparams((1,2,48000,0,'NONE','not compressed'));w.writeframes(bytes(48000*2))
        original=digest(audio.read_bytes());encode_frames((self.a if i<5 else self.b for i in range(10)),audio,target,10)
        info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(target)]));v=next(s for s in info['streams'] if s['codec_type']=='video');self.assertEqual((v['width'],v['height'],int(v['nb_frames'])),(64,36,10));self.assertAlmostEqual(float(info['format']['duration']),1,places=1);self.assertEqual(digest(audio.read_bytes()),original)
        decoded=subprocess.check_output(['ffmpeg','-v','error','-i',str(target),'-f','rawvideo','-pix_fmt','rgb24','-']);size=64*36*3;self.assertEqual(len(decoded),size*10);self.assertNotEqual(decoded[:size],decoded[-size:])
    @unittest.skipUnless(os.name == 'nt' or shutil.which('fc-list'),'Fontconfig required outside Windows')
    def test_scope_tracks_resources_not_scene_text(self):
        studio=self.p/'studio';studio.mkdir();(studio/'style.css').write_text('a');project=self.p/'project';project.mkdir();(project/'scenes.js').write_text('a');(project/'project.json').write_text('{}');(project/'asset.png').write_bytes(self.a)
        a=render_scope(self.p,project,'test',64,36);(project/'scenes.js').write_text('b');self.assertEqual(render_scope(self.p,project,'test',64,36),a);(project/'asset.png').write_bytes(self.b);self.assertNotEqual(render_scope(self.p,project,'test',64,36),a)
