"""Bounded local frame cache and streaming video encoder."""
import hashlib
import os
import platform
import re
import subprocess
import tempfile
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def file_digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()


def render_scope(root,project,browser_version,width,height):
    """Fingerprint shared code, local resources and installed fonts; pure scene markup is keyed separately."""
    h=hashlib.sha256()
    def add(s):h.update(str(s).encode('utf-8'));h.update(b'\0')
    add((platform.platform(),browser_version,width,height,'frame-cache-v1'))
    for directory in (root/'studio',project):
        for p in sorted(directory.rglob('*')):
            rel=p.relative_to(directory)
            if any(x in ('review','generated','__pycache__','.timeline-lock') for x in rel.parts):continue
            if p.is_symlink():raise ValueError('Cache does not support symlinked resources')
            if not p.is_file():continue
            if directory==project and rel.as_posix() in ('project.json','scenes.js'):continue
            add((directory.name,rel.as_posix(),file_digest(p)))
    if os.name=='nt':
        dirs=[Path(os.environ['WINDIR'])/'Fonts',Path(os.environ.get('LOCALAPPDATA',''))/'Microsoft/Windows/Fonts']
        fonts={p.resolve() for d in dirs if d.is_dir() for p in d.iterdir() if p.is_file()}
    else:
        fonts={Path(p).resolve() for p in subprocess.check_output(['fc-list','--format','%{file}\n'],text=True).splitlines() if p}
    if not fonts:raise ValueError('Cannot fingerprint installed fonts')
    for p in sorted(fonts):add((p.as_posix(),file_digest(p)))
    return h.hexdigest()


def png_dimensions(data):
    if len(data)<33 or data[:8]!=b'\x89PNG\r\n\x1a\n' or data[12:16]!=b'IHDR':raise ValueError('Expected PNG frame')
    return int.from_bytes(data[16:20],'big'),int.from_bytes(data[20:24],'big')


class FrameCache:
    def __init__(self,directory,limit,width,height):
        self.directory=Path(directory);self.limit=limit;self.size=0;self.entries={};self.dimensions=(width,height);self.created=set()
    def __enter__(self):
        self.directory.mkdir(parents=True,exist_ok=True)
        self.lock=self.directory/'.lock';self.lock.mkdir()
        try:
            for p in sorted(self.directory.glob('*.png'),key=lambda p:p.stat().st_mtime):
                m=re.fullmatch(r'([a-f0-9]{64})-([a-f0-9]{64})\.png',p.name)
                if not m or p.is_symlink():continue
                key=m[1];self.drop(key);self.entries[key]=(p,p.stat().st_size,m[2]);self.size+=p.stat().st_size
            self.trim(0);return self
        except BaseException:
            self.lock.rmdir();raise
    def __exit__(self,typ,value,tb):
        try:
            if typ is not None:
                for key in self.created:self.drop(key)
        finally:self.lock.rmdir()
    def drop(self,key):
        if key in self.entries:
            p,n,_=self.entries.pop(key);p.unlink(missing_ok=True);self.size-=n
    def trim(self,needed):
        while self.entries and self.size+needed>self.limit:self.drop(next(iter(self.entries)))
    def get(self,key):
        if key not in self.entries:return None
        p,n,h=self.entries[key]
        try:
            data=p.read_bytes()
            if digest(data)!=h or png_dimensions(data)!=self.dimensions:raise ValueError('Corrupt cache')
            os.utime(p,None)
        except (OSError,ValueError):self.drop(key);return None
        self.entries[key]=self.entries.pop(key);return data
    def put(self,key,data):
        if png_dimensions(data)!=self.dimensions:raise ValueError('Unexpected frame dimensions')
        if len(data)>self.limit:return
        self.drop(key);self.trim(len(data));h=digest(data);p=self.directory/f'{key}-{h}.png'
        with tempfile.NamedTemporaryFile(dir=self.directory,delete=False) as f:f.write(data);tmp=Path(f.name)
        try:os.replace(tmp,p)
        finally:tmp.unlink(missing_ok=True)
        self.entries[key]=(p,len(data),h);self.size+=len(data);self.created.add(key)


def frame_bytes(markup,scope,capture,cache=None):
    if cache is None:return capture(),False
    key=digest((scope+'\0'+markup).encode('utf-8'));data=cache.get(key)
    if data is not None:return data,True
    data=capture();cache.put(key,data);return data,False


def encode_frames(frames,audio,target,fps,format="mp4"):
    """Stream one PNG at a time; FFmpeg encodes video and original audio in one pass."""
    profiles={
        'mp4':['-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart'],
        'webm':['-c:v','libvpx-vp9','-pix_fmt','yuv420p','-crf','30','-b:v','0','-c:a','libopus','-b:a','96k'],
    }
    if format not in profiles:raise ValueError('Unsupported export format')
    args=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate',str(fps),'-vcodec','png','-i','pipe:0','-i',str(audio),'-map','0:v:0','-map','1:a:0',*profiles[format],str(target)]
    with tempfile.TemporaryFile() as err:
        proc=subprocess.Popen(args,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=err)
        try:
            for data in frames:proc.stdin.write(data)
            proc.stdin.close()
            if proc.wait()!=0:
                err.seek(0);raise RuntimeError('FFmpeg failed: '+err.read(8192).decode(errors='replace'))
        except BaseException:
            proc.kill();proc.wait();raise
        finally:
            if not proc.stdin.closed:
                try:proc.stdin.close()
                except OSError:pass
