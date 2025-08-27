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
        _SRC = "n = int(input())\na = [int(i) for i in input().split()]\nminy = 0\nmaxy = 0\ns = 0\nfor i in range(n):\n    if i % 2 == 0:\n        s += a[i]\n    else:\n        s -= a[i]\n    maxy = max(s, maxy)\n    miny = min(s, miny)\ndif = maxy - miny\nsize = sum(a)\nres = [[\" \"] * size for i in range(dif)]\ncur = [maxy, 0]\nfor i in range(n):\n    if i % 2 == 0:\n        cur[0] -= 1\n    else:\n        cur[0] += 1\n    for j in range(a[i]):\n        if i % 2 == 0:\n            res[cur[0]][cur[1]] = \"/\"\n            cur[0] -= 1\n        else:\n            res[cur[0]][cur[1]] = \"\\\\\"\n            cur[0] += 1\n        cur[1] += 1\n\nfor i in res:\n    print(\"\".join(i))"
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
