"""Local render evidence and installed dependency metadata (not a full SBOM)."""
import importlib.metadata as md
import json
import platform
import subprocess
import sys
from pathlib import Path
from fractions import Fraction
from render_pipeline import file_digest


def snapshot(root, project):
    files={}
    for directory,prefix in ((root/'studio','studio'),(project,'project')):
        for p in sorted(directory.rglob('*')):
            rel=p.relative_to(directory)
            if any(part in ('review','generated','__pycache__','.timeline-lock') for part in rel.parts):continue
            if p.is_symlink():raise ValueError('Symlinked render source: '+str(rel))
            if p.is_file():files[prefix+'/'+rel.as_posix()]=file_digest(p)
    for name in ('studio_tool.py','render_pipeline.py','reproducibility.py','temporal_qa.py','import_project.py','requirements.txt','package.json'):
        files[name]=file_digest(root/name)
    return files


def command(*args):
    try:return subprocess.check_output(args,stderr=subprocess.STDOUT,text=True,timeout=15).strip()
    except (OSError,subprocess.SubprocessError):return None


def inventory():
    packages=[]
    for name in ('playwright','pyee','greenlet','typing-extensions'):
        try:
            d=md.distribution(name);packages.append({'name':name,'version':d.version,'declared_license':d.metadata.get('License-Expression') or d.metadata.get('License'),'requires':d.requires or []})
        except md.PackageNotFoundError:packages.append({'name':name,'status':'not installed'})
    return {'scope':'Installed metadata; not a complete binary or transitive licence audit','python':sys.version,'platform':platform.platform(),'packages':packages,'node':command('node','--version'),'ffmpeg':command('ffmpeg','-version'),'ffprobe':command('ffprobe','-version'),'ffmpeg_license':command('ffmpeg','-L'),'chromium_cli':command('chromium','--version')}


def verify_video(target,format,width,height,fps,count,duration):
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_format','-show_streams','-of','json',str(target)]))
    streams={s['codec_type']:s for s in info['streams']};v=streams['video'];a=streams['audio']
    expected={'mp4':('h264','aac'),'webm':('vp9','opus')}[format]
    if (v['codec_name'],a['codec_name'])!=expected or (v['width'],v['height'],int(v['nb_read_frames']))!=(width,height,count) or Fraction(v['avg_frame_rate'])!=fps:raise RuntimeError('Unexpected output stream metadata')
    if abs(float(info['format']['duration'])-duration)>1/fps+.05:raise RuntimeError('Unexpected output duration')
    return info


def manifest(files,target,subs,format,width,height,fps,count,browser_version):
    return {'version':1,'scope':'Local reproducibility evidence; not a guarantee of byte-identical cross-platform renders','format':format,'resolution':[width,height],'fps':fps,'frames':count,'browser_version':browser_version,'source_sha256':files,'outputs_sha256':{target.name:file_digest(target),subs.name:file_digest(subs)},'environment':inventory()}


if __name__=='__main__':print(json.dumps(inventory(),indent=2))
