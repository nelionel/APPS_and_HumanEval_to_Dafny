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
        _SRC = "from bisect import *\n\nn, m = list(map(int, input().split()))\na = [int(i) for i in input().split()]\nb = [int(i) for i in input().split()]\n\nr = -1\n\na.sort()\nb.sort()\n\nfor i in a:\n\ty = 1000000000000\n\tx = bisect_left(b, i)\n\tif (x >= 0) and (x < m):\n\t\ty = min(y, abs(i - b[x]))\n\tx += 1\n\tif (x >= 0) and (x < m):\n\t\ty = min(y, abs(i - b[x]))\n\tx -= 2\n\tif (x >= 0) and (x < m):\n\t\ty = min(y, abs(i - b[x]))\n\tr = max(r, y)\n\nprint(r)\n"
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
