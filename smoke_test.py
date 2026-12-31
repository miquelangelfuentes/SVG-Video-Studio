"""Local integration check. Run from repository root with python smoke_test.py."""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import studio_tool as studio


def run(*args):
    subprocess.run(args, cwd=studio.ROOT, check=True)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main():
    run('npm.cmd' if sys.platform == 'win32' else 'npm', 'test')
    run(sys.executable, '-m', 'py_compile', 'studio_tool.py', 'smoke_test.py')
    studio.demo()
    p, m = studio.project('demo')
    audio = studio.check_audio(p, m)
    subs = p / m['subtitles']
    before = (digest(audio), digest(subs))
    # Test the encoding tools independently before launching a browser.
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / 'fixture.mp4'
        run('ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i',
            'color=c=white:s=640x360:r=10:d=6', '-i', str(audio), '-c:v', 'libx264',
            '-pix_fmt', 'yuv420p', '-c:a', 'aac', str(target))
        require(abs(float(studio.probe(target)['format']['duration']) - 6) < .15,
                'Independent encoding duration mismatch')
    print('PASS: independent FFmpeg encoding and audio probe', flush=True)
    try:
        out = studio.ROOT / 'output' / 'demo'
        if '--svg-only' in sys.argv:
            # This tests the same SVG scene functions, not Chromium or HTML layout.
            out.mkdir(parents=True, exist_ok=True)
            video = out / 'svg-smoke.mp4'
            with tempfile.TemporaryDirectory() as tmp:
                run('node', 'tests/export-demo-frames.js', tmp)
                run('ffmpeg', '-v', 'error', '-y', '-framerate', '10', '-i', str(Path(tmp) / '%03d.svg'),
                    '-i', str(audio), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', str(video))
        else:
            studio.review('demo', 640, 360)
            studio.render('demo', 640, 360, 10)
            video = out / 'video.mp4'
        info = studio.probe(video)
        streams = {s['codec_type']: s for s in info['streams']}
        v = streams['video']
        require((v['width'], v['height'], v['codec_name']) == (640, 360, 'h264'), 'Wrong video stream')
        require(streams['audio']['codec_name'] == 'aac', 'Wrong audio codec')
        require(int(v['nb_frames']) == 60, 'Wrong frame count')
        require(v['avg_frame_rate'] == '10/1', 'Wrong frame rate')
        require(abs(float(info['format']['duration']) - m['duration']) <= .15, 'Wrong duration')
        if '--svg-only' not in sys.argv:
            require(digest(out / 'subtitles.srt') == before[1], 'Subtitle sidecar changed')
        # Decode two representative frames and ensure they contain actual changing imagery.
        def frame(t):
            return subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', str(video),
                                            '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'])
        a, b = frame(2), frame(5)
        require(len(a) == len(b) == 640*360, 'Missing decoded frames')
        require(max(a)-min(a)>30 and max(b)-min(b)>30, 'Blank or low-contrast demo frame')
        require(a != b, 'Demo scene frames are identical')
        print(json.dumps({'status': 'PASS', 'frames': 60, 'duration': info['format']['duration'],
                          'resolution': '640x360', 'subtitles': 'original preserved' if '--svg-only' in sys.argv else 'byte-identical sidecar'}, indent=2))
    finally:
        require((digest(audio), digest(subs)) == before, 'Original inputs changed')
    print('PASS: independent SVG-only encoding; browser path untested.' if '--svg-only' in sys.argv else
          'PASS: integrated browser render. Inspect review PNGs and watch output/demo/video.mp4 manually.')


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        print(f'SMOKE FAILED OR BLOCKED: {exc}', file=sys.stderr)
        sys.exit(1)
