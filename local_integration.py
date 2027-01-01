"""Run local acceptance checks with disposable test media, never real user inputs."""
import argparse
import importlib.metadata
import json
import mimetypes
import platform
import re
import shutil
import subprocess
import sys
import threading
import urllib.request
import wave
import uuid
from pathlib import Path

import studio_tool as studio
from render_pipeline import file_digest
from reproducibility import verify_video

ROOT = studio.ROOT


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def run(*args, timeout=180):
    return subprocess.check_output(args, cwd=ROOT, stderr=subprocess.STDOUT,
                                   text=True, encoding='utf-8', errors='replace', timeout=timeout)


def fixture_fonts(page):
    """Inspect glyphs actually used by Chromium, including the caption."""
    session = page.context.new_cdp_session(page)
    try:
        session.send('DOM.enable')
        session.send('CSS.enable')
        root = session.send('DOM.getDocument')['root']['nodeId']
        nodes = session.send('DOM.querySelectorAll', {
            'nodeId': root, 'selector': '#canvas text, #caption'
        })['nodeIds']
        faces = set()
        for node in nodes:
            fonts = session.send('CSS.getPlatformFontsForNode', {'nodeId': node})['fonts']
            faces.update(f['postScriptName'] for f in fonts if f['glyphCount'])
        require(faces == {'DejaVuSans', 'DejaVuSans-Bold'}, f'Unexpected demo fonts: {sorted(faces)}')
        return sorted(faces)
    finally:
        session.detach()


def diagnostics():
    checks = {}
    def check(name, fn, optional=False):
        try:
            checks[name] = {'status': 'pass', 'detail': fn()}
        except Exception as exc:
            checks[name] = {'status': 'optional_missing' if optional else 'fail', 'detail': str(exc)}
    check('python', lambda: (require(sys.version_info >= (3, 10), 'Python 3.10+ required'), platform.python_version())[1])
    def node():
        v = run('node', '--version').strip()
        require(int(v.lstrip('v').split('.')[0]) >= 22, 'Node 22+ required')
        return v
    check('node', node)
    check('playwright', lambda: importlib.metadata.version('playwright'))
    check('ffmpeg', lambda: run('ffmpeg', '-version').splitlines()[0])
    check('ffprobe', lambda: run('ffprobe', '-version').splitlines()[0])
    def codecs():
        output = run('ffmpeg', '-hide_banner', '-encoders')
        missing = [n for n in ('libx264', 'aac', 'libvpx-vp9', 'libopus', 'png') if not re.search(r'\s'+re.escape(n)+r'\s', output)]
        require(not missing, 'Missing encoders: '+', '.join(missing))
        return 'H.264, AAC, VP9, Opus, PNG'
    check('codecs', codecs)
    def svg():
        require('librsvg' in run('ffmpeg', '-hide_banner', '-decoders'), 'FFmpeg build lacks librsvg (gallery preparation / SVG-only fixtures)')
        return 'librsvg'
    check('svg_decoder', svg, optional=True)
    def browser():
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            exe = studio.chromium_path()
            b = pw.chromium.launch(executable_path=exe, headless=True)
            try:return b.version
            finally:b.close()
    check('chromium_launch', browser)
    def mime():
        value = mimetypes.guess_type('scene.js')[0]
        require(value in ('text/javascript', 'application/javascript'), 'Invalid JS MIME mapping')
        return value
    check('javascript_mime', mime)
    return {'platform': platform.platform(), 'checks': checks}


