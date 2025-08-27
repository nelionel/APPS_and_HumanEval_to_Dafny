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
        _SRC = "n = int(input())\ns = 0\nINF = 10**9\nminx = miny = INF\nmaxx = maxy = -INF\n\nfor i in range(n):\n    x1, y1, x2, y2 = list(map(int, input().split()))\n    s += abs(x1 - x2) * abs(y1 - y2)\n    minx = min(minx, x1, x2)\n    maxx = max(maxx, x1, x2)\n    miny = min(miny, y1, y2)\n    maxy = max(maxy, y1, y2)\n\nif (maxx - minx) == (maxy - miny) and s == (maxx - minx) ** 2:\n    print (\"YES\")\nelse:\n    print (\"NO\")\n"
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
