import argparse, contextlib, functools, hashlib, http.server, json, math, mimetypes, os, re, shutil, subprocess, tempfile, threading, wave
from pathlib import Path
ROOT=Path(__file__).resolve().parent
# Windows registry MIME mappings can report JavaScript as text/plain.
mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("audio/wav", ".wav")

def project(id):
    if not re.fullmatch(r'[A-Za-z0-9_-]+',id): raise ValueError('Invalid project ID')
    path=ROOT/'projects'/id
    return path,json.loads((path/'project.json').read_text(encoding='utf-8'))

def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)]))

def demo():
    p,_=project('demo'); file=p/'input/narration.wav';file.parent.mkdir(exist_ok=True)
    if file.exists(): print('Demo fixture already exists');return
    with wave.open(str(file),'wb') as w: w.setparams((1,2,48000,0,'NONE','not compressed'));w.writeframes(bytes(6*48000*2))
    print('Created silent six-second fixture (not narration).')

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def list_directory(self,path): self.send_error(403);return None
    def do_GET(self):
        # Chromium needs byte ranges for media seeking. Ignore unsupported
        # multipart requests and return the full representation for If-Range.
        match = re.fullmatch(r'bytes=([0-9]{0,20})-([0-9]{0,20})',
                             self.headers.get('Range', '').strip(), re.I)
        if not match or not any(match.groups()) or 'If-Range' in self.headers:
            return super().do_GET()
        path = self.translate_path(self.path)
        if not os.path.isfile(path):
            return super().do_GET()
        try:
            source = open(path, 'rb')
        except OSError:
            self.send_error(404)
            return
        with source:
            size = os.fstat(source.fileno()).st_size
            left, right = match.groups()
            start = int(left) if left else max(0, size - int(right))
            end = min(size - 1, int(right)) if left and right else size - 1
            self.send_response(206 if start <= end else 416)
            self.send_header('Accept-Ranges', 'bytes')
            if start > end:
                self.send_header('Content-Range', f'bytes */{size}')
                self.send_header('Content-Length', '0')
                self.end_headers()
                return
            remaining = end - start + 1
            self.send_header('Content-Type', self.guess_type(path))
            self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
            self.send_header('Content-Length', str(remaining))
            self.end_headers()
            source.seek(start)
            while remaining:
                data = source.read(min(remaining, 64 * 1024))
                if not data:
                    break
                try:
                    self.wfile.write(data)
                except (ConnectionResetError, BrokenPipeError, ConnectionAbortedError):
                    # A seek can cancel this range while a new one is in flight.
                    self.close_connection = True
                    return
                remaining -= len(data)

    def translate_path(self,path):
        target=Path(super().translate_path(path)).resolve()
        allowed=[ROOT/'studio',ROOT/'projects']
        if not any(target.is_relative_to(a) for a in allowed) or '.git' in target.parts:return str(ROOT/'__not_served__')
        return str(target)

def server(port): return http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(Handler,directory=str(ROOT)))

def chromium_path():
    return os.environ.get("CHROMIUM_PATH") or shutil.which("chromium") or shutil.which("chromium-browser")

@contextlib.contextmanager
def page_for(id,width,height,interactive=False,*,gallery=False):
    from playwright.sync_api import sync_playwright
    srv=server(0);thread=threading.Thread(target=srv.serve_forever,daemon=True);thread.start()
    try:
        with sync_playwright() as pw:
            exe=chromium_path()
            browser=pw.chromium.launch(executable_path=exe,headless=True)
            try:
                page=browser.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
                errors=[];page.on('pageerror',lambda e: errors.append(str(e)));page.on('requestfailed',lambda r: errors.append(r.url+': '+str(r.failure)))
                page.route('**/*',lambda route: route.continue_() if route.request.url.startswith(f'http://127.0.0.1:{srv.server_port}/') else route.abort())
                mode='' if interactive else '&render=1'
                entry = 'gallery.html' if gallery else f'index.html?project={id}{mode}'
                page.goto(f'http://127.0.0.1:{srv.server_port}/studio/{entry}')
                if not gallery:
                    page.wait_for_function('!!window.studio')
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
        from reproducibility import snapshot
        from render_pipeline import file_digest
        report['source_sha256']=snapshot(ROOT,p)
        with page_for(id,width,height) as (page,errors):
            page.evaluate("document.body.classList.add('qa-captions')")
            samples=report['preflight']['sample_indices']
            for i,n in enumerate(samples):
                t=n/m['fps']
                scene=page.evaluate('(t)=>window.studio.renderAt(t)',t)
                result=page.evaluate('window.studio.reviewVisual()')
                caption=page.evaluate('window.studio.reviewCaption()')
                result['issues']+=caption['issues'];result['caption_status']=caption['status']
                frame=f'{i:03d}.png';page.screenshot(path=str(out/frame),full_page=m.get('captionPlacement')=='below')
                report['frames'].append({'time':t,'frame':n,'scene':scene,'image':frame,'sha256':file_digest(out/frame),**result})
            page.evaluate('window.studio.renderAt(1)');a=page.screenshot();page.evaluate('window.studio.renderAt(0)');page.evaluate('window.studio.renderAt(1)');b=page.screenshot()
            if hashlib.sha256(a).digest()!=hashlib.sha256(b).digest(): errors.append('Repeated frame differs')
            report['runtime_errors']=errors
            if snapshot(ROOT,p)!=report['source_sha256']:errors.append('Review sources changed during review')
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

