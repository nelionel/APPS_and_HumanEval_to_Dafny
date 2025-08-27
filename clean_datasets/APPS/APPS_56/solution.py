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
        _SRC = "n, t = list(map(int,input().split()))\ng = [[0.0] * i for i in range(1,n+1)]\n\n\nfor _ in range(t):\n    g[0][0] += 1.0\n    for i in range(n):\n        for j in range(i+1):\n            spill = max(0, g[i][j] - 1.0)\n            g[i][j] -= spill\n            if i < n - 1:\n                g[i + 1][j] += spill / 2\n                g[i + 1][j + 1] += spill / 2\n    if g[n-1][0] == 1.0:\n        break\n\ncnt = 0\nfor i in range(n):\n    for j in range(i + 1):\n        if g[i][j] == 1.0:\n            cnt += 1\nprint(cnt)\n"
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
