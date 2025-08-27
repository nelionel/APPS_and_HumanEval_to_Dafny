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
        _SRC = "from math import gcd\nn, m, q = map(int, input().split())\nd = gcd(n, m)\nx = n // d\ny = m // d\nfor _ in range(q):\n    sx, sy, ex, ey = map(int, input().split())\n    p1 = 0\n    p2 = 0\n    if sx == 1:\n        p1 = (sy - 1) // x\n    else:\n        p1 = (sy - 1) // y\n    if ex == 1:\n        p2 = (ey - 1) // x\n    else:\n        p2 = (ey - 1) // y\n    if p1 == p2:\n        print('YES')\n    else:\n        print('NO')"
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
