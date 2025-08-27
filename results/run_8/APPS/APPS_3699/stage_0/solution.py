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
        _SRC = "from math import *\n\nax, ay, bx, by, cx, cy = [int(t) for t in input().split()]\nn = int(input())\ndist = 0\nmaxv = [[-inf, -inf], [-inf, -inf]]\nindex = [[0,0], [0,0]]\n\ndef update(d, idx, p):\n    nonlocal maxv, index\n    if d > maxv[p][0]:\n        maxv[p][1] = maxv[p][0]\n        index[p][1] = index[p][0]\n        maxv[p][0] = d\n        index[p][0] = idx\n    elif d > maxv[p][1]:\n        maxv[p][1] = d\n        index[p][1] = idx\n\nfor i in range(n):\n    x, y = [int(t) for t in input().split()]\n    bottle_recycle = sqrt((cx - x) ** 2 + (cy - y) ** 2)\n    dist += bottle_recycle * 2\n    dista = bottle_recycle - sqrt((ax - x) ** 2 + (ay - y) ** 2)\n    distb = bottle_recycle - sqrt((bx - x) ** 2 + (by - y) ** 2)\n    update(dista, i, 0)\n    update(distb, i, 1)\n\nans = dist - maxv[0][0]\nans = min(ans, dist - maxv[1][0])\nif(index[0][0] != index[1][0]):\n    ans = min(ans, dist - maxv[0][0] - maxv[1][0])\nelif(n > 1):\n    ans = min(ans, dist - maxv[0][1] - maxv[1][0], dist - maxv[0][0] - maxv[1][1])\nprint(ans)"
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
