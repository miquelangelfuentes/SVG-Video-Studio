"""Initialize a private real-tutorial pilot; never infer or approve its content."""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

import import_project as importer
import studio_tool as studio

SOURCE_EXT = {'.pdf', '.txt', '.md', '.docx', '.pptx', '.odt', '.odp', '.html'}
TEMPLATES = ('storyboard.md', 'source-register.md', 'asset-register.md', 'review.md', 'pilot-brief.md')


def pilot_id(value):
    if not re.fullmatch(r'pilot-[A-Za-z0-9][A-Za-z0-9_-]{0,57}', value):
        raise ValueError('Use a private pilot ID beginning with pilot-')
    return value


def create(root, id, audio, subs, sources, fps=30):
    id = pilot_id(id)
    sources = [Path(s).resolve() for s in sources]
    if not sources or len(set(sources)) != len(sources):
        raise ValueError('Supply at least one source file, without duplicates')
    if any(not s.is_file() or s.suffix.lower() not in SOURCE_EXT for s in sources):
        raise ValueError('Unsupported or missing source file')
    templates = root/'template'
    if not all((templates/name).is_file() for name in TEMPLATES):
        raise ValueError('Pilot templates missing; update repository')
    importer.create(root, id, audio, subs, fps)
    p = root/id
    try:
        folder = p/'input'/'sources'; folder.mkdir()
        entries = []
        for i, s in enumerate(sources, 1):
            target = folder/f'source-{i:03d}{s.suffix.lower()}'
            digest = importer.digest(s)
            shutil.copyfile(s, target)
            if importer.digest(target) != digest or importer.digest(s) != digest:
                raise ValueError('Source changed during copy')
            entries.append({'path':target.relative_to(p).as_posix(), 'original_name':s.name, 'sha256':digest})
        m = json.loads((p/'project.json').read_text(encoding='utf-8'))
        cues, warnings = importer.inspect_srt(p/m['subtitles'], m['duration'])
        (p/'input'/'pilot-sources.json').write_text(json.dumps(entries, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
        cue_index = [{'cue':i, 'srt_index':c['index'], 'start':c['start'], 'end':c['end'], 'text':c['text']} for i,c in enumerate(cues)]
        (p/'input'/'cue-index.json').write_text(json.dumps(cue_index, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
        for name in TEMPLATES:
            shutil.copyfile(templates/name, p/name)
        result = verify(p)
    except BaseException:
        shutil.rmtree(p)
        raise
    return result


def verify(p):
    pilot_id(p.name)
    result = importer.verify(p)
    entries = json.loads((p/'input'/'pilot-sources.json').read_text(encoding='utf-8'))
    if not isinstance(entries,list) or not entries:
        raise ValueError('Source inventory missing')
    seen = set()
    for r in entries:
        rel = r['path']
        if not re.fullmatch(r'input/sources/source-\d{3,}\.[a-z0-9]+', rel) or rel in seen:
            raise ValueError('Invalid or duplicate source inventory path')
        seen.add(rel)
        target = p/rel
        if target.resolve() != target.absolute() or not target.is_file() or importer.digest(target) != r['sha256']:
            raise ValueError('Source integrity mismatch: '+rel)
    m = json.loads((p/'project.json').read_text(encoding='utf-8'))
    cues, _ = importer.inspect_srt(p/m['subtitles'], m['duration'])
    expected = [{'cue':i, 'srt_index':c['index'], 'start':c['start'], 'end':c['end'], 'text':c['text']} for i,c in enumerate(cues)]
    if json.loads((p/'input'/'cue-index.json').read_text(encoding='utf-8')) != expected:
        raise ValueError('Derived cue index differs from original SRT')
    if not all((p/name).is_file() for name in TEMPLATES):
        raise ValueError('Missing pilot documentation')
    return {'project':p.name, **result, 'source_files':len(entries), 'status':'inputs_verified_only', 'production_approved':False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    s = sub.add_parser('create'); s.add_argument('id'); s.add_argument('audio'); s.add_argument('subtitles'); s.add_argument('--source', action='append', required=True); s.add_argument('--fps', type=int, default=30)
    s = sub.add_parser('verify'); s.add_argument('id')
    a = parser.parse_args()
    try:
        id = pilot_id(a.id)
        root = studio.ROOT/'projects'
        result = create(root,id,a.audio,a.subtitles,a.source,a.fps) if a.command=='create' else verify(root/id)
        print(json.dumps(result, indent=2))
    except Exception as e:
        print('PILOT PREPARATION FAILED: '+str(e), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
