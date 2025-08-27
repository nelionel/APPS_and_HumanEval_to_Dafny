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
        _SRC = "def get_bounds(points):\n    if len(points) == 1:\n        return points[:]\n    points.sort()\n    bounds = [points[0], points[1]]\n    for xi, yi in points[2:]:\n        while len(bounds) > 1 and not is_convex(bounds, xi, yi):\n            del bounds[-1]\n        bounds.append((xi, yi))\n    return bounds\n\n\ndef is_convex(bounds, x2, y2):\n    x1, y1 = bounds[-1]\n    x0, y0 = bounds[-2]\n    return (x1 - x0) * (y2 - y1) < (y1 - y0) * (x2 - x1)\n\n\n\ndef read_data():\n    n, p, q = map(int, input().split())\n    ABs = []\n    for i in range(n):\n        a, b = map(int, input().split())\n        ABs.append((a, b))\n    return n, p, q, ABs\n\ndef solve(n, p, q, ABs):\n    '''\n    min sum(ds)\n    s.t. sum(ds[i] * As[i]) >= p and sum(ds[i] * Bs[i]) >= q\n    '''\n    bounds = get_bounds(ABs)\n    a0, b0 = bounds[0]\n    if len(bounds) == 1:\n        return max(p/a0, q/b0)\n    record = float('Inf')\n    for a1, b1 in bounds[1:]:\n        steps = min(max(p/a0, q/b0), max(p/a1, q/b1))\n        den = a0 * b1 - b0 * a1\n        if den != 0:\n            r0 = (b1 * p - a1 * q)/den\n            r1 = - (b0 * p - a0 * q)/den\n            if r0 > 0 and r1 > 0:\n                steps = min(steps, r0 + r1)\n        a0 = a1\n        b0 = b1\n        record = min(record, steps)\n    return record\n\nn, p, q, ABs = read_data()\nprint(solve(n, p, q, ABs))"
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
