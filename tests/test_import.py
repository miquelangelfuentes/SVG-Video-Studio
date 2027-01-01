import tempfile
import unittest
import wave
from pathlib import Path
from import_project import create, verify, inspect_srt, digest
from studio_tool import probe


class ImportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.audio = self.root / 'original.wav'
        self.subs = self.root / 'original.srt'
        with wave.open(str(self.audio), 'wb') as w:
            w.setparams((1, 2, 8000, 0, 'NONE', 'not compressed'))
            w.writeframes(bytes(8000 * 2 * 2))
        self.subs.write_bytes(b'\xef\xbb\xbf1\r\n00:00:00,000 --> 00:00:01,000\r\nHola\r\n\r\n2\r\n00:00:01,000 --> 00:00:02,000\r\nAdeu\r\n')

    def test_import_preserves_originals(self):
        before = (digest(self.audio), digest(self.subs))
        result = create(self.root, 'pilot', self.audio, self.subs)
        p = self.root / 'pilot'
        self.assertEqual(result['duration'], 2)
        self.assertEqual(result['cue_count'], 2)
        self.assertEqual((digest(p/'input/narration.wav'), digest(p/'input/subtitles.srt')), before)
        self.assertEqual((digest(self.audio), digest(self.subs)), before)
        self.assertEqual(verify(p)['integrity'], 'verified')
        with self.assertRaises(FileExistsError):
            create(self.root, 'pilot', self.audio, self.subs)
        self.assertEqual(verify(p)['integrity'], 'verified')
        (p/'input/subtitles.srt').write_text('changed')
        with self.assertRaisesRegex(ValueError, 'integrity mismatch'):
            verify(p)

    def test_unicode_probe_and_import(self):
        audio = self.audio.rename(self.root / 'Àudio de la sessió.wav')
        subs = self.subs.rename(self.root / 'Subtítols de la sessió.srt')
        self.assertEqual(Path(probe(audio)['format']['filename']), audio)
        create(self.root, 'accents', audio, subs)
        self.assertEqual(verify(self.root / 'accents')['integrity'], 'verified')

    def test_invalid_srt_does_not_create_project(self):
        self.subs.write_text('1\n00:00:00,000 --> 00:00:03,000\nToo long\n')
        with self.assertRaises(ValueError):
            create(self.root, 'pilot', self.audio, self.subs)
        self.assertFalse((self.root/'pilot').exists())

    def test_invalid_timestamp_and_overlap(self):
        self.subs.write_text('1\n00:60:00,000 --> 00:60:01,000\nInvalid\n')
        with self.assertRaises(ValueError):
            inspect_srt(self.subs, 4000)
        self.subs.write_text('1\n00:00:00,000 --> 00:00:01,500\nOne\n\n2\n00:00:01,000 --> 00:00:02,000\nTwo\n')
        self.assertEqual(len(inspect_srt(self.subs, 2)[1]), 1)

    def test_reserved_and_traversal_ids(self):
        for id in ('../escape', 'demo', 'NUL', 'template'):
            with self.assertRaises(ValueError):
                create(self.root, id, self.audio, self.subs)


if __name__ == '__main__':
    unittest.main()
