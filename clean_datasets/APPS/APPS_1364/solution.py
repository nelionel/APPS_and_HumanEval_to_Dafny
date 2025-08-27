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
        _SRC = "mi = lambda: [int(i) for i in input().split()]\n\nn = int(input())\nt = mi()\n\na = []\nv = 0\nc = 0\n\nfor i in t:\n    if i == v:\n        c += 1\n    else:\n        if c != 0:\n            a.append(c)\n        c = 1\n        v = i\na.append(c)\n\nr = 0\nfor k in range(1, len(a)):\n    r = max(r, min(a[k - 1], a[k]) * 2)\nprint(r)\n"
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
