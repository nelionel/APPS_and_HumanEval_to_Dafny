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
        _SRC = "#!/usr/bin/env python3\n\nn, m, k = [int(x) for x in input().split()]\n\nrow = [(0, -1)] * n\ncol = [(0, -1)] * m\nfor i in range(0, k):\n    t, num, color = [int(x) for x in input().split()]\n    num -= 1\n    if t == 1:\n        row[num] = (color, i)\n    else:\n        assert t == 2\n        col[num] = (color, i)\n\nfor r in row:\n    for c in col:\n        if c[1] > r[1]:\n            print(c[0], end=' ')\n        else:\n            print(r[0], end=' ')\n    print()\n\n"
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
