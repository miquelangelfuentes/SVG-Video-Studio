import http.client
import threading
import unittest
from unittest.mock import Mock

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

    def test_seek_disconnect_stops_only_the_abandoned_transfer(self):
        handler = object.__new__(studio.Handler)
        handler.headers = {'Range': 'bytes=0-'}
        handler.path = '/projects/demo/subtitles.srt'
        handler.directory = str(studio.ROOT)
        handler.request_version = 'HTTP/1.1'
        handler.requestline = 'GET ' + handler.path + ' HTTP/1.1'
        handler.wfile = Mock()
        for error in (ConnectionResetError, BrokenPipeError, ConnectionAbortedError, OSError):
            with self.subTest(error=error):
                handler.close_connection = False
                handler.wfile.write.side_effect = [None, error('write failed')]
                if error is OSError:
                    with self.assertRaises(OSError):
                        handler.do_GET()
                else:
                    handler.do_GET()
                    self.assertTrue(handler.close_connection)
                    handler.wfile.write.assert_called_with(self.data)
                    self.assertEqual(self.request('bytes=3-')[2], self.data[3:])
