import argparse, contextlib, functools, hashlib, http.server, json, math, os, re, shutil, subprocess, tempfile, threading, wave
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def project(id):
    if not re.fullmatch(r'[A-Za-z0-9_-]+',id): raise ValueError('Invalid project ID')
    path=ROOT/'projects'/id
    return path,json.loads((path/'project.json').read_text(encoding='utf-8'))

def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)],text=True))

def demo():
    p,_=project('demo'); file=p/'input/narration.wav';file.parent.mkdir(exist_ok=True)
    if file.exists(): print('Demo fixture already exists');return
    with wave.open(str(file),'wb') as w: w.setparams((1,2,48000,0,'NONE','not compressed'));w.writeframes(bytes(6*48000*2))
    print('Created silent six-second fixture (not narration).')

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def list_directory(self,path): self.send_error(403);return None
    def translate_path(self,path):
        target=Path(super().translate_path(path)).resolve()
        allowed=[ROOT/'studio',ROOT/'projects']
        if not any(target.is_relative_to(a) for a in allowed) or '.git' in target.parts:return str(ROOT/'__not_served__')
        return str(target)

def server(port): return http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(Handler,directory=str(ROOT)))

@contextlib.contextmanager
def page_for(id,width,height):
    from playwright.sync_api import sync_playwright
    srv=server(0);thread=threading.Thread(target=srv.serve_forever,daemon=True);thread.start()
    try:
        with sync_playwright() as pw:
            exe=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium') or shutil.which('chromium-browser')
            browser=pw.chromium.launch(executable_path=exe,headless=True)
            try:
                page=browser.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
                errors=[];page.on('pageerror',lambda e: errors.append(str(e)));page.on('requestfailed',lambda r: errors.append(r.url+': '+str(r.failure)))
                page.route('**/*',lambda route: route.continue_() if route.request.url.startswith(f'http://127.0.0.1:{srv.server_port}/') else route.abort())
                page.goto(f'http://127.0.0.1:{srv.server_port}/studio/index.html?project={id}&render=1');page.wait_for_function('!!window.studio')
                yield page,errors
            finally: browser.close()
    finally: srv.shutdown();srv.server_close();thread.join()

def check_audio(p,meta):
    audio=(p/meta['audio']).resolve()
    if not audio.is_relative_to(p):raise ValueError('Audio must be inside project')
    d=probe(audio);duration=float(d['format']['duration'])
    if not any(s['codec_type']=='audio' for s in d['streams']):raise ValueError('Missing audio stream')
    if abs(duration-meta['duration'])>.05:raise ValueError(f'Audio duration {duration} differs from project {meta["duration"]}')
    return audio

