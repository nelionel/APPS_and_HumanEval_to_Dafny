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
        _SRC = "import math\n\nn = int(input())\nxy = [list(map(float, input().split())) for _ in range(n)]\n\nret = 100000000\ndef update(px, py):\n    nonlocal ret\n    r = 0\n    for p in range(n):\n        r = max(r, math.hypot(px - xy[p][0], py - xy[p][1]))\n    ret = min(ret, r)\n\nfor i in range(n):\n    x1 = xy[i][0]\n    y1 = xy[i][1]\n    for j in range(i + 1, n):\n        x2 = xy[j][0]\n        y2 = xy[j][1]\n        update((x1 + x2) / 2, (y1 + y2) / 2)\n        for k in range(j + 1, n):\n            x3 = xy[k][0]\n            y3 = xy[k][1]\n\n            d = 2 * (y1 - y3) * (x1 - x2) - 2 * (y1 - y2) * (x1 - x3)\n            if d != 0:\n                px = ((y1 - y3) * (y1 ** 2 - y2 ** 2 + x1 ** 2 - x2 ** 2) - (y1 - y2) * (y1 ** 2 - y3 ** 2 + x1 ** 2 - x3 ** 2)) / d\n                py = ((x1 - x3) * (x1 ** 2 - x2 ** 2 + y1 ** 2 - y2 ** 2) - (x1 - x2) * (x1 ** 2 - x3 ** 2 + y1 ** 2 - y3 ** 2)) / -d\n                update(px, py)\n\nprint(ret)\n"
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
