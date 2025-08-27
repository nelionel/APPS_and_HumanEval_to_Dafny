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
        _SRC = "from copy import copy\nn, m = map(int, input().split())\nP = []\nz = set()\nfor i in range(1, n + 1):\n    z.add(i)\nfor i in range(m):\n    P.append(list(map(int, input().split())))\nfor x in P[0][0], P[0][1]:\n    s = copy(z)\n    for i in range(1, m):\n        a, b = P[i]\n        if a != x and b != x:\n            s.intersection_update({a, b})\n    if len(s):\n        print('YES')\n        return\nprint('NO')"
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
