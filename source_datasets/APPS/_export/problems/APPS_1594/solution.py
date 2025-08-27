import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "n, m = [int(i) for i in input().split()]\nc = []; t = []\nfor i in range(n):\n\tsong = input().split()\n\tc.append(int(song[0]))\n\tt.append(int(song[1]))\nreq = [int(i) for i in input().split()]\n\nreq_index = total_length = 0\nfor i in range(len(c)):\n\ttotal_length += c[i] * t[i]\n\twhile(req_index < len(req)):\n\t\tif(req[req_index] <= total_length):\n\t\t\tprint(i + 1)\n\t\t\treq_index += 1\n\t\telse:\n\t\t\tbreak\n\tif req_index == len(req): break"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
