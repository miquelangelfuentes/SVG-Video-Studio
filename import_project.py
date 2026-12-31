"""Import existing narration and SRT, preserving their bytes. Local only."""
import argparse
import hashlib
import json
import math
import re
import shutil
import sys
from pathlib import Path

import studio_tool as studio

AUDIO_EXT = {'.wav', '.mp3', '.m4a', '.aac', '.ogg', '.opus', '.flac', '.webm'}
RESERVED = {'demo', 'template', 'con', 'prn', 'aux', 'nul', *(f'{p}{i}' for p in ('com', 'lpt') for i in range(1, 10))}


def digest(path):
    with path.open('rb') as f:
        h = hashlib.sha256()
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def timestamp(value):
    m = re.fullmatch(r'(\d+):([0-5]\d):([0-5]\d)[,.](\d{3})', value)
    if not m:
        raise ValueError(f'Invalid timestamp: {value}')
    h, m, s, ms = map(int, m.groups())
    return (h * 3600000 + m * 60000 + s * 1000 + ms) / 1000


def inspect_srt(path, duration):
    text = path.read_text(encoding='utf-8-sig').strip()
    if not text:
        raise ValueError('SRT is empty')
    cues, warnings = [], []
    for i, block in enumerate(re.split(r'\n[ \t]*\n+', text), 1):
        lines = block.splitlines()
        if len(lines) < 3 or not re.fullmatch(r'\d+', lines[0].strip()) or lines[1].count('-->') != 1:
            raise ValueError(f'Invalid SRT block {i}: expected index, timing and text')
        a, b = [v.strip().split()[0] if v.strip() else '' for v in lines[1].split('-->')]
        start, end = timestamp(a), timestamp(b)
        if end <= start or end > duration + .001 or not '\n'.join(lines[2:]).strip():
            raise ValueError(f'Invalid interval or empty text in SRT block {i} (audio {duration:.3f}s)')
        if cues and start < cues[-1]['start']:
            raise ValueError(f'SRT block {i} is out of chronological order')
        if cues and start < max(c['end'] for c in cues):
            warnings.append(f'Overlapping subtitles at block {i}; review captions')
        cues.append({'index': int(lines[0]), 'start': start, 'end': end, 'text': '\n'.join(lines[2:])})
    return cues, warnings


def inspect_audio(path):
    if path.suffix.lower() not in AUDIO_EXT or not path.is_file():
        raise ValueError('Select an existing supported audio file: ' + ', '.join(sorted(AUDIO_EXT)))
    info = studio.probe(path)
    streams = info.get('streams', [])
    if len([s for s in streams if s['codec_type'] == 'audio']) != 1 or any(s['codec_type'] == 'video' and not s.get('disposition', {}).get('attached_pic') for s in streams):
        raise ValueError('Expected one audio stream, not a video or multitrack file')
    duration = float(info['format']['duration'])
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError('Invalid audio duration')
    return duration


def create(root, id, audio, subs, fps=30):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}', id) or id.lower() in RESERVED:
        raise ValueError('Invalid or reserved project ID')
    if fps not in (24, 25, 30, 50, 60):
        raise ValueError('Unsupported frame rate')
    audio, subs = Path(audio).resolve(), Path(subs).resolve()
    if not subs.is_file() or subs.suffix.lower() != '.srt':
        raise ValueError('Select an existing UTF-8 SRT file')
    duration = inspect_audio(audio)
    cues, warnings = inspect_srt(subs, duration)
    p = root / id
    p.mkdir()  # Never overwrite an existing project.
    try:
        inputs = p / 'input'
        inputs.mkdir()
        paths = {'audio': 'input/narration' + audio.suffix.lower(), 'subtitles': 'input/subtitles.srt'}
        hashes = {}
        for key, source in [('audio', audio), ('subtitles', subs)]:
            hashes[key] = digest(source)
            shutil.copyfile(source, p / paths[key])
            if digest(p / paths[key]) != hashes[key] or digest(source) != hashes[key]:
                raise ValueError(f'Input changed during copy: {key}')
        meta = {'title': id, 'duration': duration, 'fps': fps, **paths,
                'scenes': [{'id': 'placeholder', 'title': 'Storyboard pending', 'start': 0, 'end': duration}]}
        (p / 'project.json').write_text(json.dumps(meta, indent=2) + '\n', encoding='utf-8')
        (inputs / 'integrity.json').write_text(json.dumps({'sha256': hashes, 'duration': duration, 'cue_count': len(cues), 'warnings': warnings}, indent=2) + '\n', encoding='utf-8')
        (p / 'scenes.js').write_text("import {base} from '../../studio/components.js';\nexport const scenes={placeholder:()=>base('Storyboard pending','<text x=\"120\" y=\"420\" font-size=\"48\">Preview only - not a finished tutorial</text>')};\n", encoding='utf-8')
        (p / 'storyboard.md').write_text('# Storyboard pending\n\nGroup subtitle cues by educational meaning; replace the placeholder before rendering. Add source references and cue-specific visual events.\n', encoding='utf-8')
        verify(p)
    except BaseException:
        shutil.rmtree(p)
        raise
    return {'project': id, 'duration': duration, 'cue_count': len(cues), 'warnings': warnings, 'status': 'storyboard pending'}


def verify(p):
    meta = json.loads((p / 'project.json').read_text(encoding='utf-8'))
    record = json.loads((p / 'input/integrity.json').read_text(encoding='utf-8'))
    for key in ('audio', 'subtitles'):
        path = (p / meta[key]).resolve()
        if not path.is_relative_to((p / 'input').resolve()) or digest(path) != record['sha256'][key]:
            raise ValueError(f'Original {key} integrity mismatch')
    duration = inspect_audio(p / meta['audio'])
    cues, warnings = inspect_srt(p / meta['subtitles'], duration)
    if abs(duration - record['duration']) > .001 or abs(duration - meta['duration']) > .001 or len(cues) != record['cue_count']:
        raise ValueError('Input metadata mismatch')
    return {'duration': duration, 'cue_count': len(cues), 'warnings': warnings, 'integrity': 'verified'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    s = sub.add_parser('create'); s.add_argument('id'); s.add_argument('audio'); s.add_argument('subtitles'); s.add_argument('--fps', type=int, default=30)
    s = sub.add_parser('verify'); s.add_argument('id')
    a = parser.parse_args()
    try:
        if a.command == 'create':
            result = create(studio.ROOT / 'projects', a.id, a.audio, a.subtitles, a.fps)
        else:
            p, _ = studio.project(a.id)
            result = verify(p)
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f'IMPORT FAILED: {e}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
