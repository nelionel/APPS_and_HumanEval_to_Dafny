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
        _SRC = "from sys import *\nf = list(map(int, stdin.read().split()))\n\nn, m = f[0], f[1]\nd = [[] for i in range(100001)]\n\nfor j in range(2, len(f), 3):\n    x, y, w = f[j:j + 3]\n    d[w].append((y, x))\n\ns = [0] * (n + 1)\nfor q in d:\n    for y, k in [(y, s[x]) for y, x in q]: s[y] = max(s[y], k + 1)\nprint(max(s))"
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
