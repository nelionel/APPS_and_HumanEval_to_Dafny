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
        _SRC = "n, m = list(map(int, input().split()))\n\nfield = []\nfor i in range(n):\n    field.append(input())\n\nans = 0\nfor i in range(n - 1):\n    for j in range(m - 1):\n        t = set()\n        t.add(field[i][j])\n        t.add(field[i + 1][j + 1])\n        t.add(field[i + 1][j])\n        t.add(field[i][j + 1])\n\n        if t == set('face'):\n            ans += 1\nprint(ans)\n"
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
