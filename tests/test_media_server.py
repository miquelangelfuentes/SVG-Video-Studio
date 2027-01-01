import http.client
import threading
import unittest

import studio_tool as studio


class MediaServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = studio.server(0)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.data = (studio.ROOT / 'projects/demo/subtitles.srt').read_bytes()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def request(self, value, path='/projects/demo/subtitles.srt', **headers):
        conn = http.client.HTTPConnection('127.0.0.1', self.server.server_port, timeout=5)
        try:
            conn.request('GET', path, headers={'Range': value, **headers})
            r = conn.getresponse()
            return r.status, r.headers, r.read()
        finally:
            conn.close()

    def test_byte_ranges(self):
        n = len(self.data)
        for value, start, stop in [('0-', 0, n), ('2-2', 2, 3), ('-8', n-8, n),
                                   ('4-9999', 4, n), ('3-10', 3, 11)]:
            with self.subTest(value=value):
                status, h, body = self.request('bytes=' + value)
                self.assertEqual(status, 206)
                self.assertEqual(h['Accept-Ranges'], 'bytes')
                self.assertEqual(h['Content-Range'], f'bytes {start}-{stop-1}/{n}')
                self.assertEqual(int(h['Content-Length']), stop-start)
                self.assertEqual(body, self.data[start:stop])

    def test_range_errors_and_fallback(self):
        for value in ('9999-', '5-3', '-0'):
            status, h, body = self.request('bytes=' + value)
            self.assertEqual((status, body), (416, b''))
            self.assertEqual(h['Content-Range'], f'bytes */{len(self.data)}')
        for value in ('bytes=0-1,4-5', 'bytes=-', 'unknown=1-2'):
            status, _, body = self.request(value)
            self.assertEqual((status, body), (200, self.data))
        self.assertEqual(self.request('bytes=2-', **{'If-Range': '"old"'})[2], self.data)

    def test_range_keeps_server_path_restrictions(self):
        self.assertEqual(self.request('bytes=0-', '/README.md')[0], 404)
        self.assertEqual(self.request('bytes=0-', '/projects/')[0], 403)
