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
        _SRC = "from math import inf\nn, p = [int(x) for x in input().split()]\nl = []\nfor i in range(n):\n    a, b = [int(x) for x in input().split()]\n    l.append((a, b, b/a))\nl.sort(key=lambda x: x[2])\nasum = 0\nbsum = 0\nsumt = 0\nfor i in range(n):\n    a0, b0, _ = l[i]\n    c1 = inf if i == n-1 else l[i+1][2]\n    asum += a0\n    bsum += b0\n    dp = asum - p\n    if dp > 0:\n        t = bsum / dp\n        if t < c1:\n            print(t)\n            return\nprint(-1)"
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
