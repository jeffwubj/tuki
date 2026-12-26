#!/usr/bin/env python3
"""Run a local test with owned servers; see ../UPSTREAM.md and ../LICENSE.txt.

--server accepts trusted shell commands supplied by the task, not page content.
"""
import argparse
import os
from pathlib import Path
import signal
import socket
import subprocess
import sys
import tempfile
import time


def listening(port):
    try:
        with socket.create_connection(('127.0.0.1', port), timeout=0.2):
            return True
    except OSError:
        return False


def stop(process):
    if os.name == 'posix':
        # Shells may exit before children. Signal the owned process group even then.
        try:
            os.killpg(process.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        try:
            process.wait(timeout=2)
        except subprocess.TimeoutExpired:
            pass
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        except PermissionError:
            # macOS can report EPERM for a group whose leader was already reaped.
            # Do not mask a failure to stop a still-running owned process.
            if process.poll() is None:
                raise
        process.wait(timeout=5)
    else:
        subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10)
        if process.poll() is None:
            process.kill()
        process.wait(timeout=5)


def process_options():
    if os.name == 'posix':
        return {'start_new_session': True}
    return {'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--server', action='append', required=True)
    parser.add_argument('--port', action='append', type=int, required=True)
    parser.add_argument('--timeout', type=float, default=30, help='Startup seconds per server')
    parser.add_argument('--command-timeout', type=float, default=180, help='Test command seconds')
    parser.add_argument('--log-dir', type=Path, help='Private log directory; default temporary')
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ['--'] else args.command
    if not command or len(args.server) != len(args.port):
        parser.error('Provide a test command and one --port per --server')
    if len(set(args.port)) != len(args.port) or any(p < 1 or p > 65535 for p in args.port):
        parser.error('Ports must be unique and between 1 and 65535')
    if args.timeout <= 0 or args.command_timeout <= 0:
        parser.error('Timeouts must be positive')
    for port in args.port:
        if listening(port):
            parser.error(f'Port {port} is occupied; use that server directly or another port')
    logs = args.log_dir or Path(tempfile.mkdtemp(prefix='webapp-testing-'))
    logs.mkdir(parents=True, exist_ok=True, mode=0o700)
    print(f'Server logs: {logs}', flush=True)
    processes = []
    try:
        for index, (server, port) in enumerate(zip(args.server, args.port), 1):
            log_path = logs / f'server-{index}.log'
            with log_path.open('xb') as stream:
                os.chmod(log_path, 0o600)
                process = subprocess.Popen(server, shell=True, stdout=stream,
                                           stderr=subprocess.STDOUT, **process_options())
            processes.append(process)
            deadline = time.monotonic() + args.timeout
            while True:
                if process.poll() is not None:
                    raise RuntimeError(f'Server {index} exited before readiness; inspect {log_path}')
                if listening(port):
                    break
                if time.monotonic() >= deadline:
                    raise RuntimeError(f'Server {index} did not open port {port}; inspect {log_path}')
                time.sleep(0.1)
            print(f'Server {index} ready on port {port}', flush=True)
        test = subprocess.Popen(command, **process_options())
        processes.append(test)
        return test.wait(timeout=args.command_timeout)
    except subprocess.TimeoutExpired:
        print('Test command exceeded --command-timeout', file=sys.stderr)
        return 124
    except KeyboardInterrupt:
        return 130
    except (OSError, RuntimeError) as error:
        print(str(error), file=sys.stderr)
        return 1
    finally:
        for process in reversed(processes):
            stop(process)


if __name__ == '__main__':
    sys.exit(main())
