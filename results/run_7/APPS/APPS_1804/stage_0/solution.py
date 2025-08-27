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
        _SRC = "#!/usr/bin/env python3\n\nn, m = list(map(int, input().split()))\nminx = miny = n + m\nmaxx = maxy = - minx\ndist = n + m + 1\n\nc = int(input())\nfor _ in range(c):\n    x, y = list(map(int, input().split()))\n    minx = min(minx, x - y)\n    miny = min(miny, x + y)\n    maxx = max(maxx, x - y)\n    maxy = max(maxy, x + y)\n\nh = int(input())\nfor i in range(h):\n    a, b = list(map(int, input().split()))\n    x = a - b\n    y = a + b\n    maxxy = max(\n        max(abs(minx - x), abs(maxx - x)),\n        max(abs(miny - y), abs(maxy - y))\n        )\n    if  maxxy < dist:\n        dist = maxxy\n        res = i + 1\n\nprint(dist)\nprint(res)\n"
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
