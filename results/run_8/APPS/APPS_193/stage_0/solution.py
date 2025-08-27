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
        _SRC = "def seg(x, y, h):\n    A = [x - h, x + h]\n    B = [y - h, y + h]\n    Z = []\n    for a in A:\n        for b in B:\n            Z.append(a * b)\n    Z.sort()\n    return (Z[0], Z[-1])\n\ndef check(a, b, c, d, h):\n    x1, y1 = seg(a, d, h)\n    x2, y2 = seg(b, c, h)\n    return max(x1, x2) <= min(y1, y2)\n\na, b = list(map(int, input().split()))\nc, d = list(map(int, input().split()))\nl = 0\nr = max(abs(a), abs(b), abs(c), abs(d))\nfor i in range(100):\n    m = (l + r) / 2\n    if check(a, b, c, d, m):\n        r = m\n    else:\n        l = m\nprint((r + l) / 2)\n\n"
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
