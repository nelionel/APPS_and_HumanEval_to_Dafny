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
        _SRC = "a, b, c, d, e, f = map(int, input().split())\ns = set()\nfor i in range(30 // a + 1):\n    for j in range(30 // b + 1):\n        if 0 < (a * i + b * j) * 100 <= f:\n            s = s | {a * i + b * j}\ns2 = set()\nfor i in range(3000 // c + 1):\n    for j in range(3000 // d + 1):\n        if c * i + d * j <= f:\n            s2 = s2 | {c * i + d * j}\nans = []\nfor i in s:\n    for j in s2:\n        if i * 100 + j <= f and j <= i * e:\n            ans.append([j / i * -1, i * 100 + j, j])\nans.sort()\nprint(ans[0][1], ans[0][2])"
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
