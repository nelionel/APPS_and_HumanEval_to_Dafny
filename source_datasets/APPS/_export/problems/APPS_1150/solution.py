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
        _SRC = "def f(x, y, a, b, n):\n    return a + (x - a) * cos[n] - (y - b) * sin[n], b + (x - a) * sin[n] + (y - b) * cos[n]\n\n\ndef check(p):\n    d = {}\n    for i in range(len(p) - 1):\n        for j in range(i + 1, len(p)):\n            dist = (p[i][0] - p[j][0]) ** 2 + (p[i][1] - p[j][1]) ** 2\n            d[dist] = d.get(dist, 0) + 1\n    if len(d) != 2:\n        return 0\n    a, b = sorted(d)\n    return 2 * a == b and d[a] == 4 and d[b] == 2\n\n\ncos, sin, variants = [1, 0, -1, 0], [0, 1, 0, -1], [[x, y, z, a] for x in range(4) for y in range(4) for z in range(4) for a in range(4)]\nfor t in range(int(input())):\n    moles, ans = [list(map(int, input().split())) for x in range(4)], 13\n    for a in variants:\n        if check([f(moles[i][0], moles[i][1], moles[i][2], moles[i][3], a[i]) for i in range(4)]):\n            ans = min(ans, sum(a))\n    print(ans if ans != 13 else -1)\n"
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
