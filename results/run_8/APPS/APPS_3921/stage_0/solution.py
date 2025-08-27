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
        _SRC = "n = 100001\np = [0] * n\nt = [[] for i in range(n)]\nt[1] = [1]\nfor i in range(2, n):\n    if not t[i]:\n        t[i] = [i]\n        for j in range(2 * i, n, i): t[j].append(i)\ninput()\na = list(map(int, input().split()))\nfor i in a:\n    x = max(p[j] for j in t[i]) + 1\n    for j in t[i]: p[j] = x\nprint(max(p))"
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
