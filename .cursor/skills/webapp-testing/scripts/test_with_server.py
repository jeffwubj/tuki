"""Offline lifecycle regressions for the locally adapted server helper."""
import os
from pathlib import Path
import shlex
import socket
import subprocess
import sys
import tempfile
import unittest

HELPER = Path(__file__).with_name('with_server.py')


class ServerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.server = self.root / 'server.py'
        self.server.write_text(
            'import http.server,sys\n'
            'sys.stdout.write("x" * 200000);sys.stdout.flush()\n'
            'http.server.HTTPServer(("127.0.0.1",int(sys.argv[1])), '
            'http.server.SimpleHTTPRequestHandler).serve_forever()\n'
        )
        with socket.socket() as listener:
            listener.bind(('127.0.0.1', 0))
            self.port = listener.getsockname()[1]

    def tearDown(self):
        self.temp.cleanup()

    def run_helper(self, test, extra=(), server=None):
        server = server or shlex.join([sys.executable, str(self.server), str(self.port)])
        if os.name == 'posix' and server.endswith(str(self.port)):
            server += ' & wait'  # Exercise a child of the shell, not only its leader.
        return subprocess.run(
            [sys.executable, str(HELPER), '--server', server, '--port', str(self.port),
             '--timeout', '3', '--log-dir', str(self.root / 'logs'), *extra,
             '--', sys.executable, '-c', test],
            capture_output=True, text=True, timeout=12,
        )

    def assert_closed(self):
        with socket.socket() as probe:
            self.assertNotEqual(probe.connect_ex(('127.0.0.1', self.port)), 0)

    @unittest.skipUnless(os.name == 'posix', 'POSIX shell descendant scenario')
    def test_success_drains_logs_and_stops_descendants(self):
        r = self.run_helper('import urllib.request; urllib.request.urlopen('
                            f'"http://127.0.0.1:{self.port}").read()')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assert_closed()
        self.assertGreater((self.root / 'logs/server-1.log').stat().st_size, 200000)

    def test_test_failure_exit_code_is_preserved(self):
        r = self.run_helper('raise SystemExit(17)')
        self.assertEqual(r.returncode, 17, r.stdout + r.stderr)
        self.assert_closed()

    def test_timeout_cleans_up(self):
        r = self.run_helper('import time; time.sleep(30)', ['--command-timeout', '0.1'])
        self.assertEqual(r.returncode, 124, r.stdout + r.stderr)
        self.assert_closed()

    def test_occupied_port_is_not_owned_or_killed(self):
        with socket.socket() as listener:
            listener.bind(('127.0.0.1', self.port))
            listener.listen()
            r = self.run_helper('raise SystemExit(99)')
            self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
            self.assertIn('occupied', r.stderr)
            self.assertEqual(listener.getsockname()[1], self.port)

    def test_failed_startup_does_not_run_test(self):
        marker = self.root / 'test-ran'
        server = shlex.join([sys.executable, '-c', 'raise SystemExit(7)'])
        r = self.run_helper(f'from pathlib import Path; Path({str(marker)!r}).touch()', server=server)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertFalse(marker.exists())
        self.assert_closed()


if __name__ == '__main__':
    unittest.main()
