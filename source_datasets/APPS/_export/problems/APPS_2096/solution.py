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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\ng = [[] for i in range(100)]\nfor i in range(2 * n):\n    g[a[i]].append(i)\nx = [0, 0]\ncur = 1\nmus = []\nans = [0] * 2 * n\nfor i in range(10, 100):\n    if len(g[i]) == 1:\n        ans[g[i][0]] = cur\n        x[cur - 1] += 1\n        cur = 3 - cur\n    if len(g[i]) >= 2:\n        ans[g[i][0]] = 1\n        ans[g[i][1]] = 2\n        x[0] += 1\n        x[1] += 1\n        for j in range(2, len(g[i])):\n            mus.append(g[i][j])\nfor i in range(len(mus)):\n    ans[mus[i]] = 2 - (i % 2)\nprint(x[0] * x[1])\nprint(*ans)\n        \n"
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
