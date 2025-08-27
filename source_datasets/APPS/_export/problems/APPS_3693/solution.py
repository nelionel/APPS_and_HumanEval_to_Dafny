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
        _SRC = "a = list(map(int, input().split()))\nb = list(map(int, input().split()))\nx1 = min(a[0], a[2], a[4], a[6])\nx2 = max(a[0], a[2], a[4], a[6])\ny1 = min(a[1], a[3], a[5], a[7])\ny2 = max(a[1], a[3], a[5], a[7])\nd1 = min(b[0] - b[1], b[2] - b[3], b[4] - b[5], b[6] - b[7])\nd2 = max(b[0] - b[1], b[2] - b[3], b[4] - b[5], b[6] - b[7])\ns1 = min(b[0] + b[1], b[2] + b[3], b[4] + b[5], b[6] + b[7])\ns2 = max(b[0] + b[1], b[2] + b[3], b[4] + b[5], b[6] + b[7])\nfor x in range(-100, 101):\n    for y in range(-100, 101):\n        d = x - y\n        s = x + y\n        if x1 <= x <= x2 and y1 <= y <= y2 and s1 <= s <= s2 and d1 <= d <= d2:\n            print(\"YES\")\n            return\nprint(\"NO\")"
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
