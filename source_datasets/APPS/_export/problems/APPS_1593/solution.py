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
        _SRC = "n, s = map(int, input().split())\nc = []\nfor i in range(n):\n    x, y, z = map(int, input().split())\n    c.append((x, y, z))\nminans = 10**20\nfor i in range(n):\n    nc = 0\n    total = s\n    for j in range(n):\n        if c[j][0] ** 2 + c[j][1] ** 2 <= c[i][0] ** 2 + c[i][1] ** 2:\n            total += c[j][2]\n    if total >= 10**6 and c[i][0] ** 2 + c[i][1] ** 2 < minans:\n        minans = c[i][0] ** 2 + c[i][1] ** 2\nif minans != 10**20:\n    print(minans ** 0.5)\nelse:\n    print(-1)"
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
