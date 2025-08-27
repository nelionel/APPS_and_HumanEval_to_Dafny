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
        _SRC = "def calcdiff(listx):\n    maxim = -1\n    for i in range(1, len(listx)):\n        maxim = max(maxim, listx[i] - listx[i-1])\n    return maxim\nx = int(input())\nt = list(map(int, input().split(' ')))\nmaximx = 90000001\nfor i in range(1, x-1):\n    maximx = min(maximx, calcdiff(t[:i] + t[i+1:]))\nprint(maximx)\n    \n"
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
