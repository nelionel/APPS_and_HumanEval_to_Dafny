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
        _SRC = "import math\n\nn, k = map(int, input().split())\na = list(map(int, input().split()))\nnow = [-1] * k\nt = [0] * k\nnxt = 0\nm = 0\nintr = [False for i in range(n)]\nwhile m < n:\n    for i in range(k):\n        if now[i] != 1005 and (now[i] == -1 or t[i] == a[now[i]]):\n            if now[i] != -1:\n                m += 1\n            if nxt == n:\n                now[i] == 1005\n                t[i] = 1000\n            else:\n                now[i] = nxt\n                nxt += 1\n                t[i] = 0\n        t[i] += 1\n    d = (200 * m + n) // (2 * n)\n    for i in range(k):\n        if d == t[i]:\n            intr[now[i]] = True\nprint(sum(intr))"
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