def acceptance():
    report = diagnostics()
    from evaluate_pilot import toolkit_snapshot
    report['toolkit_sha256'] = toolkit_snapshot(ROOT)
    stages = report['stages'] = {}
    report['scope'] = 'Synthetic local fixture; no real tutorial or full licence certification'
    out = ROOT/'output'/'local-acceptance'
    id = 'qa-'+uuid.uuid4().hex[:12]
    out = out/id
    out.mkdir(parents=True, exist_ok=False)
    p = ROOT/'projects'/id
    results = ROOT/'output'/id
    def stage(name, fn, depends=()):
        if any(stages[k]['status'] != 'pass' for k in depends):
            stages[name] = {'status':'blocked', 'detail':'Prerequisite failed or blocked: '+', '.join(depends)}
        else:
            try:stages[name]={'status':'pass','detail':fn()}
            except Exception as exc:
                detail = str(exc)
                if isinstance(exc, subprocess.CalledProcessError):detail += '\n'+str(exc.output)[-4000:]
                stages[name]={'status':'blocked' if 'ERR_BLOCKED_BY_ADMINISTRATOR' in detail else 'fail','detail':detail}
        print(name+': '+stages[name]['status'], flush=True)
    try:
        def fixture():
            src=ROOT/'projects'/'demo'
            p.mkdir()
            for name in ('project.json','scenes.js','subtitles.srt'):shutil.copyfile(src/name,p/name)
            (p/'input').mkdir()
            with wave.open(str(p/'input/narration.wav'),'wb') as w:
                w.setparams((1,2,48000,0,'NONE','not compressed'));w.writeframes(bytes(6*48000*2))
            return 'Disposable six-second silent WAV/SRT fixture: '+id
        stage('fixture',fixture)
        def http_check():
            with studio.server(0) as srv:
                thread=threading.Thread(target=srv.serve_forever,daemon=True);thread.start()
                try:
                    base=f'http://127.0.0.1:{srv.server_port}'
                    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
                    with opener.open(base+'/studio/app.js',timeout=5) as r:
                        require(r.status==200 and r.headers.get_content_type() in ('text/javascript','application/javascript'),'Invalid JS MIME response');r.read()
                    with opener.open(base+f'/projects/{id}/input/narration.wav',timeout=5) as r:
                        require(r.headers.get_content_type() in ('audio/wav','audio/x-wav'),'Invalid WAV MIME response');r.read()
                finally:srv.shutdown();thread.join()
            return 'Loopback HTTP serves JavaScript modules and WAV with correct MIME types'
        stage('http',http_check,('fixture',))
        stage('javascript_tests',lambda:run('node','--test',*[str(x.relative_to(ROOT)) for x in sorted((ROOT/'tests').glob('*.test.js'))])[-1500:])
        stage('python_tests',lambda:run(sys.executable,'-m','unittest','discover','-s','tests','-p','test_*.py')[-1500:])
        stage('preflight',lambda:run(sys.executable,'studio_tool.py','preflight',id),('fixture',))
        def gallery_prepare():
            if report['checks']['svg_decoder']['status']!='pass':raise RuntimeError('Gallery preparation requires librsvg')
            return run('node','tests/prepare-gallery.js')
        stage('gallery_prepare',gallery_prepare)
        def preview():
            with studio.page_for(id,960,540,interactive=True) as (page,errors):
                page.wait_for_function("document.querySelector('audio').readyState >= 1")
                require(abs(page.locator('audio').evaluate('(a)=>a.duration')-6)<.05,'Audio duration mismatch')
                page.locator('.scene-track button').last.click()
                page.wait_for_function("Math.abs(document.querySelector('audio').currentTime-3)<.05")
                page.locator('#subs').uncheck();require(page.locator('#caption').is_hidden(),'Caption toggle failed')
                page.locator('#subs').check();require(page.locator('#caption').is_visible(),'Expected caption')
                faces = fixture_fonts(page)
                page.locator('#back').click()
                page.locator('audio').evaluate('(a)=>a.play()')
                page.wait_for_function("document.querySelector('audio').currentTime>3.1")
                page.locator('audio').evaluate('(a)=>a.pause()')
                page.locator('.boundary-row input').first.fill('2.5');page.locator('.boundary-row button').first.click()
                require(page.evaluate('window.studio.project.scenes[0].end')==2.5,'Boundary edit failed')
                page.get_by_role('button',name='Apply event',exact=True).click()
                require(page.evaluate('window.studio.project.events.length')==1,'Event edit failed')
                with page.expect_download() as download:page.get_by_role('button',name='Export timeline draft',exact=True).click()
                draft=out/'timeline-draft.json';download.value.save_as(draft)
                page.screenshot(path=str(out/'preview.png'),full_page=True)
                require(not errors,'; '.join(errors))
            return {'checks':'Audio playback, scene seeking, captions, boundary and event edits, draft download',
                    'rendered_fonts':faces}
        stage('browser_preview',preview,('fixture','preflight'))
        def persistence():
            originals=[p/'input/narration.wav',p/'subtitles.srt'];before=[file_digest(x) for x in originals]
            draft=out/'timeline-draft.json';run('node','apply-timeline.js',id,str(draft))
            m=json.loads((p/'project.json').read_text(encoding='utf-8'));require(m['scenes'][0]['end']==2.5 and len(m['events'])==1,'Persisted edits missing')
            try:run('node','apply-timeline.js',id,str(draft))
            except subprocess.CalledProcessError as e:require('Stale' in e.output,'Expected stale draft rejection')
            else:raise RuntimeError('Stale draft accepted')
            require(before==[file_digest(x) for x in originals],'Input bytes changed')
            return 'Draft saved, stale draft rejected, inputs unchanged'
        stage('timeline_persistence',persistence,('browser_preview',))
        def gallery():
            with studio.page_for(id,960,540,gallery=True) as (page,errors):
                page.wait_for_function("document.querySelector('#entries').children.length===13")
                page.locator('#filter').select_option('Conceptes i dades');require(page.locator('#entries button').count()==4,'Gallery filter failed')
                page.locator('#entries button').last.click();page.locator('#restart').click();page.locator('#play').click()
                page.wait_for_function("Number(document.querySelector('#seek').value)>.1")
                page.locator('#play').click()
                require(page.locator('#play').inner_text()=='Reprodueix','Gallery did not pause')
                page.screenshot(path=str(out/'gallery.png'),full_page=True)
                require(not errors,'; '.join(errors))
            return '13 entries, filter, selection, restart, play/pause'
        stage('browser_gallery',gallery,('fixture','gallery_prepare'))
        def review():
            studio.review(id,640,360)
            r=json.loads((p/'review/visual-qa.json').read_text());require(r['frames'] and r['status']=='review_required','No measured review frames')
            shutil.copytree(p/'review',out/'review',dirs_exist_ok=True)
            return {'sample_count':len(r['frames']),'status':r['status']}
        stage('browser_review',review,('fixture','preflight'))
        def render(fmt,incremental=False):
            studio.render(id,640,360,10,incremental=incremental,cache_mib=64,format=fmt)
            d=results if fmt=='mp4' else results/'webm'
            verify_video(d/('video.'+fmt),fmt,640,360,10,60,6)
            require(file_digest(d/'subtitles.srt')==file_digest(p/'subtitles.srt'),'Subtitle mismatch')
            manifest=json.loads((d/'render-manifest.json').read_text());require(manifest['outputs_sha256']['video.'+fmt]==file_digest(d/('video.'+fmt)),'Manifest hash mismatch')
            return json.loads((d/'render-stats.json').read_text())
        stage('mp4',lambda:render('mp4'),('browser_review',))
        stage('webm',lambda:render('webm'),('browser_review',))
        def cache():
            a=render('mp4',True);b=render('mp4',True)
            require(a['cache_enabled'] and b['cache_enabled'] and b['reused']==60,'Cache unavailable or second render missed frames')
            # Change only the opening frame of the disposable project. Keep the
            # unchanged export and its matching manifest as the primary output.
            source = p/'scenes.js'
            original = source.read_bytes()
            baseline = file_digest(results/'video.mp4')
            try:
                with source.open('a', encoding='utf-8') as f:
                    f.write("\nconst initial = scenes.process;\n"
                            "scenes.process = (t,s,ctx) => initial(t,s,ctx) + "
                            "(t === 0 ? '<rect x=\"120\" y=\"200\" width=\"80\" height=\"80\"/>' : '');\n")
                changed = render('mp4',True)
                require(changed['captured']==1 and changed['reused']==59, 'Expected one invalidated frame')
                require(file_digest(results/'video.mp4') != baseline, 'Edited video did not change')
                variant = out/'changed'
                variant.mkdir()
                for name in ('video.mp4','render-stats.json','render-manifest.json','ffprobe.json','subtitles.srt'):
                    shutil.copyfile(results/name,variant/name)
                shutil.copyfile(source,variant/'scenes.js')
            finally:
                source.write_bytes(original)
            restored = render('mp4',True)
            require(restored['reused']==60, 'Original cached frames unavailable after edit')
            return {'first':a,'second':b,'changed':changed,'restored':restored}
        stage('incremental',cache,('mp4',))
    finally:
        if (p/'review').is_dir():shutil.copytree(p/'review',out/'review',dirs_exist_ok=True)
        if p.exists():shutil.rmtree(p)
        report['toolkit_unchanged'] = report['toolkit_sha256'] == toolkit_snapshot(ROOT)
        report['status']='pass' if report['toolkit_unchanged'] and all(x['status']=='pass' for x in stages.values()) and all(x['status'] in ('pass','optional_missing') for x in report['checks'].values()) else 'incomplete'
        report['fixture_outputs']=str(results.relative_to(ROOT))
        (out/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
        print('Report:',out/'report.json',flush=True)
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--diagnostics-only',action='store_true');args=parser.parse_args()
    result=diagnostics() if args.diagnostics_only else acceptance()
    if args.diagnostics_only:print(json.dumps(result,indent=2))
    sys.exit(0 if (all(x['status'] in ('pass','optional_missing') for x in result['checks'].values()) if args.diagnostics_only else result['status']=='pass') else 1)
