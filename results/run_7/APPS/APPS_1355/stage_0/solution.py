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
        _SRC = "def main():\n    from math import hypot\n    n, m = list(map(int, input().split()))\n    vertices = list(tuple(map(float, input().split())) for _ in range(n))\n    ax, ay = vertices[-1]\n    for i, (bx, by) in enumerate(vertices):\n        vertices[i], ax, ay = (bx, by, bx - ax, by - ay), bx, by\n    for _ in range(m):\n        x0, y0, x1, y1 = list(map(float, input().split()))\n        x1 -= x0\n        y1 -= y0\n        bx, by = vertices[-1][:2]\n        tmp = (bx - x0) * y1 - (by - y0) * x1\n        t = -1 if tmp < 0 else 1 if tmp > 0 else 0\n        res = []\n        for bx, by, abx, aby in vertices:\n            s, tmp = t, (bx - x0) * y1 - (by - y0) * x1\n            t = -1 if tmp < 0 else 1 if tmp > 0 else 0\n            if s != t:\n                res.append((((bx - x0) * aby - (by - y0) * abx) / (x1 * aby - y1 * abx), s - t))\n        res.sort()\n        t, w = 0, 0.\n        for i, (tmp, s) in enumerate(res, -1):\n            if t:\n                w += tmp - res[i][0]\n            t += s\n        print(w * hypot(x1, y1))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