def review(id,width,height):
    p,m=project(id);out=p/'review';out.mkdir(exist_ok=True)
    report={'version':2,'project':id,'viewport':[width,height],'status':'incomplete','frames':[],'runtime_errors':[], 'scope':'Critical frames, sampled geometry, captions and declared opaque contrast; manual review required'}
    try:
        from temporal_qa import preflight
        check_import(p);check_audio(p,m)
        if min(width,height)<=0 or width*9!=height*16:raise ValueError('Review requires 16:9 dimensions')
        report['preflight']=preflight(p,m)
        with page_for(id,width,height) as (page,errors):
            page.evaluate("document.body.classList.add('qa-captions')")
            samples=report['preflight']['sample_indices']
            for i,n in enumerate(samples):
                t=n/m['fps']
                scene=page.evaluate('(t)=>window.studio.renderAt(t)',t)
                result=page.evaluate('window.studio.reviewVisual()')
                caption=page.evaluate('window.studio.reviewCaption()')
                result['issues']+=caption['issues'];result['caption_status']=caption['status']
                frame=f'{i:03d}.png';page.screenshot(path=str(out/frame))
                report['frames'].append({'time':t,'frame':n,'scene':scene,'image':frame,**result})
            page.evaluate('window.studio.renderAt(1)');a=page.screenshot();page.evaluate('window.studio.renderAt(0)');page.evaluate('window.studio.renderAt(1)');b=page.screenshot()
            if hashlib.sha256(a).digest()!=hashlib.sha256(b).digest(): errors.append('Repeated frame differs')
            report['runtime_errors']=errors
            issues=[i for f in report['frames'] for i in f['issues']]
            report['status']='fail' if errors or any(i['severity']=='error' for i in issues) else 'review_required'
            if report['status']=='fail':raise RuntimeError('Visual QA errors; see visual-qa.json')
    except Exception as exc:
        if report['status']!='fail':report['status']='blocked_or_failed'
        report['failure']=str(exc)
        raise
    finally:
        (out/'visual-qa.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(f"Sampled {len(report['frames'])} frames; inspect {out / 'visual-qa.json'} and screenshots manually.")

def check_import(p):
    if (p/'input/integrity.json').exists():
        from import_project import verify
        verify(p)

def render(id,width,height,fps):
    p,m=project(id);check_import(p)
    if any(s['id']=='placeholder' for s in m['scenes']):raise ValueError('Replace the storyboard placeholder before rendering')
    audio=check_audio(p,m);fps=fps or m['fps'];count=math.ceil(m['duration']*fps);out=ROOT/'output'/id;out.mkdir(parents=True,exist_ok=True)
    if min(width,height,fps)<=0 or width%2 or height%2 or width*9!=height*16: raise ValueError('Use positive even 16:9 dimensions and positive fps')
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        with page_for(id,width,height) as (page,errors):
            for i in range(count):
                page.evaluate('(t)=>window.studio.renderAt(t)',i/fps);page.screenshot(path=str(tmp/f'{i:07d}.png'))
                if (i+1)%max(1,fps)==0 or i+1==count:print(f'Frames {i+1}/{count} ({100*(i+1)/count:.1f}%)',flush=True)
            if errors: raise RuntimeError('\n'.join(errors))
        target=tmp/'video.mp4';subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate',str(fps),'-i',str(tmp/'%07d.png'),'-i',str(audio),'-map','0:v:0','-map','1:a:0','-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(target)],check=True)
        info=probe(target);streams={s['codec_type']:s for s in info['streams']};assert streams['video']['width']==width and streams['video']['height']==height and 'audio' in streams
        if abs(float(info['format']['duration'])-m['duration'])>1/fps+.05:raise RuntimeError('Unexpected output duration')
        shutil.copyfile(target,out/'video.mp4');shutil.copyfile(p/m['subtitles'],out/'subtitles.srt');(out/'ffprobe.json').write_text(json.dumps(info,indent=2))
    print(f'PASS: {out / "video.mp4"}')

def main():
    parser=argparse.ArgumentParser();sub=parser.add_subparsers(dest='cmd',required=True);sub.add_parser('demo');s=sub.add_parser('preflight');s.add_argument('project');s=sub.add_parser('preview');s.add_argument('--port',type=int,default=8000)
    for name in ['render','review']:
        s=sub.add_parser(name);s.add_argument('project');s.add_argument('--width',type=int,default=1920);s.add_argument('--height',type=int,default=1080)
        if name=='render':s.add_argument('--fps',type=int)
    a=parser.parse_args()
    if a.cmd=='demo':demo()
    elif a.cmd=='preflight':
        from temporal_qa import preflight
        p,m=project(a.project);check_import(p);check_audio(p,m);print(json.dumps(preflight(p,m),indent=2))
    elif a.cmd=='preview':
        with server(a.port) as srv:print(f'http://127.0.0.1:{a.port}/studio/index.html?project=demo',flush=True);srv.serve_forever()
    elif a.cmd=='review':review(a.project,a.width,a.height)
    else:render(a.project,a.width,a.height,a.fps)
if __name__=='__main__':main()