def render(id,width,height,fps,incremental=False,cache_mib=512,format="mp4"):
    from render_pipeline import FrameCache,render_scope,frame_bytes,encode_frames,file_digest
    from temporal_qa import preflight
    from reproducibility import snapshot,manifest,verify_video
    if format not in ("mp4","webm"):raise ValueError("Unsupported export format")
    p,m=project(id);check_import(p);preflight(p,m)
    if any(s['id']=='placeholder' for s in m['scenes']):raise ValueError('Replace the storyboard placeholder before rendering')
    audio=check_audio(p,m);subs=(p/m['subtitles']).resolve();original=(file_digest(audio),file_digest(subs));source_files=[p/'project.json',p/'scenes.js'];source_before=tuple(file_digest(f) for f in source_files)
    fps=fps or m['fps'];count=math.ceil(m['duration']*fps);out=ROOT/'output'/id;out=out/'webm' if format=='webm' else out;out.mkdir(parents=True,exist_ok=True)
    if min(width,height,fps)<=0 or width%2 or height%2 or width*9!=height*16:raise ValueError('Use positive even 16:9 dimensions and positive fps')
    if cache_mib<1:raise ValueError('Cache limit must be positive')
    hits=0;before=snapshot(ROOT,p)
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        tmp=Path(tmp);target=tmp/('video.'+format)
        with page_for(id,width,height) as (page,errors):
            browser_version=page.context.browser.version
            scope=None
            if incremental:
                try:scope=render_scope(ROOT,p,page.context.browser.version,width,height)
                except (OSError,ValueError,subprocess.SubprocessError) as exc:print(f'Cache disabled: {exc}',flush=True)
            with FrameCache(out/'frame-cache',cache_mib*1024**2,width,height) if scope else contextlib.nullcontext(None) as cache:
                def capture():
                    page.evaluate("""async()=>{await document.fonts.ready;await Promise.all([...document.querySelectorAll('#canvas image')].map(async el=>{const img=new Image();img.src=el.getAttribute('href')||el.getAttribute('xlink:href');await img.decode()}))}""")
                    return page.screenshot(type='png')
                def frames():
                    nonlocal hits
                    for i in range(count):
                        page.evaluate('(t)=>window.studio.renderAt(t)',i/fps)
                        markup=page.locator('#canvas').evaluate('(e)=>e.outerHTML') if cache else ''
                        data,hit=frame_bytes(markup,scope,capture,cache)
                        hits+=int(hit)
                        if errors:raise RuntimeError('\n'.join(errors))
                        if (i+1)%max(1,fps)==0 or i+1==count:print(f'Frames {i+1}/{count} ({100*(i+1)/count:.1f}%) | reused {hits} | captured {i+1-hits}',flush=True)
                        yield data
                print('Rendering and encoding concurrently',flush=True)
                encode_frames(frames(),audio,target,fps,format)
                if errors:raise RuntimeError('\n'.join(errors))
                if tuple(file_digest(f) for f in source_files)!=source_before:raise RuntimeError('Scene source or manifest changed during render')
                if scope and scope!=render_scope(ROOT,p,page.context.browser.version,width,height):raise RuntimeError('Rendering resources changed during render')
        info=verify_video(target,format,width,height,fps,count,m['duration'])
        if snapshot(ROOT,p)!=before:raise RuntimeError('Rendering sources or inputs changed during render')
        if (file_digest(audio),file_digest(subs))!=original:raise RuntimeError('Original inputs changed during render')
        shutil.copyfile(subs,tmp/'subtitles.srt')
        if file_digest(tmp/'subtitles.srt')!=original[1]:raise RuntimeError('Subtitle copy mismatch')
        (tmp/'ffprobe.json').write_text(json.dumps(info,indent=2),encoding='utf-8')
        (tmp/'render-stats.json').write_text(json.dumps({'frames':count,'reused':hits,'captured':count-hits,'cache_enabled':bool(scope),'fps':fps,'resolution':[width,height]},indent=2),encoding='utf-8')
        record=manifest(before,target,tmp/'subtitles.srt',format,width,height,fps,count,browser_version)
        (tmp/'render-manifest.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
        for name in (target.name,'subtitles.srt','ffprobe.json','render-stats.json','render-manifest.json'):os.replace(tmp/name,out/name)
    print(f'PASS: {out / target.name} | reused {hits}/{count}',flush=True)

def main():
    parser=argparse.ArgumentParser();sub=parser.add_subparsers(dest='cmd',required=True);sub.add_parser('demo');s=sub.add_parser('preflight');s.add_argument('project');s=sub.add_parser('preview');s.add_argument('--port',type=int,default=8000)
    for name in ['render','review']:
        s=sub.add_parser(name);s.add_argument('project');s.add_argument('--width',type=int,default=1920);s.add_argument('--height',type=int,default=1080)
        if name=='render':
            s.add_argument('--fps',type=int);s.add_argument('--incremental',action='store_true');s.add_argument('--cache-mib',type=int,default=512);s.add_argument('--format',choices=['mp4','webm'],default='mp4')
    a=parser.parse_args()
    if a.cmd=='demo':demo()
    elif a.cmd=='preflight':
        from temporal_qa import preflight
        p,m=project(a.project);check_import(p);check_audio(p,m);print(json.dumps(preflight(p,m),indent=2))
    elif a.cmd=='preview':
        with server(a.port) as srv:print(f'http://127.0.0.1:{a.port}/studio/index.html?project=demo',flush=True);srv.serve_forever()
    elif a.cmd=='review':review(a.project,a.width,a.height)
    else:render(a.project,a.width,a.height,a.fps,a.incremental,a.cache_mib,a.format)
if __name__=='__main__':main()
